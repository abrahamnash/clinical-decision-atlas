# Genetics and rare disease

[← Pathology and laboratory](pathology-and-laboratory.md) · [All specialties](README.md) · [Medication safety and care transitions →](medication-safety-and-care-transitions.md)

[Studies, code and data for this specialty](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/landscape/specialties/genetics-and-rare-disease.md)

**392 decisions across 112 clinical problems.** Open a problem to see its decisions, in order of care.

■ AI acts, a clinician checks samples: 3 · ● AI recommends, the clinician decides: 134 · ▲ AI informs, the clinician decides: 255

AI might help with 361 of these. The other 31 rest on human judgment.

> **Research only. No clinician has reviewed it. Never use it for patient care.** AI wrote it. Each decision says how far it has been checked.

<details>
<summary><b>Abnormal prenatal screen</b> (7)</summary>

**Offer fetal diagnosis for increased neck fluid when the fetal DNA screen is normal?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Placental sampling with microarray now / Early anatomy and heart ultrasound, then decide / Amniocentesis later with microarray, then exome if normal / No further tests
- *It depends on:* neck fluid thickness, cystic hygroma, other anomalies, weeks of pregnancy, family history, parents' wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: screening for fetal chromosomal abnormalities; ACOG: prenatal diagnostic testing
- *Documents:* [Practice Bulletin No. 162: Prenatal Diagnostic Testing for Genetic Disorders](https://doi.org/10.1097/aog.0000000000001405) (2016)
- <sub>`geneti-155`, checked by an AI acting as a specialist</sub>

**Test the fetus when a screen flags 22q11.2 deletion and ultrasound looks normal?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Amniocentesis or placental sampling with microarray / Fetal heart ultrasound first / Test the mother as well as the fetus / Test the baby at birth with calcium checks
- *It depends on:* chance the result is true, fetal heart and palate views, mother's own signs of the deletion, weeks of pregnancy, parents' wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SMFM: cell-free DNA screening; ACOG: screening for fetal chromosomal abnormalities
- *Documents:* [Society for Maternal-Fetal Medicine Consult Series #74: Cell-free DNA screening for…](https://doi.org/10.1002/pmf2.70139) (2025)
- <sub>`geneti-156`, checked by an AI acting as a specialist</sub>

**Test the fetus, the mother or both when a screen suggests a sex chromosome change?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Amniocentesis or placental sampling / Mother's chromosome test / Fetal and maternal tests together / Test the baby after birth
- *It depends on:* chromosome change flagged, ultrasound findings, mother's height, periods and age, past transplant or tumor, weeks of pregnancy, parents' wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SMFM: cell-free DNA screening; ACMG: noninvasive prenatal screening
- *Documents:* [Society for Maternal-Fetal Medicine Consult Series #74: Cell-free DNA screening for…](https://doi.org/10.1002/pmf2.70139) (2025)
- <sub>`geneti-157`, checked by an AI acting as a specialist</sub>

**Confirm a high-risk fetal DNA blood screen with placental sampling, amniocentesis or testing after birth?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Placental sampling / Amniocentesis / Detailed ultrasound only / Test after birth
- *It depends on:* condition flagged, chance the result is true, maternal age, ultrasound findings, risk of placental mosaicism, weeks of pregnancy, parental wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: screening for fetal chromosomal abnormalities; SMFM: cell-free DNA screening
- *Documents:* [Society for Maternal-Fetal Medicine Consult Series #74: Cell-free DNA screening for…](https://doi.org/10.1002/pmf2.70139) (2025); [Noninvasive prenatal screening (NIPS) for fetal chromosome abnormalities in a general-risk…](https://doi.org/10.1016/j.gim.2022.11.004) (2023); [Practice Bulletin No. 162: Prenatal Diagnostic Testing for Genetic Disorders](https://doi.org/10.1097/aog.0000000000001405) (2016)
- <sub>`geneti-017`, checked by an AI acting as a specialist</sub>

**Go on to amniocentesis when placental sampling shows a mix of normal and abnormal cells?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Amniocentesis with detailed ultrasound / Add a test for both copies from one parent / Ultrasound and growth checks only / Test after birth
- *It depends on:* chromosome involved, which cell layers, share of abnormal cells, imprinted chromosome, ultrasound growth and anatomy, weeks of pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: prenatal diagnostic testing; ACMG: uniparental disomy testing
- *Documents:* [Practice Bulletin No. 162: Prenatal Diagnostic Testing for Genetic Disorders](https://doi.org/10.1097/aog.0000000000001405) (2016)
- <sub>`geneti-158`, checked by an AI acting as a specialist</sub>

**Investigate the mother for cancer when a fetal DNA screen shows several chromosome changes or no clear result?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Whole-body MRI and blood tests for the mother / Fetal diagnostic test first / Repeat the screen / Reassure
- *It depends on:* pattern of chromosome changes, fetal ultrasound, diagnostic fetal result, maternal symptoms, blood count, weeks of pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACMG: noninvasive prenatal screening; ACOG: screening for fetal chromosomal abnormalities
- *Documents:* [Society for Maternal-Fetal Medicine Consult Series #74: Cell-free DNA screening for…](https://doi.org/10.1002/pmf2.70139) (2025)
- <sub>`geneti-136`, checked by an AI acting as a specialist</sub>

**Which next step for a high-risk fetal DNA result in twins, including after early loss of one twin?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Diagnostic sampling of each living twin / Detailed ultrasound first, then decide / Test after birth
- *It depends on:* shared or separate placentas, weeks since the loss, chromosome flagged, ultrasound of each twin, parents' wishes, procedure risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SMFM: cell-free DNA screening; ACOG: screening for fetal chromosomal abnormalities
- *Documents:* [Society for Maternal-Fetal Medicine Consult Series #74: Cell-free DNA screening for…](https://doi.org/10.1002/pmf2.70139) (2025)
- <sub>`geneti-159`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Achondroplasia</b> (2)</summary>

**Order a sleep study in the first year for a baby with achondroplasia who seems to breathe well?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Sleep study now / Sleep study plus neck MRI together / Examine closely and test if signs appear
- *It depends on:* age, head and neck control, reflexes, pauses or sweating in sleep, skull base imaging, weight gain, altitude
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: health supervision for people with achondroplasia
- *Documents:* [Health Supervision for People With Achondroplasia](https://doi.org/10.1542/peds.2020-1010) (2020)
- <sub>`geneti-160`, checked by an AI acting as a specialist</sub>

**Refer an infant with achondroplasia for neck decompression when MRI shows a narrow skull base opening?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Urgent neurosurgery referral / Sleep study and repeat MRI soon / Routine surveillance
- *It depends on:* cord compression or signal change, central sleep apnea, reflexes and tone, age, head growth, anesthetic risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: health supervision for people with achondroplasia
- *Documents:* [Health Supervision for People With Achondroplasia](https://doi.org/10.1542/peds.2020-1010) (2020)
- <sub>`geneti-137`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Acid sphingomyelinase deficiency</b> (3)</summary>

**Test acid sphingomyelinase when a large spleen looks like Gaucher disease but that enzyme is normal?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Enzyme test for acid sphingomyelinase / Combined lysosomal gene panel / Bone marrow or liver biopsy / Hematology workup first
- *It depends on:* lung changes on CT, HDL cholesterol, foam cells, liver tests, neurologic signs, lyso-sphingomyelin level
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: GeneReviews acid sphingomyelinase deficiency; ACMG: lysosomal storage disease diagnosis
- <sub>`geneti-018`, checked by an AI acting as a specialist</sub>

**Start olipudase alfa now in a person with mild chronic disease, or watch?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start olipudase alfa / Watch lungs, liver and spleen on a schedule / Repeat lung tests soon then decide
- *It depends on:* lung gas transfer, spleen size and platelets, growth in a child, liver scarring, brain signs, travel for slow dose build-up
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: olipudase alfa label; NIH: GeneReviews acid sphingomyelinase deficiency
- <sub>`geneti-161`, checked by an AI acting as a specialist</sub>

**Resume olipudase alfa at the same dose or step back after missed doses or raised liver enzymes?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Resume at same dose / Step back and rebuild / Hold until liver tests settle
- *It depends on:* number of missed doses, current step in dose build-up, liver enzyme trend, earlier reactions, fever or infection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: olipudase alfa label
- <sub>`geneti-019`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Acute porphyria</b> (7)</summary>

**Trust one normal urine porphobilinogen taken after the pain has passed?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Repeat urine during the next attack / Gene test now / Accept as negative when taken in severe pain
- *It depends on:* days since the attack, porphobilinogen per creatinine, sample kept from light, past attacks, family history, hemin already given
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: acute hepatic porphyria; NIH: GeneReviews acute intermittent porphyria
- *Documents:* [Guidelines for the management of acute porphyria: recommendations from the International…](https://doi.org/10.1016/s2352-3026%2826%2900044-x) (2026)
- <sub>`geneti-162`, checked by an AI acting as a specialist</sub>

**Give hemin before confirmation when severe belly pain and weakness suggest an acute porphyria attack?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Save urine then give hemin now / Glucose and same-day urine result when strength is normal / Stop triggers and look for a surgical cause
- *It depends on:* urine porphobilinogen sent or pending, muscle weakness and breathing, sodium, seizures, trigger drug, known porphyria or past attacks
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: GeneReviews acute intermittent porphyria; AGA: acute hepatic porphyria
- *Documents:* [Guidelines for the management of acute porphyria: recommendations from the International…](https://doi.org/10.1016/s2352-3026%2826%2900044-x) (2026)
- <sub>`geneti-020`, checked by an AI acting as a specialist</sub>

**Start preventive givosiran or scheduled hemin for repeated acute porphyria attacks?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Givosiran / Scheduled hemin / Hormone suppression if attacks follow periods / Trigger control only
- *It depends on:* attacks per year, pain between attacks, kidney and liver function, iron overload, vein access, pregnancy plans
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: givosiran and hemin labels; AGA: acute hepatic porphyria
- *Documents:* [Guidelines for the management of acute porphyria: recommendations from the International…](https://doi.org/10.1016/s2352-3026%2826%2900044-x) (2026)
- <sub>`geneti-021`, checked by an AI acting as a specialist</sub>

**Move a patient to ICU when sodium falls or limbs weaken during a porphyria attack?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ICU now with hemin running / Monitored bed with breathing tests every few hours / Ward care when sodium and strength are stable
- *It depends on:* sodium and speed of fall, vital capacity, weakness spread, swallowing, seizures, heart rate and blood pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: acute hepatic porphyria; NIH: GeneReviews acute intermittent porphyria
- *Documents:* [Guidelines for the management of acute porphyria: recommendations from the International…](https://doi.org/10.1016/s2352-3026%2826%2900044-x) (2026)
- <sub>`geneti-163`, checked by an AI acting as a specialist</sub>

**Prescribe a needed drug with unclear safety in porphyria, or find another?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Choose a safer drug / Give it with urine and symptom checks / Seek porphyria specialist advice first
- *It depends on:* porphyria drug database rating, urgency of need, safer alternatives, recent attacks, planned length of use
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* American Porphyria Foundation: drug safety database; AGA: acute hepatic porphyria
- *Documents:* [Guidelines for the management of acute porphyria: recommendations from the International…](https://doi.org/10.1016/s2352-3026%2826%2900044-x) (2026)
- <sub>`geneti-022`, checked by an AI acting as a specialist</sub>

**Start regular liver ultrasound for cancer in a person with acute porphyria but no cirrhosis?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Ultrasound every six months with or without AFP / No scans until risk rises / Contrast MRI when ultrasound is poor
- *It depends on:* age over 50, urine porphobilinogen, past attacks, known liver disease, diabetes or alcohol, fitness for cancer treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: GeneReviews acute intermittent porphyria
- *Documents:* [Guidelines for the management of acute porphyria: recommendations from the International…](https://doi.org/10.1016/s2352-3026%2826%2900044-x) (2026)
- <sub>`geneti-164`, checked by an AI acting as a specialist</sub>

**Test well relatives after acute porphyria is found, and at what age?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Gene test all adult relatives / Test children before puberty / Measure urine porphobilinogen when no family variant is known / Give drug-avoidance advice and test later
- *It depends on:* known family variant, age and puberty, planned drugs or surgery, relative's wishes, insurance worries
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: GeneReviews acute intermittent porphyria; AGA: acute hepatic porphyria
- *Documents:* [Guidelines for the management of acute porphyria: recommendations from the International…](https://doi.org/10.1016/s2352-3026%2826%2900044-x) (2026)
- <sub>`geneti-165`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Adrenoleukodystrophy</b> (4)</summary>

**Give emergency steroid before cortisol returns to a vomiting boy with adrenoleukodystrophy?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Draw blood then inject steroid at once / Raised oral dose with same-day review if keeping it down / Await same-day cortisol when alert with normal pressure, sugar and salts
- *It depends on:* blood pressure, alertness, glucose, sodium and potassium, known adrenal failure, missed steroid doses, fever
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Endocrine Society: primary adrenal insufficiency; NIH: GeneReviews X-linked adrenoleukodystrophy
- *Documents:* [International Recommendations for the Diagnosis and Management of Patients With…](https://doi.org/10.1212/wnl.0000000000201374) (2022)
- <sub>`geneti-166`, checked by an AI acting as a specialist</sub>

**Offer donor transplant to a man with a new brain lesion from adrenoleukodystrophy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Urgent transplant referral / Repeat contrast MRI within weeks / Supportive care when disease is advanced
- *It depends on:* MRI severity score, contrast enhancement, walking disability from spinal cord disease, thinking tests, donor match, age and fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: GeneReviews X-linked adrenoleukodystrophy
- *Documents:* [International Recommendations for the Diagnosis and Management of Patients With…](https://doi.org/10.1212/wnl.0000000000201374) (2022)
- <sub>`geneti-167`, checked by an AI acting as a specialist</sub>

**Add an MRI to adrenal blood tests at this visit for a well boy with adrenoleukodystrophy?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Adrenal tests plus MRI / Adrenal tests only until MRI is due / Contrast MRI and urgent specialist call for any change
- *It depends on:* age, date of last MRI, last morning cortisol and ACTH, school or behavior change, sedation need, earlier unclear MRI
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: GeneReviews X-linked adrenoleukodystrophy
- *Documents:* [International Recommendations for the Diagnosis and Management of Patients With…](https://doi.org/10.1212/wnl.0000000000201374) (2022); [Use of Brain MRI in Cerebral Adrenoleukodystrophy: International Recommendations for…](https://doi.org/10.1212/wnl.0000000000214657) (2026)
- <sub>`geneti-168`, checked by an AI acting as a specialist</sub>

**Refer a boy for transplant or gene therapy at the first brain MRI change in adrenoleukodystrophy?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer for donor transplant / Refer for gene therapy only if no matched donor / Repeat MRI at a short interval
- *It depends on:* MRI severity score, contrast enhancement, age, neurologic function, donor match, blood cancer risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: elivaldogene autotemcel label; NIH: GeneReviews X-linked adrenoleukodystrophy
- *Documents:* [International Recommendations for the Diagnosis and Management of Patients With…](https://doi.org/10.1212/wnl.0000000000201374) (2022); [Use of Brain MRI in Cerebral Adrenoleukodystrophy: International Recommendations for…](https://doi.org/10.1212/wnl.0000000000214657) (2026); [FDA Approves Required Labeling Changes for Increased Risk of Hematologic Malignancy Following…](https://www.fda.gov/vaccines-blood-biologics/fda-approves-required-labeling-changes-increased-risk-hematologic-malignancy-following-treatment) (2025)
- <sub>`geneti-001`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Alpha-mannosidosis</b> (1)</summary>

**Choose donor transplant or velmanase alfa for a young child with alpha-mannosidosis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Donor transplant / Velmanase alfa infusions / Supportive care with hearing aids and infection control
- *It depends on:* age, developmental level, hearing and infections, donor match, brain involvement, infusion access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: velmanase alfa label; NIH: GeneReviews alpha-mannosidosis
- <sub>`geneti-169`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Batten disease and gangliosidoses</b> (3)</summary>

**Bring in a child with fever days after enzyme was given through a brain device?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency visit with device fluid sample and antibiotics / Emergency assessment before any tap / Same-day clinic when mild and another source is clear
- *It depends on:* hours since infusion, temperature, headache, vomiting or sleepiness, scalp redness or leak, seizures, other clear source
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: cerliponase alfa label; IDSA: healthcare-associated ventriculitis and meningitis
- *Documents:* [2017 Infectious Diseases Society of America's Clinical Practice Guidelines for…](https://doi.org/10.1093/cid/ciw861) (2017)
- <sub>`geneti-170`, checked by an AI acting as a specialist</sub>

**Test for CLN2 disease now in a late-talking young child with a first unprovoked seizure?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Send TPP1 enzyme test now / Epilepsy gene panel including TPP1 / Treat seizures and test only if skills are lost
- *It depends on:* age, speech delay, skill loss, unsteady walking, EEG response to slow flashes, turnaround of the epilepsy gene panel
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACMG: lysosomal storage disease diagnosis
- <sub>`geneti-171`, checked by an AI acting as a specialist</sub>

**Stop brain-infused enzyme when a child with CLN2 disease no longer walks or speaks?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Continue with a review date / Stop and focus on comfort / Lengthen visits by agreement and reassess
- *It depends on:* motor and language score trend, seizures and comfort, device infections, infusion burden, vision, family goals
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* FDA: cerliponase alfa label; AAP: pediatric palliative care
- <sub>`geneti-172`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Carrier screening</b> (5)</summary>

**Offer expanded carrier screening, or only tests chosen by family history, before or early in pregnancy?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Expanded panel / Limited panel offered to everyone / Tests chosen by family history and ancestry / Decline screening
- *It depends on:* country and funded program, family history, blood relation between partners, ancestry, weeks of pregnancy, partner availability, earlier screening
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACMG: carrier screening; CCMG: reproductive carrier screening
- *Documents:* [Reproductive carrier screening for genetic disorders: position statement of the Canadian…](https://doi.org/10.1136/jmg-2025-110871) (2025)
- <sub>`geneti-023`, checked by an AI acting as a specialist</sub>

**Choose placental sampling, amniocentesis or testing after birth in a fragile X premutation carrier?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Placental sampling with later confirmation if unclear / Amniocentesis / Test the child after birth / No test
- *It depends on:* repeat length, AGG interruptions, weeks of pregnancy, family member with the full mutation, limits of methylation results in placenta, parents' wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: carrier screening for genetic conditions; ACMG: fragile X testing
- *Documents:* [Practice Bulletin No. 162: Prenatal Diagnostic Testing for Genetic Disorders](https://doi.org/10.1097/aog.0000000000001405) (2016)
- <sub>`geneti-173`, checked by an AI acting as a specialist</sub>

**Retest a partner with a wider panel when the two carrier reports used different gene lists?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Full sequencing of the matching gene in the partner / Accept the narrow test and state the remaining risk / Test both partners again on one shared panel
- *It depends on:* genes on each panel, variant found in the first partner, detection rate in the partner's ancestry, weeks of pregnancy, condition severity
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACMG: carrier screening; ACOG: carrier screening for genetic conditions
- <sub>`geneti-174`, checked by an AI acting as a specialist</sub>

**Test the fetus when one partner is a carrier and the other cannot be tested?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Estimate risk and rely on newborn testing / Fetal DNA blood test for that gene / Placental sampling or amniocentesis
- *It depends on:* condition severity, carrier rate in the partner's ancestry, weeks of pregnancy, treatment needed at birth, fetal DNA test available for that gene, parents' wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: carrier screening for genetic conditions; ACMG: carrier screening
- <sub>`geneti-175`, checked by an AI acting as a specialist</sub>

**Accept an egg or sperm donor who carries a recessive gene variant?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Accept after a negative test in the other genetic parent / Choose another donor / Accept with embryo testing
- *It depends on:* condition severity, recipient partner's carrier result and test coverage, other donors available, embryo testing possible, donor match wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASRM: gamete and embryo donation
- *Documents:* [Gamete and embryo donation guidance](https://doi.org/10.1016/j.fertnstert.2024.06.004) (2024)
- <sub>`geneti-176`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cascade testing</b> (4)</summary>

**Order only the family's known variant, or a full gene panel, for a relative?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Single variant test / Full panel / Single variant now and panel if the history suggests
- *It depends on:* family report in hand, cancers or illness on the other side, ancestry, relative's own symptoms, age of the first test
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: genetic familial high-risk assessment; NSGC: hereditary cancer testing
- <sub>`geneti-367`, draft</sub>

**Test a relative now when the family's laboratory report can't be obtained?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Wait and request the report / Test an affected relative first / Full panel now with limits explained
- *It depends on:* exact variant known or hearsay, affected relative willing to be tested, urgency, which laboratory ran it, release form signed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NSGC: hereditary cancer testing; NCCN: genetic familial high-risk assessment
- <sub>`geneti-368`, draft</sub>

**Who contacts at-risk relatives: the patient, the clinic or a public health program?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Patient with a family letter / Clinic contacts with permission / Public health program / Repeat reminder at next visit
- *It depends on:* patient's consent, family closeness, urgency of the condition, relatives' location, language, state program available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: tier 1 genomic applications; NSGC: family communication
- <sub>`geneti-369`, draft</sub>

**Stop extra heart or cancer checks after a relative tests negative for the family variant?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Return to average-risk checks / Keep extra checks for another reason / Confirm the variant first
- *It depends on:* variant certainty, sample and laboratory, other side of the family, own past findings, guideline for average risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: genetic familial high-risk assessment; AHA: genetic testing for inherited heart disease
- <sub>`geneti-370`, draft</sub>

</details>

<details>
<summary><b>Congenital adrenal hyperplasia</b> (1)</summary>

**Bring in a newborn with a high 17-hydroxyprogesterone screen today, or repeat the sample?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency visit with electrolytes and steroid cover / Same-day clinic with confirmatory bloods / Repeat screen only
- *It depends on:* screen level for weight and gestation, sex and genital appearance, age in days, feeding and weight loss, sodium and potassium, prematurity or illness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACMG: newborn screening ACT sheets; Endocrine Society: congenital adrenal hyperplasia
- *Documents:* [Congenital Adrenal Hyperplasia Due to Steroid 21-Hydroxylase Deficiency: An Endocrine Society…](https://doi.org/10.1210/jc.2018-01865) (2018)
- <sub>`geneti-138`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Consumer genetic test result</b> (2)</summary>

**Confirm a consumer or raw-data DNA finding in a clinical laboratory before changing care?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Confirm in a clinical laboratory first / Order a full clinical panel instead / Reassure without testing
- *It depends on:* gene and variant reported, test method, personal and family history, action being considered, anxiety, cost of confirmation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACMG: direct-to-consumer genetic testing; FDA: direct-to-consumer tests
- <sub>`geneti-139`, checked by an AI acting as a specialist</sub>

**Order full clinical BRCA testing after a negative consumer DNA test in a person with family cancer?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Order a clinical multigene panel / Test the affected relative first / Test only for the known family variant / Routine screening if family history is low risk
- *It depends on:* variants the kit covers, relatives with breast or ovarian cancer and their ages, ancestry, living affected relative, known family variant
- *AI:* ● recommends. Today: early research
- *Guidance to check:* USPSTF: BRCA-related cancer risk assessment; FDA: direct-to-consumer tests
- *Documents:* [Risk Assessment, Genetic Counseling, and Genetic Testing for BRCA-Related Cancer: US…](https://doi.org/10.1001/jama.2019.10987) (2019)
- <sub>`geneti-177`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Critically ill newborn</b> (2)</summary>

**Send rapid genome sequencing now in a critically ill newborn without a clear cause?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Rapid genome now / Targeted panel / Standard exome / Wait for first-line results
- *It depends on:* organ systems affected, seizures or low tone, metabolic results, likely alternative cause, parent samples, treatment decisions pending
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACMG: exome and genome sequencing for congenital anomalies or developmental delay
- *Documents:* [Exome and genome sequencing for pediatric patients with congenital anomalies or intellectual…](https://doi.org/10.1038/s41436-021-01242-6) (2021)
- <sub>`geneti-024`, checked by an AI acting as a specialist</sub>

**Limit intensive care when a rapid genome result predicts early death or severe disability?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Continue full treatment with set review / Time-limited trial / Comfort-focused care
- *It depends on:* certainty of the diagnosis, range of outcomes for that gene, treatment available, current organ failure, parents' goals, second opinion
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: life-sustaining treatment decisions; AAP: pediatric palliative care
- *Documents:* [Guideline on the Care and Management of Pediatric and Neonatal Intensive Care Patients at the…](https://www.sccm.org/category?cat=Guidelines) (2026)
- <sub>`geneti-178`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cystic fibrosis</b> (1)</summary>

**Continue a CFTR modulator when liver tests rise or mood worsens?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue with closer checks / Lower the dose / Pause, recheck and restart if settled / Switch to another modulator
- *It depends on:* size of liver test rise and bilirubin, known cirrhosis, mood and suicide risk, interacting medicines, time since start, lung benefit so far
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Cystic Fibrosis Foundation: CFTR modulator therapy; FDA: CFTR modulator labels
- <sub>`geneti-140`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cystinosis</b> (3)</summary>

**Test for cystinosis when a toddler has poor growth, thirst and sugar in the urine with normal glucose?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Send white cell cystine now / Eye slit-lamp examination first / Kidney tubule gene panel / Look for drug or toxin cause
- *It depends on:* age in months, bicarbonate, phosphate, urine amino acids, rickets, eye crystals, eGFR
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: GeneReviews cystinosis
- *Documents:* [Clinical practice recommendations for the diagnosis and management of nephropathic cystinosis](https://doi.org/10.1038/s41581-026-01089-7) (2026)
- <sub>`geneti-025`, checked by an AI acting as a specialist</sub>

**Raise cysteamine or fix timing and adherence when the white cell cystine level is high?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Repeat a correctly timed sample / Raise dose slowly / Switch to delayed-release form / Treat side effects and support adherence
- *It depends on:* time from dose to sample, missed night doses, formulation, stomach side effects, weight change, body odor concerns
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: cysteamine labels; NIH: GeneReviews cystinosis
- *Documents:* [Clinical practice recommendations for the diagnosis and management of nephropathic cystinosis](https://doi.org/10.1038/s41581-026-01089-7) (2026)
- <sub>`geneti-026`, checked by an AI acting as a specialist</sub>

**Which next step when an adult with cystinosis has new hand weakness or trouble swallowing?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Swallow X-ray plus nerve and muscle tests / Fix doses or raise cysteamine / Stop a medicine that harms muscle and recheck
- *It depends on:* white cell cystine, missed cysteamine doses, swallow test, choking or chest infections, lung capacity, statin or transplant medicines
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: GeneReviews cystinosis
- *Documents:* [Clinical practice recommendations for the diagnosis and management of nephropathic cystinosis](https://doi.org/10.1038/s41581-026-01089-7) (2026)
- <sub>`geneti-179`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Developmental delay</b> (2)</summary>

**Offer gene testing to an adult with intellectual disability who has never been tested?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Exome or genome sequencing / Microarray and fragile X test / Targeted test for a recognized syndrome / No testing
- *It depends on:* cause known or not, seizures or new illness, features of a syndrome, relatives planning children, consent and capacity, earlier test type
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACMG: exome and genome sequencing in developmental delay
- *Documents:* [Exome and genome sequencing for pediatric patients with congenital anomalies or intellectual…](https://doi.org/10.1038/s41436-021-01242-6) (2021)
- <sub>`geneti-180`, checked by an AI acting as a specialist</sub>

**Order exome or genome sequencing first, or a chromosome microarray and fragile X test?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Exome or genome first / Microarray and fragile X first / Single-gene or panel test
- *It depends on:* birth defects, seizures, autism features, family history, parent samples available, insurance coverage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACMG: exome and genome sequencing in developmental delay; AAP: genetic evaluation of developmental delay
- *Documents:* [Exome and genome sequencing for pediatric patients with congenital anomalies or intellectual…](https://doi.org/10.1038/s41436-021-01242-6) (2021); [Genetic Evaluation of the Child With Intellectual Disability or Global Developmental Delay:…](https://doi.org/10.1542/peds.2025-072219) (2025)
- *Also faced in:* [Pediatrics and newborn care](pediatrics-and-newborn-care.md)
- <sub>`geneti-027`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Down syndrome</b> (4)</summary>

**Order neck X-rays before anesthesia or sport in a person with Down syndrome?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Examine and ask about symptoms only / Bending neck X-rays / Urgent neck MRI and spine surgery advice for nerve signs
- *It depends on:* gait change or clumsiness, neck pain or head tilt, reflexes, new bladder problems, age, planned neck position
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: health supervision in Down syndrome; Global Down Syndrome Foundation: adult medical care
- *Documents:* [Health Supervision for Children and Adolescents With Down Syndrome](https://doi.org/10.1542/peds.2022-057010) (2022); [Medical Care of Adults With Down Syndrome: A Clinical Guideline](https://doi.org/10.1001/jama.2020.17024) (2020)
- <sub>`geneti-181`, checked by an AI acting as a specialist</sub>

**Which workup when a teenager with Down syndrome suddenly loses speech or daily skills?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Blood tests, brain MRI, EEG and spinal tap together / Thyroid, sleep and mood causes first / Lorazepam challenge for catatonia while tests run
- *It depends on:* speed of loss, catatonia signs, sleep apnea, thyroid and celiac tests, recent stress or infection, seizures
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: health supervision in Down syndrome
- *Documents:* [Assessment and Diagnosis of Down Syndrome Regression Disorder: International Expert Consensus](https://doi.org/10.3389/fneur.2022.940175) (2022)
- <sub>`geneti-182`, checked by an AI acting as a specialist</sub>

**Call it Alzheimer disease when an adult with Down syndrome over 40 is losing skills?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat reversible causes and retest / Diagnose and offer a dementia drug / Brain MRI and memory clinic review with biomarkers
- *It depends on:* own past level of skills, new seizures, sleep apnea, thyroid and B12, hearing and vision, recent loss or low mood
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Global Down Syndrome Foundation: adult medical care
- *Documents:* [Medical Care of Adults With Down Syndrome: A Clinical Guideline](https://doi.org/10.1001/jama.2020.17024) (2020)
- <sub>`geneti-183`, checked by an AI acting as a specialist</sub>

**Treat or watch the leukemia-like blood state in a newborn with Down syndrome?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Low-dose cytarabine / Watch with frequent blood counts / Exchange transfusion then cytarabine for very high counts
- *It depends on:* white cell and blast count, liver size and bilirubin, fluid around heart or lungs, breathing effort, clotting, GATA1 result
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: health supervision in Down syndrome; COG: myeloid disease of Down syndrome
- <sub>`geneti-184`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Drug-gene alerts</b> (2)</summary>

**Show a pop-up, a quiet note or nothing when a prescription meets a drug-gene result?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Interrupting alert / Passive note / Send to the pharmacist to review / No alert
- *It depends on:* strength of evidence, harm if missed, dose ordered, patient already stable on it, result source, other alerts firing
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CPIC: clinical decision support for pharmacogenetics; ISMP: computerized alerts
- <sub>`geneti-380`, draft</sub>

**Who carries a drug-gene result into the next hospital's or pharmacy's record?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Pharmacist enters it as a lasting alert / Send a letter to the pharmacy / Give the patient a card and ask to confirm
- *It depends on:* result format, laboratory certified or consumer test, drugs likely to be used, shared record system, patient card or app
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CPIC: clinical decision support for pharmacogenetics; ASHP: pharmacogenomics
- <sub>`geneti-381`, draft</sub>

</details>

<details>
<summary><b>Drug-gene interaction</b> (6)</summary>

**Order a multi-drug gene panel before any drug problem, or one gene test when a drug needs it?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Panel now with results in the record / Single gene test at the time of prescribing / No gene test and usual monitoring
- *It depends on:* number of medicines, drugs likely soon, past severe reaction, record system that can alert prescribers, coverage, ancestry coverage of the panel
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CPIC: gene and drug guidelines; FDA: table of pharmacogenetic associations
- <sub>`geneti-185`, checked by an AI acting as a specialist</sub>

**Switch from clopidogrel when a CYP2C19 loss variant is found after a coronary stent?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Prasugrel if no past stroke / Ticagrelor / Keep clopidogrel because bleeding risk is high
- *It depends on:* one or two loss variants, time since stent, past stroke or brain bleed, bleeding risk, age and weight, anticoagulant use, breathlessness or slow heart rate
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* CPIC: CYP2C19 and clopidogrel; FDA: clopidogrel label
- *Documents:* [Clinical Pharmacogenetics Implementation Consortium Guideline for CYP2C19 Genotype and…](https://doi.org/10.1002/cpt.2526) (2022)
- <sub>`geneti-186`, checked by an AI acting as a specialist</sub>

**Give gentamicin to a septic newborn when deafness from antibiotics runs in the mother's family?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Another effective antibiotic combination now / Gentamicin now without delay / Gentamicin now, then stop if a rapid gene test is positive
- *It depends on:* how ill the baby is, mother's gene result, rapid test time, likely bacteria, safer antibiotic available, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CPIC: aminoglycosides and MT-RNR1; AAP: early-onset neonatal sepsis
- <sub>`geneti-187`, checked by an AI acting as a specialist</sub>

**How far to lower starting mercaptopurine in a child with leukemia and a TPMT or NUDT15 variant?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Usual start with close blood counts / Reduced start and adjust by counts / Greatly reduced dose on fewer days each week
- *It depends on:* TPMT result, NUDT15 result, variants in both genes, starting dose in the protocol, other marrow-lowering drugs, infection risk
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* CPIC: thiopurines with TPMT and NUDT15; FDA: mercaptopurine label
- *Documents:* [Clinical Pharmacogenetics Implementation Consortium (CPIC) Guideline for Thiopurine Dosing…](https://doi.org/10.1002/cpt.70209) (2026)
- <sub>`geneti-188`, checked by an AI acting as a specialist</sub>

**Test DPYD before fluorouracil or capecitabine, and reduce the dose if a variant is found?**

- *When:* Dose and deliver · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Test before first dose / Start reduced dose while waiting / Use another drug / Start full dose
- *It depends on:* DPYD result, ancestry and test coverage, treatment urgency, treatment aim, kidney function, past toxicity
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* CPIC: DPYD and fluoropyrimidines; FDA: fluorouracil and capecitabine labels
- *Documents:* [Safety labeling update for capecitabine and fluorouracil (5-FU) on risks associated with…](https://www.fda.gov/drugs/resources-information-approved-drugs/safety-labeling-update-capecitabine-and-fluorouracil-5-fu-risks-associated-dihydropyrimidine) (2026)
- <sub>`geneti-141`, checked by an AI acting as a specialist</sub>

**Change hormone treatment when a CYP2D6 test suggests tamoxifen is poorly activated?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep tamoxifen and disregard the test / Replace the interacting medicine and keep tamoxifen / Aromatase inhibitor, with ovarian suppression before menopause / Higher tamoxifen dose with specialist advice
- *It depends on:* metabolizer status, menopause status, cancer recurrence risk, interacting antidepressant, clot risk, bone density, purpose of tamoxifen
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* CPIC: CYP2D6 and tamoxifen; NCCN: breast cancer
- *Documents:* [Clinical Pharmacogenetics Implementation Consortium (CPIC) Guideline for CYP2D6 and Tamoxifen…](https://doi.org/10.1002/cpt.1007) (2018)
- <sub>`geneti-189`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Duchenne muscular dystrophy</b> (5)</summary>

**Which heart check for a woman who carries a Duchenne gene change and feels well?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* ECG and echo now, repeat every few years / Heart MRI with contrast / Wait for symptoms after a normal first scan
- *It depends on:* age, creatine kinase, muscle weakness, ECG, pregnancy plans, last heart scan
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Duchenne muscular dystrophy care considerations; AHA: heart disease in neuromuscular disorders
- *Documents:* [Diagnosis and management of Duchenne muscular dystrophy, part 2: respiratory, cardiac, bone…](https://doi.org/10.1016/s1474-4422%2818%2930025-5) (2018)
- <sub>`geneti-190`, checked by an AI acting as a specialist</sub>

**Treat sudden breathlessness or confusion after a fall as fat embolism in a boy with Duchenne?**

- *When:* Triage · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat as fat embolism and move to intensive care / Scan for a clot while supporting breathing / Treat heart failure or pneumonia first when signs fit
- *It depends on:* time since fall or fracture, oxygen level, confusion, rash or fever, chest scan, heart function, steroid use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: Duchenne muscular dystrophy care considerations
- *Documents:* [Diagnosis and management of Duchenne muscular dystrophy, part 2: respiratory, cardiac, bone…](https://doi.org/10.1016/s1474-4422%2818%2930025-5) (2018)
- <sub>`geneti-191`, checked by an AI acting as a specialist</sub>

**Order gene sequencing or a muscle biopsy when the deletion test is negative in suspected Duchenne?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Full dystrophin sequencing / Neuromuscular gene panel / Muscle biopsy with protein and RNA study
- *It depends on:* creatine kinase level, age at walking, calf size, family history, duplication testing done, sex
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Duchenne muscular dystrophy care considerations; NIH: GeneReviews dystrophinopathies
- *Documents:* [Diagnosis and management of Duchenne muscular dystrophy, part 1: diagnosis, and neuromuscular,…](https://doi.org/10.1016/s1474-4422%2818%2930024-3) (2018)
- <sub>`geneti-028`, checked by an AI acting as a specialist</sub>

**Start steroids now in a young boy with Duchenne, and which steroid?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Prednisone / Deflazacort / Vamorolone / Delay start until vaccines are complete
- *It depends on:* age, motor plateau, vaccines complete, weight, behavior, bone health and growth, gene therapy plans
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: Duchenne muscular dystrophy care considerations; FDA: deflazacort and vamorolone labels
- *Documents:* [Diagnosis and management of Duchenne muscular dystrophy, part 1: diagnosis, and neuromuscular,…](https://doi.org/10.1016/s1474-4422%2818%2930024-3) (2018)
- <sub>`geneti-029`, checked by an AI acting as a specialist</sub>

**Give stress-dose steroids at home, or in hospital, to a vomiting boy on daily steroids for Duchenne?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Injection at home then emergency visit / Emergency visit for intravenous steroid and fluids / Higher dose by mouth when he keeps it down
- *It depends on:* missed doses, vomiting, alertness and blood pressure, sodium and glucose, fever or fracture, daily steroid dose and length
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: Duchenne muscular dystrophy care considerations; Pediatric Endocrine Society: adrenal insufficiency
- *Documents:* [Diagnosis and management of Duchenne muscular dystrophy, part 1: diagnosis, and neuromuscular,…](https://doi.org/10.1016/s1474-4422%2818%2930024-3) (2018)
- <sub>`geneti-192`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Emergency letter</b> (1)</summary>

**Follow the family's emergency letter at once, or call the metabolic team first?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start the letter's steps and call alongside / Start glucose and early tests, then call to confirm an old letter / Use the standard pathway with the team on the line
- *It depends on:* date and author of the letter, condition, how ill the patient is, allergies or new drugs, team reachable, local stock
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* GMDI: inherited metabolic nutrition; AAP: emergency information for children with special health care needs
- <sub>`geneti-389`, draft</sub>

</details>

<details>
<summary><b>Enzyme infusion reaction</b> (2)</summary>

**Restart, slow or abandon an enzyme infusion after a rash, wheeze or fall in blood pressure?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Restart at slower rate / Stop for today / Stop and arrange desensitization / Move home infusions back to hospital
- *It depends on:* blood pressure, airway signs, time since start, earlier reactions, tryptase, antibody status
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: enzyme replacement therapy labels; AAAAI: anaphylaxis and drug allergy
- <sub>`geneti-030`, checked by an AI acting as a specialist</sub>

**Move enzyme infusions from hospital to home for this patient?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Move to nurse-led home infusion / Stay in hospital for a set number of doses / Community infusion clinic
- *It depends on:* months without a reaction, antibody status, airway or heart disease, vein or port access, nurse with epinephrine, distance to emergency care
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: enzyme replacement therapy labels
- *Documents:* [Guidelines for home-based enzyme replacement therapy in children and adolescents with…](https://doi.org/10.1590/1980-220x-reeusp-2025-0589en) (2026)
- <sub>`geneti-193`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Enzyme infusion service</b> (3)</summary>

**Who gets enzyme doses first during a supply shortage?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Keep full doses for infants and the most severe / Stretch intervals in stable adults / Switch product
- *It depends on:* disease severity, age, harm from a gap, past response, stock and resupply date, other product possible
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* FDA: drug shortages; ASHP: managing drug shortages
- <sub>`geneti-393`, draft</sub>

**Rebook a missed enzyme infusion this week, or wait for the next one?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Rebook within days / Wait for the next date / Arrange home infusion / Call the specialist
- *It depends on:* disease and severity, days late, number missed, reaction history, fever now, chair or nurse free
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`geneti-394`, draft</sub>

**Let the patient leave now after an enzyme infusion, or keep watching?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Leave now / Watch longer / Keep the vein line and recheck
- *It depends on:* past reactions, new product or rate, vital signs, number of infusions so far, breathing or heart disease, travel time
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: enzyme replacement labeling; INS: infusion therapy standards
- <sub>`geneti-395`, draft</sub>

</details>

<details>
<summary><b>Exome and genome testing</b> (1)</summary>

**Test both parents with the child, or test the child alone first?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Test all three together / Child first and parents for follow-up / Child with one parent
- *It depends on:* urgency, parents available, family history, clear single diagnosis or not, cost and cover, adoption or donor conception
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACMG: exome and genome sequencing in children
- <sub>`geneti-360`, draft</sub>

</details>

<details>
<summary><b>Fabry disease</b> (9)</summary>

**Test every patient on dialysis without a clear cause for Fabry disease, or only those with clues?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Test all without a clear cause: enzyme in men, gene in women / Test only those with clues or family history / Send a wider kidney gene panel instead
- *It depends on:* sex, age at kidney failure, kidney biopsy result, family history, burning hands or skin spots, thick heart or early stroke
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: GeneReviews Fabry disease
- *Documents:* [Insights of Fabry disease: Expert consensus approach for screening, diagnosis, and…](https://doi.org/10.1016/j.jfma.2024.09.033) (2025)
- <sub>`geneti-194`, checked by an AI acting as a specialist</sub>

**Send a gene test, or enzyme activity alone, when a thick heart or kidney disease suggests Fabry disease?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Enzyme test first / Gene test first / Send both / Look for a commoner cause first
- *It depends on:* sex, family variant known, burning hand or foot pain, skin spots, heart MRI pattern, urine protein
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: GeneReviews Fabry disease; ACC/AHA: hypertrophic cardiomyopathy
- *Documents:* [Insights of Fabry disease: Expert consensus approach for screening, diagnosis, and…](https://doi.org/10.1016/j.jfma.2024.09.033) (2025)
- <sub>`geneti-031`, checked by an AI acting as a specialist</sub>

**Which next step when a gene test shows a Fabry variant of doubtful meaning?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Measure lyso-Gb3 and test relatives / Biopsy the affected organ for stored fat / Follow organs without treatment / Look for another cause
- *It depends on:* lyso-Gb3 level, enzyme activity in a man, health of relatives with the variant, classic skin or nerve signs, kidney or heart findings, other cause of organ damage
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: GeneReviews Fabry disease; ACMG: variant interpretation
- <sub>`geneti-195`, checked by an AI acting as a specialist</sub>

**Refer for a heart rhythm implant when Fabry heart scarring is found but there is no fainting?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Defibrillator referral / Pacemaker referral / Implanted rhythm monitor / Repeat monitor and MRI
- *It depends on:* scar extent on MRI, wall thickness, short runs of ventricular tachycardia, heart rate and conduction, family sudden death
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: hypertrophic cardiomyopathy; HRS: ventricular arrhythmia and sudden death
- <sub>`geneti-032`, checked by an AI acting as a specialist</sub>

**Choose the oral chaperone or enzyme infusions for a man with confirmed Fabry disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Migalastat / Agalsidase beta / Pegunigalsidase alfa / Monitor before treatment
- *It depends on:* variant amenability, eGFR, urine protein, heart involvement, reliability with alternate-day dosing, antibody risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: migalastat, agalsidase beta and pegunigalsidase alfa labels; NIH: GeneReviews Fabry disease
- <sub>`geneti-034`, checked by an AI acting as a specialist</sub>

**Start treatment in a boy with classic Fabry disease before any organ damage shows?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start enzyme infusions now / Start at the first symptom or albumin rise / Oral chaperone when age and variant allow / Watch on a fixed schedule
- *It depends on:* classic or late-onset variant, age, lyso-Gb3, urine albumin, pain or stomach symptoms, vein access and family readiness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: GeneReviews Fabry disease; FDA: agalsidase beta and migalastat labels
- *Documents:* [Preemptive treatment in children with classic Fabry disease: recommendations from the Italian…](https://doi.org/10.1016/j.ymgme.2026.110322) (2026)
- <sub>`geneti-196`, checked by an AI acting as a specialist</sub>

**Start treatment in a woman with a Fabry gene variant who has no clear organ damage?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start enzyme replacement / Start oral chaperone if variant suits / Monitor organs yearly
- *It depends on:* variant pathogenicity, albumin in urine, eGFR trend, heart MRI, nerve pain, lyso-Gb3
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: GeneReviews Fabry disease; FDA: migalastat label
- <sub>`geneti-033`, checked by an AI acting as a specialist</sub>

**Stop enzyme infusions when Fabry disease has reached end-stage heart or brain damage?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Continue for symptoms or before transplant / Trial off with agreed restart signs / Stop and move to comfort care
- *It depends on:* symptoms still helped by infusions, transplant plans, daily function, infusion burden, life expectancy, patient wishes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* NIH: GeneReviews Fabry disease
- <sub>`geneti-197`, checked by an AI acting as a specialist</sub>

**Switch enzyme product when a man with Fabry disease worsens or keeps reacting to infusions?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Test antibodies and fix missed doses first / Switch to another enzyme product / Switch to migalastat if the variant suits / Add kidney and heart drugs and stay
- *It depends on:* neutralizing antibody level, missed infusions, eGFR and heart trend, reaction severity, whether the variant suits migalastat, blood pressure control
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: agalsidase beta, pegunigalsidase alfa and migalastat labels
- *Documents:* [Immune response to enzyme replacement therapy in Fabry disease: current challenges and…](https://doi.org/10.1016/j.eclinm.2026.104375) (2026)
- <sub>`geneti-198`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Familial hypercholesterolemia</b> (1)</summary>

**Order gene testing and family screening for very high LDL cholesterol?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Gene test and cascade screening / Cholesterol tests in relatives only / Exclude secondary cause first
- *It depends on:* LDL level, age, early heart disease in family, tendon deposits, secondary causes, relatives available
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* NLA: familial hypercholesterolemia; ACC/AHA: dyslipidemia management
- *Documents:* [Update on familial hypercholesterolemia: An expert clinical consensus from the National Lipid…](https://doi.org/10.1016/j.jacl.2026.01.011) (2026)
- <sub>`geneti-142`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Familial polyposis</b> (8)</summary>

**Screen a baby who carries an APC variant for liver tumor in the first years?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Liver ultrasound with alpha-fetoprotein on schedule / Regular examination only / Gene test the at-risk baby first
- *It depends on:* gene result confirmed, age, family history of liver tumor, access to repeat ultrasound, parents' anxiety about false alarms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AACR: hereditary gastrointestinal cancer risk in children
- *Documents:* [Pediatric Cancer Screening in Hereditary Gastrointestinal Cancer Risk Syndromes: An Update…](https://doi.org/10.1158/1078-0432.ccr-24-0953) (2024); [Pediatric Hereditary Polyposis Syndromes: Diagnosis, Surveillance, and Management Across…](https://doi.org/10.1007/s10620-026-10108-3) (2026)
- <sub>`geneti-199`, checked by an AI acting as a specialist</sub>

**Start early colonoscopy in a person with one MUTYH variant, or screen at the usual age?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Screen as average risk / Screen earlier because a close relative had bowel cancer / Recheck for a second variant first
- *It depends on:* one or two variants confirmed, full gene sequenced, close relative with bowel cancer, own polyps, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: adenomatous polyposis syndromes; NCCN: genetic and familial high-risk assessment colorectal
- *Documents:* [ACG Clinical Guideline: Diagnosis and Management of Adenomatous Colorectal Polyposis Syndromes](https://doi.org/10.14309/ajg.0000000000004105) (2026)
- <sub>`geneti-200`, checked by an AI acting as a specialist</sub>

**Start scope and small-bowel checks by age 8 in a well child with Peutz-Jeghers syndrome?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Baseline scopes with small-bowel imaging now / Start only small-bowel imaging / Wait for symptoms or the later childhood start
- *It depends on:* belly pain or bleeding, anemia, STK11 result, family age at bowel blockage, sedation need, capsule or MRI access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AACR: hereditary gastrointestinal cancer risk in children; ACG: hereditary gastrointestinal cancer syndromes
- *Documents:* [Pediatric Cancer Screening in Hereditary Gastrointestinal Cancer Risk Syndromes: An Update…](https://doi.org/10.1158/1078-0432.ccr-24-0953) (2024); [Pediatric Hereditary Polyposis Syndromes: Diagnosis, Surveillance, and Management Across…](https://doi.org/10.1007/s10620-026-10108-3) (2026)
- <sub>`geneti-201`, checked by an AI acting as a specialist</sub>

**Order a polyposis gene panel based on the number of bowel adenomas found so far?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Send gene panel / Repeat colonoscopy and recount / No gene test and routine surveillance
- *It depends on:* lifetime adenoma count, age, family history, polyp type, cancer history, desmoid tumor or eye findings
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: genetic and familial high-risk assessment colorectal; ACG: hereditary gastrointestinal cancer syndromes
- *Documents:* [ACG Clinical Guideline: Diagnosis and Management of Adenomatous Colorectal Polyposis Syndromes](https://doi.org/10.14309/ajg.0000000000004105) (2026)
- <sub>`geneti-035`, checked by an AI acting as a specialist</sub>

**Add a preventive drug for polyps in familial polyposis after bowel surgery or while delaying it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Celecoxib or sulindac with scope checks / Scope control without a drug / Drug trial / Go to surgery instead
- *It depends on:* polyp burden in rectum, pouch or duodenum, heart disease risk, kidney function, ulcer history, pregnancy plans, scope control achieved
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: adenomatous polyposis syndromes
- *Documents:* [ACG Clinical Guideline: Diagnosis and Management of Adenomatous Colorectal Polyposis Syndromes](https://doi.org/10.14309/ajg.0000000000004105) (2026)
- <sub>`geneti-202`, checked by an AI acting as a specialist</sub>

**Keep the rectum or remove it when operating for familial adenomatous polyposis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Colectomy keeping the rectum / Remove rectum and make a pouch / Remove rectum with permanent stoma
- *It depends on:* rectal polyp count, rectal cancer, APC variant location, desmoid risk, fertility plans, willingness to have scope checks
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: inherited polyposis syndromes; NCCN: genetic and familial high-risk assessment colorectal
- *Documents:* [ACG Clinical Guideline: Diagnosis and Management of Adenomatous Colorectal Polyposis Syndromes](https://doi.org/10.14309/ajg.0000000000004105) (2026)
- <sub>`geneti-037`, checked by an AI acting as a specialist</sub>

**Remove duodenal polyps through the scope or operate when familial polyposis is advanced there?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Scope removal with short-interval checks / Surgery removing the duodenum / Continue surveillance only
- *It depends on:* polyp number, size and stage, ampulla involved, high-grade change, past scope removal, desmoid disease, fitness for surgery
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACG: adenomatous polyposis syndromes; ASGE: familial adenomatous polyposis endoscopy
- *Documents:* [ACG Clinical Guideline: Diagnosis and Management of Adenomatous Colorectal Polyposis Syndromes](https://doi.org/10.14309/ajg.0000000000004105) (2026)
- <sub>`geneti-203`, checked by an AI acting as a specialist</sub>

**Remove the colon now, or delay, in a teenager with familial adenomatous polyposis?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Operate now / Delay with yearly colonoscopy / Enroll in a drug trial while delaying
- *It depends on:* polyp number and size, high-grade changes, bleeding, APC variant location, desmoid risk, readiness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: inherited polyposis syndromes; ACG: hereditary gastrointestinal cancer syndromes
- *Documents:* [ACG Clinical Guideline: Diagnosis and Management of Adenomatous Colorectal Polyposis Syndromes](https://doi.org/10.14309/ajg.0000000000004105) (2026)
- <sub>`geneti-036`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Family genetic testing</b> (7)</summary>

**Offer a cancer gene panel to an adopted healthy adult with no known family history?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Offer a panel after counseling / Look for birth family records first / Standard age-based screening without gene testing
- *It depends on:* sex and age, ancestry, any birth family records, own cancer or polyps, access to counseling, coverage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: genetic and familial high-risk assessment
- <sub>`geneti-204`, checked by an AI acting as a specialist</sub>

**Advise a healthy person to settle life or disability insurance before predictive gene testing?**

- *When:* Choose tests · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Test now because care would change soon / Arrange insurance first, then test / Defer testing / Refer for legal or benefits advice before deciding
- *It depends on:* country and state law, military or other special cover, policies already held, condition tested, urgency of preventive care
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* NIH: genetic discrimination
- <sub>`geneti-205`, checked by an AI acting as a specialist</sub>

**Test a healthy child for an adult-onset condition because a parent asks?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Defer until child can choose / Test now if childhood care would change / Counsel and review later
- *It depends on:* condition and usual age at onset, childhood treatment available, child's maturity, reason for request, family distress
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP/ACMG: genetic testing of children
- *Documents:* [Update on Genetic Counselor Practice and Recommendations for Pediatric Cancer Predisposition…](https://doi.org/10.1158/1078-0432.ccr-24-1165) (2024)
- <sub>`geneti-038`, checked by an AI acting as a specialist</sub>

**Offer fetal testing in the next pregnancy when a child's variant was not found in either parent?**

- *When:* Risk and prognosis · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Placental sampling or amniocentesis for the known variant / Embryo testing before pregnancy / Detailed ultrasound only / Test the baby after birth
- *It depends on:* depth of the parents' tests, parentage confirmed, signs of mosaicism in a parent, condition severity, weeks of pregnancy, parents' wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: prenatal diagnostic testing; ACMG: consent for exome and genome sequencing
- *Documents:* [Practice Bulletin No. 162: Prenatal Diagnostic Testing for Genetic Disorders](https://doi.org/10.1097/aog.0000000000001405) (2016)
- <sub>`geneti-340`, draft</sub>

**Tell a family when trio testing shows unexpected parentage or that the parents are closely related?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Disclose only if it changes the diagnosis / Disclose to the mother first / Do not disclose / Report where safeguarding law requires
- *It depends on:* relevance to the child's diagnosis, consent wording, age of the mother at conception, safeguarding concern, state or provincial law, who asked for the test
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* NSGC: code of ethics; ACMG: consent for exome and genome sequencing
- <sub>`geneti-143`, checked by an AI acting as a specialist</sub>

**What to do when a patient refuses to tell relatives about a serious inherited risk?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Keep encouraging with family letter / Seek ethics or legal advice / Disclose without consent where law allows
- *It depends on:* severity, preventability, closeness of relatives, reason for refusal, state or provincial law, relatives already in care
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASHG: disclosure of familial genetic information; NSGC: code of ethics
- <sub>`geneti-039`, checked by an AI acting as a specialist</sub>

**Which relatives to test first once a disease-causing variant is found in a family?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Parents first to find the side it came from / Brothers, sisters and adult children first / Relatives near the age for prevention or pregnant first / Offer all close relatives testing together
- *It depends on:* ages of living relatives, side of the family known or not, age when prevention starts, current pregnancy, travel and cost, relatives already ill
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: tier 1 genomic applications; NCCN: genetic and familial high-risk assessment
- <sub>`geneti-206`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Family history intake</b> (1)</summary>

**Act on a reported family cancer or illness, or get records first?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Act on the report / Request records first / Act on part and confirm the rest
- *It depends on:* how close the relative is, detail given, age at diagnosis, action planned, records or death certificate available, consent
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NSGC: family history and risk assessment
- <sub>`geneti-373`, draft</sub>

</details>

<details>
<summary><b>Fatty acid oxidation disorder</b> (4)</summary>

**Admit for glucose when muscle pain and dark urine follow exercise or illness in a long-chain fat disorder?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Admit for glucose and fluids now / Emergency bloods and oral carbohydrate, then decide / Intensive care for high potassium or heart failure
- *It depends on:* creatine kinase and potassium, kidney function, food intake, urine color, fever, heart rhythm and function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: GeneReviews very long-chain acyl-coenzyme A dehydrogenase deficiency; GMDI: long-chain fat disorder nutrition
- *Documents:* [Nutrition management guideline for very-long chain acyl-CoA dehydrogenase deficiency (VLCAD):…](https://ohsu.elsevierpure.com/en/publications/nutrition-management-guideline-for-very-long-chain-acyl-coa-dehyd) (2020)
- <sub>`geneti-207`, checked by an AI acting as a specialist</sub>

**Bring in a newborn with an abnormal fat metabolism screen tonight, or repeat the sample as an outpatient?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency visit now / Same-day clinic with safe feeding plan / Repeat sample only
- *It depends on:* acylcarnitine pattern, feeding, age, sleepiness or vomiting, glucose, family history of infant death, which disorder the pattern suggests
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACMG: newborn screening ACT sheets; HRSA: Recommended Uniform Screening Panel
- <sub>`geneti-002`, checked by an AI acting as a specialist</sub>

**Test the baby for a fat disorder at once when the mother had acute fatty liver or HELLP?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Send acylcarnitines and gene test now with frequent feeds / Frequent feeds and wait for the routine newborn screen / Test the parents for carrier status as well
- *It depends on:* mother's diagnosis, baby's glucose and feeding, newborn screen timing, earlier infant death, heart function, creatine kinase
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: GeneReviews long-chain hydroxyacyl-CoA dehydrogenase deficiency; ACMG: newborn screening ACT sheets
- <sub>`geneti-208`, checked by an AI acting as a specialist</sub>

**Switch from medium-chain oil to triheptanoin in a long-chain fat disorder?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stay on medium-chain oil / Switch to triheptanoin / Fasting limits and diet alone in mild disease
- *It depends on:* which enzyme defect, crises and hospital days, heart function, muscle breakdown episodes, stomach side effects, access and cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: triheptanoin label; GMDI: long-chain fat disorder nutrition
- *Documents:* [Nutrition management guideline for very-long chain acyl-CoA dehydrogenase deficiency (VLCAD):…](https://ohsu.elsevierpure.com/en/publications/nutrition-management-guideline-for-very-long-chain-acyl-coa-dehyd) (2020)
- <sub>`geneti-209`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Fetal anomaly</b> (4)</summary>

**Add fetal exome sequencing when ultrasound shows anomalies and the microarray is normal?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Fetal exome or genome with parents / Targeted panel / Wait and test after birth / No more testing
- *It depends on:* number and type of anomalies, weeks of pregnancy, past affected pregnancy, parent samples, turnaround time, parental wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACMG: fetal exome sequencing; ACOG: microarray and next-generation sequencing in prenatal diagnosis
- <sub>`geneti-003`, checked by an AI acting as a specialist</sub>

**Choose a fast test or wait for a fuller one when a legal time limit on ending the pregnancy is near?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Rapid chromosome test now / Rapid fetal exome with parent samples / Decide on imaging alone / Refer to a center in another jurisdiction
- *It depends on:* weeks of pregnancy, state or provincial law, result time of each test, certainty of the ultrasound finding, ability to travel, parents' wishes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACOG: prenatal diagnostic testing
- *Documents:* [Practice Bulletin No. 162: Prenatal Diagnostic Testing for Genetic Disorders](https://doi.org/10.1097/aog.0000000000001405) (2016)
- <sub>`geneti-210`, checked by an AI acting as a specialist</sub>

**Send a fetal bone gene panel when long bones are very short, or look for placental growth failure first?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Fetal bone panel or exome / Growth and placental blood flow checks first / Both together / Test after birth
- *It depends on:* chest size, bone bowing or fractures, weeks when first seen, placental blood flow, parents' height, neck fluid
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: prenatal diagnostic testing; SMFM: fetal growth restriction
- *Documents:* [Practice Bulletin No. 162: Prenatal Diagnostic Testing for Genetic Disorders](https://doi.org/10.1097/aog.0000000000001405) (2016); [Society for Maternal-Fetal Medicine Consult Series #52: Diagnosis and management of fetal…](https://doi.org/10.1016/j.ajog.2020.05.010) (2020)
- <sub>`geneti-211`, checked by an AI acting as a specialist</sub>

**Plan comfort care or full newborn assessment when a fetal condition is expected to be fatal?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Comfort plan with memory making / Newborn assessment with a time-limited trial of treatment / Full intensive care / End the pregnancy where legal
- *It depends on:* certainty of diagnosis, expected survival, gene result pending, parents' goals, hospital able to deliver the plan, maternal birth risk
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACOG: perinatal palliative care; AAP: pediatric palliative care
- <sub>`geneti-212`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Fragile X, Rett and related disorders</b> (3)</summary>

**Which test first when a toddler loses hand use and words?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MECP2 test / Exome or genome with copy number / Enzyme and metabolic blood tests at the same time for treatable causes
- *It depends on:* age at loss, head growth, hand wringing, seizures or abnormal breathing, eye signs or large liver, sex
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACMG: exome and genome sequencing in developmental delay; NIH: GeneReviews MECP2 disorders
- *Documents:* [Exome and genome sequencing for pediatric patients with congenital anomalies or intellectual…](https://doi.org/10.1038/s41436-021-01242-6) (2021)
- <sub>`geneti-213`, checked by an AI acting as a specialist</sub>

**Start trofinetide in a child aged 2 or older with Rett syndrome?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start trofinetide with a bowel plan / Timed trial with agreed stop points / Supportive therapies alone
- *It depends on:* age, MECP2 variant confirmed, weight and nutrition, diarrhea or constipation at baseline, seizure control, family goals
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: trofinetide label; NIH: GeneReviews MECP2 disorders
- <sub>`geneti-214`, checked by an AI acting as a specialist</sub>

**Freeze eggs early in a woman who carries a fragile X premutation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Freeze eggs or embryos now / Try to conceive now with embryo or fetal testing offered / Recheck ovarian reserve yearly
- *It depends on:* age, repeat length, anti-Mullerian hormone and follicle count, irregular periods, family age at menopause, plans for children
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASRM: fertility preservation; ACOG: carrier screening for genetic conditions
- *Documents:* [Ovarian reserve in patients with FMR1 gene premutation and the role of fertility preservation](https://doi.org/10.1016/j.ando.2024.04.004) (2024)
- <sub>`geneti-339`, draft</sub>

</details>

<details>
<summary><b>Galactosemia</b> (2)</summary>

**Stop breast milk before confirmation when a newborn screen suggests galactosemia?**

- *When:* Triage · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Stop milk and use soy or other lactose-free formula now / Admit, stop milk, treat for sepsis and check clotting when unwell / Continue milk and repeat test when the pattern fits the Duarte variant
- *It depends on:* enzyme activity, galactose level, jaundice, vomiting, sepsis signs, recent blood transfusion, milder variant pattern
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACMG: newborn screening ACT sheets; NIH: GeneReviews galactosemia
- *Documents:* [International clinical guideline for the management of classical galactosemia: diagnosis,…](https://doi.org/10.1007/s10545-016-9990-5) (2017)
- <sub>`geneti-004`, checked by an AI acting as a specialist</sub>

**Restrict milk for an infant with the Duarte form of galactosemia?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Normal breast milk or formula / Milk restriction through the first year / Normal milk with one repeat metabolite level
- *It depends on:* enzyme activity, gene result, galactose-1-phosphate level, feeding method, growth, family anxiety
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: GeneReviews Duarte variant galactosemia; ACMG: laboratory diagnosis of galactosemia
- *Documents:* [International clinical guideline for the management of classical galactosemia: diagnosis,…](https://doi.org/10.1007/s10545-016-9990-5) (2017)
- <sub>`geneti-215`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Gaucher disease</b> (35)</summary>

**Give antibiotics at once for fever after splenectomy, or assess for a source first?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Take antibiotic now and go to emergency / Emergency visit now with antibiotic on arrival
- *It depends on:* temperature, blood pressure and alertness, vaccine history, preventive antibiotic use, distance from hospital, bone pain
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: asplenia and vaccination; NIH: GeneReviews Gaucher disease
- <sub>`geneti-040`, checked by an AI acting as a specialist</sub>

**Get a hip MRI now for new groin pain when the hip x-ray is normal?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI of both hips now / Protected weight bearing and early MRI / Repeat x-ray later / Look for another pain source
- *It depends on:* pain on weight bearing, hip rotation, past osteonecrosis, splenectomy, steroid use, fever
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: suspected osteonecrosis imaging; NIH: GeneReviews Gaucher disease
- <sub>`geneti-042`, checked by an AI acting as a specialist</sub>

**Test for Gaucher disease before a bone marrow biopsy when a large spleen and low platelets are unexplained?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Send enzyme test first / Do bone marrow biopsy first / Send both together
- *It depends on:* spleen size, platelet count, ferritin, bone pain, ancestry, blood film or flow cytometry result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: GeneReviews Gaucher disease; ACMG: lysosomal storage disease diagnosis
- <sub>`geneti-041`, checked by an AI acting as a specialist</sub>

**Which baseline bone imaging: femur and spine MRI with bone density, whole-body MRI, or bone density alone?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Femur and lumbar spine MRI plus bone density scan / Whole-body MRI plus bone density scan / Bone density and x-rays now with MRI deferred in a young child
- *It depends on:* age, bone pain, past bone crisis or osteonecrosis, splenectomy, need for sedation, local MRI access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: GeneReviews Gaucher disease; ACR: suspected osteonecrosis imaging
- <sub>`geneti-005`, checked by an AI acting as a specialist</sub>

**Accept the diagnosis when blood spot enzyme is low but gene testing finds only one clear variant?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Accept diagnosis / Repeat enzyme in fresh white cells / Add pseudogene-aware or deletion testing / Call carrier only
- *It depends on:* white cell enzyme activity, second variant or pseudogene rearrangement, lyso-Gb1 level, symptoms, sample quality
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACMG: lysosomal storage disease diagnosis; NIH: GeneReviews Gaucher disease
- <sub>`geneti-043`, checked by an AI acting as a specialist</sub>

**Label a young child as type 1 or as a type that affects the brain?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Care for as type 1 with routine checks / Refer for neurologic care as type 2 or 3 / Leave type open and re-examine on a schedule
- *It depends on:* genotype, eye movement speed, age at onset, swallowing or breathing problems, seizures, developmental progress
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: GeneReviews Gaucher disease
- <sub>`geneti-045`, checked by an AI acting as a specialist</sub>

**Treat sudden severe bone pain with fever as a bone crisis or as bone infection?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Manage as bone crisis / Start antibiotics after cultures / Urgent MRI / Aspirate bone
- *It depends on:* fever height, C-reactive protein, blood cultures, MRI findings, recent procedure or line, past bone crises
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: osteomyelitis; NIH: GeneReviews Gaucher disease
- <sub>`geneti-044`, checked by an AI acting as a specialist</sub>

**Act on a low bone density score in a child with Gaucher disease, or attribute it to small size?**

- *When:* Risk and prognosis · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Adjust for height and recheck later / Look for other causes / Change Gaucher treatment / Refer to pediatric bone clinic
- *It depends on:* height for age, puberty stage, fracture history, pediatric reference used, vitamin D level, treatment duration
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ISCD: pediatric bone density testing; NIH: GeneReviews Gaucher disease
- <sub>`geneti-050`, checked by an AI acting as a specialist</sub>

**Measure spleen and liver volume by MRI or rely on ultrasound to judge severity and response?**

- *When:* Risk and prognosis · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Volumetric MRI / Volumetric CT / Ultrasound only / Use examination and blood counts
- *It depends on:* treatment decision pending, earlier method used, body weight, age and sedation need, focal spleen lesions, MRI access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: GeneReviews Gaucher disease
- <sub>`geneti-047`, checked by an AI acting as a specialist</sub>

**Read a vertebral MRI change as bone death, marrow infiltration, ordinary fracture or tumor?**

- *When:* Risk and prognosis · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Report bone death / Report marrow infiltration / Add contrast MRI or CT / Refer for biopsy
- *It depends on:* MRI signal pattern, vertebral shape, pain timing, earlier MRI, paraprotein result, steroid use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: suspected osteonecrosis imaging; NIH: GeneReviews Gaucher disease
- <sub>`geneti-046`, checked by an AI acting as a specialist</sub>

**Trust a standard fracture risk score in a Gaucher patient, or treat the risk as higher than it shows?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Use the score as calculated / Treat Gaucher as a secondary cause and adjust / Image the spine for silent fractures / Refer to bone clinic
- *It depends on:* age, bone density, earlier fragility fracture, osteonecrosis, splenectomy, vertebral fracture on imaging
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* BHOF: osteoporosis prevention and treatment; ISCD: vertebral fracture assessment
- <sub>`geneti-049`, checked by an AI acting as a specialist</sub>

**Add an osteoporosis drug to Gaucher treatment for low bone density, or wait for treatment effect?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Optimize Gaucher treatment and recheck / Add bisphosphonate / Refer to bone clinic for another drug
- *It depends on:* fragility fractures, bone density trend, time on Gaucher treatment, menopause or pregnancy plans, kidney function, vitamin D level
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* BHOF: osteoporosis prevention and treatment; NIH: GeneReviews Gaucher disease
- <sub>`geneti-055`, checked by an AI acting as a specialist</sub>

**Choose core decompression, hip replacement or no surgery for femoral head osteonecrosis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Core decompression / Total hip replacement / Non-surgical care with imaging follow-up
- *It depends on:* collapse stage, lesion size, age, pain and function, bone quality, disease control on treatment, platelet count and clotting
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: GeneReviews Gaucher disease
- <sub>`geneti-007`, checked by an AI acting as a specialist</sub>

**Choose enzyme infusions or an oral substrate reduction drug for an adult with type 1 disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Enzyme replacement / Eliglustat / Miglustat if others unsuitable
- *It depends on:* CYP2D6 metabolizer status, heart rhythm disease, liver and kidney function, pregnancy plans, other medicines, infusion access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: eliglustat and imiglucerase labels; NIH: GeneReviews Gaucher disease
- <sub>`geneti-052`, checked by an AI acting as a specialist</sub>

**Continue, start or switch treatment when a woman with type 1 disease is pregnant or planning pregnancy?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue enzyme replacement / Switch from oral drug to enzyme / Start enzyme / Stay untreated with close watch
- *It depends on:* current drug, platelet count, bone disease, spleen size, trimester, past bleeding or miscarriage
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: eliglustat and imiglucerase labels; NIH: GeneReviews Gaucher disease
- <sub>`geneti-053`, checked by an AI acting as a specialist</sub>

**Manage vertebral osteonecrosis with collapse without surgery, or refer to a spine surgeon?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pain control and activity advice / Brace and repeat imaging / Spine surgery referral / Consider vertebral cement procedure
- *It depends on:* nerve signs, degree and number of collapses, change since last MRI, spinal curve angle, pain, growth remaining
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: management of vertebral compression fractures; NIH: GeneReviews Gaucher disease
- <sub>`geneti-054`, checked by an AI acting as a specialist</sub>

**Start enzyme infusions in a child with type 1 disease found by family or newborn screening?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start enzyme now / Monitor with set triggers / Repeat growth and blood checks soon
- *It depends on:* genotype, growth, spleen size, blood counts, bone pain or MRI change, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: GeneReviews Gaucher disease
- <sub>`geneti-059`, checked by an AI acting as a specialist</sub>

**Start enzyme infusions or focus on comfort care in an infant with type 2 disease?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Comfort-focused care / Time-limited enzyme trial with agreed stop points / Enzyme for body symptoms with palliative care
- *It depends on:* brainstem signs, breathing and swallowing, certainty of type 2, organ enlargement causing distress, family goals
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: pediatric palliative care; NIH: GeneReviews Gaucher disease
- <sub>`geneti-057`, checked by an AI acting as a specialist</sub>

**Start treatment now in an adult with type 1 disease and few symptoms, or keep watching?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start treatment / Monitor on a fixed schedule / Repeat bone MRI then decide
- *It depends on:* platelet count, hemoglobin, spleen volume, bone MRI findings, genotype, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: GeneReviews Gaucher disease
- <sub>`geneti-051`, checked by an AI acting as a specialist</sub>

**Start venglustat for neurologic signs in type 3 disease, or continue enzyme infusions alone?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start venglustat with specialist oversight / Enzyme alone with neurologic follow-up / Refer to a trial
- *It depends on:* body weight, coordination and cognitive trend, psychiatric history, pregnancy potential, interacting medicines, eye examination
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: venglustat label; NIH: GeneReviews Gaucher disease
- <sub>`geneti-058`, checked by an AI acting as a specialist</sub>

**Switch to another enzyme product or an oral drug after repeated infusion reactions?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stay on product with premedication / Switch enzyme product / Switch to oral drug / Refer for desensitization
- *It depends on:* reaction severity, antibody result, premedication already tried, age, carrot allergy, CYP2D6 metabolizer status
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: imiglucerase, velaglucerase, taliglucerase and eliglustat labels
- <sub>`geneti-056`, checked by an AI acting as a specialist</sub>

**Clear a patient for joint or dental surgery on platelet count alone, or do more bleeding tests?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Proceed on platelet count / Test platelet function and clotting factors / Give blood products or tranexamic acid / Delay to improve counts
- *It depends on:* platelet count, bleeding history, platelet function, factor XI and other clotting levels, procedure bleeding risk, spinal anesthesia plan
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: GeneReviews Gaucher disease
- <sub>`geneti-061`, checked by an AI acting as a specialist</sub>

**Continue, reduce or pause eliglustat when an interacting medicine is newly prescribed?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue same dose / Reduce dose / Pause eliglustat / Change the new medicine
- *It depends on:* CYP2D6 metabolizer status, CYP2D6 inhibitor use, CYP3A inhibitor use, liver function, ECG intervals, length of new course
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* FDA: eliglustat label
- <sub>`geneti-060`, checked by an AI acting as a specialist</sub>

**Act on a rising lyso-Gb1 level when the patient feels well and blood counts are stable?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Repeat the test / Check adherence and dosing / Bring imaging forward / Change treatment
- *It depends on:* size and duration of rise, same laboratory and sample type, missed doses, weight change, new interacting medicine, last bone MRI
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: GeneReviews Gaucher disease
- <sub>`geneti-009`, checked by an AI acting as a specialist</sub>

**Change the enzyme dose at review when treatment goals have been met or missed?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Raise dose / Keep dose / Lower dose or lengthen interval / Look for another cause
- *It depends on:* platelet and hemoglobin trend, spleen volume trend, bone MRI change, lyso-Gb1 trend, missed infusions, neutralizing antibodies
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: imiglucerase label; NIH: GeneReviews Gaucher disease
- <sub>`geneti-063`, checked by an AI acting as a specialist</sub>

**Change treatment when marrow stays dark on MRI although blood counts and spleen have improved?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Keep treatment and rescan later / Raise the dose / Switch treatment / Look for a second marrow disease
- *It depends on:* treatment duration, current dose, bone pain, old scar or dead bone, lyso-Gb1 trend, missed infusions
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: GeneReviews Gaucher disease
- <sub>`geneti-067`, checked by an AI acting as a specialist</sub>

**Pause or switch treatment in a stable adult who wants to stop enzyme infusions?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue with home infusion / Switch to eliglustat / Supervised pause with restart triggers / Lengthen the infusion interval
- *It depends on:* reason for stopping, vein access and infusion burden, past severity, osteonecrosis, splenectomy, CYP2D6 metabolizer status, supply or insurance problem
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: eliglustat label; NIH: GeneReviews Gaucher disease
- <sub>`geneti-072`, checked by an AI acting as a specialist</sub>

**Refer to a movement disorder clinic for subtle signs such as smell loss, tremor or acting out dreams?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer now / Re-examine at next visit / Discuss risk without referral
- *It depends on:* age, tremor or slowness, sleep behavior, smell loss, family history of Parkinson disease, patient wish to know
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: GeneReviews Gaucher disease; MDS: prodromal Parkinson disease
- <sub>`geneti-064`, checked by an AI acting as a specialist</sub>

**Repeat bone MRI on a fixed schedule or only for new symptoms in a stable treated adult?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat at the scheduled interval / Lengthen the interval / Scan now / Scan only if symptoms appear
- *It depends on:* time since last MRI, past osteonecrosis, new bone pain, recent dose or drug change, blood count and biomarker trend, sedation need
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: GeneReviews Gaucher disease
- <sub>`geneti-008`, checked by an AI acting as a specialist</sub>

**Screen for pulmonary hypertension with heart ultrasound in a patient without breathlessness?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Ultrasound now / Repeat at the routine interval / Add NT-proBNP / Refer to pulmonary hypertension clinic
- *It depends on:* past splenectomy, female sex, last heart ultrasound, exercise tolerance, liver disease, treatment history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: GeneReviews Gaucher disease
- <sub>`geneti-069`, checked by an AI acting as a specialist</sub>

**Send to hematology when a paraprotein or new anemia appears despite stable Gaucher treatment?**

- *When:* Monitor · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Refer to hematology now / Repeat blood tests at an interval / Image the skeleton first
- *It depends on:* paraprotein size and trend, free light chain ratio, hemoglobin, calcium, creatinine, new bone lesions
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* NCCN: multiple myeloma; NIH: GeneReviews Gaucher disease
- <sub>`geneti-065`, checked by an AI acting as a specialist</sub>

**Stop miglustat when tremor, numb feet, diarrhea or weight loss appears?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue with diet change / Reduce dose / Stop and reassess / Switch to enzyme or eliglustat
- *It depends on:* symptom severity, onset after starting, nerve examination, weight trend, kidney function, suitability for other treatment
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: miglustat label
- <sub>`geneti-071`, checked by an AI acting as a specialist</sub>

**Test for enzyme antibodies when a treated patient loses response or keeps reacting to infusions?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Test binding antibodies / Add neutralizing activity test / Correct missed doses first / No antibody test
- *It depends on:* reaction timing and severity, response trend, missed infusions, time since starting, enzyme product, laboratory availability
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: imiglucerase, velaglucerase and taliglucerase labels; NIH: GeneReviews Gaucher disease
- <sub>`geneti-070`, checked by an AI acting as a specialist</sub>

**Which blood biomarker to follow: lyso-Gb1, chitotriosidase or CCL18?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Follow lyso-Gb1 / Follow chitotriosidase / Follow CCL18 / Overlap two markers when changing tests
- *It depends on:* chitotriosidase gene deficiency, earlier marker used, laboratory availability, treatment status, sample type
- *AI:* ■ acts. Today: early research
- *Guidance to check:* NIH: GeneReviews Gaucher disease
- <sub>`geneti-068`, checked by an AI acting as a specialist</sub>

**Test healthy brothers, sisters and children after a new diagnosis, and with which test?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Enzyme and gene test / Gene test for family variants only / Test partner first / Wait for symptoms
- *It depends on:* known family variants, relative's age, symptoms, partner carrier status, consent
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: GeneReviews Gaucher disease; NSGC: family testing
- <sub>`geneti-073`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Gene therapy</b> (5)</summary>

**See tonight a child on steroids who has fever or vomiting weeks after viral gene therapy?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency visit with liver, clotting and blood counts / Same-day clinic and injected steroid / Home care only when well and doses stay down
- *It depends on:* days since infusion, steroid doses vomited, alertness, bruising or dark urine, last liver enzymes, feeding
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: gene therapy product labels
- <sub>`geneti-216`, checked by an AI acting as a specialist</sub>

**Add another SMN-raising drug when a child gains little after gene therapy for spinal muscular atrophy?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add nusinersen or risdiplam / Add apitegromab to a current SMN2-targeted drug from age 2 / Continue support and reassess / Look for another cause of decline
- *It depends on:* age, motor score trend, time since gene therapy, breathing and swallowing, liver and kidney tests, payer rules
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: nusinersen, risdiplam and apitegromab labels; Cure SMA: treatment
- *Documents:* [FDA table of 2026 drug and biologic approvals with orphan uses (title not shown)](https://www.fda.gov/media/196977/download) (2026); [Spinal Muscular Atrophy Update in Best Practices: Recommendations for Treatment Considerations](https://doi.org/10.1212/cpj.0000000000200374) (2025)
- <sub>`geneti-076`, checked by an AI acting as a specialist</sub>

**Admit for suspected small-vessel clotting when platelets fall soon after viral gene therapy?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Admit now with kidney and blood teams / Repeat blood and urine within a day / Start complement blocking when criteria are met
- *It depends on:* days since infusion, platelets and hemoglobin, creatinine and urine output, blood pressure, broken red cells and LDH, vomiting
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: onasemnogene and delandistrogene labels
- <sub>`geneti-217`, checked by an AI acting as a specialist</sub>

**Do a bone marrow test when blood counts fall or one cell clone grows after stem cell gene therapy?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Bone marrow test now / Repeat counts and clone test at a short interval / Refer to blood cancer team
- *It depends on:* blood count trend, months since treatment, vector insertion site results, blast cells, conditioning drug used, infection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: elivaldogene autotemcel label and safety communications; FDA: long-term follow-up after gene therapy
- *Documents:* [FDA Approves Required Labeling Changes for Increased Risk of Hematologic Malignancy Following…](https://www.fda.gov/vaccines-blood-biologics/fda-approves-required-labeling-changes-increased-risk-hematologic-malignancy-following-treatment) (2025)
- <sub>`geneti-077`, checked by an AI acting as a specialist</sub>

**Increase steroids or admit when liver enzymes rise after virus-based gene therapy?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Raise steroids and recheck / Admit with liver specialist input / Continue taper with closer tests
- *It depends on:* liver enzyme level and trend, bilirubin, INR, days since infusion, current steroid dose, infection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: gene therapy product labels
- *Documents:* [FDA Approves New Safety Warning and Revised Indication that Limits Use for Elevidys Following…](https://www.fda.gov/news-events/press-announcements/fda-approves-new-safety-warning-and-revised-indication-limits-use-elevidys-following-reports-fatal)
- <sub>`geneti-075`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Gene therapy service</b> (3)</summary>

**Does this child still meet label and payer rules for one-time gene therapy?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Submit for approval now / Repeat expired tests first / Appeal or seek a trial / Use another treatment
- *It depends on:* gene result, age and weight today, vector antibody test, liver and heart tests, payer criteria, past treatment
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: gene therapy labeling
- <sub>`geneti-397`, draft</sub>

**Who gets the next treatment slot at a gene therapy center?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Give to the patient nearest a cutoff / Give to the fastest decliner / Refer to another center
- *It depends on:* speed of decline, age or weight limit close, blood tests valid, approval and product ready, travel and lodging, hospital bed
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* FACT: gene therapy program standards; Local policy
- <sub>`geneti-396`, draft</sub>

**Which step recovers a missed weekly blood test after gene therapy?**

- *When:* Monitor · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Call today and book local tests / Home nurse draw / Bring to the center / Send to emergency care now if unwell
- *It depends on:* weeks since treatment, last liver tests, steroid dose, family distance, local laboratory, symptoms now, product given
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: gene therapy labeling; FACT: gene therapy program standards
- <sub>`geneti-398`, draft</sub>

</details>

<details>
<summary><b>Genetic counseling</b> (2)</summary>

**Who should give counseling before a gene test: counselor, ordering doctor or a digital tool?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Genetic counselor visit / Ordering doctor with a checklist / Video or chatbot with counselor backup
- *It depends on:* test type and likely impact, symptoms or healthy, distress, language and reading level, wait for a counselor, family conflict
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NSGC: genetic counseling service delivery; ACMG: informed consent for sequencing
- <sub>`geneti-361`, draft</sub>

**Give this gene result by phone, by video or in person?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Phone call now / Video visit with a counselor / In-person visit this week
- *It depends on:* seriousness of the result, patient's stated choice, support at home, mental health, language, urgent action needed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NSGC: genetic counseling service delivery
- <sub>`geneti-362`, draft</sub>

</details>

<details>
<summary><b>Genetic heart muscle disease</b> (1)</summary>

**Refer for heart transplant when the heart fails as part of a genetic disease of many organs?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer for transplant assessment now / Heart pump as a bridge or long term / Heart drugs with a set review date / Comfort-focused care
- *It depends on:* brain and muscle involvement, expected course for this gene, breathing muscle strength, metabolic crisis risk, response to heart drugs, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISHLT: heart transplant candidate selection
- <sub>`geneti-341`, draft</sub>

</details>

<details>
<summary><b>Genetic results follow-up</b> (3)</summary>

**Who follows a gene test still pending when a baby leaves intensive care?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Genetics clinic owns it / Newborn unit doctor owns it / Named nurse tracks it with a due date
- *It depends on:* ordering doctor, expected date, family contact details, next clinic visit, chance of urgent treatment, primary doctor told
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: hospital discharge of the high-risk newborn; Joint Commission: communication of test results
- <sub>`geneti-376`, draft</sub>

**Who should receive a gene result that arrives after the patient has died?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Tell the named contact / Tell the legal representative / Seek ethics or privacy advice first
- *It depends on:* named contact on the consent form, legal representative, benefit to relatives, state law, patient's stated wishes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* HHS: HIPAA and deceased persons; ACMG: consent for genomic testing
- <sub>`geneti-377`, draft</sub>

**Write a relative's gene result in this patient's chart?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Record with permission / Record the variant without naming the person / Leave it out and ask the patient to share
- *It depends on:* relative's permission, whether care depends on it, who can read the chart, portal sharing, a way to record without a name
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* HHS: HIPAA and genetic information; NSGC: family communication
- <sub>`geneti-378`, draft</sub>

</details>

<details>
<summary><b>Genetic test logistics</b> (2)</summary>

**Wait for insurer approval, use a sponsored test or bill the patient before sending the sample?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Wait for approval / Use a sponsored program / Offer a clear self-pay price / Send now as urgent
- *It depends on:* how soon the result changes care, insurer rules, sponsor eligibility, data sharing terms, patient's money, sample already drawn
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NSGC: access to genetic testing; Local policy
- <sub>`geneti-358`, draft</sub>

**Does this child meet the insurer's rules for exome or genome testing?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Submit now / Gather missing records first / Order a covered test first / Request a peer call
- *It depends on:* main findings, past test results, age, who is ordering, effect on care, policy wording
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACMG: exome and genome sequencing in children; NSGC: access to genetic testing
- <sub>`geneti-359`, draft</sub>

</details>

<details>
<summary><b>Genetic test samples</b> (1)</summary>

**Which sample for gene testing after a blood transfusion or stem cell transplant?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Use a stored earlier sample or newborn blood spot / Blood now or later, as the laboratory advises / Cheek or saliva with laboratory approval / Skin cells grown in culture
- *It depends on:* date and type of transfusion, donor transplant or not, urgency, test ordered, laboratory rules, skin healing, stored earlier sample available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACMG: clinical sequencing laboratory standards
- <sub>`geneti-357`, draft</sub>

</details>

<details>
<summary><b>Genetics referral</b> (3)</summary>

**See a new genetics referral within days, in a routine visit, or answer with written advice?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Urgent visit within days / Routine clinic visit / Written advice with a test the referring doctor orders / Counselor visit first
- *It depends on:* current pregnancy and weeks, surgery or treatment waiting on the result, critical illness, speed of decline, gene result already in hand, end of life
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACMG: indications for genetic referral
- <sub>`geneti-345`, draft</sub>

**Is the record suggestive enough of a genetic disease to prompt a referral?**

- *When:* Triage · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Flag for referral now / Ask the doctor to review the chart / No action and recheck yearly
- *It depends on:* number of body systems affected, early onset, family history, specialists seen without an answer, growth and development, past tests
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACMG: indications for genetics referral
- <sub>`geneti-374`, draft</sub>

**Trust a face-photo app's suggested syndrome when choosing a gene test?**

- *When:* Choose tests · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Use it to add genes to the list / Ignore it and test broadly / Ask a geneticist to examine
- *It depends on:* photo quality, ancestry represented in the app, exam findings, match score, parents' consent for images
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`geneti-375`, draft</sub>

</details>

<details>
<summary><b>Genome laboratory quality</b> (2)</summary>

**Confirm a sequencing finding by a second method, or report it now?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Report now / Confirm first / Give a verbal preliminary result and confirm
- *It depends on:* read depth and quality, type of change, difficult gene region, laboratory's own accuracy data, urgency, sample left
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACMG: next-generation sequencing standards; CAP: molecular pathology accreditation
- <sub>`geneti-365`, draft</sub>

**Call the laboratory director when a gene result doesn't fit the patient?**

- *When:* Diagnose · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call before acting / Repeat on a fresh sample / Accept and refer to a genetics clinic
- *It depends on:* how clear the clinical signs are, chance of sample mix-up, transfusion or transplant, variant evidence, action planned on the result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACMG: clinical laboratory standards; CAP: molecular pathology accreditation
- <sub>`geneti-366`, draft</sub>

</details>

<details>
<summary><b>Genome laboratory workload</b> (1)</summary>

**Which sample runs first when the rapid sequencing line is full?**

- *When:* Choose tests · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Run on the next rapid batch / Move to the standard line / Send to a partner laboratory
- *It depends on:* intensive care or not, treatment waiting on the result, pregnancy time limit, sample quality, parent samples arrived, time already waited
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACMG: genome sequencing in critically ill infants; Local policy
- <sub>`geneti-363`, draft</sub>

</details>

<details>
<summary><b>Glycogen storage disease</b> (4)</summary>

**Send in a child with liver glycogen disease who vomits and cannot keep cornstarch down?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency visit now for IV glucose / Ambulance with sugar by mouth or gum on the way / Retry feeds at home only if glucose holds and recheck soon
- *It depends on:* glucose now, time since last cornstarch, alertness, type of disease, IV access distance, emergency letter in hand
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACMG: glycogen storage disease type I
- <sub>`geneti-218`, checked by an AI acting as a specialist</sub>

**Offer gene therapy to a person aged 8 or older with type Ia disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Gene therapy with cornstarch taper / Continue cornstarch and diet / Wait for more follow-up data
- *It depends on:* vector antibody level, liver tumors on MRI, liver tests, steroid risk, cornstarch burden and low sugars, pregnancy plans
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: pariglasgene brecaparvovec label
- *Documents:* [Summary Basis for Regulatory Action: pariglasgene brecaparvovec-opnr (GENGLYCOS)](https://www.fda.gov/media/194583/download) (2026)
- <sub>`geneti-219`, checked by an AI acting as a specialist</sub>

**Use empagliflozin or a white cell growth factor for low neutrophils in type Ib disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Empagliflozin with glucose and ketone checks / Growth factor injections / Switch from growth factor to empagliflozin stepwise / Antibiotics for infections only
- *It depends on:* neutrophil count and infections, bowel disease, low sugar risk, spleen size, dehydration risk, current growth factor side effects
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: GeneReviews glycogen storage disease type I
- <sub>`geneti-220`, checked by an AI acting as a specialist</sub>

**Remove a growing liver adenoma in type I disease, or keep scanning?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Tighten control and repeat MRI / Resect or ablate the tumor / Refer for liver transplant
- *It depends on:* size and growth on MRI, number of tumors, bleeding or pain, metabolic control, hormone use, surgical risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACMG: glycogen storage disease type I; ACG: focal liver lesions
- *Documents:* [ACG Clinical Guideline: Focal Liver Lesions](https://doi.org/10.14309/ajg.0000000000002857) (2024)
- <sub>`geneti-221`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hereditary angioedema</b> (1)</summary>

**Give targeted hereditary angioedema treatment for swelling with no hives?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Targeted drug now, injected or by mouth / Secure airway and give targeted drug together / Treat as allergic swelling first when diagnosis is unknown
- *It depends on:* swelling site, voice or swallowing change, known diagnosis or family history, ACE inhibitor use, response to epinephrine, pregnancy, drug at home
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* US HAEA: hereditary angioedema management; AAAAI/ACAAI: angioedema
- *Documents:* [The International/Canadian hereditary angioedema guideline](https://doi.org/10.1186/s13223-025-00999-8) (2026)
- <sub>`geneti-144`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hereditary breast and ovarian cancer</b> (5)</summary>

**Add yearly breast MRI to mammograms in a carrier of a moderate-risk gene such as CHEK2 or ATM?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI with mammogram / Mammogram alone from an earlier age / Average-risk screening / Contrast mammogram when MRI is not possible
- *It depends on:* gene and variant type, personal lifetime risk estimate, family history, age, breast density, pregnancy or breastfeeding
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACMG: CHEK2 management; NCCN: genetic and familial high-risk assessment
- *Documents:* [Management of individuals with germline pathogenic/likely pathogenic variants in CHEK2: A…](https://doi.org/10.1016/j.gim.2023.100870) (2023)
- <sub>`geneti-222`, checked by an AI acting as a specialist</sub>

**Choose preventive mastectomy or yearly breast MRI for a woman with a high-risk breast cancer gene?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Preventive mastectomy / MRI with mammogram / Risk-reducing medicine with screening
- *It depends on:* gene and variant class, age, breast density, family history, past chest radiation, personal values
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* NCCN: genetic and familial high-risk assessment; ACS: breast MRI screening
- *Documents:* [Management of individuals with germline variants in PALB2: a clinical practice resource of the…](https://doi.org/10.1038/s41436-021-01151-8) (2021)
- <sub>`geneti-079`, checked by an AI acting as a specialist</sub>

**Offer BRCA gene testing to a person without cancer because of family history?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Refer for counseling and testing / Test affected relative first / No testing and routine screening
- *It depends on:* relatives with breast or ovarian cancer, ages at diagnosis, male breast cancer, ancestry, living affected relative, risk score
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* USPSTF: BRCA-related cancer risk assessment; NCCN: genetic and familial high-risk assessment
- *Documents:* [Risk Assessment, Genetic Counseling, and Genetic Testing for BRCA-Related Cancer: US…](https://doi.org/10.1001/jama.2019.10987) (2019)
- <sub>`geneti-078`, checked by an AI acting as a specialist</sub>

**Remove ovaries and tubes in a carrier of PALB2, BRIP1, RAD51C or RAD51D, and when?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove both near menopause / Remove earlier because of family history / Keep them and review yearly / Tubes first within a trial
- *It depends on:* gene, age, ovarian cancer in close relatives, childbearing complete, menopause status, hormone therapy suitability
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACMG: PALB2 management; ACMG: RAD51C, RAD51D and BRIP1 management
- *Documents:* [Management of individuals with germline variants in PALB2: a clinical practice resource of the…](https://doi.org/10.1038/s41436-021-01151-8) (2021); [Management of individuals with heterozygous germline pathogenic variants in RAD51C, RAD51D,…](https://doi.org/10.1016/j.gim.2025.101557) (2025)
- <sub>`geneti-223`, checked by an AI acting as a specialist</sub>

**Keep breast screening going in a gene carrier who is pregnant or breastfeeding?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Breast exams with ultrasound until screening restarts / Mammogram during pregnancy or breastfeeding / Restart MRI while breastfeeding / Delay all imaging until weaning if low interval risk
- *It depends on:* gene, time since last MRI and mammogram, new lump, weeks of pregnancy, planned length of breastfeeding, density
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: breast cancer screening in pregnancy and breastfeeding
- *Documents:* [ACR Appropriateness Criteria® Breast Imaging During Pregnancy](https://doi.org/10.1016/j.jacr.2025.08.045) (2025); [ACR Appropriateness Criteria® Breast Imaging During Lactation](https://doi.org/10.1016/j.jacr.2026.03.002) (2026)
- <sub>`geneti-224`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hereditary hemochromatosis</b> (3)</summary>

**Biopsy the liver or use a stiffness scan when ferritin is above 1000 in HFE disease?**

- *When:* Risk and prognosis · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Stiffness scan and blood score / Liver biopsy / MRI for iron plus stiffness
- *It depends on:* ferritin level, platelets and liver enzymes, stiffness result, alcohol or fatty liver, liver enlargement
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACG: hereditary hemochromatosis; AASLD: noninvasive liver disease assessment
- <sub>`geneti-225`, checked by an AI acting as a specialist</sub>

**Start blood removal in a well person with two C282Y copies and a mildly raised ferritin?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start blood removal / Yearly ferritin and saturation checks / Regular blood donation where accepted
- *It depends on:* ferritin level and trend, transferrin saturation, sex and age, liver tests, joint pain, wish to donate blood
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: hereditary hemochromatosis
- <sub>`geneti-226`, checked by an AI acting as a specialist</sub>

**Change treatment when a patient on maintenance cannot tolerate regular blood removal?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Space out sessions with a higher ferritin goal / Red cell removal by machine / Iron-binding tablets / Pause with ferritin checks
- *It depends on:* hemoglobin, ferritin trend, vein access, heart disease or frailty, fainting, kidney and liver function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: hereditary hemochromatosis
- *Documents:* [Delphi expert consensus on phlebotomy limitations and treatment challenges in HFE-related…](https://doi.org/10.46989/001c.166769) (2026)
- <sub>`geneti-227`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hereditary hemorrhagic telangiectasia</b> (6)</summary>

**Order a brain MRI in a well child with hereditary hemorrhagic telangiectasia?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Brain MRI with and without contrast now / Wait until no sedation is needed / No scan after shared discussion
- *It depends on:* gene confirmed, age and need for sedation, family brain bleeding, headaches or seizures, parents' view on finding a lesion
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Cure HHT: international guidelines
- *Documents:* [Second International Guidelines for the Diagnosis and Management of Hereditary Hemorrhagic…](https://doi.org/10.7326/m20-1443) (2020)
- <sub>`geneti-228`, checked by an AI acting as a specialist</sub>

**Repeat lung vessel screening, or stop, after a normal bubble echo in this inherited bleeding disorder?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat bubble echo after some years / Chest CT without contrast when the echo is unclear or symptoms appear / No repeat until pregnancy or symptoms
- *It depends on:* years since last test, age and growth, pregnancy planned, gene involved, oxygen level, past stroke or brain abscess
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Cure HHT: international guidelines; NIH: GeneReviews hereditary hemorrhagic telangiectasia
- *Documents:* [Second International Guidelines for the Diagnosis and Management of Hereditary Hemorrhagic…](https://doi.org/10.7326/m20-1443) (2020)
- <sub>`geneti-229`, checked by an AI acting as a specialist</sub>

**Which lung test for a pregnant woman with hereditary hemorrhagic telangiectasia never screened before?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Low-dose chest CT without contrast in mid-pregnancy / Bubble echo first / Emergency chest CT and hospital stay for coughing blood
- *It depends on:* weeks of pregnancy, oxygen level, breathlessness or coughing blood, past stroke, nerve or skin signs over the spine, access to embolization
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Cure HHT: international guidelines; ACR: imaging in pregnancy
- *Documents:* [Second International Guidelines for the Diagnosis and Management of Hereditary Hemorrhagic…](https://doi.org/10.7326/m20-1443) (2020)
- <sub>`geneti-230`, checked by an AI acting as a specialist</sub>

**Which next treatment when nosebleeds or gut bleeding outpace iron tablets?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Intravenous iron plus tranexamic acid / Bevacizumab infusions / Pomalidomide with clot and pregnancy checks / Nose or endoscopic procedure
- *It depends on:* hemoglobin and ferritin, infusions or transfusions per month, clot history, blood pressure and urine protein, pregnancy, nose care tried
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Cure HHT: international guidelines
- *Documents:* [Second International Guidelines for the Diagnosis and Management of Hereditary Hemorrhagic…](https://doi.org/10.7326/m20-1443) (2020); [Hereditary hemorrhagic telangiectasia: systemic therapies, guidelines, and an evolving…](https://doi.org/10.1182/blood.2020008739) (2021)
- <sub>`geneti-231`, checked by an AI acting as a specialist</sub>

**Which treatment for heart failure from liver vessel malformations?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Diuretics, iron and rhythm control / Bevacizumab / Liver transplant referral
- *It depends on:* cardiac output and lung pressures, anemia, atrial fibrillation, bile duct damage or bleeding varices, response to diuretics, transplant fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Cure HHT: international guidelines; AASLD: vascular liver disorders
- *Documents:* [Second International Guidelines for the Diagnosis and Management of Hereditary Hemorrhagic…](https://doi.org/10.7326/m20-1443) (2020)
- <sub>`geneti-232`, checked by an AI acting as a specialist</sub>

**Start a blood thinner for atrial fibrillation or a clot despite frequent nosebleeds?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start with close blood counts / Treat bleeding and iron lack first, then start / Left atrial closure device or vein filter
- *It depends on:* clot type and stroke risk, hemoglobin trend, brain or lung malformations untreated, transfusion need, kidney function, earlier tolerance
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Cure HHT: international guidelines; ACC/AHA: atrial fibrillation
- *Documents:* [Second International Guidelines for the Diagnosis and Management of Hereditary Hemorrhagic…](https://doi.org/10.7326/m20-1443) (2020); [Hereditary hemorrhagic telangiectasia: systemic therapies, guidelines, and an evolving…](https://doi.org/10.1182/blood.2020008739) (2021)
- <sub>`geneti-233`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Homocystinuria and other amino acid disorders</b> (3)</summary>

**Which tests before giving vitamins when homocysteine is very high?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Amino acids and methylmalonic acid drawn then vitamins / Treat a sick infant at once after one sample / Gene panel after biochemical results
- *It depends on:* methionine level, methylmalonic acid, vitamin B12 and folate, kidney function, lens or clot history, age and alertness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: GeneReviews homocystinuria from cystathionine beta-synthase deficiency
- <sub>`geneti-234`, checked by an AI acting as a specialist</sub>

**Give a preventive blood thinner around surgery or birth in classical homocystinuria?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Preventive heparin with fluids / Fluids and early walking only / Delay planned surgery until homocysteine falls
- *It depends on:* homocysteine level, past clot, immobility, weeks after birth, bleeding risk of the operation, fasting and fluid plan
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: GeneReviews homocystinuria from cystathionine beta-synthase deficiency
- <sub>`geneti-235`, checked by an AI acting as a specialist</sub>

**List for liver transplant when a nodule or rising AFP appears in tyrosinemia type 1 on nitisinone?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Contrast MRI and repeat AFP soon / Transplant referral now / Biopsy or resect the nodule
- *It depends on:* nodule size and MRI features, AFP trend, age nitisinone began, succinylacetone, cirrhosis, missed doses
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: GeneReviews tyrosinemia type I
- <sub>`geneti-236`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Huntington disease</b> (2)</summary>

**Which reproductive test for an at-risk person who does not want to know their own Huntington status?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Embryo testing without disclosure / Exclusion test using grandparent markers / Predictive test first after counseling / Donor egg or sperm
- *It depends on:* parent's repeat length, partner views, weeks of pregnancy if pregnant, view on ending a pregnancy, access to embryo testing, risk of learning by chance
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* HDSA: genetic testing protocol for Huntington disease; ASRM: preimplantation genetic testing for adult-onset conditions
- <sub>`geneti-237`, checked by an AI acting as a specialist</sub>

**Proceed with a predictive Huntington gene test at the first visit in a healthy adult at risk?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Proceed after counseling / Pause for further counseling / Assess mental health first / Decline to test
- *It depends on:* symptoms, reason for testing now, mood and suicide risk, support person, insurance position, parent's test status
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* HDSA: genetic testing protocol for Huntington disease
- *Documents:* [40+ years of the Huntington disease predictive genetic testing protocol: Recommendations for…](https://doi.org/10.1002/jgc4.70226) (2026)
- <sub>`geneti-080`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Inherited aortic disease</b> (6)</summary>

**Advise against pregnancy, or for surgery first, in a woman with Marfan or Loeys-Dietz syndrome?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Go ahead with specialist team / Aortic surgery before pregnancy / Advise against and discuss surrogacy or adoption
- *It depends on:* aortic size and growth, gene involved, past or family dissection, valve and heart function, current drugs, patient wishes
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACC/AHA: aortic disease; ACOG: pregnancy and heart disease
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022); [ACOG Practice Bulletin No. 212: Pregnancy and Heart Disease](https://doi.org/10.1097/aog.0000000000003243) (2019)
- *Also faced in:* [Heart, chest and vascular surgery](heart-chest-and-vascular-surgery.md)
- <sub>`geneti-081`, checked by an AI acting as a specialist</sub>

**Scan parents, siblings and children of a person with aortic disease when the gene test finds nothing?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Scan all first-degree relatives / Scan only relatives with risk features / Repeat scans over time / No scans
- *It depends on:* age at aneurysm or dissection, family history, body features, relative's age, blood pressure, valve shape
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: aortic disease
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1016/j.jacc.2022.08.004) (2022)
- <sub>`geneti-082`, checked by an AI acting as a specialist</sub>

**Order an aortopathy gene panel for a wide aorta, or make a clinical diagnosis without it?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Gene panel now / Image relatives first / Clinical diagnosis only / No genetic testing
- *It depends on:* age, aortic size for body size, family history of dissection, eye lens position, skeletal features, split uvula
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACC/AHA: aortic disease; ACMG: Marfan syndrome evaluation
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1016/j.jacc.2022.08.004) (2022)
- <sub>`geneti-083`, checked by an AI acting as a specialist</sub>

**Offer preventive aortic root surgery now, or keep imaging, in Marfan or Loeys-Dietz syndrome?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Surgery now / Repeat imaging sooner / Adjust medicine and continue surveillance
- *It depends on:* aortic size, growth rate, gene involved, family dissection history, pregnancy plans, valve leak
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: aortic disease
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1016/j.jacc.2022.08.004) (2022)
- <sub>`geneti-084`, checked by an AI acting as a specialist</sub>

**Which drug to slow aortic widening in a child or adult with Marfan or Loeys-Dietz syndrome?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Beta blocker / Angiotensin receptor blocker / Both together / Neither yet with repeat imaging when the aorta is normal
- *It depends on:* gene involved, aortic size and growth, heart rate and blood pressure, asthma, pregnancy or plans, side effects so far
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: aortic disease
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1016/j.jacc.2022.08.004) (2022)
- <sub>`geneti-238`, checked by an AI acting as a specialist</sub>

**Plan vaginal birth or cesarean in a pregnant woman with an enlarged aorta?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Assisted vaginal birth with epidural / Planned cesarean / Early delivery at an aortic surgery center
- *It depends on:* latest aortic size, growth in pregnancy, dissection, gene involved, weeks of pregnancy, spinal anatomy for epidural
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: aortic disease; ACOG: pregnancy and heart disease
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022); [ACOG Practice Bulletin No. 212: Pregnancy and Heart Disease](https://doi.org/10.1097/aog.0000000000003243) (2019)
- <sub>`geneti-085`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Inherited cancer surveillance</b> (1)</summary>

**Stop yearly scans and scopes in an older or frail gene carrier?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue / Space out or use a simpler test / Stop and review symptoms only
- *It depends on:* age, other serious illness, cancers so far, ability to have treatment, burden of tests, patient's goals
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* NCCN: genetic familial high-risk assessment; AGS: individualized care in older adults
- <sub>`geneti-372`, draft</sub>

</details>

<details>
<summary><b>Inherited muscle breakdown</b> (1)</summary>

**Order a muscle gene panel after an attack of muscle breakdown?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Gene panel with acylcarnitines / Repeat creatine kinase after weeks of rest, then decide / No testing after one well-explained attack
- *It depends on:* number of attacks, exercise, fasting or fever as trigger, creatine kinase once recovered, drugs and alcohol, family anesthetic reaction, muscle weakness between attacks
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: GeneReviews carnitine palmitoyltransferase II deficiency; MHAUS: malignant hyperthermia susceptibility
- <sub>`geneti-346`, draft</sub>

</details>

<details>
<summary><b>Joint hypermobility and Ehlers-Danlos types</b> (1)</summary>

**Order gene testing or make a clinical diagnosis in a very flexible person with joint pain?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Clinical diagnosis and physical therapy without gene test / Connective tissue gene panel / Heart echo first when features suggest Marfan
- *It depends on:* thin or see-through skin, wide scars, artery or organ rupture in family, aortic size or tall build, hearing or bone fragility, family history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: GeneReviews hypermobile Ehlers-Danlos syndrome
- <sub>`geneti-239`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Krabbe and other leukodystrophies</b> (3)</summary>

**Which tests when an adult MRI shows symmetrical white matter change without a cause?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Very long chain fats, enzyme tests and cortisol / Gene panel with structural variant testing / Finish acquired causes first / Repeat MRI
- *It depends on:* MRI pattern, family history, dizziness on standing or bladder trouble, adrenal signs, HIV and vitamin B12 results, alcohol or solvent use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: GeneReviews LMNB1-related autosomal dominant leukodystrophy; NIH: GeneReviews X-linked adrenoleukodystrophy
- *Documents:* [International Recommendations for the Diagnosis and Management of Patients With…](https://doi.org/10.1212/wnl.0000000000201374) (2022); [Clinical Practice Guidelines for the Diagnosis, Management, and Surveillance of LMNB1-Related…](https://doi.org/10.1212/nxg.0000000000200287) (2025)
- <sub>`geneti-240`, checked by an AI acting as a specialist</sub>

**Start zilganersen for Alexander disease, or give supportive care alone?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start spinal injections / Supportive care alone / Refer to a leukodystrophy center before choosing
- *It depends on:* confirmed GFAP variant, age at onset, walking and swallowing trend, spine shape and bleeding risk for spinal injections, travel, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: zilganersen label
- *Documents:* [FDA table of 2026 drug and biologic approvals with orphan uses (title not shown)](https://www.fda.gov/media/196977/download) (2026)
- <sub>`geneti-241`, checked by an AI acting as a specialist</sub>

**Transplant a well newborn whose tests point to infantile Krabbe disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transplant within the first weeks / No transplant with palliative care / Follow as later-onset disease when psychosine and genes fit
- *It depends on:* psychosine level, gene variants, nerve and MRI findings, age in days, donor or cord blood ready, family values
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Leukodystrophy Care Network: Krabbe disease newborn screening
- *Documents:* [Expert Recommendations for Rapid Response to Positive Newborn Screen for Infantile Krabbe…](https://doi.org/10.1212/nxg.0000000000200383) (2026)
- <sub>`geneti-242`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Li-Fraumeni syndrome</b> (4)</summary>

**Start a full yearly MRI program in an adult who carries a TP53 variant?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Whole-body, brain and breast MRI with colonoscopy / Breast MRI and colonoscopy only for a lower-risk variant / Confirm inherited status first
- *It depends on:* variant class, inherited or blood-cell clone, sex and breast surgery, family cancer pattern, pregnancy, contrast safety, MRI access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: genetic and familial high-risk assessment
- <sub>`geneti-243`, checked by an AI acting as a specialist</sub>

**Start whole-body MRI cancer surveillance in a child who carries a TP53 variant?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start full surveillance program / Start blood tests and ultrasound only / Defer until MRI is possible unsedated
- *It depends on:* variant class, age, need for sedation, family cancer pattern, MRI access, family anxiety about false alarms
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AACR: childhood cancer predisposition surveillance; NCCN: genetic and familial high-risk assessment
- *Documents:* [Update on Whole-Body MRI Surveillance for Pediatric Cancer Predisposition Syndromes](https://doi.org/10.1158/1078-0432.ccr-24-1374) (2024)
- <sub>`geneti-086`, checked by an AI acting as a specialist</sub>

**Test young children now when a parent carries a TP53 variant?**

- *When:* Prevent and screen · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Test in infancy or childhood and start surveillance if positive / Delay testing with symptom advice / Confirm the parent's inherited status first
- *It depends on:* variant class, inherited or blood-cell clone in the parent, child's age, access to surveillance, parents' views, child's own wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AACR: childhood cancer predisposition surveillance; NCCN: genetic and familial high-risk assessment
- *Documents:* [Update on Genetic Counselor Practice and Recommendations for Pediatric Cancer Predisposition…](https://doi.org/10.1158/1078-0432.ccr-24-1165) (2024)
- <sub>`geneti-244`, checked by an AI acting as a specialist</sub>

**Avoid breast radiation by choosing mastectomy in a woman with breast cancer and a TP53 variant?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Mastectomy to avoid radiation / Breast-conserving surgery with radiation / Mastectomy with radiation if high recurrence risk / Confirm germline status before choosing surgery
- *It depends on:* germline confirmed versus mosaic or blood-cell clone, variant class, tumor size and nodes, age, need for radiation after mastectomy, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: breast cancer; NCCN: genetic and familial high-risk assessment
- <sub>`geneti-010`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Low phosphatase and rare bone mineral disease</b> (5)</summary>

**Biopsy a new painful back or neck swelling in a child with short bent big toes?**

- *When:* Triage · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Hold biopsy and send an ACVR1 gene test / Scan without any needle and call an expert / Biopsy only if toes are normal and cancer is likely
- *It depends on:* big toe shape at birth, recent fall, muscle injection or vaccine, speed of swelling, ACVR1 gene test time, cancer warning signs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: GeneReviews fibrodysplasia ossificans progressiva
- *Documents:* [Medical guidelines for fibrodysplasia ossificans progressiva](https://doi.org/10.1093/jbmrpl/ziaf150) (2025)
- <sub>`geneti-245`, checked by an AI acting as a specialist</sub>

**Choose burosumab or phosphate with active vitamin D for a child with X-linked low phosphate?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Burosumab / Phosphate with active vitamin D / Switch from phosphate to burosumab after poor response
- *It depends on:* age, leg bowing and rickets score, growth, kidney calcium deposits, adherence to several daily doses, coverage
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: burosumab label
- *Documents:* [X-Linked Hypophosphatemia Management in Children: An International Working Group Clinical…](https://doi.org/10.1210/clinem/dgaf093) (2025)
- <sub>`geneti-246`, checked by an AI acting as a specialist</sub>

**Hold a bisphosphonate when an adult with fractures has a low alkaline phosphatase?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Hold the drug and test for hypophosphatasia / Correct zinc or magnesium lack and repeat / Refer to a bone clinic / Treat as osteoporosis once excluded
- *It depends on:* repeat phosphatase for age and sex, vitamin B6 level, foot or thigh fractures, early tooth loss, ALPL gene result, zinc or magnesium lack
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: GeneReviews hypophosphatasia
- <sub>`geneti-247`, checked by an AI acting as a specialist</sub>

**Start asfotase alfa before gene results in a newborn with soft bones and low phosphatase?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start asfotase alfa now / Await gene test when breathing is stable / Comfort care
- *It depends on:* chest size and breathing support, alkaline phosphatase, vitamin B6 seizures, calcium level, X-ray pattern, family goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: asfotase alfa label; NIH: GeneReviews hypophosphatasia
- <sub>`geneti-248`, checked by an AI acting as a specialist</sub>

**Which drug to slow new bone in fibrodysplasia ossificans, if any?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Garetosmab infusions in adults / Zilurgisertib tablets from age 12 / Palovarotene within its label age with growth plate checks / Flare care without a preventive drug
- *It depends on:* age and growth plates open, pregnancy potential, flare rate, infection or nosebleed history, infusion or tablet preference, function left
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: garetosmab, zilurgisertib and palovarotene labels
- *Documents:* [FDA table of 2026 drug and biologic approvals with orphan uses (title not shown)](https://www.fda.gov/media/196977/download) (2026)
- <sub>`geneti-249`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Lynch syndrome</b> (7)</summary>

**Add stomach scopes or urine tests to colonoscopy in a Lynch syndrome carrier?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Colonoscopy only / Add stomach scope with Helicobacter testing / Add yearly urine test / Add both
- *It depends on:* gene, family stomach or urinary cancer, age, Helicobacter pylori result, ancestry from high-risk region, blood in urine
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: hereditary gastrointestinal cancer syndromes; NCCN: genetic and familial high-risk assessment colorectal
- *Documents:* [Cancer surveillance in Lynch syndrome: A scoping review of international and national…](https://doi.org/10.1016/j.gim.2026.102610) (2026)
- <sub>`geneti-250`, checked by an AI acting as a specialist</sub>

**How often to do colonoscopy, and from what age, in a carrier of a Lynch syndrome gene variant?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Every year / Every two years / Later start for lower-risk genes / Discuss colectomy instead of surveillance
- *It depends on:* gene involved, age, youngest bowel cancer in family, last colonoscopy findings, past colon surgery, other health problems
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: genetic and familial high-risk assessment colorectal; ACG: hereditary gastrointestinal cancer syndromes
- *Documents:* [Cancer surveillance in Lynch syndrome: A scoping review of international and national…](https://doi.org/10.1016/j.gim.2026.102610) (2026)
- <sub>`geneti-146`, checked by an AI acting as a specialist</sub>

**Go straight to inherited gene testing when a bowel tumor lacks MLH1 protein, or test the tumor further?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Tumor methylation or BRAF test first / Inherited gene test now / Both together when young or family history is strong / No further testing
- *It depends on:* which repair proteins are lost, BRAF result, MLH1 methylation, age, family history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: genetic and familial high-risk assessment colorectal; ACG: hereditary gastrointestinal cancer syndromes
- <sub>`geneti-087`, checked by an AI acting as a specialist</sub>

**Test a child with cancer and brown skin spots for two-copy mismatch repair deficiency?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Blood gene and functional tests now / Stain tumor and normal tissue for repair proteins first / NF1 test first / All tests together before treatment
- *It depends on:* cancer type, number of brown spots, NF1 gene result, relatives with bowel cancer, parents related, treatment decision pending
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AACR: replication repair deficiency in children
- *Documents:* [Clinical Updates and Surveillance Recommendations for DNA Replication Repair Deficiency…](https://doi.org/10.1158/1078-0432.ccr-23-3994) (2024)
- <sub>`geneti-251`, checked by an AI acting as a specialist</sub>

**Follow Lynch screening when a tumor lacks MSH2 or MSH6 protein but the blood test is negative?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Sequence the tumor for two acquired changes / Follow Lynch surveillance until explained / Screen by family history / Repeat blood testing with RNA or deletion methods
- *It depends on:* protein lost, blood test coverage for deletions and inversions, tumor sequencing result, age, family history, repeat staining
- *AI:* ● recommends. Today: early research
- *Guidance to check:* US Multi-Society Task Force: Lynch syndrome; NCCN: genetic and familial high-risk assessment colorectal
- <sub>`geneti-252`, checked by an AI acting as a specialist</sub>

**Order Lynch gene testing for a person without cancer because relatives had bowel or womb cancer?**

- *When:* Risk and prognosis · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Gene panel after counseling / Test an affected relative or their tumor first / Colonoscopy schedule by family history without a gene test
- *It depends on:* number of relatives affected, ages at diagnosis, risk model score, tumor results in the family, living affected relative, known family variant
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACG: hereditary gastrointestinal cancer syndromes; NCCN: genetic and familial high-risk assessment colorectal
- *Documents:* [Development and Validation of the PREMM5 Model for Comprehensive Risk Assessment of Lynch…](https://doi.org/10.1200/JCO.2016.69.6120) (2017)
- <sub>`geneti-338`, draft</sub>

**Start long-term aspirin to prevent bowel cancer in a Lynch syndrome carrier, and at what dose level?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Low-dose aspirin / Higher-dose aspirin / No aspirin and colonoscopy only
- *It depends on:* gene, age, bleeding or ulcer history, blood thinner use, kidney function, pregnancy plans, colonoscopy adherence
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: hereditary gastrointestinal cancer syndromes; NCCN: genetic and familial high-risk assessment colorectal
- *Documents:* [Cancer surveillance in Lynch syndrome: A scoping review of international and national…](https://doi.org/10.1016/j.gim.2026.102610) (2026)
- <sub>`geneti-253`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Lysosomal acid lipase deficiency</b> (2)</summary>

**Test acid lipase in a slim child or adult with fatty liver and high LDL cholesterol?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Blood enzyme test now / Cholesterol and liver gene panel / Lifestyle advice and repeat tests first
- *It depends on:* body weight, HDL and LDL, liver enzymes, spleen size, family cholesterol pattern, fine fat droplets on biopsy, statin response
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: GeneReviews lysosomal acid lipase deficiency
- *Documents:* [Overview of pediatric and adult lysosomal acid lipase deficiency: expert recommendations from…](https://doi.org/10.1186/s13023-025-04158-5) (2025)
- <sub>`geneti-254`, checked by an AI acting as a specialist</sub>

**Start sebelipase before gene confirmation in a failing infant with a big liver and spleen?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start enzyme now with low-fat feeding / Wait for repeat enzyme or gene result / Comfort care when organ failure is irreversible
- *It depends on:* enzyme result, weight loss and vomiting, adrenal calcium on imaging, liver function, ferritin and blood counts, family goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: sebelipase alfa label; NIH: GeneReviews lysosomal acid lipase deficiency
- <sub>`geneti-255`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Malignant hyperthermia risk</b> (1)</summary>

**Use trigger-free anesthesia when a relative had malignant hyperthermia but the patient is untested?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Trigger-free anesthesia now / Delay planned surgery and test first / Regional or local technique instead
- *It depends on:* closeness of relative, family RYR1 variant, own past anesthetics, urgency of surgery, muscle disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* MHAUS: malignant hyperthermia susceptibility; CPIC: RYR1 and CACNA1S
- <sub>`geneti-088`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>MEN1 and paraganglioma syndromes</b> (2)</summary>

**Start blood and scan checks in early childhood in a child who carries a MEN1 variant?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start blood tests in early childhood and imaging later / Start blood tests and imaging together at an older age / Check only for symptoms until the teens
- *It depends on:* age, family age at first tumor, low sugar episodes, growth and puberty, calcium, sedation need for MRI
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AACR: hereditary endocrine tumors in children; AACE: multiple endocrine neoplasia type 1
- *Documents:* [Updated Recommendations for Pediatric Surveillance in Hereditary Endocrine Neoplasia…](https://doi.org/10.1158/1078-0432.ccr-24-3860) (2025); [American Association of Clinical Endocrinology Consensus Statement on Management of Multiple…](https://doi.org/10.1016/j.eprac.2025.02.001) (2025)
- <sub>`geneti-256`, checked by an AI acting as a specialist</sub>

**Which scan plan for a well carrier of an SDHB, SDHD or related gene variant?**

- *When:* Prevent and screen · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Whole-body MRI with yearly metanephrines / Add one baseline PET scan in an adult / Metanephrines only / No tumor checks when the gene came through the silent parent line
- *It depends on:* gene, variant inherited from father or mother, age, last metanephrine result, blood pressure, contrast safety, earlier tumor
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AACR: hereditary pheochromocytoma and paraganglioma in children; Endocrine Society: pheochromocytoma and paraganglioma
- *Documents:* [Update on Tumor Surveillance for Children with Hereditary Pheochromocytoma/Paraganglioma…](https://doi.org/10.1158/1078-0432.ccr-24-4354) (2025)
- <sub>`geneti-257`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Metabolic crisis</b> (5)</summary>

**Send a vomiting child with a known metabolic disorder to hospital for glucose, or use the home sick plan?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency visit for intravenous glucose / Home sick plan with timed recheck / Direct admission
- *It depends on:* disorder, oral intake, alertness, glucose, hours since last feed, distance from hospital
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: emergency care of children with special needs; NIH: GeneReviews organic acidemias
- *Documents:* [Guidelines for the diagnosis and management of methylmalonic acidaemia and propionic…](https://doi.org/10.1002/jimd.12370) (2021)
- <sub>`geneti-089`, checked by an AI acting as a specialist</sub>

**Plan birth at a metabolic center when an older sibling had a severe metabolic disorder?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Birth at a metabolic center with treatment from birth / Local birth with a written plan and same-day tests / Local birth with routine screening when the fetus is unaffected
- *It depends on:* sibling's diagnosis and variants, fetal gene result, usual age at first crisis, local ammonia test time, distance to the center, weeks of pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: GeneReviews urea cycle disorders; NIH: GeneReviews organic acidemias
- <sub>`geneti-342`, draft</sub>

**Add insulin or cut the glucose rate when blood sugar climbs during a metabolic crisis?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Start low-rate insulin and keep the glucose going / Lower the glucose rate and add intravenous fat if the disorder allows / Lower the glucose rate when lactate is rising
- *It depends on:* blood glucose, lactate, which disorder, ammonia or leucine level, potassium, age and weight
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: GeneReviews organic acidemias; NIH: GeneReviews urea cycle disorders
- <sub>`geneti-258`, checked by an AI acting as a specialist</sub>

**Admit for glucose before surgery, or allow a short fast, in a child with a fasting-sensitive disorder?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Admit early and run glucose until eating / First on the list with sugary clear fluids until the allowed hour / Postpone planned surgery until well for some weeks
- *It depends on:* which disorder, usual safe fasting time, length and size of surgery, recent illness, last crisis, ketogenic diet use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Mitochondrial Medicine Society: anesthesia and surgery; NIH: GeneReviews organic acidemias
- *Documents:* [Guidelines for the diagnosis and management of methylmalonic acidaemia and propionic…](https://doi.org/10.1002/jimd.12370) (2021); [Patient care standards for primary mitochondrial disease: a consensus statement from the…](https://doi.org/10.1038/gim.2017.107) (2017)
- <sub>`geneti-259`, checked by an AI acting as a specialist</sub>

**Send a baby home after a first metabolic crisis, or wait until the home plan is secure?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Discharge with a visit and blood tests within days / Stay until formula, drugs and training are in place / Transfer to a hospital near home first
- *It depends on:* feeds tolerated at full protein, ammonia or glucose trend, special formula and drugs in hand, emergency letter, family able to spot illness, distance to hospital
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: GeneReviews organic acidemias; NIH: GeneReviews urea cycle disorders
- <sub>`geneti-356`, draft</sub>

</details>

<details>
<summary><b>Metabolic diet care</b> (3)</summary>

**Which stopgap when a patient's medical formula has run out or is delayed?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Borrow clinic or hospital stock / Switch to a similar product / Short dietitian-led plan / Admit
- *It depends on:* disorder, age, days of supply left, other formulas at hand, insurer or shipment problem, illness now
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* GMDI: inherited metabolic nutrition; FDA: medical foods
- <sub>`geneti-392`, draft</sub>

**Change the medical formula or protein allowance after this week's blood level?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Keep the plan / Raise or lower natural protein / Adjust formula / Repeat the sample before changing
- *It depends on:* blood level trend, weight and growth, recent illness, diet record, sample timing, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* GMDI: inherited metabolic nutrition; ACMG: phenylalanine hydroxylase deficiency
- <sub>`geneti-390`, draft</sub>

**How often should this patient send home blood spots?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Weekly or more / Monthly / Only at clinic visits / Extra after illness
- *It depends on:* age, recent level swings, illness, pregnancy or planning, new drug, missed samples
- *AI:* ● recommends. Today: early research
- *Guidance to check:* GMDI: inherited metabolic nutrition; ACMG: phenylalanine hydroxylase deficiency
- <sub>`geneti-391`, draft</sub>

</details>

<details>
<summary><b>Metachromatic leukodystrophy</b> (3)</summary>

**Offer donor stem cell transplant to a teenager or adult with late-onset disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transplant now while signs are absent or minimal / Watch closely with set triggers / Supportive care only / Refer to a gene therapy trial
- *It depends on:* walking and thinking tests, MRI score, speed of change, donor match, heart, lung and liver fitness, patient understanding
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* US MLD expert panel: metachromatic leukodystrophy
- *Documents:* [Consensus guidelines for the monitoring and management of metachromatic leukodystrophy in the…](https://doi.org/10.1016/j.jcyt.2024.03.487) (2024)
- <sub>`geneti-260`, checked by an AI acting as a specialist</sub>

**Refer a child with metachromatic leukodystrophy for gene therapy before symptoms, and how fast?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Urgent gene therapy referral / Donor transplant referral / Supportive care only / Repeat assessment at a short interval
- *It depends on:* subtype predicted by genotype, age, walking and cognitive status, MRI score, sibling course, time to treatment center
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: atidarsagene autotemcel label; NIH: GeneReviews arylsulfatase A deficiency
- *Documents:* [Consensus guidelines for the monitoring and management of metachromatic leukodystrophy in the…](https://doi.org/10.1016/j.jcyt.2024.03.487) (2024)
- <sub>`geneti-148`, checked by an AI acting as a specialist</sub>

**Remove the gallbladder when ultrasound shows polyps or a thick wall in this disease?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove the gallbladder / Repeat ultrasound sooner / Leave alone and treat symptoms when frail
- *It depends on:* polyp size and growth, bleeding or pain, wall change, anesthetic risk, gene therapy date, stage of brain disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* US MLD expert panel: metachromatic leukodystrophy
- *Documents:* [Gallbladder involvement in metachromatic leukodystrophy: a systematic review and comparison of…](https://doi.org/10.1016/j.ymgme.2026.110283) (2026)
- <sub>`geneti-261`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Microdeletion and imprinting syndromes</b> (5)</summary>

**Start diazoxide choline for constant hunger in Prader-Willi syndrome?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start with glucose and swelling checks / Strengthen food security and behavior plan first / Treat diabetes or fluid overload before starting / Refer to a trial
- *It depends on:* age, severity of food seeking, food locks and supervision, A1c and glucose, leg swelling or heart disease, other sedating drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: diazoxide choline label
- *Documents:* [Special Report: 2025 Neurology FDA Drug &amp; Device Approvals &amp; Clearances](https://practicalneurology.com/diseases-diagnoses/alzheimer-disease-dementias/special-report-2025-drug-device-approvals/54790/) (2025)
- <sub>`geneti-262`, checked by an AI acting as a specialist</sub>

**Start growth hormone in an infant with Prader-Willi syndrome now, or settle sleep breathing first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start once the sleep study is acceptable, then repeat it / Treat airway blockage before starting / Delay until infection and weight are controlled
- *It depends on:* sleep apnea and oxygen dips, tonsil size, weight for length, recent chest infection, cortisol result, muscle tone
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: somatropin label; NIH: GeneReviews Prader-Willi syndrome
- <sub>`geneti-263`, checked by an AI acting as a specialist</sub>

**Go ahead with sedation for a scan or dental work in a child with Williams syndrome?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Heart review first, then heart-trained anesthesia team in hospital / Do it without sedation / Postpone or cancel the procedure
- *It depends on:* age under three, narrowing above the aortic valve, both-side outflow narrowing, chest pain or ST change, QT interval, need for the procedure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: health supervision in Williams syndrome; NIH: GeneReviews Williams syndrome
- <sub>`geneti-264`, checked by an AI acting as a specialist</sub>

**Order irradiated blood for a newborn's heart surgery before 22q11.2 and T-cell results return?**

- *When:* Dose and deliver · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Irradiated, CMV-safe blood until T cells are known / Standard leukocyte-reduced blood when risk is low / Rapid T-cell count then decide if surgery can wait
- *It depends on:* heart defect type, thymus seen at surgery or on scan, calcium, newborn immune screen, urgency, blood bank shelf time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AABB: irradiated blood components; AAP: health supervision in 22q11.2 deletion syndrome
- *Documents:* [Health Supervision for Children With 22q11.2 Deletion Syndrome: Clinical Report](https://doi.org/10.1542/peds.2025-072717) (2025)
- <sub>`geneti-265`, checked by an AI acting as a specialist</sub>

**Treat low calcium by vein or by mouth in a newborn with 22q11.2 deletion?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Intravenous calcium with heart monitoring / Calcium and active vitamin D by mouth / Repeat level soon without treatment when mild and well
- *It depends on:* ionized calcium, seizures or jitteriness, QT interval, heart surgery planned, magnesium, parathyroid hormone
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: health supervision in 22q11.2 deletion syndrome; NIH: GeneReviews 22q11.2 deletion syndrome
- *Documents:* [Health Supervision for Children With 22q11.2 Deletion Syndrome: Clinical Report](https://doi.org/10.1542/peds.2025-072717) (2025)
- <sub>`geneti-266`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Mitochondrial disease</b> (7)</summary>

**Start with blood gene testing or go to muscle biopsy when mitochondrial disease is suspected?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Blood nuclear and mitochondrial genome test / Test urine or muscle DNA / Muscle biopsy with enzyme studies
- *It depends on:* age, muscle weakness or eye signs, maternal inheritance, earlier exome result, urgency, anesthesia risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Mitochondrial Medicine Society: diagnosis and management of mitochondrial disease; NIH: GeneReviews primary mitochondrial disorders
- <sub>`geneti-090`, checked by an AI acting as a specialist</sub>

**Treat sudden vision loss or weakness as a mitochondrial stroke-like episode or an artery stroke?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Follow acute stroke pathway / Treat as stroke-like episode with seizure control / Urgent MRI and EEG to decide
- *It depends on:* onset time, seizures, headache, MRI pattern against artery territory, vessel imaging, known m.3243A&gt;G variant
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Mitochondrial Medicine Society: patient care standards; AHA/ASA: acute ischemic stroke
- *Documents:* [Patient care standards for primary mitochondrial disease: a consensus statement from the…](https://doi.org/10.1038/gim.2017.107) (2017)
- <sub>`geneti-091`, checked by an AI acting as a specialist</sub>

**Place a pacemaker early for mild heart block in Kearns-Sayre syndrome?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pacemaker now / Longer heart monitor and early repeat ECG / Pacemaker with defibrillator assessment
- *It depends on:* PR and QRS duration, change since last ECG, fainting or palpitations, heart function, planned anesthesia, family wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/HRS: bradycardia and conduction delay; HRS: arrhythmia in neuromuscular disorders
- *Documents:* [2018 ACC/AHA/HRS Guideline on the Evaluation and Management of Patients With Bradycardia and…](https://doi.org/10.1161/cir.0000000000000628) (2019)
- <sub>`geneti-267`, checked by an AI acting as a specialist</sub>

**Give intravenous arginine for a stroke-like episode in a person with the m.3243A&gt;G variant?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Arginine now plus seizure control / Seizure control and glucose without arginine / Arginine only after MRI confirms the episode
- *It depends on:* hours since onset, seizures on EEG, MRI pattern, blood pressure and potassium, artery blockage ruled out, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Mitochondrial Medicine Society: patient care standards; NIH: GeneReviews MELAS
- *Documents:* [Patient care standards for primary mitochondrial disease: a consensus statement from the…](https://doi.org/10.1038/gim.2017.107) (2017)
- <sub>`geneti-268`, checked by an AI acting as a specialist</sub>

**Start doxecitine and doxribtimine for thymidine kinase 2 deficiency?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start treatment / Confirm the unclear variant first with muscle study / Supportive care when symptoms began in later life / Refer to a trial
- *It depends on:* age at first symptom, two disease-causing variants confirmed, breathing and swallowing strength, liver tests, diarrhea, walking ability
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: doxecitine and doxribtimine label; NIH: GeneReviews TK2-related mitochondrial DNA maintenance defect
- *Documents:* [Novel Drug Approvals for 2025](https://www.fda.gov/drugs/novel-drug-approvals-fda/novel-drug-approvals-2025) (2025)
- <sub>`geneti-269`, checked by an AI acting as a specialist</sub>

**Use valproate for uncontrolled seizures when a POLG-related disorder has not been excluded?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Avoid valproate and choose another drug / Send urgent POLG test and bridge with another drug / Use valproate only after a negative POLG test
- *It depends on:* age under two, seizure type, developmental regression, liver enzymes, family history, POLG result pending, drugs already tried
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: valproate label; NIH: GeneReviews POLG-related disorders
- *Documents:* [Safety of drug use in patients with a primary mitochondrial disease: An international…](https://doi.org/10.1002/jimd.12196) (2020)
- <sub>`geneti-092`, checked by an AI acting as a specialist</sub>

**Start elamipretide in a person with Barth syndrome?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start elamipretide with set review points / Heart failure care without it / Expanded access when below the label weight
- *It depends on:* weight against the label limit, muscle strength, ejection fraction, neutrophil count, kidney function, family goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: elamipretide label; NIH: GeneReviews Barth syndrome
- *Documents:* [Elamipretide: The first cardiolipin-directed mitochondrial therapeutic for Barth syndrome…](https://doi.org/10.5582/ddt.2025.01111) (2026)
- <sub>`geneti-353`, draft</sub>

</details>

<details>
<summary><b>Mucopolysaccharidosis</b> (8)</summary>

**Which follow-up when a newborn screen shows low iduronidase activity?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Urgent metabolic visit with sugar-chain and gene tests / Repeat the blood spot first / Close as pseudodeficiency once sugar chains are normal
- *It depends on:* urine or blood sugar-chain level, both gene variants, known pseudodeficiency variant, repeat enzyme in white cells, physical signs, age in days
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACMG: newborn screening ACT sheets; NIH: GeneReviews mucopolysaccharidosis type I
- <sub>`geneti-270`, checked by an AI acting as a specialist</sub>

**Choose stem cell transplant or enzyme treatment alone in a young child with mucopolysaccharidosis type I?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transplant with enzyme bridging / Enzyme alone / Refer to a gene therapy trial
- *It depends on:* genotype severity, age, developmental score, heart and lung function, donor match
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACMG: mucopolysaccharidosis type I; NIH: GeneReviews mucopolysaccharidosis type I
- <sub>`geneti-093`, checked by an AI acting as a specialist</sub>

**Choose tividenofusp alfa or standard idursulfase for a boy with type II disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Tividenofusp alfa / Standard idursulfase / Refer for transplant assessment / Refer to a trial
- *It depends on:* genotype severity, developmental trend, age and weight, current enzyme response, earlier infusion reactions, product access, existing neurologic impairment
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: tividenofusp alfa and idursulfase labels; NIH: GeneReviews mucopolysaccharidosis type II
- *Documents:* [FDA table of 2026 drug and biologic approvals with orphan uses (title not shown)](https://www.fda.gov/media/196977/download) (2026); [Mucopolysaccharidosis Type II Screening, Diagnosis, and Management: A Literature Review and…](https://doi.org/10.3390/ijns12030066) (2026)
- <sub>`geneti-011`, checked by an AI acting as a specialist</sub>

**Move to comfort-focused care when a child with brain disease keeps losing skills on enzyme?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Keep enzyme with palliative care added / Stop infusions and focus on comfort / Time-limited trial with a review date
- *It depends on:* skills lost, swallowing and chest infections, seizures and sleep, infusion and hospital burden, comfort, family goals
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: pediatric palliative care
- <sub>`geneti-271`, checked by an AI acting as a specialist</sub>

**Offer one-time gene therapy to a child with type IIIA (Sanfilippo) disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Gene therapy now / Clear infection or recheck antibodies then decide / Supportive care without gene therapy / Refer to a trial
- *It depends on:* age, developmental level and speed of loss, vector antibody level, liver tests, current infection, family goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: rebisufligene etisparvovec label
- *Documents:* [FDA Approves Gene Therapy for Pediatric Patients With Sanfilippo Syndrome Type A](https://www.aabb.org/news-resources/news/article/2026/09/18/fda-approves-gene-therapy-for-pediatric-patients-with-sanfilippo-syndrome-type-a) (2026)
- <sub>`geneti-272`, checked by an AI acting as a specialist</sub>

**Operate on a narrowed or unstable upper neck in mucopolysaccharidosis before weakness appears?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Decompression or fusion now / Repeat MRI sooner / Continue yearly surveillance / Urgent surgery for new signs
- *It depends on:* cord compression or signal change on MRI, movement on flexion imaging, walking endurance, reflexes, age, anesthetic risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: GeneReviews mucopolysaccharidosis type IVA
- <sub>`geneti-094`, checked by an AI acting as a specialist</sub>

**Place a shunt when the brain ventricles enlarge but pressure signs are unclear?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Measure spinal fluid pressure first / Place a shunt / Repeat MRI at a short interval
- *It depends on:* change in ventricle size, spinal fluid opening pressure, behavior or walking change, swollen optic nerves, anesthetic and airway risk, transplant plans
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: GeneReviews mucopolysaccharidosis type I
- <sub>`geneti-273`, checked by an AI acting as a specialist</sub>

**Go ahead with minor surgery locally, or move it to a center with a difficult-airway team?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Proceed locally / Transfer to specialist center / Combine procedures under one anesthetic / Avoid or defer surgery
- *It depends on:* mucopolysaccharidosis type, neck stability, sleep apnea, earlier intubation difficulty, heart function, surgical urgency
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: difficult airway management; NIH: GeneReviews mucopolysaccharidosis type IVA
- *Documents:* [Peri-anesthetic management of children and young adults with mucopolysaccharidosis: French…](https://doi.org/10.1016/j.ymgme.2026.110762) (2026)
- <sub>`geneti-095`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Multiple endocrine neoplasia 2</b> (3)</summary>

**Test for pheochromocytoma before surgery or pregnancy in a RET variant carrier?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Blood or urine metanephrines before going ahead / Go ahead on a recent normal test / Adrenal imaging with metanephrines when symptoms are present
- *It depends on:* exact RET variant, age, headache, sweating or high blood pressure, last metanephrine test, urgency of surgery, weeks of pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATA: medullary thyroid carcinoma; Endocrine Society: pheochromocytoma and paraganglioma
- *Documents:* [Revised American Thyroid Association guidelines for the management of medullary thyroid…](https://doi.org/10.1089/thy.2014.0335) (2015)
- <sub>`geneti-274`, checked by an AI acting as a specialist</sub>

**How early to remove the thyroid in a child who carries a RET gene variant?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Operate in the first year for the highest-risk variant / Operate in early childhood / Watch with calcitonin and ultrasound for a moderate-risk variant
- *It depends on:* exact RET variant and risk class, age, calcitonin trend, neck ultrasound, pheochromocytoma screen when old enough, surgeon experience, family age at onset
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATA: medullary thyroid carcinoma; AACR: hereditary endocrine tumors in children
- *Documents:* [Updated Recommendations for Pediatric Surveillance in Hereditary Endocrine Neoplasia…](https://doi.org/10.1158/1078-0432.ccr-24-3860) (2025); [Revised American Thyroid Association guidelines for the management of medullary thyroid…](https://doi.org/10.1089/thy.2014.0335) (2015)
- <sub>`geneti-096`, checked by an AI acting as a specialist</sub>

**Scan, operate again or watch when calcitonin rises after thyroid removal?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Neck ultrasound and repeat markers / Body scans for spread / Repeat neck surgery for disease found there / Targeted drug for progressive spread
- *It depends on:* calcitonin level and doubling time, carcinoembryonic antigen, neck ultrasound, first operation extent, symptoms such as diarrhea, organ spread
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ATA: medullary thyroid carcinoma
- *Documents:* [Revised American Thyroid Association guidelines for the management of medullary thyroid…](https://doi.org/10.1089/thy.2014.0335) (2015)
- <sub>`geneti-275`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Myotonic dystrophy</b> (3)</summary>

**Send a repeat-length test for myotonic dystrophy in a floppy newborn with weak feeding?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Myotonic repeat test now and examine the mother / Exome or genome first with repeat analysis / Prader-Willi and spinal muscular atrophy tests at the same time
- *It depends on:* mother's grip, face and family history, extra amniotic fluid, clubfoot, breathing support, exome already sent, arm versus leg weakness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: GeneReviews myotonic dystrophy type 1
- <sub>`geneti-276`, checked by an AI acting as a specialist</sub>

**Which pregnancy plan for a woman with myotonic dystrophy whose fetus may be affected?**

- *When:* Choose tests · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Placental or fluid testing now / No test, with birth beside a newborn ICU / Ultrasound follow-up first, test if signs appear
- *It depends on:* mother's repeat length and symptoms, weeks of pregnancy, fluid volume and fetal movement, mother's heart and lungs, wishes on testing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Myotonic Dystrophy Foundation: consensus care recommendations; ACOG: prenatal diagnostic testing
- *Documents:* [Consensus-based care recommendations for adults with myotonic dystrophy type 1](https://doi.org/10.1212/cpj.0000000000000531) (2018)
- <sub>`geneti-277`, checked by an AI acting as a specialist</sub>

**Refer for a pacemaker or heart rhythm study when the ECG worsens without symptoms?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pacemaker or defibrillator referral / Electrophysiology study / Longer heart monitor / Repeat ECG yearly
- *It depends on:* PR and QRS duration, change over time, family sudden death, fainting, heart function, atrial arrhythmia
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* HRS: arrhythmia in neuromuscular disorders; Myotonic Dystrophy Foundation: consensus care recommendations
- *Documents:* [Consensus-based care recommendations for adults with myotonic dystrophy type 1](https://doi.org/10.1212/cpj.0000000000000531) (2018)
- <sub>`geneti-097`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Negative genetic test</b> (5)</summary>

**Reanalyze a negative exome, or move to a test that finds repeats, deletions or RNA effects?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Reanalyze existing data / Genome sequencing / Repeat expansion test / RNA sequencing
- *It depends on:* years since test, new symptoms, inheritance pattern, suspicion of repeat disorder, test coverage gaps, muscle or skin tissue available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACMG: reanalysis of exome and genome data
- <sub>`geneti-098`, checked by an AI acting as a specialist</sub>

**Repeat hereditary cancer testing in a person whose older or narrower test was negative?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Order updated multigene panel / Keep the old result / Test an affected relative instead
- *It depends on:* year and genes covered, deletion testing done, new cancers in family, treatment decision pending, ancestry, insurance rules
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: genetic and familial high-risk assessment
- <sub>`geneti-099`, checked by an AI acting as a specialist</sub>

**Search for a second variant when a recessive disease fits but only one variant is found?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Deletion testing or long-read genome / RNA test / Enzyme or other functional test / Accept carrier status and look for another cause
- *It depends on:* fit of symptoms with the disease, enzyme or protein test available, regions the first test missed, parent samples, treatment decision pending
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACMG/AMP: sequence variant interpretation; ACMG: exome and genome sequencing in developmental delay
- <sub>`geneti-278`, checked by an AI acting as a specialist</sub>

**Test affected skin or tissue when patchy signs suggest a mosaic condition but blood is negative?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Biopsy affected tissue for deep sequencing / Repeat blood test at greater depth / Manage by the clinical diagnosis without more tests
- *It depends on:* overgrowth or skin pattern, tissue affected, sequencing depth of the blood test, biopsy risk, tumor screening decision, targeted drug possible
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACMG: isolated lateralized overgrowth
- *Documents:* [Isolated lateralized overgrowth and the need for tumor screening: A clinical practice resource…](https://doi.org/10.1016/j.gim.2025.101480) (2025)
- <sub>`geneti-279`, checked by an AI acting as a specialist</sub>

**Which old negative exomes should be reanalyzed first?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Reanalyze this month / Put in the yearly batch / Ask for updated findings first
- *It depends on:* years since last analysis, new symptoms, strength of suspicion, young or pregnant family member, new gene discoveries, data still stored
- *AI:* ■ acts. Today: early research
- *Guidance to check:* ACMG: reevaluation and reanalysis of genomic tests
- <sub>`geneti-364`, draft</sub>

</details>

<details>
<summary><b>Neurofibromatosis type 1</b> (4)</summary>

**Start yearly breast screening early in a woman with neurofibromatosis type 1?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Yearly mammogram from about age 30 / Mammogram with breast MRI / Average-risk screening age
- *It depends on:* age, breast nerve tumors that hide the image, family breast cancer, other gene variants, pregnancy, MRI access and contrast safety
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACMG: adults with neurofibromatosis type 1; NCCN: genetic and familial high-risk assessment
- *Documents:* [Care of adults with neurofibromatosis type 1: a clinical practice resource of the American…](https://doi.org/10.1038/gim.2018.28) (2018)
- <sub>`geneti-344`, draft</sub>

**Send an NF1 gene test or wait and watch in a child with only cafe-au-lait spots?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* NF1 and SPRED1 gene test now / Yearly skin and eye checks / Examine parents and slit lamp first
- *It depends on:* number and size of spots, age, parents' skin and eyes, freckling, eye examination, development, family wish for certainty
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: health supervision in neurofibromatosis type 1
- *Documents:* [Health Supervision for Children With Neurofibromatosis Type 1](https://doi.org/10.1542/peds.2019-0660) (2019); [Revised diagnostic criteria for neurofibromatosis type 1 and Legius syndrome: an international…](https://doi.org/10.1038/s41436-021-01170-5) (2021)
- <sub>`geneti-280`, checked by an AI acting as a specialist</sub>

**Which next step for a growing or painful nerve tumor in a person with neurofibromatosis?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI and PET, then targeted needle biopsy / Remove it whole at a sarcoma center / Early repeat MRI when signs are mild
- *It depends on:* night or constant pain, growth rate, new weakness, size and depth, past radiation, MRI diffusion pattern
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACMG: adults with neurofibromatosis type 1; AAP: health supervision in neurofibromatosis type 1
- *Documents:* [Care of adults with neurofibromatosis type 1: a clinical practice resource of the American…](https://doi.org/10.1038/gim.2018.28) (2018); [Consensus recommendations for an integrated diagnostic approach to peripheral nerve sheath…](https://doi.org/10.1093/neuonc/noae235) (2025)
- <sub>`geneti-281`, checked by an AI acting as a specialist</sub>

**Treat a plexiform tumor with a MEK inhibitor, surgery or observation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* MEK inhibitor / Surgery / Observe with MRI / Biopsy for malignancy
- *It depends on:* symptoms, growth rate, tumor location, cancer warning signs, age, heart and eye status
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACMG: neurofibromatosis type 1; FDA: MEK inhibitor labels
- *Documents:* [Special Report: 2025 Neurology FDA Drug &amp; Device Approvals &amp; Clearances](https://practicalneurology.com/diseases-diagnoses/alzheimer-disease-dementias/special-report-2025-drug-device-approvals/54790/) (2025)
- *Also faced in:* [Neurosurgery and spine](neurosurgery-and-spine.md)
- <sub>`geneti-149`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Newborn genome screening</b> (1)</summary>

**Act on a gene finding from newborn genome screening when the baby looks well?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Confirm with a matching blood or enzyme test now / Start safe prevention while confirming / Follow with set triggers / Review the variant evidence first
- *It depends on:* variant class, usual age at onset, matching blood or enzyme test, treatment that works before symptoms, family history, parents' consent and wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACMG/AMP: sequence variant interpretation; HRSA: Recommended Uniform Screening Panel
- <sub>`geneti-354`, draft</sub>

</details>

<details>
<summary><b>Newborn screening follow-up</b> (1)</summary>

**Which step when a family cannot be reached after an urgent abnormal newborn screen?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Call every contact again with an interpreter / Same-day home visit by public health staff / Ask police for a welfare check tonight
- *It depends on:* condition flagged, baby's age, hours since first call, birth hospital and doctor contacts, language needs, home address known
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`geneti-355`, draft</sub>

</details>

<details>
<summary><b>Newborn screening logistics</b> (6)</summary>

**What to do when parents refuse the newborn blood spot screen?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Discuss and offer destruction of leftovers / Record refusal and plan sickness advice / Return to it at the first visit
- *It depends on:* reason for refusal, state law, family history, worry about stored samples, baby's feeding and health, home birth
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: newborn screening; ACMG: newborn screening
- <sub>`geneti-388`, draft</sub>

**Which abnormal newborn screens get phoned out first this morning?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Call now for same-day assessment / Call today with a repeat in days / Letter and repeat card
- *It depends on:* condition flagged, size of the abnormal value, baby's age, baby at home or in hospital, feeding, weekend cover
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACMG: newborn screening action sheets; APHL: newborn screening
- <sub>`geneti-385`, draft</sub>

**Take the newborn screening card before a transfusion, transfer or early discharge?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Take it now and repeat later / Wait until the usual time / Hand over in writing to the next unit
- *It depends on:* hours since birth, time of transfusion or transfer, feeding started, unit receiving the baby, state rules for repeats
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CLSI: newborn screening sample collection; APHL: newborn screening
- <sub>`geneti-382`, draft</sub>

**Test a poorly filled or late newborn screening card, or ask for a new one?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Test and report / Test what is valid and request a repeat / Reject and call for a new card today
- *It depends on:* spots filled, layering or clots, days in transit, baby's age at sampling, baby's health, conditions affected
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CLSI: newborn screening sample collection; APHL: newborn screening
- <sub>`geneti-383`, draft</sub>

**Run a second-tier test first, or call the family straight away?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Call now and run the second test alongside / Run the second test first / Ask for a repeat card
- *It depends on:* condition and speed of harm, size of the abnormal value, second-tier turnaround, baby's age, birth weight, false alarm rate
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APHL: newborn screening; ACMG: newborn screening action sheets
- <sub>`geneti-386`, draft</sub>

**Send newborn screening cards by courier today, or hold for the next batch?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Courier today / Next morning pickup / Overnight mail / Hand-carry for a sick baby
- *It depends on:* hours since collection, weekend or holiday, laboratory opening days, any sick baby, weather, distance
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APHL: newborn screening; HRSA: newborn screening timeliness
- *Documents:* [Newborn screening timeliness quality improvement initiative: Impact of national…](https://doi.org/10.1371/journal.pone.0231050) (2020)
- <sub>`geneti-384`, draft</sub>

</details>

<details>
<summary><b>NF2-related schwannomatosis</b> (1)</summary>

**Try bevacizumab, surgery or watching when hearing fades from both-side ear nerve tumors?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bevacizumab or a drug trial / Watch with hearing tests and MRI / Hearing-sparing surgery or decompression / Radiosurgery for a growing tumor
- *It depends on:* word recognition score, tumor growth and size, brainstem pressure, other ear's hearing, kidney function and blood pressure, pregnancy plans
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CNS: vestibular schwannoma
- *Documents:* [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guidelines on Emerging…](https://doi.org/10.1093/neuros/nyx516) (2018)
- <sub>`geneti-282`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Niemann-Pick disease type C</b> (3)</summary>

**Test for Niemann-Pick type C in newborn jaundice with a large spleen, or in unexplained adult psychosis?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Blood biomarker first / NPC1 and NPC2 gene test / Broad gene panel or exome / Continue standard workup
- *It depends on:* vertical eye movement, spleen size, clumsiness, sudden loss of muscle tone with laughter, liver tests, cognitive decline
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* NIH: GeneReviews Niemann-Pick disease type C
- *Documents:* [2025 Consensus Clinical Management Guidelines for Niemann-Pick Disease Type C](https://doi.org/10.1002/jimd.70185) (2026)
- <sub>`geneti-100`, checked by an AI acting as a specialist</sub>

**Choose arimoclomol with miglustat, levacetylleucine or miglustat alone for neurologic Niemann-Pick type C?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Arimoclomol with miglustat / Levacetylleucine alone or added to miglustat / Miglustat alone / Supportive care without a drug
- *It depends on:* age and weight, neurologic signs, swallowing, kidney function, pregnancy potential, current miglustat use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: arimoclomol and levacetylleucine labels; NIH: GeneReviews Niemann-Pick disease type C
- *Documents:* [2025 Consensus Clinical Management Guidelines for Niemann-Pick Disease Type C](https://doi.org/10.1002/jimd.70185) (2026)
- <sub>`geneti-101`, checked by an AI acting as a specialist</sub>

**Place a feeding tube when swallowing worsens in Niemann-Pick type C?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Change food texture and posture / Place a stomach feeding tube / Careful hand feeding for comfort
- *It depends on:* swallow X-ray result, weight trend, chest infections, meal length, anesthetic risk, patient and family goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: GeneReviews Niemann-Pick disease type C
- *Documents:* [2025 Consensus Clinical Management Guidelines for Niemann-Pick Disease Type C](https://doi.org/10.1002/jimd.70185) (2026)
- <sub>`geneti-283`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Noonan syndrome</b> (2)</summary>

**Which bleeding tests before surgery in a person with Noonan syndrome?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Blood count and clotting times only / Add clotting factor levels and platelet function / Hematology review before a booking date
- *It depends on:* past bruising or bleeding, size of operation, platelet count, clotting times, aspirin or valproate use, earlier surgery without bleeding
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: GeneReviews Noonan syndrome
- <sub>`geneti-347`, draft</sub>

**Try trametinib for severe heart muscle thickening in an infant with Noonan syndrome?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Beta blocker and close follow-up / Off-label trametinib at an expert center / Surgery to relieve blockage / Transplant assessment
- *It depends on:* gene variant, outflow blockage and heart failure, lung pressure, response to a beta blocker, age, transplant or surgery options
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: GeneReviews Noonan syndrome
- *Documents:* [Rapid haemodynamic improvement with trametinib in Noonan syndrome-associated hypertrophic…](https://doi.org/10.1017/S1047951126123889) (2026)
- <sub>`geneti-348`, draft</sub>

</details>

<details>
<summary><b>Organic acid disorder</b> (6)</summary>

**Read a high propionylcarnitine newborn screen as an organic acid disorder or as low vitamin B12?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat as organic acid disorder and admit / Test mother and baby for low B12 / Repeat screen with safety advice
- *It depends on:* acylcarnitine ratios, urine methylmalonic acid, homocysteine, mother's B12 and diet, feeding and alertness, blood gas
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACMG: newborn screening ACT sheets; NIH: GeneReviews organic acidemias
- *Documents:* [Guidelines for the diagnosis and management of methylmalonic acidaemia and propionic…](https://doi.org/10.1002/jimd.12370) (2021)
- <sub>`geneti-102`, checked by an AI acting as a specialist</sub>

**Read bleeding over the brain as glutaric aciduria or possible abuse in a baby?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Report to child protection and send metabolic and gene tests together / Report and do the full injury workup, adding metabolic tests if the scan pattern fits / Report and hold the final opinion until metabolic results return
- *It depends on:* newborn screen result, head size and brain MRI pattern, retinal bleeding, other fractures or bruises, injury history, movement disorder
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: evaluation of suspected child physical abuse; NIH: GeneReviews glutaric acidemia type I
- *Documents:* [Recommendations for diagnosing and managing individuals with glutaric aciduria type 1: Third…](https://doi.org/10.1002/jimd.12566) (2023)
- <sub>`geneti-284`, checked by an AI acting as a specialist</sub>

**Choose liver, kidney or combined transplant in methylmalonic acidemia with falling kidney function?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Combined liver and kidney / Liver alone / Kidney alone / Continue medical treatment
- *It depends on:* enzyme subtype, B12 response, crisis frequency, eGFR trend, heart function, neurologic state
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: GeneReviews isolated methylmalonic acidemia
- *Documents:* [Guidelines for the diagnosis and management of methylmalonic acidaemia and propionic…](https://doi.org/10.1002/jimd.12370) (2021)
- <sub>`geneti-103`, checked by an AI acting as a specialist</sub>

**Refer for liver transplant when heart muscle weakens in propionic acidemia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer for liver transplant now / Heart failure drugs and tighter metabolic control, then review / Joint heart and liver transplant assessment / Comfort-focused care
- *It depends on:* ejection fraction and trend, QT interval, crisis frequency, neurologic state, response to heart drugs, fitness for anesthesia
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: GeneReviews propionic acidemia
- *Documents:* [Guidelines for the diagnosis and management of methylmalonic acidaemia and propionic…](https://doi.org/10.1002/jimd.12370) (2021)
- <sub>`geneti-285`, checked by an AI acting as a specialist</sub>

**Dialyze or use leucine-free feeds for a leucine crisis in maple syrup urine disease?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Leucine-free feeds with extra isoleucine and valine / Leucine-free intravenous nutrition with insulin / Dialysis now then leucine-free nutrition
- *It depends on:* leucine level and trend, alertness and vomiting, signs of brain swelling, sodium, age, whether feeds are tolerated
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* GMDI: maple syrup urine disease nutrition; NIH: GeneReviews maple syrup urine disease
- *Documents:* [Nutrition management guideline for maple syrup urine disease: an evidence- and consensus-based…](https://doi.org/10.1016/j.ymgme.2014.05.006) (2014)
- <sub>`geneti-286`, checked by an AI acting as a specialist</sub>

**Give carglumic acid at once for high ammonia in a newborn with a suspected organic acid disorder?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give now with glucose and carnitine while tests run / Glucose and carnitine first, add it if ammonia stays high / Go to dialysis without waiting for a drug response
- *It depends on:* ammonia level and rate of rise, blood gas and ketones, alertness, drug in stock, time to dialysis center, response to glucose and carnitine
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: carglumic acid label; NIH: GeneReviews organic acidemias
- *Documents:* [Guidelines for the diagnosis and management of methylmalonic acidaemia and propionic…](https://doi.org/10.1002/jimd.12370) (2021)
- <sub>`geneti-287`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Orphan drug access</b> (3)</summary>

**Seek expanded access to an unapproved drug, or steer toward a clinical trial?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Enroll in a trial / Request expanded access / Request under Right to Try law / Continue approved care
- *It depends on:* country, trial eligibility, speed of decline, approved options, safety data so far, company willingness, travel burden
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: expanded access; NIH: ClinicalTrials.gov
- <sub>`geneti-104`, checked by an AI acting as a specialist</sub>

**Appeal, switch or use a manufacturer supply when insurance denies a rare disease drug?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Urgent appeal with specialist call / External review / Manufacturer bridge supply / Switch to a covered drug
- *It depends on:* denial reason, harm from delay, labeled use or not, alternatives tried, plan type, appeal deadline
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: health plan appeals and external review; FDA: orphan drug designations and approvals
- <sub>`geneti-105`, checked by an AI acting as a specialist</sub>

**Stop a costly rare disease drug when benefit is unclear at review?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Stop with a review plan / Continue for a fixed period / Change dose or drug
- *It depends on:* agreed goals and results, time on drug, expected course untreated, side effects, patient and family view
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Canada's Drug Agency: drugs for rare diseases
- <sub>`geneti-106`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Osteogenesis imperfecta</b> (2)</summary>

**Investigate brittle bone disease alongside a child protection report in an infant with several fractures?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Report and send gene test / Report without gene test when injuries are clearly inflicted / Report and ask a bone specialist before the final opinion
- *It depends on:* fracture type and age, injury history, blue sclera, bone density on x-ray, family history, bruising or head injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: evaluating young children with fractures for child abuse; NIH: GeneReviews osteogenesis imperfecta
- *Documents:* [Evaluating Young Children With Fractures for Child Abuse: Clinical Report](https://doi.org/10.1542/peds.2024-070074) (2025)
- <sub>`geneti-107`, checked by an AI acting as a specialist</sub>

**Start a bisphosphonate in a child with osteogenesis imperfecta?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start intravenous infusions / Watch with therapy and yearly spine x-ray in mild disease / Correct vitamin D and calcium, then start
- *It depends on:* long bone breaks per year, spine compression on x-ray, bone pain, severity type, vitamin D and calcium, planned bone surgery or dental work
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: GeneReviews osteogenesis imperfecta
- <sub>`geneti-288`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Other inherited cancer syndromes</b> (5)</summary>

**Start thyroid ultrasound in childhood in a child with a PTEN variant?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start ultrasound in childhood and repeat on schedule / Neck examination only until the teens / Ultrasound only for a lump
- *It depends on:* age, neck lump, thyroid test results, family thyroid cancer, developmental needs, access to pediatric thyroid care
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AACR: PTEN, DICER1 and tuberous sclerosis in children
- *Documents:* [Update on Pediatric Surveillance Recommendations for PTEN Hamartoma Tumor Syndrome,…](https://doi.org/10.1158/1078-0432.ccr-24-1947) (2025)
- <sub>`geneti-289`, checked by an AI acting as a specialist</sub>

**Order a chest CT in a well infant who carries a DICER1 variant?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* One low-dose chest CT in infancy / Chest x-rays on schedule / Test the at-risk infant's gene first / CT now for any symptom or cyst
- *It depends on:* age in months, prenatal lung findings, chest x-ray, breathing symptoms, gene result confirmed, sedation risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AACR: PTEN, DICER1 and tuberous sclerosis in children
- *Documents:* [Update on Pediatric Surveillance Recommendations for PTEN Hamartoma Tumor Syndrome,…](https://doi.org/10.1158/1078-0432.ccr-24-1947) (2025)
- <sub>`geneti-290`, checked by an AI acting as a specialist</sub>

**Test relatives for the family leukemia gene before one donates stem cells?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Test relatives and use only those without the variant / Choose an unrelated donor / Use another alternative donor when time is short
- *It depends on:* gene such as DDX41 or RUNX1, urgency of transplant, unrelated donor match, donor blood counts, donor's consent to learn the result
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NSGC: hematologic malignancy risk assessment; AACR: hematopoietic malignancy predisposition
- *Documents:* [Update on Recommendations for Surveillance for Children with Predisposition to Hematopoietic…](https://doi.org/10.1158/1078-0432.ccr-24-0685) (2024); [Risk assessment and genetic counseling for hematologic malignancies-Practice resource of the…](https://doi.org/10.1002/jgc4.1959) (2025)
- <sub>`geneti-291`, checked by an AI acting as a specialist</sub>

**Operate promptly on a small kidney tumor in a person with a fumarate hydratase variant?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove the tumor promptly with wide margins / Biopsy first / Repeat MRI in weeks when the lesion is doubtful
- *It depends on:* solid or cystic mass, size, spread on scans, one or two kidneys, eGFR, variant class
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AACR: hereditary leiomyomatosis and kidney cancer in children; NCCN: kidney cancer
- *Documents:* [Update on Cancer Screening in Children with Syndromes of Bone Lesions, Hereditary…](https://doi.org/10.1158/1078-0432.ccr-24-2171) (2025)
- <sub>`geneti-292`, checked by an AI acting as a specialist</sub>

**Watch or remove kidney tumors in Birt-Hogg-Dube or inherited papillary kidney cancer?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat MRI until the size threshold / Kidney-sparing surgery now / Ablation when surgery is risky
- *It depends on:* gene involved, largest solid tumor size, growth rate, tumor number in both kidneys, eGFR, past kidney surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: kidney cancer; AUA: renal mass and localized kidney cancer
- *Documents:* [Renal Mass and Localized Renal Cancer: Evaluation, Management, and Follow-Up: AUA Guideline:…](https://doi.org/10.1097/ju.0000000000001911) (2021); [Renal Mass and Localized Renal Cancer: Evaluation, Management, and Follow-up: AUA Guideline:…](https://doi.org/10.1097/ju.0000000000001912) (2021)
- <sub>`geneti-293`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Other inherited nerve and muscle disease</b> (3)</summary>

**Test a healthy adult relative for a family ALS gene change?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Counsel then test / Join a research program with or without learning the result / Wait and revisit later
- *It depends on:* which gene and how often carriers fall ill, reason for asking, mood and support, insurance position, trial access, children planned
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* NIH: GeneReviews amyotrophic lateral sclerosis overview
- <sub>`geneti-294`, checked by an AI acting as a specialist</sub>

**Order a muscular dystrophy gene panel when presumed myositis fails to improve on treatment?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Gene panel now and pause escalation / Review or repeat biopsy first / Genome or repeat-size test when the panel is negative
- *It depends on:* age at onset, family history, no rash or antibody, weakness pattern, muscle MRI, biopsy staining, time on treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: GeneReviews limb-girdle muscular dystrophy overview
- *Documents:* [Expert Consensus on Genetic Diagnostic Approaches for Patients With Limb-Girdle Muscular…](https://doi.org/10.1212/wnl.0000000000214291) (2025)
- <sub>`geneti-295`, checked by an AI acting as a specialist</sub>

**Give vincristine to a patient with cancer and known or suspected Charcot-Marie-Tooth disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Use a regimen without vincristine / Test for the gene before the first dose if the cancer can wait / Give it with close nerve checks once the nerve-insulation type is ruled out
- *It depends on:* gene result and nerve test type, family history, foot shape and reflexes, cancer type and cure chance, other regimens, earlier vincristine effects
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: vincristine label; NIH: GeneReviews Charcot-Marie-Tooth hereditary neuropathy
- <sub>`geneti-296`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Phenylketonuria</b> (6)</summary>

**Advise delaying conception until phenylalanine is controlled in a woman with phenylketonuria?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Delay with contraception and diet restart / Try to conceive now with close checks / Urgent control if already pregnant
- *It depends on:* recent phenylalanine levels, current drug, diet adherence, contraception, already pregnant or not, access to metabolic clinic
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACMG: phenylalanine hydroxylase deficiency; ACOG: management of women with phenylalanine hydroxylase deficiency
- *Documents:* [Phenylalanine hydroxylase deficiency treatment and management: A systematic evidence review of…](https://doi.org/10.1016/j.gim.2022.12.005) (2023)
- <sub>`geneti-108`, checked by an AI acting as a specialist</sub>

**Admit a woman with phenylketonuria who is newly pregnant with a high phenylalanine level?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Admit to restart diet and formula / Same-day clinic with twice-weekly levels / Add sapropterin if a known responder
- *It depends on:* phenylalanine level, weeks of pregnancy, vomiting, formula at hand, past response to sapropterin, home test access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: management of women with phenylalanine hydroxylase deficiency; ACMG: phenylalanine hydroxylase deficiency
- *Documents:* [Phenylalanine hydroxylase deficiency diagnosis and management: A 2023 evidence-based clinical…](https://doi.org/10.1016/j.gim.2025.101602) (2026)
- <sub>`geneti-297`, checked by an AI acting as a specialist</sub>

**Add a cofactor-type drug or enzyme injections when phenylalanine stays high on diet?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Timed trial of sapropterin or sepiapterin / Start pegvaliase from age 12 / Intensify diet support
- *It depends on:* phenylalanine level against target, age, gene variants, past response to a drug trial, diet adherence, past anaphylaxis
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: sapropterin, sepiapterin and pegvaliase labels; ACMG: phenylalanine hydroxylase deficiency
- *Documents:* [Phenylalanine hydroxylase deficiency diagnosis and management: A 2023 evidence-based clinical…](https://doi.org/10.1016/j.gim.2025.101602) (2026)
- <sub>`geneti-110`, checked by an AI acting as a specialist</sub>

**Restart treatment in an adult who left the phenylketonuria diet years ago and feels well?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Return to diet with formula / Drug or enzyme treatment with a freer diet / Yearly checks without treatment
- *It depends on:* current phenylalanine, attention and mood, pregnancy potential, walking or vision change, vitamin B12, willingness and food costs
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACMG: phenylalanine hydroxylase deficiency
- *Documents:* [Phenylalanine hydroxylase deficiency treatment and management: A systematic evidence review of…](https://doi.org/10.1016/j.gim.2022.12.005) (2023)
- <sub>`geneti-298`, checked by an AI acting as a specialist</sub>

**Start diet treatment in a newborn whose blood phenylalanine is only mildly raised?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start diet now / Recheck weekly on normal feeds / Try a cofactor drug first
- *It depends on:* phenylalanine level and trend, age at sample, protein intake, gene variants, cofactor disorder tests, family capacity
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACMG: phenylalanine hydroxylase deficiency; HRSA: Recommended Uniform Screening Panel
- *Documents:* [Phenylalanine hydroxylase deficiency diagnosis and management: A 2023 evidence-based clinical…](https://doi.org/10.1016/j.gim.2025.101602) (2026)
- <sub>`geneti-109`, checked by an AI acting as a specialist</sub>

**Restart pegvaliase after a severe reaction or lasting joint pain?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Restart at a lower dose under observation / Hold and rebuild slowly / Stop and use diet or a cofactor drug
- *It depends on:* reaction severity and timing, blood pressure, epinephrine used, dose step, phenylalanine response so far, premedication use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: pegvaliase label
- <sub>`geneti-299`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pompe disease</b> (7)</summary>

**Start enzyme on the enzyme result alone in a baby with a thick heart and low muscle tone?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start now while gene and CRIM results are pending / Wait days for gene confirmation / Look for another cause of the thick heart first
- *It depends on:* enzyme activity, heart wall thickness and pumping, urine glucose tetrasaccharide, breathing and feeding, CRIM result time, other cause of a thick heart
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACMG: Pompe disease; FDA: alglucosidase alfa label
- <sub>`geneti-300`, checked by an AI acting as a specialist</sub>

**Start enzyme treatment in a well baby found by screening to have late-onset Pompe disease?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start treatment / Monitor with set triggers / Repeat specialist motor assessment soon / Reclassify as carrier or pseudodeficiency
- *It depends on:* genotype and pseudodeficiency alleles, creatine kinase, urine glucose tetrasaccharide, motor assessment, heart ultrasound, family preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACMG: newborn screening ACT sheets; NIH: GeneReviews Pompe disease
- <sub>`geneti-012`, checked by an AI acting as a specialist</sub>

**Start night breathing support in Pompe disease before daytime breathing failure appears?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start night support / Sleep study or carbon dioxide test first / Repeat lung function soon / Add cough assistance only
- *It depends on:* lying lung capacity, morning headache, overnight carbon dioxide, sleep study, cough strength, chest infections
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CHEST: respiratory management of neuromuscular weakness; NIH: GeneReviews Pompe disease
- *Documents:* [Respiratory Management of Patients With Neuromuscular Weakness: An American College of Chest…](https://doi.org/10.1016/j.chest.2023.03.011) (2023)
- <sub>`geneti-111`, checked by an AI acting as a specialist</sub>

**Give immune tolerance treatment before the first enzyme infusion in an infant with Pompe disease?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Enzyme plus tolerance treatment now / Enzyme now and add tolerance later / Enzyme alone with antibody checks
- *It depends on:* CRIM status, genotype, age, infection, heart function, delay it would cause
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACMG: Pompe disease; FDA: alglucosidase alfa label
- <sub>`geneti-112`, checked by an AI acting as a specialist</sub>

**Use general anesthesia for a line or tube in an infant with Pompe disease and a very thick heart?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Numbing medicine with light sedation / General anesthesia with a heart anesthesia team / Use a small vein and delay until the heart improves
- *It depends on:* heart wall thickness and outflow block, ejection fraction, rhythm on ECG, breathing support, urgency, weeks of enzyme treatment
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACMG: Pompe disease; NIH: GeneReviews Pompe disease
- <sub>`geneti-301`, checked by an AI acting as a specialist</sub>

**Raise the enzyme dose when a child with infantile Pompe disease loses strength on treatment?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Give a higher or more frequent dose / Switch to a newer enzyme / Treat high antibodies first / Keep the dose and add breathing and therapy support
- *It depends on:* antibody level, motor score trend, current dose and product, creatine kinase, breathing at night, missed infusions
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: alglucosidase alfa and avalglucosidase alfa labels; NIH: GeneReviews Pompe disease
- <sub>`geneti-302`, checked by an AI acting as a specialist</sub>

**Switch to a newer enzyme product when an adult with late-onset Pompe disease declines on treatment?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Check antibodies and missed doses then stay / Switch to avalglucosidase alfa / Switch to cipaglucosidase alfa with miglustat / Stop enzyme and give breathing and mobility support
- *It depends on:* upright and lying lung capacity, walking distance trend, time on current product, antibody level, weight, pregnancy plans
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: avalglucosidase alfa and cipaglucosidase alfa labels; NIH: GeneReviews Pompe disease
- <sub>`geneti-113`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Preimplantation genetic testing</b> (5)</summary>

**Confirm the embryo test result with placental sampling or amniocentesis once pregnant?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Placental sampling / Amniocentesis / Fetal DNA blood screen and ultrasound / Test the baby after birth
- *It depends on:* single gene or chromosome number test, laboratory error rate, weeks of pregnancy, ultrasound findings, miscarriage fear, treatment needed at birth
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: preimplantation genetic testing; ASRM: preimplantation genetic testing for monogenic disorders
- <sub>`geneti-114`, checked by an AI acting as a specialist</sub>

**Transfer an embryo reported as mosaic, or start another cycle?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Transfer after counseling / Start another cycle / Re-biopsy embryo / Keep frozen for later
- *It depends on:* chromosome involved, mosaic level, number of other embryos, maternal age, past failed cycles, willingness for prenatal testing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASRM: management of embryos with mosaic results; ACOG: preimplantation genetic testing
- <sub>`geneti-013`, checked by an AI acting as a specialist</sub>

**Choose embryo testing or natural conception when a partner carries a balanced chromosome rearrangement?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Conceive naturally with fetal testing offered / Fertility treatment with embryo testing / Donor egg or sperm
- *It depends on:* type of rearrangement, past losses or affected child, live births, maternal age and egg reserve, cost, views on ending a pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASRM: recurrent pregnancy loss; ACOG: preimplantation genetic testing
- *Documents:* [Recurrent pregnancy loss: a committee opinion](https://doi.org/10.1016/j.fertnstert.2026.03.001) (2026)
- <sub>`geneti-303`, checked by an AI acting as a specialist</sub>

**Choose embryo testing or natural conception with prenatal testing when both partners are carriers?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Fertility treatment with embryo testing / Conceive and test in pregnancy / Donor egg or sperm / Conceive without testing
- *It depends on:* condition severity, maternal age, ovarian reserve, cost and coverage, views on termination, exact variants known
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACOG: preimplantation genetic testing; ASRM: preimplantation genetic testing for monogenic disorders
- <sub>`geneti-115`, checked by an AI acting as a specialist</sub>

**Pick an embryo by a polygenic disease risk score when parents ask?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Do not offer and explain the limits / Offer standard single-gene testing only / Use within a research study
- *It depends on:* single-gene risk in the family, disease scored, ancestry match, number of embryos, size of expected benefit, parents' understanding
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASRM: embryo testing for polygenic disorders; ACMG: polygenic risk scores
- *Documents:* [Use of preimplantation genetic testing for polygenic disorders (PGT-P): an Ethics Committee…](https://doi.org/10.1016/j.fertnstert.2025.10.023) (2026)
- <sub>`geneti-304`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Progressive genetic disease</b> (1)</summary>

**Start care planning while a young person with a progressive genetic disease is still stable?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Start now with a palliative care team / Agree a milestone that starts the talk / Follow the patient's lead and ask at each visit
- *It depends on:* expected course for this gene, heart and lung trend, recent hospital stays, ability to take part in decisions, planned surgery, family readiness
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: pediatric palliative care
- <sub>`geneti-343`, draft</sub>

</details>

<details>
<summary><b>Rare disease clinic days</b> (1)</summary>

**Book the yearly scans and specialist visits on one day, or spread them out?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* One combined day / Two short days / Local tests first and one specialist day
- *It depends on:* travel distance, number of visits, sedation needed, stamina, school or work, results needed before others
- *AI:* ■ acts. Today: early research
- *Guidance to check:* AAP: care coordination for children with special health care needs; Local policy
- <sub>`geneti-399`, draft</sub>

</details>

<details>
<summary><b>Recurrent pregnancy loss genetics</b> (1)</summary>

**Trust a normal female chromosome result from miscarriage tissue, or check for the mother's own cells?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Microarray with comparison to the mother's sample / Accept the result / Test parents' chromosomes instead
- *It depends on:* test method, mother's sample available for comparison, how tissue was collected, number of losses, plans for next pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASRM: recurrent pregnancy loss
- *Documents:* [Recurrent pregnancy loss: a committee opinion](https://doi.org/10.1016/j.fertnstert.2026.03.001) (2026)
- <sub>`geneti-305`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>RNA therapy</b> (1)</summary>

**Offer an exon-skipping drug to a boy with Duchenne muscular dystrophy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Offer matched exon-skipping drug with steroids / Continue steroids, with or without givinostat / Refer to a trial / Discuss gene therapy first if still walking
- *It depends on:* exact deletion and reading frame, walking ability, age, kidney function, infusion access, gene therapy plans, strength of benefit evidence
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: exon-skipping drug labels; CDC: Duchenne muscular dystrophy care considerations
- *Documents:* [FDA Approves New Safety Warning and Revised Indication that Limits Use for Elevidys Following…](https://www.fda.gov/news-events/press-announcements/fda-approves-new-safety-warning-and-revised-indication-limits-use-elevidys-following-reports-fatal); [FDA Accepts sNDAs to Review Traditional Approval for AMONDYS 45 and VYONDYS 53](https://www.parentprojectmd.org/?p=28112) (2026)
- <sub>`geneti-116`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Secondary genetic findings</b> (3)</summary>

**Report medically actionable findings unrelated to the reason for an exome test?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Report with counseling / Do not look or report / Report after renewed consent
- *It depends on:* consent choice, age, gene and variant class, family history, effect on relatives, insurance concerns
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACMG: secondary findings in exome and genome sequencing
- *Documents:* [ACMG SF v3.3 list for reporting of secondary findings in clinical exome and genome sequencing:…](https://doi.org/10.1016/j.gim.2025.101454) (2025)
- <sub>`geneti-117`, checked by an AI acting as a specialist</sub>

**Use a polygenic risk score to change screening or treatment in a healthy adult?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Use standard risk factors only / Combine the score with a validated risk model / Refer for genetic counseling and single-gene testing
- *It depends on:* disease scored, match between the person's ancestry and the score's data, standard risk estimate, family history, single-gene test result, action planned
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACMG: polygenic risk scores; NSGC: polygenic scores
- *Documents:* [The clinical application of polygenic risk scores: A points to consider statement of the…](https://doi.org/10.1016/j.gim.2023.100803) (2023); [Clinical genetic counseling and translation considerations for polygenic scores in…](https://doi.org/10.1002/jgc4.1668) (2023)
- <sub>`geneti-306`, checked by an AI acting as a specialist</sub>

**Start full gene-based checks in a healthy adult found by population DNA screening, or a baseline check only?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Confirm in a clinical laboratory and refer to a specialist clinic / Baseline organ checks then decide / Full gene-based surveillance now / Reassess the variant evidence first
- *It depends on:* gene and variant class, clinical laboratory confirmation, family history, age, past screening results, usual risk when found by chance
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: tier 1 genomic applications; ACMG: secondary findings in exome and genome sequencing
- <sub>`geneti-307`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Severe combined immunodeficiency</b> (1)</summary>

**Isolate the baby and stop live vaccine and breast milk after an abnormal newborn immune screen?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Urgent immunology admission with isolation, no live vaccine and milk held if mother has CMV / Home isolation with the same precautions and same-week tests / Repeat sample only
- *It depends on:* T-cell marker level, prematurity, infection signs, lymphocyte count, mother's CMV status, repeat result
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACMG: newborn screening ACT sheets; HRSA: Recommended Uniform Screening Panel
- <sub>`geneti-150`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Sex chromosome conditions</b> (4)</summary>

**Advise for or against pregnancy, including with a donor egg, in a woman with Turner syndrome?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Go ahead with a heart and pregnancy team / Treat the aorta or blood pressure first / Advise against and discuss surrogacy or adoption
- *It depends on:* aortic size for height, two-leaf valve or narrowing, blood pressure, past dissection or surgery, scan within two years, kidney and liver function
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASRM: pregnancy in Turner syndrome; ACOG: pregnancy and heart disease
- *Documents:* [Clinical practice guidelines for the care of girls and women with Turner syndrome](https://doi.org/10.1093/ejendo/lvae050) (2024)
- <sub>`geneti-308`, checked by an AI acting as a specialist</sub>

**Order heart MRI under anesthesia now, or wait, in a young girl with Turner syndrome?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Wait for MRI without anesthesia after a full normal echo / MRI now / ECG-timed CT instead
- *It depends on:* echo quality and result, two-leaf aortic valve or narrowing, blood pressure, symptoms, age and ability to lie still, planned surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Pediatric Endocrine Society: Turner syndrome; AHA: cardiovascular health in Turner syndrome
- *Documents:* [Clinical practice guidelines for the care of girls and women with Turner syndrome](https://doi.org/10.1093/ejendo/lvae050) (2024)
- <sub>`geneti-309`, checked by an AI acting as a specialist</sub>

**Start estrogen at 11 to 12, or wait, in a girl with Turner syndrome?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start low-dose estrogen patches / Repeat hormone tests while puberty may start alone / Refer for egg freezing advice before starting
- *It depends on:* repeated follicle-stimulating hormone level, any breast growth, height and growth left, growth hormone use, liver tests, girl's own wishes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Pediatric Endocrine Society: Turner syndrome
- *Documents:* [Clinical practice guidelines for the care of girls and women with Turner syndrome](https://doi.org/10.1093/ejendo/lvae050) (2024)
- <sub>`geneti-310`, checked by an AI acting as a specialist</sub>

**Try to retrieve sperm now or later in a young man with Klinefelter syndrome?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Semen test and storage first / Surgical sperm retrieval now / Wait until he wants children / Donor sperm or adoption
- *It depends on:* age, sperm in semen, testosterone use, hormone levels, partner and family plans, maturity and wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA/ASRM: male infertility
- *Documents:* [European academy of andrology guidelines on Klinefelter Syndrome Endorsing Organization:…](https://doi.org/10.1111/andr.12909) (2021)
- <sub>`geneti-311`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Skin porphyria</b> (2)</summary>

**Remove blood or give low-dose hydroxychloroquine for porphyria cutanea tarda?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Blood removal / Low-dose hydroxychloroquine / Treat hepatitis C first when present / Stop alcohol and estrogen and watch
- *It depends on:* ferritin and iron saturation, HFE result, hepatitis C and HIV, anemia, G6PD, eye disease, advanced liver scarring
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: GeneReviews familial porphyria cutanea tarda
- <sub>`geneti-312`, checked by an AI acting as a specialist</sub>

**Start afamelanotide implants or rely on sun protection in an adult with protoporphyria?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Afamelanotide implants / Sun protection and vitamin D only / Refer to a trial of an oral drug
- *It depends on:* minutes of light tolerated, work and daily limits, liver tests, moles or melanoma history, travel for implants, pregnancy plans
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: afamelanotide label; NIH: GeneReviews erythropoietic protoporphyria
- <sub>`geneti-313`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Spinal muscular atrophy</b> (3)</summary>

**Treat now or watch when newborn screening finds spinal muscular atrophy with four or more SMN2 copies?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Treat now / Monitor with set triggers / Repeat copy number in another laboratory
- *It depends on:* SMN2 copy number and its accuracy, motor examination, nerve response size, sibling course, family preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Cure SMA: newborn screening treatment algorithm; HRSA: Recommended Uniform Screening Panel
- *Documents:* [Spinal Muscular Atrophy Update in Best Practices: Recommendations for Diagnosis Considerations](https://doi.org/10.1212/cpj.0000000000200310) (2024)
- <sub>`geneti-118`, checked by an AI acting as a specialist</sub>

**Treat or give comfort care to a baby born already weak and on a ventilator from spinal muscular atrophy?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Start an SMN-raising drug as a time-limited trial / Comfort care / Continue breathing support while parents meet specialists
- *It depends on:* SMN2 copy number, joint contractures, breathing need, heart defects, nerve response size, parents' goals
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Cure SMA: treatment considerations; AAP: guidance on forgoing life-sustaining medical treatment
- *Documents:* [Spinal Muscular Atrophy Update in Best Practices: Recommendations for Treatment Considerations](https://doi.org/10.1212/cpj.0000000000200374) (2025)
- <sub>`geneti-314`, checked by an AI acting as a specialist</sub>

**Which way to keep treating spinal muscular atrophy when a fused spine makes injections hard?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch to risdiplam / Continue nusinersen with image guidance or an implanted port / Gene therapy given into the spinal fluid if eligible / Pause with set strength checks
- *It depends on:* spine anatomy and hardware, response to nusinersen so far, age and weight, liver function, pregnancy plans, vector antibodies
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Cure SMA: treatment considerations; FDA: nusinersen, risdiplam and onasemnogene labels
- *Documents:* [Spinal Muscular Atrophy Update in Best Practices: Recommendations for Treatment Considerations](https://doi.org/10.1212/cpj.0000000000200374) (2025)
- <sub>`geneti-315`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Stored newborn samples</b> (1)</summary>

**Ask the state for the stored newborn blood spot to settle a late diagnosis?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Request the stored spot / Test a fresh sample / Accept no proof and treat on signs
- *It depends on:* child's age, state storage time, question asked, parental consent, other sample options, child alive or dead
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APHL: newborn screening; HRSA: residual newborn blood spots
- <sub>`geneti-387`, draft</sub>

</details>

<details>
<summary><b>Sudden death in the young</b> (1)</summary>

**Send a genetic sample after a sudden unexplained death in a young person?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Post-mortem gene panel / Store DNA only / Test living relatives clinically first
- *It depends on:* autopsy findings, circumstances of death, family history, stored tissue, coroner authority, next of kin wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HRS: sudden unexplained death and inherited arrhythmia; NSGC: post-mortem genetic testing
- *Documents:* [2020 APHRS/HRS expert consensus statement on the investigation of decedents with sudden…](https://doi.org/10.1016/j.hrthm.2020.10.010) (2021)
- <sub>`geneti-119`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Suspected rare disease</b> (1)</summary>

**Refer a person with several unexplained problems to genetics, or finish the specialty workup first?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer to genetics now / Order a gene test and refer in parallel / Complete targeted workup first
- *It depends on:* number of organ systems involved, age at onset, family history, unusual facial or body features, regression, tests already done
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACMG: indications for genetic referral; NIH: Undiagnosed Diseases Network
- <sub>`geneti-120`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Talking to children about genetics</b> (1)</summary>

**Tell a child about their genetic diagnosis now, and how much?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Share simple facts now / Plan small steps over visits / Coach the parents to tell first
- *It depends on:* age and understanding, questions asked, visible signs or treatment, parents' views, effect on school, sibling knowledge
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: disclosure of illness to children; NSGC: counseling of minors
- <sub>`geneti-379`, draft</sub>

</details>

<details>
<summary><b>Transition to adult care</b> (2)</summary>

**Move a young adult with a rare disease to adult care now, or delay the handover?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Transfer now / Delay with a set date / Run joint pediatric and adult visits
- *It depends on:* age, readiness score, disease stability, adult specialist available, insurance change date, learning disability
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AAP: health care transition; HRSA: Got Transition
- <sub>`geneti-121`, checked by an AI acting as a specialist</sub>

**Support guardianship or supported decision-making when a young person with a rare disease turns 18?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Supported decision-making / Health care proxy / Limited guardianship / Full guardianship
- *It depends on:* capacity for each type of decision, communication aids, family views, state or provincial law, safeguarding concerns, own wishes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: health care transition
- <sub>`geneti-122`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Transthyretin amyloidosis</b> (3)</summary>

**Start yearly nerve and heart checks now in a healthy carrier of a TTR variant?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Baseline tests now then yearly / Start about ten years before family onset / Teach symptoms and test only if they appear
- *It depends on:* variant type, age, earliest age at onset in the family, carpal tunnel or stomach symptoms, baseline heart and nerve tests
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: GeneReviews hereditary transthyretin amyloidosis
- <sub>`geneti-316`, checked by an AI acting as a specialist</sub>

**Start a gene silencer or a stabilizer in a carrier of a TTR variant with early nerve or heart signs?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Gene silencer / Stabilizer / Monitor with yearly nerve and heart checks / Refer for liver or heart transplant assessment
- *It depends on:* variant, nerve conduction and symptoms, heart imaging and biomarkers, age against family onset, pregnancy plans, drug access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: cardiac amyloidosis; FDA: transthyretin silencer and stabilizer labels
- *Documents:* [Disease modifying treatment of hereditary transthyretin amyloidosis with polyneuropathy in…](https://doi.org/10.1186/s42466-026-00521-4) (2026); [Diagnosis and treatment of hereditary transthyretin amyloidosis with polyneuropathy in the…](https://doi.org/10.1002/mus.28026) (2024)
- <sub>`geneti-151`, checked by an AI acting as a specialist</sub>

**Switch or combine drugs when nerve disease worsens on a transthyretin stabilizer?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch to a gene silencer / Add a silencer to the stabilizer / Look for another nerve disease / Continue and recheck soon
- *It depends on:* nerve score trend, time on drug, missed doses, heart involvement, vitamin A level, earlier liver transplant, payer rules
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: vutrisiran and eplontersen labels; NIH: GeneReviews hereditary transthyretin amyloidosis
- *Documents:* [Disease modifying treatment of hereditary transthyretin amyloidosis with polyneuropathy in…](https://doi.org/10.1186/s42466-026-00521-4) (2026)
- <sub>`geneti-317`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Treatable brain metabolic disease</b> (4)</summary>

**Test cholestanol in a young person with early cataracts, lasting diarrhea or tendon lumps?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Blood cholestanol now / CYP27A1 gene test or wider panel / Look for commoner causes of each problem first
- *It depends on:* age at cataract, diarrhea since infancy, tendon lumps with normal cholesterol, learning or walking decline, newborn jaundice, relatives affected
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: GeneReviews cerebrotendinous xanthomatosis
- <sub>`geneti-349`, draft</sub>

**Give biotin and thiamine at once to a child with sudden confusion and deep brain changes on MRI?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give both vitamins now and send the SLC19A3 test / Vitamins with brain infection treatment until excluded / Wait for the gene result
- *It depends on:* MRI pattern in the deep brain on both sides, seizures or stiffness, recent fever, lactate, related parents or affected sibling, infection signs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: GeneReviews biotin-thiamine-responsive basal ganglia disease
- <sub>`geneti-350`, draft</sub>

**Start copper histidinate before gene results in a baby boy with possible Menkes disease?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start now while the gene test runs / Urgent catecholamine and gene tests first / Supportive care when brain damage is advanced
- *It depends on:* age in weeks, affected male relative, blood catecholamine pattern, copper and ceruloplasmin for age, seizures, kinked hair or low tone
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: copper histidinate label; NIH: GeneReviews ATP7A-related copper transport disorders
- *Documents:* [FDA approval of copper histidinate (Zycubo) for Menkes disease: a therapeutic breakthrough in…](https://doi.org/10.1097/MS9.0000000000005071) (2026)
- <sub>`geneti-351`, draft</sub>

**Offer gene therapy into the brain to a child with AADC deficiency?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Gene therapy at an approved center / Dopamine-type drugs and vitamin B6 / Wait until the skull is mature enough / Supportive care
- *It depends on:* gene and enzyme result, age and skull maturity, movement level, vector antibody level, anesthetic risk, response to dopamine-type drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: eladocagene exuparvovec label; NIH: GeneReviews aromatic L-amino acid decarboxylase deficiency
- *Documents:* [Long-term efficacy and safety of eladocagene exuparvovec in patients with AADC deficiency](https://doi.org/10.1016/j.ymthe.2021.11.005) (2022)
- <sub>`geneti-352`, draft</sub>

</details>

<details>
<summary><b>Treatable infant seizures</b> (2)</summary>

**Do a fasting spinal tap or gene test first when a glucose transport disorder is suspected?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Fasting spinal tap with paired blood glucose / SLC2A1 or epilepsy gene panel / Both together, with ketogenic diet started early
- *It depends on:* seizure type and age at onset, spells of abnormal eye or limb movement, meal effect, anesthetic risk, gene test turnaround, other reasons for a spinal tap
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: GeneReviews glucose transporter type 1 deficiency
- *Documents:* [Glut1 Deficiency Syndrome (Glut1DS): State of the art in 2020 and recommendations of the…](https://doi.org/10.1002/epi4.12414) (2020)
- <sub>`geneti-318`, checked by an AI acting as a specialist</sub>

**Add a low-lysine diet to pyridoxine in a child with proven pyridoxine-dependent epilepsy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pyridoxine plus low-lysine diet and arginine / Pyridoxine plus arginine without the diet / Pyridoxine alone with follow-up
- *It depends on:* age at diagnosis, development, seizure control, lysine metabolite levels, nutrition and growth, family capacity for the diet
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: GeneReviews pyridoxine-dependent epilepsy
- *Documents:* [Consensus guidelines for the diagnosis and management of pyridoxine-dependent epilepsy due to…](https://doi.org/10.1002/jimd.12332) (2021)
- <sub>`geneti-319`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Trisomy 13 or 18</b> (2)</summary>

**Offer heart surgery and intensive care, or comfort-focused care, to a newborn with trisomy 18 or 13?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Comfort-focused care / Feeding and breathing support without heart surgery / Time-limited intensive care with agreed review / Heart surgery with full support
- *It depends on:* full or mosaic trisomy, heart defect type, breathing and feeding, other anomalies, parents' goals, surgical team experience
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: trisomy 13 and trisomy 18; AAP: pediatric palliative care
- *Documents:* [The American Association for Thoracic Surgery (AATS) 2023 Expert Consensus Document:…](https://doi.org/10.1016/j.jtcvs.2023.11.054) (2024)
- <sub>`geneti-152`, checked by an AI acting as a specialist</sub>

**Screen a longer-surviving child with trisomy 18 or 13 for liver and kidney tumors?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Ultrasound with alpha-fetoprotein on schedule / Ultrasound only / No screening because goals are comfort
- *It depends on:* age, full or mosaic form, liver ultrasound result, overall health, family goals, whether treatment would be wanted
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: trisomy 13 and trisomy 18
- <sub>`geneti-320`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Tuberous sclerosis</b> (3)</summary>

**Start vigabatrin for an abnormal EEG before any seizure in a baby with tuberous sclerosis?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start vigabatrin now / Repeat EEG often and start at the first seizure / Repeat EEG soon to confirm the change
- *It depends on:* EEG change on serial records, age, TSC2 variant, eye check access, development, parents able to spot spasms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* International TSC Consensus Group: surveillance and management; FDA: vigabatrin label
- *Documents:* [Updated International Tuberous Sclerosis Complex Diagnostic Criteria and Surveillance and…](https://doi.org/10.1016/j.pediatrneurol.2021.07.011) (2021); [Updated clinical recommendations for the management of tuberous sclerosis complex associated…](https://doi.org/10.1016/j.ejpn.2023.08.005) (2023)
- <sub>`geneti-321`, checked by an AI acting as a specialist</sub>

**Use an mTOR drug, surgery or watching for a heart tumor in a newborn with tuberous sclerosis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with repeat echo / mTOR drug with level checks / Surgery / Keep the duct open while the team decides
- *It depends on:* blood flow blocked in or out of the heart, rhythm problems, heart function, tumor number and site, infection risk, duct-dependent flow
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* International TSC Consensus Group: surveillance and management; NIH: GeneReviews tuberous sclerosis complex
- *Documents:* [Updated International Tuberous Sclerosis Complex Diagnostic Criteria and Surveillance and…](https://doi.org/10.1016/j.pediatrneurol.2021.07.011) (2021)
- <sub>`geneti-322`, checked by an AI acting as a specialist</sub>

**Use everolimus or embolization for a growing or bleeding kidney tumor in tuberous sclerosis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* mTOR drug with level checks / Embolization, then steroids for a bleeding tumor / Kidney-sparing surgery when cancer is suspected / Repeat MRI on schedule
- *It depends on:* tumor size, growth rate, bleeding or blood pressure, small aneurysms in the tumor, kidney function, infection risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* International TSC Consensus Group: surveillance and management; FDA: everolimus label
- *Documents:* [Updated International Tuberous Sclerosis Complex Diagnostic Criteria and Surveillance and…](https://doi.org/10.1016/j.pediatrneurol.2021.07.011) (2021)
- *Also faced in:* [Neurology and stroke](neurology-and-stroke.md)
- <sub>`geneti-323`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Tumor sequencing result</b> (2)</summary>

**Test for an inherited cause now, or store DNA, when a patient with cancer is close to death?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Collect blood or saliva and test now / Store DNA for the family / Test relatives directly later
- *It depends on:* expected survival, tumor type and age, family history, relatives who would act, consent or proxy, treatment still possible
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* NSGC: post-mortem genetic testing; NCCN: genetic and familial high-risk assessment
- <sub>`geneti-324`, checked by an AI acting as a specialist</sub>

**Send a blood test for an inherited variant when tumor sequencing finds a cancer gene change?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Refer for inherited gene test / Treat as tumor-only change / Test skin cells if blood is unreliable
- *It depends on:* gene, variant fraction, tumor type, age, family history, chance of blood cell origin
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACMG: presumed germline variants in tumor sequencing; NCCN: genetic and familial high-risk assessment
- *Documents:* [Points to consider for reporting of germline variation in patients undergoing tumor testing: a…](https://doi.org/10.1038/s41436-020-0783-8) (2020)
- *Also faced in:* [Pathology and laboratory](pathology-and-laboratory.md)
- <sub>`geneti-123`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Uncertain gene variant</b> (5)</summary>

**Order RNA testing, family testing or both to settle a suspected splicing variant?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* RNA test on blood or tissue / Test affected and unaffected relatives / RNA and family testing together / Wait for the laboratory's own review
- *It depends on:* predicted splicing effect, whether the gene is active in blood, affected and unaffected relatives available, treatment decision waiting on the result, laboratory offering RNA tests
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACMG/AMP: sequence variant interpretation; ClinGen: variant curation
- <sub>`geneti-325`, checked by an AI acting as a specialist</sub>

**Act on a variant of uncertain significance, or treat the result as not explaining the illness?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Do not change care / Test parents or affected relatives / Order functional or enzyme test / Ask lab to reclassify
- *It depends on:* population frequency, prediction scores, fit with symptoms, segregation in family, functional data, inheritance
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACMG/AMP: sequence variant interpretation; ClinGen: variant curation
- *Documents:* [Points to consider for the reporting of variants of uncertain significance in germline genetic…](https://doi.org/10.1016/j.gim.2026.102583) (2026)
- <sub>`geneti-124`, checked by an AI acting as a specialist</sub>

**Treat a low-fraction cancer gene variant in blood as inherited, or as a blood-cell clone?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Test cultured skin cells / Test parents or children for the variant / Refer to hematology for a blood-cell clone / Skin cell test and hematology referral together
- *It depends on:* variant fraction, gene involved, age, past chemotherapy or radiation, blood counts, family cancer pattern, decision waiting on the result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: genetic and familial high-risk assessment; NSGC: hematologic malignancy risk assessment
- *Documents:* [Risk assessment and genetic counseling for hematologic malignancies-Practice resource of the…](https://doi.org/10.1002/jgc4.1959) (2025)
- <sub>`geneti-326`, checked by an AI acting as a specialist</sub>

**Recontact a past patient when a laboratory changes a variant's classification?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Contact now and revise care / Raise at next visit / Ask lab to confirm first / File amended report without recontact
- *It depends on:* old and new class, treatment based on old result, surgery planned or done, relatives tested, consent to recontact, contact details
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACMG: patient recontact after genomic testing; CCMG: recontact for reinterpreted results
- *Documents:* [Canadian College of Medical Geneticists: clinical practice advisory document - responsibility…](https://doi.org/10.1136/jmg-2024-110330) (2024)
- <sub>`geneti-014`, checked by an AI acting as a specialist</sub>

**Stop special screening when a laboratory downgrades the variant?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and return to routine / Continue on family history / Ask for a second review
- *It depends on:* new class and evidence, other laboratories' view, family history alone, surgery already done, patient's worry
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACMG: variant reclassification and recontact; NCCN: genetic familial high-risk assessment
- <sub>`geneti-371`, draft</sub>

</details>

<details>
<summary><b>Undiagnosed disease</b> (1)</summary>

**Apply to an undiagnosed disease program now, or finish local tests first?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Apply now / Reanalyze genome data and then apply / Refer to regional genetics center / Continue local follow-up
- *It depends on:* exome or genome already done, objective findings, pace of decline, specialists already seen, ability to travel, records complete
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: Undiagnosed Diseases Network
- <sub>`geneti-125`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Urea cycle disorder</b> (8)</summary>

**Send an ammonia level now in an adult newly confused after childbirth, steroids or fasting?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Send ammonia now / Treat common causes first and send if no better / Send ammonia and call metabolic team before result
- *It depends on:* level of alertness, breathing rate, blood gas, protein avoidance, liver disease, family history of infant death
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: GeneReviews urea cycle disorders; Urea Cycle Disorders Consortium: hyperammonemia
- *Documents:* [Suggested guidelines for the diagnosis and management of urea cycle disorders: First revision](https://doi.org/10.1002/jimd.12100) (2019)
- <sub>`geneti-126`, checked by an AI acting as a specialist</sub>

**Continue or stop intensive care for a newborn in long deep coma from very high ammonia?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Continue full treatment toward transplant / Time-limited trial with a set review / Comfort care with family support
- *It depends on:* highest ammonia, hours in coma, brain MRI and EEG, enzyme defect, chance of transplant, parents' wishes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: guidance on forgoing life-sustaining medical treatment
- *Documents:* [Guideline on the Care and Management of Pediatric and Neonatal Intensive Care Patients at the…](https://www.sccm.org/category?cat=Guidelines) (2026)
- <sub>`geneti-327`, checked by an AI acting as a specialist</sub>

**Refer a child with a urea cycle disorder for early liver transplant, or continue diet and drugs?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer for transplant now / Continue medical treatment with set triggers / Refer to a gene therapy trial
- *It depends on:* enzyme defect, number of ammonia crises, development, liver function, distance from specialist hospital, family preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: GeneReviews urea cycle disorders; AASLD: pediatric liver transplant evaluation
- *Documents:* [Suggested guidelines for the diagnosis and management of urea cycle disorders: First revision](https://doi.org/10.1002/jimd.12100) (2019)
- <sub>`geneti-015`, checked by an AI acting as a specialist</sub>

**Stop protein and start ammonia-lowering drugs in a newborn before the enzyme defect is known?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start treatment now / Repeat ammonia first / Treat as sepsis and call metabolic team
- *It depends on:* ammonia level, level of alertness, blood gas, glucose and ketones, sepsis risk, time to metabolic center
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Urea Cycle Disorders Consortium: hyperammonemia; NIH: GeneReviews urea cycle disorders
- *Documents:* [Suggested guidelines for the diagnosis and management of urea cycle disorders: First revision](https://doi.org/10.1002/jimd.12100) (2019)
- <sub>`geneti-153`, checked by an AI acting as a specialist</sub>

**Which long-term ammonia-lowering drug for a person with a urea cycle disorder?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Glycerol phenylbutyrate / Sodium phenylbutyrate, plain or taste-masked / Carglumic acid when the defect responds to it / Diet and amino acid supplement alone in mild disease
- *It depends on:* which enzyme defect, age and weight, taste and tube feeding, salt load tolerated, liver function, ammonia and glutamine trend
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: phenylbutyrate and carglumic acid labels; NIH: GeneReviews urea cycle disorders
- *Documents:* [Suggested guidelines for the diagnosis and management of urea cycle disorders: First revision](https://doi.org/10.1002/jimd.12100) (2019)
- <sub>`geneti-328`, checked by an AI acting as a specialist</sub>

**Restart protein now after a high ammonia crisis, or keep it stopped longer?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Restart a small amount now / Keep protein stopped and recheck soon / Give essential amino acids only
- *It depends on:* hours without protein, ammonia trend, amino acid levels, calorie intake, scavenger drug use, alertness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Urea Cycle Disorders Consortium: hyperammonemia; NIH: GeneReviews urea cycle disorders
- *Documents:* [Nutrition management guideline for urea cycle disorders: An evidence- and consensus-based…](https://doi.org/10.1016/j.ymgme.2026.110781) (2026)
- <sub>`geneti-128`, checked by an AI acting as a specialist</sub>

**Start dialysis straight away for very high ammonia, or try scavenger drugs first?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Dialysis now / Scavenger drugs and recheck within hours / Transfer to metabolic center / Discuss comfort care
- *It depends on:* ammonia level and rate of rise, coma depth, age, suspected enzyme defect, brain swelling signs, time to transfer
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Urea Cycle Disorders Consortium: hyperammonemia; NIH: GeneReviews urea cycle disorders
- *Documents:* [Suggested guidelines for the diagnosis and management of urea cycle disorders: First revision](https://doi.org/10.1002/jimd.12100) (2019)
- <sub>`geneti-127`, checked by an AI acting as a specialist</sub>

**Which plan for birth and the weeks after in a woman who carries a urea cycle gene change?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Birth at a metabolic center with ammonia checks until weeks after / Local birth with a written emergency plan and set ammonia checks / Local birth with ammonia only if symptoms, when low risk is confirmed
- *It depends on:* past confusion or protein avoidance, past ammonia levels, steroids planned, fetal sex and gene result, distance from metabolic center, nausea and food intake
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* GMDI: urea cycle disorder nutrition; NIH: GeneReviews urea cycle disorders
- *Documents:* [Nutrition management guideline for urea cycle disorders: An evidence- and consensus-based…](https://doi.org/10.1016/j.ymgme.2026.110781) (2026)
- <sub>`geneti-329`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Variant sharing</b> (1)</summary>

**Send this variant and the patient's findings to a public database?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Submit without personal details / Ask for consent first / Do not submit
- *It depends on:* variant class, rare or known, consent wording, risk of identifying the person, data complete, already submitted
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACMG: laboratory and clinical data sharing; NIH: ClinVar
- <sub>`geneti-400`, draft</sub>

</details>

<details>
<summary><b>Vascular Ehlers-Danlos syndrome</b> (5)</summary>

**Get urgent CT angiography for new chest, belly or flank pain in vascular Ehlers-Danlos syndrome?**

- *When:* Triage · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT angiography now with the surgical team told / Bedside ultrasound while CT is arranged when unstable / MR angiography when stable and pregnant or contrast is unsafe
- *It depends on:* pain onset, blood pressure and pulse, known aneurysm, past rupture, pregnancy, kidney function, hemoglobin
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: aortic disease; NIH: GeneReviews vascular Ehlers-Danlos syndrome
- <sub>`geneti-016`, checked by an AI acting as a specialist</sub>

**Repair an enlarging artery aneurysm before it ruptures in vascular Ehlers-Danlos syndrome?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Blood pressure control with repeat imaging / Embolization or stent / Planned open repair at an expert center
- *It depends on:* artery involved, size and growth, pain or leak, COL3A1 variant type, past rupture or dissection, surgical team experience
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: aortic disease; NIH: GeneReviews vascular Ehlers-Danlos syndrome
- *Documents:* [A multi-institutional experience in the aortic and arterial pathology in individuals with…](https://doi.org/10.1016/j.jvs.2019.01.069) (2019)
- <sub>`geneti-336`, draft</sub>

**Advise for or against pregnancy in a woman with vascular Ehlers-Danlos syndrome?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Advise against and discuss surrogacy or adoption / Scan arteries first, then decide together / Go ahead with a specialist team and planned early birth
- *It depends on:* COL3A1 variant type, past artery, bowel or uterine rupture, current artery scans, already pregnant or not, access to a specialist team, her wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: GeneReviews vascular Ehlers-Danlos syndrome
- <sub>`geneti-337`, draft</sub>

**Rejoin the bowel, form a stoma or remove the colon after a rupture in vascular Ehlers-Danlos syndrome?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove torn segment with stoma / Remove most of the colon with stoma or joined small bowel / Rejoin the bowel when small and clean
- *It depends on:* site and number of tears, infection in belly, blood pressure, earlier bowel surgery, tissue quality, patient's view on a stoma
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: GeneReviews vascular Ehlers-Danlos syndrome
- <sub>`geneti-330`, checked by an AI acting as a specialist</sub>

**Start celiprolol through special access, use another drug, or none, in vascular Ehlers-Danlos syndrome?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Celiprolol by special import or trial / Another beta blocker or angiotensin blocker / Blood pressure control and imaging without a preventive drug
- *It depends on:* variant type, past artery events, blood pressure and heart rate, asthma, access to unapproved drug, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: aortic disease; NIH: GeneReviews vascular Ehlers-Danlos syndrome
- <sub>`geneti-331`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Von Hippel-Lindau disease</b> (4)</summary>

**Repeat brain, spine, eye and adrenal checks before or during pregnancy in von Hippel-Lindau disease?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Full checks before conception / Eye check and metanephrines with MRI without contrast in pregnancy / Test only for new symptoms after a recent clear scan
- *It depends on:* weeks of pregnancy, last scans, known brain or spine tumors, headache or balance signs, metanephrines, belzutifan use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* VHL Alliance: surveillance guidelines
- <sub>`geneti-332`, checked by an AI acting as a specialist</sub>

**Operate on a kidney tumor now, or keep watching, in von Hippel-Lindau disease?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Kidney-sparing surgery now / Repeat imaging on schedule / Ablation / Start belzutifan
- *It depends on:* largest solid tumor size, growth rate, number of tumors, eGFR, past kidney surgery, other active tumors
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: kidney cancer; VHL Alliance: surveillance guidelines
- <sub>`geneti-129`, checked by an AI acting as a specialist</sub>

**Start belzutifan rather than surgery for tumors in the brain, pancreas or kidney?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Belzutifan / Surgery / Continued surveillance / Surgery first then belzutifan
- *It depends on:* tumor sites and urgency, vision or nerve symptoms, hemoglobin, oxygen level, pregnancy plans, surgical risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: belzutifan label; NCCN: kidney cancer
- *Documents:* [WELIREG (belzutifan) prescribing information, revised 06/2026](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/215383s015lbl.pdf) (2026)
- <sub>`geneti-130`, checked by an AI acting as a specialist</sub>

**Hold, reduce or continue belzutifan when hemoglobin or oxygen level falls?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue with closer checks / Hold until recovery, then restart lower / Transfuse and hold / Stop for good
- *It depends on:* hemoglobin level and trend, oxygen level at rest and on effort, breathlessness, heart or lung disease, tumor response, interacting medicines
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: belzutifan label
- *Documents:* [WELIREG (belzutifan) prescribing information, revised 06/2026](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/215383s015lbl.pdf) (2026)
- <sub>`geneti-333`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Wilson disease</b> (7)</summary>

**Move a young person with liver failure and hemolysis to a transplant center before copper tests return?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transfer now with copper tests sent / Call the transplant center and repeat labs within hours / Stay when liver function is stable and another cause is proven
- *It depends on:* INR and bilirubin, confusion, low alkaline phosphatase for the bilirubin, direct antibody test, kidney injury, age
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AASLD: acute liver failure; AASLD: Wilson disease
- *Documents:* [A multidisciplinary approach to the diagnosis and management of Wilson disease: 2022 Practice…](https://doi.org/10.1002/hep.32801) (2025)
- <sub>`geneti-334`, checked by an AI acting as a specialist</sub>

**Do a liver biopsy when ceruloplasmin and urine copper are borderline for Wilson disease?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Gene test first / Liver biopsy with copper measurement / Repeat urine copper / Look for another liver disease
- *It depends on:* ceruloplasmin, 24-hour urine copper, eye rings, ATP7B variants found, inflammation or estrogen use, neurologic signs
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AASLD: Wilson disease; NIH: GeneReviews Wilson disease
- *Documents:* [Minimal Criteria to Screen for Wilson Disease: A Delphi Consensus in the United States](https://doi.org/10.1155/ijh/5525442) (2025)
- <sub>`geneti-131`, checked by an AI acting as a specialist</sub>

**Choose penicillamine, trientine or zinc as first treatment for Wilson disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Trientine / Penicillamine / Zinc alone when liver injury is absent or mild / Chelator first then zinc, given at separate times
- *It depends on:* liver injury severity, neurologic symptoms, symptom-free sibling or not, pregnancy, drug allergy, access and cost
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASLD: Wilson disease; FDA: penicillamine, trientine and zinc acetate labels
- *Documents:* [A multidisciplinary approach to the diagnosis and management of Wilson disease: 2022 Practice…](https://doi.org/10.1002/hep.32801) (2025)
- <sub>`geneti-132`, checked by an AI acting as a specialist</sub>

**List for transplant now or try chelation with plasma exchange first in Wilson disease liver failure?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* List for transplant now / Chelation with plasma exchange while being assessed / Medical treatment with repeat scoring within hours
- *It depends on:* bilirubin, INR, liver enzymes, white cell count and albumin, confusion, kidney function
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AASLD: Wilson disease; AASLD: acute liver failure
- *Documents:* [A multidisciplinary approach to the diagnosis and management of Wilson disease: 2022 Practice…](https://doi.org/10.1002/hep.32801) (2025)
- <sub>`geneti-133`, checked by an AI acting as a specialist</sub>

**Lower the copper-binding drug dose during pregnancy in a woman with stable Wilson disease?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Lower dose and monitor / Keep the same dose / Switch to zinc
- *It depends on:* trimester, current drug, copper control before pregnancy, liver function, planned cesarean, breastfeeding plans
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASLD: Wilson disease; AASLD: reproductive health and liver disease
- *Documents:* [A multidisciplinary approach to the diagnosis and management of Wilson disease: 2022 Practice…](https://doi.org/10.1002/hep.32801) (2025)
- <sub>`geneti-134`, checked by an AI acting as a specialist</sub>

**Change treatment when tremor or speech worsens soon after starting a copper-binding drug?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Slow or lower the dose / Switch drug / Continue and reassess / Look for another cause
- *It depends on:* weeks since start, dose increase speed, urine copper, non-ceruloplasmin copper, missed doses, other drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASLD: Wilson disease
- *Documents:* [A multidisciplinary approach to the diagnosis and management of Wilson disease: 2022 Practice…](https://doi.org/10.1002/hep.32801) (2025)
- <sub>`geneti-135`, checked by an AI acting as a specialist</sub>

**Cut Wilson treatment when blood counts fall or numb feet appear years into therapy?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lower the dose and recheck copper / Pause briefly for clear copper lack / Keep the dose and look for another cause
- *It depends on:* urine copper on treatment, non-ceruloplasmin copper, neutrophils and hemoglobin, zinc use, liver tests, missed doses
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASLD: Wilson disease
- *Documents:* [A multidisciplinary approach to the diagnosis and management of Wilson disease: 2022 Practice…](https://doi.org/10.1002/hep.32801) (2025)
- <sub>`geneti-335`, checked by an AI acting as a specialist</sub>

</details>

## Documents behind this page

208 of 392 decisions name a document. When one of these changes, the decisions that use it need another look.

<details>
<summary>See all 134 documents</summary>

| Document | From | Decisions | How far AI read it |
| :--- | :--- | ---: | :--- |
| [Guidelines for the management of acute porphyria: recommendations from the International Porphyria Network](https://doi.org/10.1016/s2352-3026%2826%2900044-x) (2026) | International Porphyria Network | 7 | AI read the summary |
| [Practice Bulletin No. 162: Prenatal Diagnostic Testing for Genetic Disorders](https://doi.org/10.1097/aog.0000000000001405) (2016) | ACOG | 7 | AI read the summary |
| [A multidisciplinary approach to the diagnosis and management of Wilson disease: 2022 Practice Guidance on Wilson disease from the American Association for the Study of Liver Diseases](https://doi.org/10.1002/hep.32801) (2025) | AASLD | 6 | AI saw it only in search results |
| [ACG Clinical Guideline: Diagnosis and Management of Adenomatous Colorectal Polyposis Syndromes](https://doi.org/10.14309/ajg.0000000000004105) (2026) | ACG | 6 | AI read the summary |
| [Guidelines for the diagnosis and management of methylmalonic acidaemia and propionic acidaemia: First revision](https://doi.org/10.1002/jimd.12370) (2021) | European expert group | 6 | AI opened the full text |
| [Second International Guidelines for the Diagnosis and Management of Hereditary Hemorrhagic Telangiectasia](https://doi.org/10.7326/m20-1443) (2020) | International HHT Guidelines panel | 6 | AI read the summary |
| [International Recommendations for the Diagnosis and Management of Patients With Adrenoleukodystrophy: A Consensus-Based Approach](https://doi.org/10.1212/wnl.0000000000201374) (2022) | International ALD expert panel | 5 | AI opened the full text |
| [Society for Maternal-Fetal Medicine Consult Series #74: Cell-free DNA screening for aneuploidies: Updated guidance](https://doi.org/10.1002/pmf2.70139) (2025) | SMFM | 5 | AI read the summary |
| [Suggested guidelines for the diagnosis and management of urea cycle disorders: First revision](https://doi.org/10.1002/jimd.12100) (2019) | European expert group | 5 | AI read the summary |
| [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the American Heart Association/American College of Cardiology Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1016/j.jacc.2022.08.004) (2022) | ACC/AHA | 4 | AI read the summary |
| [Exome and genome sequencing for pediatric patients with congenital anomalies or intellectual disability: an evidence-based clinical guideline of the American College of Medical Genetics and Genomics (ACMG)](https://doi.org/10.1038/s41436-021-01242-6) (2021) | ACMG | 4 | AI read the summary |
| [FDA table of 2026 drug and biologic approvals with orphan uses (title not shown)](https://www.fda.gov/media/196977/download) (2026) | FDA | 4 | AI read the summary |
| [2025 Consensus Clinical Management Guidelines for Niemann-Pick Disease Type C](https://doi.org/10.1002/jimd.70185) (2026) | INPDA/INPDR | 3 | AI opened the full text |
| [Cancer surveillance in Lynch syndrome: A scoping review of international and national guidelines](https://doi.org/10.1016/j.gim.2026.102610) (2026) | Genetics in Medicine review | 3 | AI read the summary |
| [Clinical practice guidelines for the care of girls and women with Turner syndrome](https://doi.org/10.1093/ejendo/lvae050) (2024) | Pediatric Endocrine Society and European Society of Endocrinology | 3 | AI opened the full text |
| [Clinical practice recommendations for the diagnosis and management of nephropathic cystinosis](https://doi.org/10.1038/s41581-026-01089-7) (2026) | International expert group | 3 | AI read the summary |
| [Diagnosis and management of Duchenne muscular dystrophy, part 1: diagnosis, and neuromuscular, rehabilitation, endocrine, and gastrointestinal and nutritional management](https://doi.org/10.1016/s1474-4422%2818%2930024-3) (2018) | DMD Care Considerations Working Group | 3 | AI read the summary |
| [Patient care standards for primary mitochondrial disease: a consensus statement from the Mitochondrial Medicine Society](https://doi.org/10.1038/gim.2017.107) (2017) | Mitochondrial Medicine Society | 3 | AI opened the full text |
| [Phenylalanine hydroxylase deficiency diagnosis and management: A 2023 evidence-based clinical guideline of the American College of Medical Genetics and Genomics (ACMG)](https://doi.org/10.1016/j.gim.2025.101602) (2026) | ACMG | 3 | AI saw it only in search results |
| [Revised American Thyroid Association guidelines for the management of medullary thyroid carcinoma](https://doi.org/10.1089/thy.2014.0335) (2015) | ATA | 3 | AI read the summary |
| [Spinal Muscular Atrophy Update in Best Practices: Recommendations for Treatment Considerations](https://doi.org/10.1212/cpj.0000000000200374) (2025) | Cure SMA working group | 3 | AI opened the full text |
| [Updated International Tuberous Sclerosis Complex Diagnostic Criteria and Surveillance and Management Recommendations](https://doi.org/10.1016/j.pediatrneurol.2021.07.011) (2021) | International TSC Consensus Group | 3 | AI read the summary |
| [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the American Heart Association/American College of Cardiology Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1161/cir.0000000000001106) (2022) | ACC/AHA | 2 | AI opened the full text |
| [ACOG Practice Bulletin No. 212: Pregnancy and Heart Disease](https://doi.org/10.1097/aog.0000000000003243) (2019) | ACOG | 2 | AI read the summary |
| [Care of adults with neurofibromatosis type 1: a clinical practice resource of the American College of Medical Genetics and Genomics (ACMG)](https://doi.org/10.1038/gim.2018.28) (2018) | ACMG | 2 | AI read the summary |
| [Consensus guidelines for the monitoring and management of metachromatic leukodystrophy in the United States](https://doi.org/10.1016/j.jcyt.2024.03.487) (2024) | US MLD expert panel | 2 | AI read the summary |
| [Consensus-based care recommendations for adults with myotonic dystrophy type 1](https://doi.org/10.1212/cpj.0000000000000531) (2018) | Myotonic Dystrophy Foundation | 2 | AI read the summary |
| [Diagnosis and management of Duchenne muscular dystrophy, part 2: respiratory, cardiac, bone health, and orthopaedic management](https://doi.org/10.1016/s1474-4422%2818%2930025-5) (2018) | DMD Care Considerations Working Group | 2 | AI read the summary |
| [Disease modifying treatment of hereditary transthyretin amyloidosis with polyneuropathy in Germany - expert consensus of the German society of amyloid diseases (DGAK) and the German neurological society (DGN)](https://doi.org/10.1186/s42466-026-00521-4) (2026) | German DGAK and DGN | 2 | AI read the summary |
| [FDA Approves New Safety Warning and Revised Indication that Limits Use for Elevidys Following Reports of Fatal Liver Injury](https://www.fda.gov/news-events/press-announcements/fda-approves-new-safety-warning-and-revised-indication-limits-use-elevidys-following-reports-fatal) | FDA | 2 | AI saw it only in search results |
| [FDA Approves Required Labeling Changes for Increased Risk of Hematologic Malignancy Following Treatment with Skysona (elivaldogene autotemcel)](https://www.fda.gov/vaccines-blood-biologics/fda-approves-required-labeling-changes-increased-risk-hematologic-malignancy-following-treatment) (2025) | FDA | 2 | AI saw it only in search results |
| [Guideline on the Care and Management of Pediatric and Neonatal Intensive Care Patients at the End of Life 2026](https://www.sccm.org/category?cat=Guidelines) (2026) | SCCM | 2 | AI saw it only in search results |
| [Health Supervision for Children With 22q11.2 Deletion Syndrome: Clinical Report](https://doi.org/10.1542/peds.2025-072717) (2025) | AAP | 2 | AI read the summary |
| [Health Supervision for People With Achondroplasia](https://doi.org/10.1542/peds.2020-1010) (2020) | AAP | 2 | AI read the summary |
| [Hereditary hemorrhagic telangiectasia: systemic therapies, guidelines, and an evolving standard of care](https://doi.org/10.1182/blood.2020008739) (2021) | Blood (review) | 2 | AI read the summary |
| [Insights of Fabry disease: Expert consensus approach for screening, diagnosis, and multidisciplinary management in chronic kidney disease](https://doi.org/10.1016/j.jfma.2024.09.033) (2025) | Taiwan expert panel | 2 | AI read the summary |
| [International clinical guideline for the management of classical galactosemia: diagnosis, treatment, and follow-up](https://doi.org/10.1007/s10545-016-9990-5) (2017) | Galactosemia Network | 2 | AI opened the full text |
| [Management of individuals with germline variants in PALB2: a clinical practice resource of the American College of Medical Genetics and Genomics (ACMG)](https://doi.org/10.1038/s41436-021-01151-8) (2021) | ACMG | 2 | AI read the summary |
| [Medical Care of Adults With Down Syndrome: A Clinical Guideline](https://doi.org/10.1001/jama.2020.17024) (2020) | Global Down Syndrome Foundation | 2 | AI read the summary |
| [Nutrition management guideline for urea cycle disorders: An evidence- and consensus-based approach](https://doi.org/10.1016/j.ymgme.2026.110781) (2026) | GMDI/Emory | 2 | AI read the summary |
| [Nutrition management guideline for very-long chain acyl-CoA dehydrogenase deficiency (VLCAD): An evidence- and consensus-based approach](https://ohsu.elsevierpure.com/en/publications/nutrition-management-guideline-for-very-long-chain-acyl-coa-dehyd) (2020) | GMDI/SERN | 2 | AI saw it only in search results |
| [Pediatric Cancer Screening in Hereditary Gastrointestinal Cancer Risk Syndromes: An Update from the AACR Childhood Cancer Predisposition Working Group](https://doi.org/10.1158/1078-0432.ccr-24-0953) (2024) | AACR | 2 | AI read the summary |
| [Pediatric Hereditary Polyposis Syndromes: Diagnosis, Surveillance, and Management Across Evolving Guidelines](https://doi.org/10.1007/s10620-026-10108-3) (2026) | Digestive Diseases and Sciences review | 2 | AI read the summary |
| [Phenylalanine hydroxylase deficiency treatment and management: A systematic evidence review of the American College of Medical Genetics and Genomics (ACMG)](https://doi.org/10.1016/j.gim.2022.12.005) (2023) | ACMG | 2 | AI read the summary |
| [Recurrent pregnancy loss: a committee opinion](https://doi.org/10.1016/j.fertnstert.2026.03.001) (2026) | ASRM | 2 | AI read the summary |
| [Risk Assessment, Genetic Counseling, and Genetic Testing for BRCA-Related Cancer: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2019.10987) (2019) | USPSTF | 2 | AI read the summary |
| [Risk assessment and genetic counseling for hematologic malignancies-Practice resource of the National Society of Genetic Counselors](https://doi.org/10.1002/jgc4.1959) (2025) | NSGC | 2 | AI read the summary |
| [Special Report: 2025 Neurology FDA Drug &amp; Device Approvals &amp; Clearances](https://practicalneurology.com/diseases-diagnoses/alzheimer-disease-dementias/special-report-2025-drug-device-approvals/54790/) (2025) | FDA (as summarized by Practical Neurology) | 2 | AI saw it only in search results |
| [Update on Genetic Counselor Practice and Recommendations for Pediatric Cancer Predisposition Evaluation and Surveillance](https://doi.org/10.1158/1078-0432.ccr-24-1165) (2024) | AACR | 2 | AI read the summary |
| [Update on Pediatric Surveillance Recommendations for PTEN Hamartoma Tumor Syndrome, DICER1-Related Tumor Predisposition, and Tuberous Sclerosis Complex](https://doi.org/10.1158/1078-0432.ccr-24-1947) (2025) | AACR | 2 | AI read the summary |
| [Updated Recommendations for Pediatric Surveillance in Hereditary Endocrine Neoplasia Syndromes: Multiple Endocrine Neoplasias, Hyperparathyroidism-Jaw Tumor Syndrome, and Carney Complex](https://doi.org/10.1158/1078-0432.ccr-24-3860) (2025) | AACR | 2 | AI read the summary |
| [Use of Brain MRI in Cerebral Adrenoleukodystrophy: International Recommendations for Screening, Monitoring, and Research](https://doi.org/10.1212/wnl.0000000000214657) (2026) | International ALD expert panel | 2 | AI read the summary |
| [WELIREG (belzutifan) prescribing information, revised 06/2026](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/215383s015lbl.pdf) (2026) | FDA | 2 | AI saw it only in search results |
| [2017 Infectious Diseases Society of America's Clinical Practice Guidelines for Healthcare-Associated Ventriculitis and Meningitis](https://doi.org/10.1093/cid/ciw861) (2017) | IDSA | 1 | AI read the summary |
| [2018 ACC/AHA/HRS Guideline on the Evaluation and Management of Patients With Bradycardia and Cardiac Conduction Delay: A Report of the American College of Cardiology/American Heart Association Task Force on Clinical Practice Guidelines and the Heart Rhythm Society](https://doi.org/10.1161/cir.0000000000000628) (2019) | ACC/AHA/HRS | 1 | AI saw it only in search results |
| [2020 APHRS/HRS expert consensus statement on the investigation of decedents with sudden unexplained death and patients with sudden cardiac arrest, and of their families](https://doi.org/10.1016/j.hrthm.2020.10.010) (2021) | APHRS/HRS | 1 | AI opened the full text |
| [40+ years of the Huntington disease predictive genetic testing protocol: Recommendations for an update](https://doi.org/10.1002/jgc4.70226) (2026) | NSGC journal authors | 1 | AI read the summary |
| [A multi-institutional experience in the aortic and arterial pathology in individuals with genetically confirmed vascular Ehlers-Danlos syndrome](https://doi.org/10.1016/j.jvs.2019.01.069) (2019) | J Vasc Surg, multicenter cohort | 1 | AI read the summary |
| [ACG Clinical Guideline: Focal Liver Lesions](https://doi.org/10.14309/ajg.0000000000002857) (2024) | ACG | 1 | AI read the summary |
| [ACMG SF v3.3 list for reporting of secondary findings in clinical exome and genome sequencing: A policy statement of the American College of Medical Genetics and Genomics (ACMG)](https://doi.org/10.1016/j.gim.2025.101454) (2025) | ACMG | 1 | AI saw it only in search results |
| [ACR Appropriateness Criteria® Breast Imaging During Lactation](https://doi.org/10.1016/j.jacr.2026.03.002) (2026) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Breast Imaging During Pregnancy](https://doi.org/10.1016/j.jacr.2025.08.045) (2025) | ACR | 1 | AI read the summary |
| [American Association of Clinical Endocrinology Consensus Statement on Management of Multiple Endocrine Neoplasia Type 1](https://doi.org/10.1016/j.eprac.2025.02.001) (2025) | AACE | 1 | AI opened the full text |
| [Assessment and Diagnosis of Down Syndrome Regression Disorder: International Expert Consensus](https://doi.org/10.3389/fneur.2022.940175) (2022) | International expert panel | 1 | AI read the summary |
| [Canadian College of Medical Geneticists: clinical practice advisory document - responsibility to recontact for reinterpretation of clinical genetic testing](https://doi.org/10.1136/jmg-2024-110330) (2024) | CCMG | 1 | AI read the summary |
| [Clinical Pharmacogenetics Implementation Consortium (CPIC) Guideline for CYP2D6 and Tamoxifen Therapy](https://doi.org/10.1002/cpt.1007) (2018) | CPIC | 1 | AI read the summary |
| [Clinical Pharmacogenetics Implementation Consortium (CPIC) Guideline for Thiopurine Dosing Based on TPMT and NUDT15 Genotypes: 2025 Update](https://doi.org/10.1002/cpt.70209) (2026) | CPIC | 1 | AI opened the full text |
| [Clinical Pharmacogenetics Implementation Consortium Guideline for CYP2C19 Genotype and Clopidogrel Therapy: 2022 Update](https://doi.org/10.1002/cpt.2526) (2022) | CPIC | 1 | AI opened the full text |
| [Clinical Practice Guidelines for the Diagnosis, Management, and Surveillance of LMNB1-Related Autosomal Dominant Leukodystrophy](https://doi.org/10.1212/nxg.0000000000200287) (2025) | International expert group | 1 | AI read the summary |
| [Clinical Updates and Surveillance Recommendations for DNA Replication Repair Deficiency Syndromes in Children and Young Adults](https://doi.org/10.1158/1078-0432.ccr-23-3994) (2024) | AACR | 1 | AI read the summary |
| [Clinical genetic counseling and translation considerations for polygenic scores in personalized risk assessments: A Practice Resource from the National Society of Genetic Counselors](https://doi.org/10.1002/jgc4.1668) (2023) | NSGC | 1 | AI read the summary |
| [Congenital Adrenal Hyperplasia Due to Steroid 21-Hydroxylase Deficiency: An Endocrine Society Clinical Practice Guideline](https://doi.org/10.1210/jc.2018-01865) (2018) | Endocrine Society | 1 | AI read the summary |
| [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guidelines on Emerging Therapies for the Treatment of Patients With Vestibular Schwannomas](https://doi.org/10.1093/neuros/nyx516) (2018) | CNS | 1 | AI read the summary |
| [Consensus guidelines for the diagnosis and management of pyridoxine-dependent epilepsy due to α-aminoadipic semialdehyde dehydrogenase deficiency](https://doi.org/10.1002/jimd.12332) (2021) | International PDE Consortium | 1 | AI read the summary |
| [Consensus recommendations for an integrated diagnostic approach to peripheral nerve sheath tumors arising in the setting of Neurofibromatosis Type 1](https://doi.org/10.1093/neuonc/noae235) (2025) | Expert pathology group | 1 | AI read the summary |
| [Delphi expert consensus on phlebotomy limitations and treatment challenges in HFE-related hemochromatosis](https://doi.org/10.46989/001c.166769) (2026) | International Delphi panel with US members | 1 | AI read the summary |
| [Development and Validation of the PREMM5 Model for Comprehensive Risk Assessment of Lynch Syndrome](https://doi.org/10.1200/JCO.2016.69.6120) (2017) | J Clin Oncol, development and validation study | 1 | AI read the summary |
| [Diagnosis and treatment of hereditary transthyretin amyloidosis with polyneuropathy in the United States: Recommendations from a panel of experts](https://doi.org/10.1002/mus.28026) (2024) | US expert panel | 1 | AI read the summary |
| [Elamipretide: The first cardiolipin-directed mitochondrial therapeutic for Barth syndrome approved under accelerated approval](https://doi.org/10.5582/ddt.2025.01111) (2026) | Drug Discov Ther, review | 1 | AI read the summary |
| [European academy of andrology guidelines on Klinefelter Syndrome Endorsing Organization: European Society of Endocrinology](https://doi.org/10.1111/andr.12909) (2021) | European Academy of Andrology | 1 | AI read the summary |
| [Evaluating Young Children With Fractures for Child Abuse: Clinical Report](https://doi.org/10.1542/peds.2024-070074) (2025) | AAP | 1 | AI read the summary |
| [Expert Consensus on Genetic Diagnostic Approaches for Patients With Limb-Girdle Muscular Dystrophy](https://doi.org/10.1212/wnl.0000000000214291) (2025) | Expert consensus (Neurology) | 1 | AI read the summary |
| [Expert Recommendations for Rapid Response to Positive Newborn Screen for Infantile Krabbe Disease](https://doi.org/10.1212/nxg.0000000000200383) (2026) | US leukodystrophy network experts | 1 | AI opened the full text |
| [FDA Accepts sNDAs to Review Traditional Approval for AMONDYS 45 and VYONDYS 53](https://www.parentprojectmd.org/?p=28112) (2026) | PPMD | 1 | AI saw it only in search results |
| [FDA Approves Gene Therapy for Pediatric Patients With Sanfilippo Syndrome Type A](https://www.aabb.org/news-resources/news/article/2026/09/18/fda-approves-gene-therapy-for-pediatric-patients-with-sanfilippo-syndrome-type-a) (2026) | AABB | 1 | AI saw it only in search results |
| [FDA approval of copper histidinate (Zycubo) for Menkes disease: a therapeutic breakthrough in a rare pediatric neurodegenerative disorder](https://doi.org/10.1097/MS9.0000000000005071) (2026) | Ann Med Surg (Lond), review | 1 | AI read the summary |
| [Gallbladder involvement in metachromatic leukodystrophy: a systematic review and comparison of American and European surveillance recommendations](https://doi.org/10.1016/j.ymgme.2026.110283) (2026) | Review (Mol Genet Metab) | 1 | AI read the summary |
| [Gamete and embryo donation guidance](https://doi.org/10.1016/j.fertnstert.2024.06.004) (2024) | ASRM | 1 | AI read the summary |
| [Genetic Evaluation of the Child With Intellectual Disability or Global Developmental Delay: Clinical Report](https://doi.org/10.1542/peds.2025-072219) (2025) | AAP | 1 | AI read the summary |
| [Glut1 Deficiency Syndrome (Glut1DS): State of the art in 2020 and recommendations of the international Glut1DS study group](https://doi.org/10.1002/epi4.12414) (2020) | International Glut1DS study group | 1 | AI opened the full text |
| [Guidelines for home-based enzyme replacement therapy in children and adolescents with mucopolysaccharidosis: a scoping review](https://doi.org/10.1590/1980-220x-reeusp-2025-0589en) (2026) | Review (scoping) | 1 | AI read the summary |
| [Health Supervision for Children With Neurofibromatosis Type 1](https://doi.org/10.1542/peds.2019-0660) (2019) | AAP | 1 | AI read the summary |
| [Health Supervision for Children and Adolescents With Down Syndrome](https://doi.org/10.1542/peds.2022-057010) (2022) | AAP | 1 | AI saw it only in search results |
| [Immune response to enzyme replacement therapy in Fabry disease: current challenges and practical recommendations](https://doi.org/10.1016/j.eclinm.2026.104375) (2026) | Expert review (eClinicalMedicine) | 1 | AI read the summary |
| [Isolated lateralized overgrowth and the need for tumor screening: A clinical practice resource of the American College of Medical Genetics and Genomics (ACMG)](https://doi.org/10.1016/j.gim.2025.101480) (2025) | ACMG | 1 | AI read the summary |
| [Long-term efficacy and safety of eladocagene exuparvovec in patients with AADC deficiency](https://doi.org/10.1016/j.ymthe.2021.11.005) (2022) | Mol Ther, trial follow-up | 1 | AI read the summary |
| [Management of individuals with germline pathogenic/likely pathogenic variants in CHEK2: A clinical practice resource of the American College of Medical Genetics and Genomics (ACMG)](https://doi.org/10.1016/j.gim.2023.100870) (2023) | ACMG | 1 | AI read the summary |
| [Management of individuals with heterozygous germline pathogenic variants in RAD51C, RAD51D, and BRIP1: A clinical practice resource of the American College of Medical Genetics and Genomics (ACMG)](https://doi.org/10.1016/j.gim.2025.101557) (2025) | ACMG | 1 | AI read the summary |
| [Medical guidelines for fibrodysplasia ossificans progressiva](https://doi.org/10.1093/jbmrpl/ziaf150) (2025) | International Clinical Council on FOP | 1 | AI read the summary |
| [Minimal Criteria to Screen for Wilson Disease: A Delphi Consensus in the United States](https://doi.org/10.1155/ijh/5525442) (2025) | US Delphi panel | 1 | AI read the summary |
| [Mucopolysaccharidosis Type II Screening, Diagnosis, and Management: A Literature Review and Practical Recommendations for Newborn Screening Programs and Health Care Providers to Support Families and Improve Outcomes](https://doi.org/10.3390/ijns12030066) (2026) | US newborn screening expert panel | 1 | AI read the summary |
| [Newborn screening timeliness quality improvement initiative: Impact of national recommendations and data repository](https://doi.org/10.1371/journal.pone.0231050) (2020) | PLoS One (US screening programs) | 1 | AI read the summary |
| [Noninvasive prenatal screening (NIPS) for fetal chromosome abnormalities in a general-risk population: An evidence-based clinical guideline of the American College of Medical Genetics and Genomics (ACMG)](https://doi.org/10.1016/j.gim.2022.11.004) (2023) | ACMG | 1 | AI read the summary |
| [Novel Drug Approvals for 2025](https://www.fda.gov/drugs/novel-drug-approvals-fda/novel-drug-approvals-2025) (2025) | FDA | 1 | AI saw it only in search results |
| [Nutrition management guideline for maple syrup urine disease: an evidence- and consensus-based approach](https://doi.org/10.1016/j.ymgme.2014.05.006) (2014) | GMDI/SERC | 1 | AI saw it only in search results |
| [Ovarian reserve in patients with FMR1 gene premutation and the role of fertility preservation](https://doi.org/10.1016/j.ando.2024.04.004) (2024) | Ann Endocrinol (Paris), cohort study | 1 | AI read the summary |
| [Overview of pediatric and adult lysosomal acid lipase deficiency: expert recommendations from a Gulf cooperation council working group](https://doi.org/10.1186/s13023-025-04158-5) (2025) | Gulf expert group | 1 | AI read the summary |
| [Peri-anesthetic management of children and young adults with mucopolysaccharidosis: French national consensus endorsed by the national reference center for inherited metabolic diseases](https://doi.org/10.1016/j.ymgme.2026.110762) (2026) | French reference network | 1 | AI read the summary |
| [Points to consider for reporting of germline variation in patients undergoing tumor testing: a statement of the American College of Medical Genetics and Genomics (ACMG)](https://doi.org/10.1038/s41436-020-0783-8) (2020) | ACMG | 1 | AI saw it only in search results |
| [Points to consider for the reporting of variants of uncertain significance in germline genetic and genomic testing: A statement of the American College of Medical Genetics and Genomics (ACMG)](https://doi.org/10.1016/j.gim.2026.102583) (2026) | ACMG | 1 | AI saw it only in search results |
| [Preemptive treatment in children with classic Fabry disease: recommendations from the Italian E-TREAT Delphi consensus](https://doi.org/10.1016/j.ymgme.2026.110322) (2026) | Italian E-TREAT group | 1 | AI read the summary |
| [Rapid haemodynamic improvement with trametinib in Noonan syndrome-associated hypertrophic obstructive cardiomyopathy: a report of two cases with distinct genotypes](https://doi.org/10.1017/S1047951126123889) (2026) | Cardiol Young, case report | 1 | AI read the summary |
| [Recommendations for diagnosing and managing individuals with glutaric aciduria type 1: Third revision](https://doi.org/10.1002/jimd.12566) (2023) | International expert group | 1 | AI read the summary |
| [Renal Mass and Localized Renal Cancer: Evaluation, Management, and Follow-Up: AUA Guideline: Part I](https://doi.org/10.1097/ju.0000000000001911) (2021) | AUA | 1 | AI read the summary |
| [Renal Mass and Localized Renal Cancer: Evaluation, Management, and Follow-up: AUA Guideline: Part II](https://doi.org/10.1097/ju.0000000000001912) (2021) | AUA | 1 | AI read the summary |
| [Reproductive carrier screening for genetic disorders: position statement of the Canadian College of Medical Geneticists](https://doi.org/10.1136/jmg-2025-110871) (2025) | CCMG | 1 | AI read the summary |
| [Respiratory Management of Patients With Neuromuscular Weakness: An American College of Chest Physicians Clinical Practice Guideline and Expert Panel Report](https://doi.org/10.1016/j.chest.2023.03.011) (2023) | CHEST | 1 | AI read the summary |
| [Revised diagnostic criteria for neurofibromatosis type 1 and Legius syndrome: an international consensus recommendation](https://doi.org/10.1038/s41436-021-01170-5) (2021) | International NF1 consensus group | 1 | AI read the summary |
| [Safety labeling update for capecitabine and fluorouracil (5-FU) on risks associated with dihydropyrimidine dehydrogenase (DPD) deficiency](https://www.fda.gov/drugs/resources-information-approved-drugs/safety-labeling-update-capecitabine-and-fluorouracil-5-fu-risks-associated-dihydropyrimidine) (2026) | FDA | 1 | AI saw it only in search results |
| [Safety of drug use in patients with a primary mitochondrial disease: An international Delphi-based consensus](https://doi.org/10.1002/jimd.12196) (2020) | International Delphi panel | 1 | AI opened the full text |
| [Society for Maternal-Fetal Medicine Consult Series #52: Diagnosis and management of fetal growth restriction: (Replaces Clinical Guideline Number 3, April 2012)](https://doi.org/10.1016/j.ajog.2020.05.010) (2020) | SMFM | 1 | AI read the summary |
| [Spinal Muscular Atrophy Update in Best Practices: Recommendations for Diagnosis Considerations](https://doi.org/10.1212/cpj.0000000000200310) (2024) | Cure SMA working group | 1 | AI read the summary |
| [Summary Basis for Regulatory Action: pariglasgene brecaparvovec-opnr (GENGLYCOS)](https://www.fda.gov/media/194583/download) (2026) | FDA | 1 | AI saw it only in search results |
| [The American Association for Thoracic Surgery (AATS) 2023 Expert Consensus Document: Recommendation for the care of children with trisomy 13 or trisomy 18 and a congenital heart defect](https://doi.org/10.1016/j.jtcvs.2023.11.054) (2024) | AATS | 1 | AI read the summary |
| [The International/Canadian hereditary angioedema guideline](https://doi.org/10.1186/s13223-025-00999-8) (2026) | Canadian Hereditary Angioedema Network | 1 | AI opened the full text |
| [The clinical application of polygenic risk scores: A points to consider statement of the American College of Medical Genetics and Genomics (ACMG)](https://doi.org/10.1016/j.gim.2023.100803) (2023) | ACMG | 1 | AI saw it only in search results |
| [Update on Cancer Screening in Children with Syndromes of Bone Lesions, Hereditary Leiomyomatosis and Renal Cell Carcinoma Syndrome, and Other Rare Syndromes](https://doi.org/10.1158/1078-0432.ccr-24-2171) (2025) | AACR | 1 | AI read the summary |
| [Update on Recommendations for Surveillance for Children with Predisposition to Hematopoietic Malignancy](https://doi.org/10.1158/1078-0432.ccr-24-0685) (2024) | AACR | 1 | AI read the summary |
| [Update on Tumor Surveillance for Children with Hereditary Pheochromocytoma/Paraganglioma Syndromes](https://doi.org/10.1158/1078-0432.ccr-24-4354) (2025) | AACR | 1 | AI read the summary |
| [Update on Whole-Body MRI Surveillance for Pediatric Cancer Predisposition Syndromes](https://doi.org/10.1158/1078-0432.ccr-24-1374) (2024) | AACR | 1 | AI read the summary |
| [Update on familial hypercholesterolemia: An expert clinical consensus from the National Lipid Association](https://doi.org/10.1016/j.jacl.2026.01.011) (2026) | NLA | 1 | AI read the summary |
| [Updated clinical recommendations for the management of tuberous sclerosis complex associated epilepsy](https://doi.org/10.1016/j.ejpn.2023.08.005) (2023) | European expert group | 1 | AI read the summary |
| [Use of preimplantation genetic testing for polygenic disorders (PGT-P): an Ethics Committee opinion](https://doi.org/10.1016/j.fertnstert.2025.10.023) (2026) | ASRM | 1 | AI read the summary |
| [X-Linked Hypophosphatemia Management in Children: An International Working Group Clinical Practice Guideline](https://doi.org/10.1210/clinem/dgaf093) (2025) | International working group | 1 | AI read the summary |

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Remove the stomach or keep watching in a healthy CDH1 gene carrier? ([Gastroenterology and liver](gastroenterology-and-liver.md))
- Start blood removal for raised ferritin with hemochromatosis genes, or look for another cause? ([Gastroenterology and liver](gastroenterology-and-liver.md))
- Test for Wilson disease in a young patient with unexplained liver disease or liver failure? ([Gastroenterology and liver](gastroenterology-and-liver.md))
- Move from factor infusions to a non-factor preventive drug or gene therapy? ([Hematology and transfusion](hematology-and-transfusion.md))
- Pursue gene therapy or donor transplant instead of continuing disease-modifying drugs? ([Hematology and transfusion](hematology-and-transfusion.md))
- Avoid codeine or tramadol when a stored gene result shows abnormal activation? ([Medication safety and care transitions](medication-safety-and-care-transitions.md))
- Offer gene therapy to a boy with Duchenne muscular dystrophy? ([Neurology and stroke](neurology-and-stroke.md))
- Start omaveloxolone in a person with Friedreich ataxia? ([Neurology and stroke](neurology-and-stroke.md))
- Which treatment should an infant with spinal muscular atrophy found on newborn screening start? ([Neurology and stroke](neurology-and-stroke.md))
- Offer preventive hysterectomy and ovary removal to a patient with Lynch syndrome? ([Obstetrics and gynecology](obstetrics-and-gynecology.md))
- When should a BRCA carrier have the tubes and ovaries removed? ([Obstetrics and gynecology](obstetrics-and-gynecology.md))
- Treat an optic pathway tumor in a child, or watch? ([Ophthalmology](ophthalmology.md))
