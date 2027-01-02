# Obstetrics and gynecology

[← Urology](urology.md) · [All specialties](README.md) · [Anesthesia and pain →](anesthesia-and-pain.md)

[Studies, code and data for this specialty](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/landscape/specialties/obstetrics-and-gynecology.md)

**379 decisions across 97 clinical problems.** Open a problem to see its decisions, in order of care.

■ AI acts, a clinician checks samples: 1 · ● AI recommends, the clinician decides: 132 · ▲ AI informs, the clinician decides: 246

AI might help with 365 of these. The other 14 rest on human judgment.

> **Research only. No clinician has reviewed it. Never use it for patient care.** AI wrote it. Each decision says how far it has been checked.

<details>
<summary><b>Abnormal cervical screening</b> (6)</summary>

**Which samples to take when a smear shows abnormal gland cells?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Colposcopy with canal sampling / Colposcopy with canal and womb lining sampling / Canal and womb lining sampling first / Colposcopy alone in pregnancy
- *It depends on:* gland-cell type reported, age 35 or over, abnormal bleeding, obesity or long cycles, pregnancy, previous excision
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCCP: risk-based management of abnormal cervical screening
- *Documents:* [2019 ASCCP Risk-Based Management Consensus Guidelines for Abnormal Cervical Cancer Screening…](https://doi.org/10.1097/lgt.0000000000000525) (2020)
- <sub>`obstet-072`, checked by an AI acting as a specialist</sub>

**What follows a positive HPV test with a normal or mildly abnormal smear?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Repeat HPV test in a year / Colposcopy with biopsy / Dual-stain test to decide
- *It depends on:* HPV type, smear result, past results, past high-grade change or treatment, age under 25, immune suppression
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASCCP: risk-based management of abnormal cervical screening
- *Documents:* [2019 ASCCP Risk-Based Management Consensus Guidelines for Abnormal Cervical Cancer Screening…](https://doi.org/10.1097/lgt.0000000000000525) (2020)
- <sub>`obstet-001`, checked by an AI acting as a specialist</sub>

**Repeat the excision when high-grade change reaches the edge of the removed cervical tissue?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* HPV test at six months / Repeat excision / Hysterectomy, usual for gland-cell precancer once childbearing is complete
- *It depends on:* squamous or gland-cell disease, canal sample result, age, childbearing wish, invasive cancer excluded, ability to attend checks
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCCP: risk-based management of abnormal cervical screening
- *Documents:* [2019 ASCCP Risk-Based Management Consensus Guidelines for Abnormal Cervical Cancer Screening…](https://doi.org/10.1097/lgt.0000000000000525) (2020)
- <sub>`obstet-073`, checked by an AI acting as a specialist</sub>

**Treat a high-grade smear at the first visit without a biopsy to prove it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Excision at the first visit / Colposcopy with biopsy first / Colposcopy only, treatment after birth if pregnant
- *It depends on:* smear grade, HPV type, age 25 or over, pregnancy, time since last screening, wish for future pregnancy, likelihood of return
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASCCP: risk-based management of abnormal cervical screening
- *Documents:* [2019 ASCCP Risk-Based Management Consensus Guidelines for Abnormal Cervical Cancer Screening…](https://doi.org/10.1097/lgt.0000000000000525) (2020)
- <sub>`obstet-074`, checked by an AI acting as a specialist</sub>

**Treat or watch a biopsy-proven high-grade change in someone young, pregnant or planning pregnancy?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Loop excision / Ablation by freezing or heat / Colposcopy and HPV test every six months / Recheck in pregnancy, treat after birth
- *It depends on:* biopsy grade 2 or 3, age under 25, pregnant now, whole abnormal area seen, canal sample result, ability to attend checks
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCCP: risk-based management of abnormal cervical screening
- *Documents:* [2019 ASCCP Risk-Based Management Consensus Guidelines for Abnormal Cervical Cancer Screening…](https://doi.org/10.1097/lgt.0000000000000525) (2020)
- <sub>`obstet-075`, checked by an AI acting as a specialist</sub>

**How hard to chase a patient who missed a colposcopy or repeat test?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Text and portal reminder / Personal call and rebook / Letter plus navigator or outreach visit
- *It depends on:* risk level of the result, time overdue, pregnancy, contacts tried, language or transport barriers, cover lapsed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCCP: risk-based management; CDC: breast and cervical cancer early detection program
- <sub>`obstet-373`, draft</sub>

</details>

<details>
<summary><b>Abnormal uterine bleeding</b> (5)</summary>

**Sample the uterine lining in a patient under 45 with irregular bleeding?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Office biopsy / Treat first and reassess / Hysteroscopy with sampling
- *It depends on:* years without regular cycles, obesity, failed drug treatment, Lynch syndrome, polycystic ovaries, lining on ultrasound
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: abnormal uterine bleeding from ovulatory dysfunction; SGO: endometrial cancer
- *Documents:* [Visually Directed Hysteroscopic Biopsy in the Evaluation of Abnormal Uterine Bleeding and…](https://doi.org/10.1016/j.jmig.2026.06.018) (2026)
- <sub>`obstet-002`, checked by an AI acting as a specialist</sub>

**Destroy the womb lining for heavy bleeding, or choose a hormonal device or hysterectomy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hormonal intrauterine device / Endometrial ablation / Hysterectomy
- *It depends on:* finished childbearing, lining biopsy result, cavity size and shape, past cesarean or fibroid surgery, cancer risk, age and pain
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SOGC: endometrial ablation; ACOG: endometrial ablation
- *Documents:* [Guideline No. 453: Endometrial Ablation in the Management of Abnormal Uterine Bleeding](https://doi.org/10.1016/j.jogc.2024.102641) (2024)
- <sub>`obstet-076`, checked by an AI acting as a specialist</sub>

**Remove a womb polyp seen on ultrasound, or watch it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hysteroscopic removal / Fluid-filled ultrasound to confirm it first / Watch and rescan
- *It depends on:* menopausal status, bleeding, polyp size, tamoxifen use, infertility, obesity or Lynch syndrome
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: hysteroscopy for intrauterine pathology
- *Documents:* [The Use of Hysteroscopy for the Diagnosis and Treatment of Intrauterine Pathology: ACOG…](https://doi.org/10.1097/aog.0000000000003712) (2020)
- <sub>`obstet-077`, checked by an AI acting as a specialist</sub>

**Which long-term treatment first for heavy regular periods when no growth or cancer is found?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hormonal intrauterine device / Combined pill or progestin / Tranexamic acid or anti-inflammatory tablets / Ablation or hysterectomy after childbearing
- *It depends on:* childbearing plans, need for contraception, clot risk, hemoglobin and iron, pain, past treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SOGC: abnormal uterine bleeding in premenopausal women; ACOG: abnormal uterine bleeding
- <sub>`obstet-078`, checked by an AI acting as a specialist</sub>

**Which treatment for a patient bleeding very heavily from the uterus tonight?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* High-dose hormones, with transfusion if needed / Tranexamic acid when estrogen is unsafe / Uterine balloon or suction procedure / Embolization or hysterectomy when other steps fail
- *It depends on:* pulse and blood pressure, hemoglobin, pregnancy test, clot risk, bleeding disorder, fibroid or known cause
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: acute abnormal uterine bleeding
- <sub>`obstet-003`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Abortion care</b> (6)</summary>

**Provide medication abortion without an ultrasound first?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Proceed on history / Ultrasound first / hCG test and ectopic evaluation
- *It depends on:* certainty of last period, ectopic risk factors, pain or bleeding, intrauterine device, bleeding disorder or anticoagulant, distance to emergency care
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: medication abortion; FDA: mifepristone label
- *Documents:* [Medication Abortion Up to 70 Days of Gestation: ACOG Practice Bulletin, Number 225](https://doi.org/10.1097/aog.0000000000004082) (2020)
- <sub>`obstet-004`, checked by an AI acting as a specialist</sub>

**Can the pregnancy be ended now for waters breaking before viability under local law?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Offer immediate ending of pregnancy / Watch in hospital, or at home once stable, by patient choice / Transfer to a hospital able to act
- *It depends on:* weeks of pregnancy, infection or bleeding, fetal heartbeat, patient wishes, state exceptions, transfer time
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* SMFM: high-risk pregnancy care when abortion is restricted; SMFM: previable membrane rupture
- *Documents:* [Society for Maternal-Fetal Medicine Special Statement: Considerations for management of…](https://doi.org/10.1002/pmf2.70376) (2026); [Society for Maternal-Fetal Medicine Consult Series #71: Management of previable and periviable…](https://doi.org/10.1016/j.ajog.2024.07.016) (2024)
- <sub>`obstet-005`, checked by an AI acting as a specialist</sub>

**Dilation and evacuation or induction to end a second-trimester pregnancy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cervical preparation, then dilation and evacuation / Mifepristone plus misoprostol induction / Misoprostol alone if mifepristone is unavailable / Transfer to a specialist center
- *It depends on:* weeks of pregnancy, number of cesareans, placenta over the scar, wish for fetal exam or to hold the baby, trained staff, state law
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Society of Family Planning/SMFM: medication abortion after 14 weeks; ACOG: second-trimester abortion
- *Documents:* [Society of Family Planning Clinical Recommendation: Medication abortion between 14 0/7 and 27…](https://doi.org/10.1016/j.ajog.2023.09.097) (2025)
- <sub>`obstet-079`, checked by an AI acting as a specialist</sub>

**Pills or a procedure to end a pregnancy in the first 12 weeks?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Mifepristone plus misoprostol / Misoprostol alone if mifepristone is unavailable / Suction procedure
- *It depends on:* weeks of pregnancy, pregnancy seen in uterus, patient preference, bleeding disorder or anticoagulant, mifepristone access and state law, distance to emergency care
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: medication abortion; Society of Family Planning: abortion before 42 days
- *Documents:* [Society of Family Planning Clinical Recommendation: Management of undesired pregnancy of…](https://doi.org/10.1016/j.contraception.2025.110865) (2025); [Medication Abortion Up to 70 Days of Gestation: ACOG Practice Bulletin, Number 225](https://doi.org/10.1097/aog.0000000000004082) (2020)
- <sub>`obstet-080`, checked by an AI acting as a specialist</sub>

**What next when there is little bleeding, or pregnancy symptoms continue, after abortion pills?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ultrasound with hCG today / Repeat misoprostol / Suction procedure / Emergency assessment for ectopic pregnancy
- *It depends on:* time since misoprostol, earlier scan showing uterine pregnancy, one-sided pain, weeks of pregnancy, hCG change, missed or vomited pills
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: medication abortion; FDA: mifepristone label
- *Documents:* [Medication Abortion Up to 70 Days of Gestation: ACOG Practice Bulletin, Number 225](https://doi.org/10.1097/aog.0000000000004082) (2020)
- <sub>`obstet-081`, checked by an AI acting as a specialist</sub>

**Record or report that a bleeding patient may have taken abortion pills?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Treat as a miscarriage without asking or recording the cause / Record only facts needed for care / Ask hospital counsel before any report
- *It depends on:* whether it changes treatment, what the patient chose to say, state reporting law, age under 18, signs of abuse or trauma, who can view the record
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* SMFM: high-risk pregnancy care when abortion is restricted
- *Documents:* [Society for Maternal-Fetal Medicine Special Statement: Considerations for management of…](https://doi.org/10.1002/pmf2.70376) (2026)
- <sub>`obstet-082`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Absent periods</b> (5)</summary>

**Look inside the uterus when periods stop after a procedure or infection there?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hysteroscopy with release of scar tissue / Fluid-filled ultrasound or X-ray dye test first / Hormone tests first / No treatment when pregnancy is not wanted and there is no pain
- *It depends on:* time since the procedure, pregnancy test, hormone results, monthly pain, wish for pregnancy, tuberculosis risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAGL: intrauterine adhesions; ASRM: amenorrhea evaluation
- *Documents:* [Current evaluation of amenorrhea: a committee opinion](https://doi.org/10.1016/j.fertnstert.2024.02.001) (2024); [The Use of Hysteroscopy for the Diagnosis and Treatment of Intrauterine Pathology: ACOG…](https://doi.org/10.1097/aog.0000000000003712) (2020)
- <sub>`obstet-083`, checked by an AI acting as a specialist</sub>

**Which tests for a 15-year-old whose periods have never started?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Pelvic ultrasound plus hormone tests / Add chromosome test when hormones are high or the womb is absent / Pelvic MRI for a blocked tract / Recheck in months only when exam and growth are normal and breasts developed recently
- *It depends on:* pregnancy test, breast development, height, monthly pelvic pain, vaginal exam, weight and exercise, family pattern
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASRM: amenorrhea evaluation; ACOG: menstruation in adolescents as a vital sign
- *Documents:* [Current evaluation of amenorrhea: a committee opinion](https://doi.org/10.1016/j.fertnstert.2024.02.001) (2024)
- <sub>`obstet-084`, checked by an AI acting as a specialist</sub>

**Which tests when periods have stopped for three months and pregnancy is excluded?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Ovary, pituitary and thyroid hormone tests / Same tests plus androgens and pelvic ultrasound / Same tests plus pituitary MRI / Stop the likely drug and recheck
- *It depends on:* weight change and exercise, hot flashes, milk discharge or headache, acne or hair growth, recent contraceptive, new drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASRM: amenorrhea evaluation
- *Documents:* [Current evaluation of amenorrhea: a committee opinion](https://doi.org/10.1016/j.fertnstert.2024.02.001) (2024)
- <sub>`obstet-085`, checked by an AI acting as a specialist</sub>

**Give estrogen, or restore food intake first, when low energy intake stops periods?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* More food and less training with dietitian and therapy support / Add an estrogen patch with cyclic progesterone after a failed trial / Refer to an eating disorder team
- *It depends on:* months without periods, bone density, stress fractures, body weight trend, eating disorder, contraception need
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: functional hypothalamic amenorrhea; ACOG: female athlete triad
- <sub>`obstet-086`, checked by an AI acting as a specialist</sub>

**Stretch with dilators or operate when the vagina is absent from birth?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Self-dilation with coaching / Surgery at an expert center after dilation fails / No treatment now, with counseling and peer support
- *It depends on:* patient's own wish and readiness, age, vaginal length, working womb tissue on MRI, kidney or spine defects, emotional support
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: mullerian agenesis
- <sub>`obstet-330`, draft</sub>

</details>

<details>
<summary><b>Adenomyosis and pelvic pain</b> (2)</summary>

**Do a laparoscopy for long-standing pelvic pain when scans are normal?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pelvic floor therapy with pain education and psychological care / Nerve-pain drug trial / Trigger point injection / Laparoscopy
- *It depends on:* pain pattern with periods, tender pelvic muscles, bowel or bladder symptoms, past surgery, mood and trauma history, hormone trial result
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SOGC: chronic pelvic pain; ACOG: chronic pelvic pain
- *Documents:* [Guideline No. 445: Management of Chronic Pelvic Pain](https://doi.org/10.1016/j.jogc.2023.102283) (2024); [Chronic Pelvic Pain: ACOG Practice Bulletin, Number 218](https://doi.org/10.1097/aog.0000000000003716) (2020)
- <sub>`obstet-087`, checked by an AI acting as a specialist</sub>

**Which treatment for painful heavy periods caused by adenomyosis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hormonal intrauterine device / Progestin or hormone-blocking tablets / Embolization or removal of the affected area / Hysterectomy
- *It depends on:* childbearing plans, uterine size, anemia, clot risk, endometriosis or fibroids as well, past hormone response
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SOGC: adenomyosis
- <sub>`obstet-089`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Adnexal mass</b> (4)</summary>

**Send an ovarian mass to a gynecologic oncologist, or watch with repeat ultrasound?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Repeat ultrasound / Pelvic MRI / Gynecologic oncology referral / Surgery by general gynecologist
- *It depends on:* ultrasound risk features, menopausal status, CA-125, free fluid, family history, symptoms
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACR: O-RADS ovarian imaging; ACOG: evaluation of adnexal masses
- *Documents:* [O-RADS US v2022: An Update from the American College of Radiology's Ovarian-Adnexal Reporting…](https://doi.org/10.1148/radiol.230685) (2023); [O-RADS MRI Risk Stratification System: Guide for Assessing Adnexal Lesions from the ACR O-RADS…](https://doi.org/10.1148/radiol.204371) (2022); [ACR Appropriateness Criteria® Clinically Suspected Adnexal Mass, No Acute Symptoms: 2023 Update](https://doi.org/10.1016/j.jacr.2024.02.017) (2024)
- *Also faced in:* [Radiology](radiology.md)
- <sub>`obstet-006`, checked by an AI acting as a specialist</sub>

**Operate on an ovarian mass in pregnancy or wait until after birth?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat ultrasound and leave until after birth / Keyhole surgery early in the second trimester / Surgery now for torsion or likely cancer
- *It depends on:* weeks of pregnancy, size, solid or worrying features on ultrasound, pain suggesting torsion, growth, MRI result
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: evaluation of adnexal masses; ACOG: nonobstetric surgery in pregnancy
- *Documents:* [ACOG Committee Opinion No. 775: Nonobstetric Surgery During Pregnancy](https://doi.org/10.1097/aog.0000000000003174) (2019)
- <sub>`obstet-090`, checked by an AI acting as a specialist</sub>

**Operate tonight on a burst ovarian cyst with blood in the abdomen?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Observe with repeat hemoglobin / Laparoscopy now / Reverse anticoagulant and transfuse, then reassess
- *It depends on:* pulse and blood pressure, hemoglobin trend, amount of blood on scan, anticoagulant or bleeding disorder, pregnancy test, torsion suspected
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`obstet-091`, checked by an AI acting as a specialist</sub>

**Follow, stop following or remove a simple ovarian cyst found after menopause?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* No follow-up for small simple cysts / Repeat ultrasound in months / Remove the ovary and tube
- *It depends on:* cyst size, any solid part or thick wall, scan quality, growth since last scan, pain, BRCA or family history
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACR: O-RADS ovarian imaging; Society of Radiologists in Ultrasound: simple adnexal cysts
- *Documents:* [O-RADS US v2022: An Update from the American College of Radiology's Ovarian-Adnexal Reporting…](https://doi.org/10.1148/radiol.230685) (2023)
- <sub>`obstet-092`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Amniotic fluid problems</b> (2)</summary>

**Drain extra amniotic fluid or keep watching?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch without drainage / Drain fluid / Early birth at a specialist hospital
- *It depends on:* fluid depth, breathlessness or pain, contractions, weeks of pregnancy, cause found, cervical length
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SMFM: polyhydramnios
- *Documents:* [SMFM Consult Series #46: Evaluation and management of polyhydramnios](https://doi.org/10.1016/j.ajog.2018.07.016) (2018)
- <sub>`obstet-093`, checked by an AI acting as a specialist</sub>

**Induce for low amniotic fluid alone near term?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Induce now / Drink fluids and recheck within days / Continue with twice-weekly testing
- *It depends on:* deepest fluid pocket, leaking excluded, weeks of pregnancy, fetal growth, fetal heart testing, fluid after drinking
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: medically indicated late-preterm and early-term deliveries
- *Documents:* [Medically Indicated Late-Preterm and Early-Term Deliveries: ACOG Committee Opinion, Number 831](https://doi.org/10.1097/aog.0000000000004447) (2021)
- <sub>`obstet-094`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Anemia in pregnancy</b> (1)</summary>

**Use iron tablets or iron by vein for iron deficiency anemia in pregnancy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Iron tablets with a repeat count in weeks / Iron by vein after the first trimester / Test for thalassemia, B12 or folate lack first when cell size does not fit
- *It depends on:* hemoglobin, ferritin, weeks until birth, response to or tolerance of tablets, gut surgery or poor absorption, bleeding risk at birth
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: anemia in pregnancy
- *Documents:* [Anemia in Pregnancy: ACOG Practice Bulletin, Number 233](https://doi.org/10.1097/AOG.0000000000004477) (2021); [Intravenous Ferumoxytol Compared With Oral Ferrous Sulfate for Iron Deficiency Anemia in…](https://doi.org/10.1097/AOG.0000000000006245) (2026)
- <sub>`obstet-323`, draft</sub>

</details>

<details>
<summary><b>Birth team planning</b> (1)</summary>

**Call the newborn resuscitation team to this birth, or rely on the birth room nurse?**

- *When:* Dose and deliver · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Full team in the room before birth / One trained extra person present / Team on standby nearby
- *It depends on:* weeks of pregnancy, fetal tracing, meconium, opioid or magnesium given, type of birth, known fetal problem
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: Neonatal Resuscitation Program; ACOG: delivery of the newborn
- <sub>`obstet-362`, draft</sub>

</details>

<details>
<summary><b>Bladder care after birth or surgery</b> (2)</summary>

**Take the urinary catheter out soon after cesarean, or leave it longer?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Take it out now / Take it out once walking / Leave in for a set reason
- *It depends on:* spinal drug and time given, able to walk, bladder injury or blood in urine, magnesium running, urine output tracking
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SOAP: enhanced recovery after cesarean; ERAS Society: cesarean delivery
- <sub>`obstet-366`, draft</sub>

**Scan, catheterize or wait when a patient has not passed urine after birth?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Help to the toilet and recheck / Scan the bladder / Drain once / Leave a catheter in
- *It depends on:* hours since birth, bladder scan volume, epidural wearing off, swelling or tear, discomfort, bleeding with a soft uterus
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AWHONN: postpartum nursing care; Local policy
- <sub>`obstet-367`, draft</sub>

</details>

<details>
<summary><b>Bleeding in late pregnancy</b> (6)</summary>

**Admit a patient whose fetal vessels cross the cervix, or keep her at home until planned cesarean?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Admit in the early third trimester / Home with frequent cervical length checks / Repeat scan to see if vessels have moved away
- *It depends on:* weeks of pregnancy, cervical length, contractions or bleeding, previous preterm birth, single or twin, minutes from hospital
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SMFM: vasa previa; SOGC: vasa previa
- <sub>`obstet-123`, checked by an AI acting as a specialist</sub>

**Deliver at once or test the blood when bleeding starts as the waters break and the heart rate falls?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Immediate cesarean and ready blood for the newborn / Vacuum or forceps when birth is minutes away / Quick bedside ultrasound only if the tracing is normal
- *It depends on:* fetal heart tracing, amount of bleeding, placenta and cord position on earlier scan, weeks of pregnancy, cervix dilation, mother's pulse
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SMFM: vasa previa; SOGC: vasa previa
- <sub>`obstet-125`, checked by an AI acting as a specialist</sub>

**Deliver now or keep watching after a bleed from a placenta covering the cervix before 34 weeks?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Emergency cesarean / Admit, give steroids and observe / Outpatient care after a bleed-free period
- *It depends on:* amount of bleeding and pulse, fetal heart tracing, weeks of pregnancy, number of bleeds, hemoglobin, steroids given
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: medically indicated late-preterm and early-term deliveries; SOGC: placenta previa
- *Documents:* [Medically Indicated Late-Preterm and Early-Term Deliveries: ACOG Committee Opinion, Number 831](https://doi.org/10.1097/aog.0000000000004447) (2021)
- <sub>`obstet-007`, checked by an AI acting as a specialist</sub>

**Deliver now or watch when the placenta may be separating before 34 weeks?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Immediate cesarean / Vaginal birth when close or the baby has died / Admit, give steroids and monitor
- *It depends on:* bleeding and pain, fetal heartbeat and tracing, mother's pulse and pressure, fibrinogen, weeks of pregnancy, cervix dilation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: medically indicated late-preterm and early-term deliveries
- *Documents:* [Medically Indicated Late-Preterm and Early-Term Deliveries: ACOG Committee Opinion, Number 831](https://doi.org/10.1097/aog.0000000000004447) (2021)
- <sub>`obstet-095`, checked by an AI acting as a specialist</sub>

**Plan vaginal birth when the placenta ends close to the cervix but does not cover it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaginal birth in a hospital ready for surgery / Repeat the vaginal scan near term / Planned cesarean
- *It depends on:* distance from edge to cervix on late vaginal scan, bleeding so far, previous cesarean, placenta edge thickness, weeks of pregnancy, blood bank on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SOGC: placenta previa; ACOG: medically indicated late-preterm and early-term deliveries
- *Documents:* [Medically Indicated Late-Preterm and Early-Term Deliveries: ACOG Committee Opinion, Number 831](https://doi.org/10.1097/aog.0000000000004447) (2021)
- <sub>`obstet-096`, checked by an AI acting as a specialist</sub>

**Send home a patient with placenta previa once a first bleed has stopped?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with strict return plan / Stay in hospital until birth / Move to lodging near the hospital
- *It depends on:* bleed-free days, number and size of bleeds, cervical length, previous cesarean, minutes from hospital, adult at home with transport
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SOGC: placenta previa
- <sub>`obstet-097`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Blood clots in pregnancy</b> (2)</summary>

**Give preventive heparin during pregnancy after a past clot or with an inherited clotting disorder?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No heparin before birth, heparin after / Preventive-dose heparin through pregnancy / Higher-dose heparin through pregnancy and after
- *It depends on:* past clot and its trigger, thrombophilia type, family history of clots, body mass index and immobility, bleeding risk, planned epidural timing
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: thromboembolism in pregnancy; ACOG: inherited thrombophilias in pregnancy
- *Documents:* [American Society of Hematology 2018 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2018024802) (2018)
- *Also faced in:* [Hematology and transfusion](hematology-and-transfusion.md)
- <sub>`obstet-098`, checked by an AI acting as a specialist</sub>

**Give heparin after a vaginal birth when several smaller clot risks add up?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Early walking and fluids without drugs / Leg pumps or heparin until discharge / Heparin continued for weeks at home
- *It depends on:* body mass index, long bed rest or hospital stay, heavy bleeding or transfusion, infection, preeclampsia or lupus, current bleeding risk, epidural catheter removal time
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACOG: thromboembolism in pregnancy
- *Documents:* [Development and validation of risk prediction model for venous thromboembolism in postpartum…](https://doi.org/10.1136/bmj.i6253) (2016)
- <sub>`obstet-317`, draft</sub>

</details>

<details>
<summary><b>Cardiac arrest in pregnancy</b> (2)</summary>

**Treat sudden collapse in labor as amniotic fluid embolism before tests confirm it?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat as embolism with blood products and right heart support / Treat high spinal block, bleeding or drug reaction first / Start clot-dissolving treatment for lung clot / Call for heart-lung machine support
- *It depends on:* low pressure and oxygen, bleeding without clots, minutes from birth, recent spinal dose or drug, fever, right heart strain on bedside echo
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SMFM: amniotic fluid embolism; AHA: cardiac arrest in pregnancy
- *Documents:* [Society for Maternal-Fetal Medicine Special Statement: Checklist for initial management of…](https://doi.org/10.1002/pmf2.70364) (2026)
- <sub>`obstet-099`, checked by an AI acting as a specialist</sub>

**Deliver the baby at once during maternal cardiac arrest?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Immediate bedside cesarean / Vacuum or forceps when the head is crowning / Continue resuscitation with uterus pushed aside in earlier pregnancy
- *It depends on:* uterus at or above navel, minutes since arrest, return of pulse, cervix dilation and head station, team and equipment present
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: cardiac arrest in pregnancy; ACOG: critical care in pregnancy
- *Documents:* [Society for Maternal-Fetal Medicine Special Statement: Checklist for initial management of…](https://doi.org/10.1002/pmf2.70364) (2026); [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart…](https://doi.org/10.1161/cir.0000000000001380) (2025); [Critical Care in Pregnancy](https://www.guidelinecentral.com/guideline/41860/) (2019)
- *Also faced in:* [Critical care](critical-care.md), [Emergency medicine](emergency-medicine.md)
- <sub>`obstet-008`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cervical cancer</b> (5)</summary>

**Delay treatment, treat now or end the pregnancy when cervical cancer is found in pregnancy?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Close checks and treatment after birth / Chemotherapy during pregnancy, then cesarean and surgery / Limited cervical surgery now / End the pregnancy and treat
- *It depends on:* weeks of pregnancy, tumor size and stage, node status, cell type, wish to continue the pregnancy, local law
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* NCCN: cervical cancer
- <sub>`obstet-100`, checked by an AI acting as a specialist</sub>

**How to stop heavy vaginal bleeding from cervical cancer tonight?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaginal packing and transfusion, then urgent radiation / Embolization / Comfort care with sedation when dying
- *It depends on:* pulse and blood pressure, hemoglobin, earlier pelvic radiation, anticoagulant or clotting problem, embolization available, goals of care
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SGO/ACOG/ASCCP/ASTRO/ABS: cervical cancer care standards
- *Documents:* [Embracing and implementing the WHO cervical cancer elimination campaign goals: A consensus…](https://doi.org/10.1016/j.ygyno.2025.08.007) (2025)
- *Also faced in:* [Oncology](oncology.md)
- <sub>`obstet-101`, checked by an AI acting as a specialist</sub>

**Remove the pelvic organs for cervical cancer that returns in the center of the pelvis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pelvic exenteration / Radiation with chemotherapy if not radiated before / Chemotherapy with immunotherapy / Comfort-focused care
- *It depends on:* earlier pelvic radiation, distant spread on PET, side wall involvement, time since treatment, fitness and nutrition, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: cervical cancer
- *Also faced in:* [Oncology](oncology.md)
- <sub>`obstet-102`, checked by an AI acting as a specialist</sub>

**Simple hysterectomy, radical hysterectomy or fertility-sparing surgery for small early cervical cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Simple hysterectomy with node assessment / Open radical hysterectomy with node assessment / Cone or cervix removal with node assessment / Radiation with chemotherapy
- *It depends on:* tumor size, depth and vessel invasion, cell type, node imaging, margins on cone biopsy, childbearing wish, fitness for surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SGO: surgical management of cervical cancer; SGO/ACOG/ASCCP/ASTRO/ABS: cervical cancer care standards
- *Documents:* [Embracing and implementing the WHO cervical cancer elimination campaign goals: A consensus…](https://doi.org/10.1016/j.ygyno.2025.08.007) (2025); [Surgical management of cervical cancer: A Society of Gynecologic Oncology evidence-based review](https://doi.org/10.1016/j.ygyno.2026.10.034) (2026)
- <sub>`obstet-009`, checked by an AI acting as a specialist</sub>

**What next when cervical cancer is found by chance after a simple hysterectomy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Follow-up only for the smallest tumors / Pelvic radiation with or without chemotherapy / Second operation to remove side tissue and nodes
- *It depends on:* depth and width of invasion, vessel invasion, margins, node and distant scan results, cell type, fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: cervical cancer
- <sub>`obstet-103`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cervical cancer screening</b> (3)</summary>

**Stop cervical screening at 65 or after a hysterectomy, or carry on?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop screening / Do the missing tests first, then decide / Continue testing every three years after past high-grade change
- *It depends on:* results of tests in the past ten years, treated high-grade change within 25 years, cervix removed or left, immune suppression, life expectancy, new bleeding
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACS: cervical cancer screening; ASCCP: risk-based management of abnormal cervical screening
- *Documents:* [2019 ASCCP Risk-Based Management Consensus Guidelines for Abnormal Cervical Cancer Screening…](https://doi.org/10.1097/lgt.0000000000000525) (2020); [Self-collected vaginal specimens for human papillomavirus testing and guidance on screening…](https://doi.org/10.3322/caac.70041) (2026)
- <sub>`obstet-104`, checked by an AI acting as a specialist</sub>

**Which cervical screening schedule suits a patient with HIV, a transplant or immune-suppressing drugs?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Yearly smears at first, then every three years / Smear plus HPV test every three years from age 30 / Usual average-risk schedule if suppression was brief or has ended
- *It depends on:* cause of immune suppression, age, years since first sex, past results, HPV type if known, cervix present
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCCP: risk-based management of abnormal cervical screening; NIH/CDC: opportunistic infections in HIV
- *Documents:* [2019 ASCCP Risk-Based Management Consensus Guidelines for Abnormal Cervical Cancer Screening…](https://doi.org/10.1097/lgt.0000000000000525) (2020)
- <sub>`obstet-105`, checked by an AI acting as a specialist</sub>

**What next when a self-collected HPV test comes back positive?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Colposcopy without a smear first for the highest-risk types / Clinic visit for a smear or dual-stain test to decide / Prompt exam and biopsy if symptoms
- *It depends on:* HPV type, able to attend a pelvic exam, past screening results, pregnancy, immune suppression, bleeding after sex
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCCP: self-collected HPV testing; ACS: cervical cancer screening
- *Documents:* [Self-collected vaginal specimens for human papillomavirus testing and guidance on screening…](https://doi.org/10.3322/caac.70041) (2026)
- <sub>`obstet-106`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cesarean problems</b> (6)</summary>

**Add heparin to compression stockings or pumps after a cesarean?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pumps and early walking alone / Add low-molecular-weight heparin in hospital / Heparin for six weeks after a past clot or high-risk disorder
- *It depends on:* past clot or clotting disorder, body mass index, blood loss or hysterectomy, infection, preeclampsia, bleeding risk and platelet count
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: thromboembolism in pregnancy; SMFM: thromboembolism prevention for cesarean
- <sub>`obstet-107`, checked by an AI acting as a specialist</sub>

**Add azithromycin to the usual antibiotic before this cesarean?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cefazolin plus azithromycin / Cefazolin alone / Clindamycin plus gentamicin for severe allergy / Extend current treatment to cover surgery
- *It depends on:* in labor, membranes broken, penicillin or cefazolin allergy, body weight, heart rhythm risk, antibiotics already running for infection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: prophylactic antibiotics in labor and delivery
- *Documents:* [ACOG Practice Bulletin No. 199: Use of Prophylactic Antibiotics in Labor and Delivery](https://doi.org/10.1097/aog.0000000000002833) (2018)
- <sub>`obstet-108`, checked by an AI acting as a specialist</sub>

**How to free a head wedged deep in the pelvis at a full-dilation cesarean?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Push the head up from below / Deliver feet first through the incision / Relax the uterus with a drug and widen the incision / Raise the head with a balloon device placed beforehand
- *It depends on:* head station and position, fetal heart rate, tightness of the uterus, assistant present, failed vacuum or forceps, incision site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`obstet-109`, checked by an AI acting as a specialist</sub>

**Skip the sponge and instrument count to start an emergency cesarean sooner, and X-ray later?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Do a fast count as the patient is prepared / Skip it and X-ray before leaving the room / Use tagged sponges with a scan
- *It depends on:* minutes available, fetal tracing, set packed and sealed, second nurse available, X-ray access, body size
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AORN: retained surgical items
- <sub>`obstet-364`, draft</sub>

**Give another antibiotic dose during this cesarean after heavy bleeding or a long operation?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Repeat the dose now / No repeat / Change to a treatment course
- *It depends on:* time since the first dose, drug used, measured blood loss, kidney function, body weight, infection already present
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: prophylactic antibiotics in labor and delivery
- *Documents:* [ACOG Practice Bulletin No. 199: Use of Prophylactic Antibiotics in Labor and Delivery](https://doi.org/10.1097/aog.0000000000002833) (2018)
- <sub>`obstet-365`, draft</sub>

**Take a patient back to surgery for falling blood pressure hours after a cesarean?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Return to the operating room now / Bedside ultrasound, then decide / CT and artery embolization if stable / Transfuse and correct clotting with close watch
- *It depends on:* pulse and pressure trend, hemoglobin drop, urine output, belly swelling or pain, vaginal bleeding and uterine tone, clotting tests
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: postpartum hemorrhage
- <sub>`obstet-110`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cesarean urgency</b> (1)</summary>

**Which cesarean goes first when two are ready and only one operating room is staffed?**

- *When:* Choose treatment · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* First patient now / Second patient now / Open a second room with the backup team
- *It depends on:* fetal tracing, maternal bleeding or instability, labor progress with a uterine scar, time since decision, second team availability
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: cesarean urgency and decision timing; Local policy
- <sub>`obstet-338`, draft</sub>

</details>

<details>
<summary><b>Cholestasis of pregnancy</b> (2)</summary>

**Deliver now or continue when bile acids are raised?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Deliver now / Continue and repeat bile acids weekly / Deliver at an agreed later week
- *It depends on:* highest bile acid level, weeks of pregnancy, previous stillbirth, twins, preeclampsia or diabetes, itch without raised bile acids
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SMFM: intrahepatic cholestasis of pregnancy; SOGC: intrahepatic cholestasis of pregnancy
- *Documents:* [Society for Maternal-Fetal Medicine Consult Series #53: Intrahepatic cholestasis of pregnancy:…](https://doi.org/10.1016/j.ajog.2020.11.002) (2021); [Guideline No. 452: Diagnosis and Management of Intrahepatic Cholestasis of Pregnancy](https://doi.org/10.1016/j.jogc.2024.102618) (2024); [Medically Indicated Late-Preterm and Early-Term Deliveries: ACOG Committee Opinion, Number 831](https://doi.org/10.1097/aog.0000000000004447) (2021)
- <sub>`obstet-111`, checked by an AI acting as a specialist</sub>

**Which treatment for itching from cholestasis of pregnancy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ursodiol / Ursodiol plus antihistamine and skin care / Rifampin added for resistant itch / Skin care alone
- *It depends on:* bile acid level, itch severity and sleep loss, liver tests, drugs tried, weeks of pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SMFM: intrahepatic cholestasis of pregnancy; AGA: pregnancy-related gastrointestinal disease
- *Documents:* [Society for Maternal-Fetal Medicine Consult Series #53: Intrahepatic cholestasis of pregnancy:…](https://doi.org/10.1016/j.ajog.2020.11.002) (2021); [AGA Clinical Practice Update on Pregnancy-Related Gastrointestinal and Liver Disease: Expert…](https://doi.org/10.1053/j.gastro.2024.06.014) (2024)
- <sub>`obstet-112`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Chronic hypertension</b> (2)</summary>

**Is a late rise in blood pressure superimposed preeclampsia, or worsening chronic hypertension?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Admit and treat as superimposed preeclampsia / Adjust drugs and repeat tests in days / Admit briefly for tests and fetal checks
- *It depends on:* blood pressure trend and drugs taken, new or rising urine protein, platelets and liver tests, creatinine, headache or vision change, fetal growth
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: chronic hypertension in pregnancy; ACOG: gestational hypertension and preeclampsia
- *Documents:* [ACOG Practice Bulletin No. 203: Chronic Hypertension in Pregnancy](https://doi.org/10.1097/aog.0000000000003020) (2019); [Gestational Hypertension and Preeclampsia: ACOG Practice Bulletin, Number 222](https://doi.org/10.1097/aog.0000000000003891) (2020)
- <sub>`obstet-113`, checked by an AI acting as a specialist</sub>

**Start medicine for mildly raised blood pressure before 20 weeks of pregnancy?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start labetalol or nifedipine / Continue safe pre-pregnancy drug / Switch an unsafe drug / Home monitoring only
- *It depends on:* blood pressure on repeat, home readings, diabetes or kidney disease, previous preeclampsia, current drug safety, fetal growth
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SMFM: chronic hypertension treatment in pregnancy; ACOG: chronic hypertension in pregnancy
- *Documents:* [ACOG Practice Bulletin No. 203: Chronic Hypertension in Pregnancy](https://doi.org/10.1097/aog.0000000000003020) (2019)
- <sub>`obstet-010`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Contraception</b> (14)</summary>

**Which contraceptive is safe with migraine, high blood pressure, smoking or a past clot?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Intrauterine device or implant / Progestin-only pill / Combined pill, patch or ring / Barrier method
- *It depends on:* migraine aura, blood pressure, clot history, smoking and age, days since birth, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: medical eligibility criteria for contraceptive use
- *Documents:* [ACOG Practice Bulletin No. 206 Summary: Use of Hormonal Contraception in Women With Coexisting…](https://doi.org/10.1097/aog.0000000000003073) (2019)
- *Also faced in:* [Primary care and prevention](primary-care-and-prevention.md)
- <sub>`obstet-011`, checked by an AI acting as a specialist</sub>

**What next when the strings of an intrauterine device cannot be seen?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Gentle string search in clinic / Pelvic ultrasound / Abdominal X-ray when ultrasound shows no device
- *It depends on:* pregnancy test, pain or bleeding, device ever seen on scan, time since insertion, wish to keep or remove it
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: selected practice recommendations for contraceptive use; ACOG: clinical challenges of long-acting reversible contraception
- *Documents:* [U.S. Selected Practice Recommendations for Contraceptive Use, 2024](https://doi.org/10.15585/mmwr.rr7303a1) (2024)
- <sub>`obstet-114`, checked by an AI acting as a specialist</sub>

**How to deal with an intrauterine device stuck in the womb wall or lying outside it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Removal in clinic with ultrasound guidance / Removal by hysteroscopy / Laparoscopic removal / Leave a working device that causes no symptoms
- *It depends on:* device position on imaging, copper or hormonal type, pain or bleeding, strings visible, pregnancy test, surgical risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: clinical challenges of long-acting reversible contraception
- <sub>`obstet-115`, checked by an AI acting as a specialist</sub>

**Place an intrauterine device or implant before leaving hospital after birth, or wait for the visit?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Device within minutes of placenta delivery / Implant before discharge / Device or implant at the postpartum visit / Another method or none by choice
- *It depends on:* womb infection or heavy bleeding, vaginal or cesarean birth, chance of returning, expulsion risk accepted, insurance cover, preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: long-acting reversible contraception access; CDC: medical eligibility criteria for contraceptive use
- *Documents:* [Increasing Access to Intrauterine Devices and Contraceptive Implants: ACOG Committee Statement…](https://doi.org/10.1097/aog.0000000000005127) (2023)
- <sub>`obstet-116`, checked by an AI acting as a specialist</sub>

**Remove both tubes, block them, or use another method for permanent contraception?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Removal of both tubes / Clipping, tying or sealing the tubes / Partner vasectomy / Long-acting reversible device
- *It depends on:* certainty of choice, age, surgical and anesthesia risk, cesarean planned, family ovarian cancer risk, consent form timing
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACOG: permanent contraception; SGO: opportunistic salpingectomy
- <sub>`obstet-117`, checked by an AI acting as a specialist</sub>

**Take the intrauterine device out when a pregnancy is found with it in place?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove it now by the strings / Leave it and teach warning signs / Treat an ectopic pregnancy first / Remove it while ending the pregnancy
- *It depends on:* pregnancy site on ultrasound, strings visible, weeks of pregnancy, wish to continue, fever or bleeding, device position
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: selected practice recommendations for contraceptive use; ACOG: clinical challenges of long-acting reversible contraception
- *Documents:* [U.S. Selected Practice Recommendations for Contraceptive Use, 2024](https://doi.org/10.15585/mmwr.rr7303a1) (2024)
- <sub>`obstet-118`, checked by an AI acting as a specialist</sub>

**Which contraceptive for a patient who has had breast cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Copper intrauterine device / Barrier method / Tube removal or partner vasectomy / Hormonal device only years after cure, with oncology agreement
- *It depends on:* hormone receptor status, years since treatment, tamoxifen use, heavy bleeding, finished childbearing, partner options
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: medical eligibility criteria for contraceptive use; ACOG: gynecologic issues after breast cancer
- *Documents:* [U.S. Medical Eligibility Criteria for Contraceptive Use, 2024](https://www.cdc.gov/mmwr/volumes/73/rr/rr7304a1.htm) (2024)
- <sub>`obstet-119`, checked by an AI acting as a specialist</sub>

**Which emergency contraception after unprotected sex in the past five days?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Copper or hormonal intrauterine device / Ulipristal pill / Levonorgestrel pill
- *It depends on:* hours since sex, body weight, likely ovulation day, hormone use in past week, pregnancy test, same-day device insertion available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: selected practice recommendations for contraceptive use; ACOG: emergency contraception
- *Documents:* [U.S. Selected Practice Recommendations for Contraceptive Use, 2024](https://doi.org/10.15585/mmwr.rr7303a1) (2024)
- <sub>`obstet-120`, checked by an AI acting as a specialist</sub>

**Which pain relief for placing an intrauterine device?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Local anesthetic gel, spray or cervical block / Anti-inflammatory tablet only / Sedation or anesthesia / Misoprostol after a failed attempt
- *It depends on:* past painful or failed insertion, no vaginal birth, anxiety or trauma history, chronic pelvic pain, drug allergy, sedation available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: selected practice recommendations for contraceptive use; ACOG: pain management for in-office uterine and cervical procedures
- *Documents:* [U.S. Selected Practice Recommendations for Contraceptive Use, 2024](https://doi.org/10.15585/mmwr.rr7303a1) (2024)
- <sub>`obstet-121`, checked by an AI acting as a specialist</sub>

**Place the intrauterine device today when pregnancy can't be fully ruled out?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Place it today / Start a bridge method and retest / Use a copper device as emergency contraception
- *It depends on:* days since last period, unprotected sex and when, urine test, method used now, recent birth or breastfeeding, type of device
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: selected practice recommendations for contraceptive use
- *Documents:* [U.S. Selected Practice Recommendations for Contraceptive Use, 2024](https://doi.org/10.15585/mmwr.rr7303a1) (2024)
- <sub>`obstet-375`, draft</sub>

**Give the contraceptive injection today when the patient comes back late?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Give it today / Give it with backup method and later retest / Switch method
- *It depends on:* weeks since last injection, unprotected sex since, pregnancy test, bone or meningioma risk, wish to change method
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: selected practice recommendations for contraceptive use
- *Documents:* [U.S. Selected Practice Recommendations for Contraceptive Use, 2024](https://doi.org/10.15585/mmwr.rr7303a1) (2024)
- <sub>`obstet-376`, draft</sub>

**Add emergency contraception after missed contraceptive pills?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Restart pills with condoms for a week / Skip the hormone-free days / Add emergency contraception / Pregnancy test and change method
- *It depends on:* pill type, number of pills missed, week of pack, unprotected sex in past five days, vomiting, interacting drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: selected practice recommendations for contraceptive use
- *Documents:* [U.S. Selected Practice Recommendations for Contraceptive Use, 2024](https://doi.org/10.15585/mmwr.rr7303a1) (2024)
- <sub>`obstet-122`, checked by an AI acting as a specialist</sub>

**Keep using the contraceptive injection despite bone loss or meningioma concerns?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue / Switch to another method / Stop and get brain imaging
- *It depends on:* years of use, bone risk factors, known or past meningioma, new headache or vision change, other options, preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: medroxyprogesterone acetate injection label; CDC: medical eligibility criteria for contraceptive use
- *Documents:* [U.S. Medical Eligibility Criteria for Contraceptive Use, 2024](https://www.cdc.gov/mmwr/volumes/73/rr/rr7304a1.htm) (2024)
- <sub>`obstet-012`, checked by an AI acting as a specialist</sub>

**Take out an intrauterine device at its labeled end date, or leave it longer?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Replace now / Leave in for evidence-based extended use / Remove and stop
- *It depends on:* type of device, age, years in place, wish for pregnancy, bleeding control use, need for womb lining protection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Society of Family Planning: extended use of long-acting contraception
- <sub>`obstet-377`, draft</sub>

</details>

<details>
<summary><b>Cord prolapse and uterine rupture</b> (2)</summary>

**Cesarean or assisted vaginal birth when the cord has slipped below the baby's head?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lift the head by hand and do immediate cesarean / Vacuum or forceps when fully dilated and quicker / Lift the head and fill the bladder during transfer / Vaginal birth without cesarean when the baby has died
- *It depends on:* cervix dilation, head station, fetal heartbeat present, weeks of pregnancy, minutes to operating room, cord pulse
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`obstet-124`, checked by an AI acting as a specialist</sub>

**Operate at once for a sudden fetal heart drop in labor after a past cesarean?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Immediate open surgery for suspected rupture / Vacuum or forceps if the head is low, then check the uterus / Stop oxytocin and turn the patient while the room is readied
- *It depends on:* length and depth of the heart rate drop, pain between contractions, vaginal bleeding, loss of head station, mother's pulse and pressure, cervix dilation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: vaginal birth after cesarean
- *Documents:* [ACOG Practice Bulletin No. 205: Vaginal Birth After Cesarean Delivery](https://doi.org/10.1097/aog.0000000000003078) (2019)
- <sub>`obstet-126`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Discharge after cesarean</b> (1)</summary>

**Does this patient meet the rules to go home the day after a cesarean?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Go home today with early follow-up / Stay one more night / Mother discharged but rooming with the baby
- *It depends on:* blood pressure, bleeding and hemoglobin, pain on tablets, walking and passing urine, baby ready, help at home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SOAP: enhanced recovery after cesarean; AAP: hospital stay for healthy term newborns
- <sub>`obstet-369`, draft</sub>

</details>

<details>
<summary><b>Early loss of ovarian function</b> (3)</summary>

**Which cause tests for ovarian failure before age 40?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Chromosome and fragile X tests plus adrenal and thyroid antibodies / Add a wider gene panel / No cause tests after known surgery or chemotherapy
- *It depends on:* age at onset, height and heart findings, family intellectual disability or early menopause, autoimmune disease, past cancer treatment, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASRM: premature ovarian insufficiency; ACOG: primary ovarian insufficiency in young women
- *Documents:* [Evidence-based guideline: Premature Ovarian Insufficiency](https://doi.org/10.1016/j.fertnstert.2024.11.007) (2025)
- <sub>`obstet-127`, checked by an AI acting as a specialist</sub>

**Diagnose early ovarian failure on one raised hormone test, or test again?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Diagnose and start care / Repeat the test in weeks / Add an ovarian reserve blood test / Stop hormones, then test
- *It depends on:* age under 40, months without regular periods, hormone contraceptive use, pregnancy test, chemotherapy or surgery, first result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASRM: premature ovarian insufficiency
- *Documents:* [Evidence-based guideline: Premature Ovarian Insufficiency](https://doi.org/10.1016/j.fertnstert.2024.11.007) (2025)
- <sub>`obstet-128`, checked by an AI acting as a specialist</sub>

**Which hormone replacement for ovarian failure before 40, and until what age?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Skin estrogen with a progestogen to usual menopause age / Combined pill taken without breaks / Tablet estrogen with a progestogen / Nonhormonal care after hormone-sensitive cancer
- *It depends on:* contraception need, clot risk, bone density, breast cancer or BRCA, uterus present, Turner syndrome or high blood pressure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASRM: premature ovarian insufficiency; ACOG: hormone therapy in primary ovarian insufficiency
- *Documents:* [Evidence-based guideline: Premature Ovarian Insufficiency](https://doi.org/10.1016/j.fertnstert.2024.11.007) (2025)
- <sub>`obstet-129`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Ectopic pregnancy</b> (8)</summary>

**Bring in a newly pregnant caller tonight for one-sided pain and light bleeding?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency department now / Early pregnancy clinic next morning / Home care if a scan already shows a uterine pregnancy
- *It depends on:* pain severity, fainting or shoulder pain, prior ectopic or tubal surgery, intrauterine device, earlier scan result, distance from hospital
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: tubal ectopic pregnancy; ACEP: early pregnancy complaints
- <sub>`obstet-013`, checked by an AI acting as a specialist</sub>

**Go straight to surgery for suspected ruptured ectopic pregnancy when blood pressure is falling?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgery now with blood running / Bedside ultrasound while the operating room is readied / Transfer at once with blood running when no surgeon is on site
- *It depends on:* pulse and blood pressure, positive pregnancy test, free fluid on bedside ultrasound, fainting or shoulder pain, earlier scan showing a uterine pregnancy, surgeon and blood on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: tubal ectopic pregnancy; ACEP: early pregnancy complaints
- <sub>`obstet-324`, draft</sub>

**What next when the pregnancy test is positive but ultrasound shows no pregnancy anywhere?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat hCG in two days, with ultrasound / Uterine aspiration to locate it / Start abortion care with hCG follow-up if unwanted / Laparoscopy if unstable
- *It depends on:* hCG level and trend, pain, bleeding, fluid in pelvis, progesterone level, whether pregnancy is wanted
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACOG: tubal ectopic pregnancy; Society of Family Planning: undesired pregnancy of unknown location
- *Documents:* [Society of Family Planning Clinical Recommendation: Management of undesired pregnancy of…](https://doi.org/10.1016/j.contraception.2025.110865) (2025)
- <sub>`obstet-014`, checked by an AI acting as a specialist</sub>

**Drugs or surgery for a pregnancy in the uterine corner or the cervix?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Methotrexate by vein or muscle, with or without injection into the sac / Laparoscopic removal of a corner pregnancy / Suction with a balloon ready for a cervical pregnancy / Embolization, then evacuation
- *It depends on:* exact site, heartbeat, hCG level, bleeding or shock, wall thickness, wish for future pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SOGC: tubal and nontubal ectopic pregnancy
- <sub>`obstet-130`, checked by an AI acting as a specialist</sub>

**Remove the tube or open and save it at surgery for a tubal pregnancy?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove the tube / Open the tube and check hCG weekly after / Remove both tubes if childbearing is complete
- *It depends on:* other tube healthy, childbearing wish, bleeding control, tube damage, earlier ectopic in same tube, access to IVF
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: tubal ectopic pregnancy; SOGC: tubal and nontubal ectopic pregnancy
- *Documents:* [Diagnosis and Management of Ectopic Pregnancy: A Comparative Review of Major National…](https://doi.org/10.1097/ogx.0000000000000832) (2020)
- <sub>`obstet-131`, checked by an AI acting as a specialist</sub>

**Treat a stable ectopic pregnancy with methotrexate or surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Methotrexate / Laparoscopic surgery / Watchful waiting with falling hCG
- *It depends on:* hCG level, fetal heartbeat, mass size, pain or pelvic blood, kidney and liver tests, ability to return
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACOG: tubal ectopic pregnancy; ASRM: medical treatment of ectopic pregnancy
- *Documents:* [Diagnosis and Management of Ectopic Pregnancy: A Comparative Review of Major National…](https://doi.org/10.1097/ogx.0000000000000832) (2020)
- <sub>`obstet-015`, checked by an AI acting as a specialist</sub>

**Which treatment for a pregnancy growing in a cesarean scar?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Suction under ultrasound with balloon ready / Surgical removal and scar repair / Methotrexate injected into the sac / Continue after counseling, with accreta care
- *It depends on:* weeks of pregnancy, heartbeat, muscle thickness to bladder, bleeding, childbearing wish, surgical and embolization skill
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SMFM: cesarean scar ectopic pregnancy
- *Documents:* [Society for Maternal-Fetal Medicine Consult Series #63: Cesarean scar ectopic pregnancy](https://doi.org/10.1016/j.ajog.2022.06.024) (2022)
- <sub>`obstet-132`, checked by an AI acting as a specialist</sub>

**Second methotrexate dose, wait or surgery when hormone levels fall too little or pain returns?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat ultrasound and blood count, continue to watch / Second methotrexate dose / Laparoscopy now
- *It depends on:* hCG change between day 4 and 7, pulse and blood pressure, blood in pelvis on scan, pain severity, blood count and liver tests, distance from hospital
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: tubal ectopic pregnancy; SOGC: tubal and nontubal ectopic pregnancy
- *Documents:* [Diagnosis and Management of Ectopic Pregnancy: A Comparative Review of Major National…](https://doi.org/10.1097/ogx.0000000000000832) (2020)
- <sub>`obstet-133`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Endometrial cancer</b> (6)</summary>

**Map sentinel nodes, remove all pelvic nodes or leave nodes alone in endometrial cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Sentinel node mapping / Full removal on any side that does not map / No node surgery / Remove enlarged nodes only
- *It depends on:* tumor grade and cell type, depth on imaging, enlarged nodes, dye mapped both sides, frailty, molecular class
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SGO: endometrial cancer
- *Documents:* [Endometrial cancer: A Society of Gynecologic Oncology evidence-based review and…](https://doi.org/10.1016/j.ygyno.2026.04.004) (2026)
- <sub>`obstet-134`, checked by an AI acting as a specialist</sub>

**Offer hormone treatment instead of hysterectomy to a patient with early endometrial cancer who wants a child?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hormone device with or without oral progestin, resample every three to six months / Hysterectomy, keep ovaries / Hysterectomy with ovaries removed
- *It depends on:* tumor grade, muscle invasion on MRI, molecular class, Lynch syndrome, weight, readiness for repeat sampling
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SGO: endometrial cancer; NCCN: uterine neoplasms
- *Documents:* [Endometrial cancer: A Society of Gynecologic Oncology evidence-based review and…](https://doi.org/10.1016/j.ygyno.2026.05.006) (2026)
- *Also faced in:* [Oncology](oncology.md)
- <sub>`obstet-135`, checked by an AI acting as a specialist</sub>

**What next when a uterine sarcoma is found by chance after fibroid surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Complete hysterectomy at a sarcoma center / Re-explore if morcellated / Imaging follow-up only / Hormone or chemotherapy if spread
- *It depends on:* sarcoma type and grade, whether tissue was morcellated, uterus or cervix left, chest and abdomen CT, hormone receptors, childbearing wish
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: uterine neoplasms
- *Also faced in:* [Oncology](oncology.md)
- <sub>`obstet-136`, checked by an AI acting as a specialist</sub>

**What to do when standard surgery is too risky for a patient with early endometrial cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Robotic or vaginal surgery at an expert center / Hormone-releasing device / Radiation to the uterus / Weight-loss treatment, then surgery
- *It depends on:* heart and lung risk, body mass index, grade, depth on imaging, bleeding, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SGO/SAGES: obesity treatment in endometrial cancer; ABS: brachytherapy for inoperable endometrial cancer
- *Documents:* [The role of metabolic and bariatric surgery for obesity management in endometrial…](https://doi.org/10.1016/j.ygyno.2026.07.016) (2026)
- *Also faced in:* [Oncology](oncology.md)
- <sub>`obstet-137`, checked by an AI acting as a specialist</sub>

**Which treatment when endometrial cancer returns?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Radiation or surgery for one pelvic site / Platinum chemotherapy with immunotherapy if not given before / Immunotherapy with or without lenvatinib after chemotherapy / Trastuzumab deruxtecan if HER2-positive, or hormone treatment if slow-growing
- *It depends on:* single or many sites, earlier radiation, earlier immunotherapy, mismatch repair and HER2 status, hormone receptors and grade, blood pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SGO: endometrial cancer; FDA: lenvatinib label
- *Documents:* [Endometrial cancer: A Society of Gynecologic Oncology evidence-based review and…](https://doi.org/10.1016/j.ygyno.2026.05.006) (2026)
- <sub>`obstet-138`, checked by an AI acting as a specialist</sub>

**Hand follow-up of low-risk endometrial cancer to primary care, or keep specialist visits?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Shared plan with primary care and a fast route back / Regular gynecologic oncology visits / Patient-led follow-up with symptom teaching
- *It depends on:* stage, grade and molecular class, treatment given, years since treatment, ability to report bleeding, Lynch syndrome, primary care in place
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SGO: surveillance after gynecologic cancer
- <sub>`obstet-335`, draft</sub>

</details>

<details>
<summary><b>Endometrial hyperplasia</b> (2)</summary>

**Hysterectomy or hormone treatment for precancer of the womb lining?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hysterectomy / Hormone-releasing intrauterine device / Oral progestin / Hormone device plus weight-loss treatment, then surgery
- *It depends on:* abnormal cells on biopsy, childbearing wish, menopause status, weight and surgical risk, Lynch syndrome, ability to attend repeat sampling
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: endometrial intraepithelial neoplasia; SOGC: endometrial hyperplasia
- *Documents:* [The role of metabolic and bariatric surgery for obesity management in endometrial…](https://doi.org/10.1016/j.ygyno.2026.07.016) (2026); [Management of Endometrial Hyperplasia: A Comparative Review of Guidelines](https://doi.org/10.3390/cancers17193143) (2025)
- <sub>`obstet-139`, checked by an AI acting as a specialist</sub>

**What next when womb lining overgrowth persists on repeat biopsy after months of progestin?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue and resample in three to six months / Add or switch progestin / Hysterectomy
- *It depends on:* abnormal cells now or never, months treated, hormone device or tablets taken reliably, weight change, childbearing wish, surgical risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: endometrial intraepithelial neoplasia; SOGC: endometrial hyperplasia
- *Documents:* [Management of Endometrial Hyperplasia: A Comparative Review of Guidelines](https://doi.org/10.3390/cancers17193143) (2025)
- <sub>`obstet-140`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Endometriosis</b> (7)</summary>

**Which imaging for suspected deep endometriosis: routine scan, expert ultrasound or MRI?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Expert endometriosis ultrasound / Pelvic MRI / Routine pelvic ultrasound only
- *It depends on:* pain with bowel movement or urination, exam nodules, fixed uterus, expert sonographer available, planned surgery, age and virginal status
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: endometriosis diagnosis; SOGC: endometriosis diagnosis
- *Documents:* [Diagnosis of Endometriosis](https://doi.org/10.1097/aog.0000000000006181) (2026); [Guideline No. 449: Diagnosis and Impact of Endometriosis - A Canadian Guideline](https://doi.org/10.1016/j.jogc.2024.102450) (2024)
- <sub>`obstet-141`, checked by an AI acting as a specialist</sub>

**Treat suspected endometriosis without a laparoscopy to prove it?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Start hormonal treatment / Specialist ultrasound or MRI / Laparoscopy with biopsy
- *It depends on:* period pain pattern, pain with sex or bowel movements, exam nodules, ultrasound or MRI findings, pregnancy plans, failed treatments
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: endometriosis; SOGC: endometriosis
- *Documents:* [Diagnosis of Endometriosis](https://doi.org/10.1097/aog.0000000000006181) (2026); [Guideline No. 449: Diagnosis and Impact of Endometriosis - A Canadian Guideline](https://doi.org/10.1016/j.jogc.2024.102450) (2024)
- <sub>`obstet-016`, checked by an AI acting as a specialist</sub>

**Send endometriosis near the ureter or bowel to a specialist surgical team?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer for joint surgery at a specialist center / Drain the kidney urgently, then refer / Hormones with repeat kidney scans / Bowel surgery consult now for blockage
- *It depends on:* kidney swelling on ultrasound, bowel narrowing, cyclic rectal bleeding, creatinine, past surgery, distance to center
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SOGC: endometriosis management; ACR: endometriosis imaging
- *Documents:* [Guideline No. 468: Clinical Management of Endometriosis](https://doi.org/10.1016/j.jogc.2026.103382) (2026)
- <sub>`obstet-142`, checked by an AI acting as a specialist</sub>

**Operate for endometriosis pain, or keep going with drugs?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue or change hormones / Laparoscopic removal of disease / Pelvic pain team before any surgery
- *It depends on:* response to hormones, pregnancy wish, past operations, disease on imaging, ovarian reserve, central pain features
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SOGC: endometriosis management; ACOG: endometriosis
- *Documents:* [Guideline No. 468: Clinical Management of Endometriosis](https://doi.org/10.1016/j.jogc.2026.103382) (2026)
- <sub>`obstet-143`, checked by an AI acting as a specialist</sub>

**Remove an ovarian endometriosis cyst before IVF, or leave it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Go straight to IVF / Remove the cyst first / Drain or sclerose the cyst / Freeze eggs or embryos, then operate
- *It depends on:* cyst size, pain, ovarian reserve tests, one or both ovaries, past ovarian surgery, worrying features on ultrasound
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASRM: endometriosis and infertility
- <sub>`obstet-144`, checked by an AI acting as a specialist</sub>

**Step up to a hormone-blocking drug when first hormones fail for endometriosis pain?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Oral blocker with added hormones / Injected blocker with added hormones / Switch to another progestin / Laparoscopic surgery
- *It depends on:* months on current treatment, bone density, mood disorder, clot risk, pregnancy plans, other pain sources
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SOGC: endometriosis management; FDA: elagolix label
- *Documents:* [Guideline No. 468: Clinical Management of Endometriosis](https://doi.org/10.1016/j.jogc.2026.103382) (2026)
- <sub>`obstet-145`, checked by an AI acting as a specialist</sub>

**Which hormone treatment first for endometriosis pain when pregnancy is not wanted now?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Progestin tablets / Hormonal intrauterine device or implant / Continuous combined pill / Anti-inflammatory tablets alone
- *It depends on:* clot risk and migraine aura, contraception need, bowel or bladder pain, bone density, mood history, past hormone side effects
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SOGC: endometriosis management; ACOG: endometriosis
- *Documents:* [Guideline No. 468: Clinical Management of Endometriosis](https://doi.org/10.1016/j.jogc.2026.103382) (2026)
- <sub>`obstet-146`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Existing diabetes in pregnancy</b> (5)</summary>

**Deliver before 39 weeks when diabetes predates the pregnancy?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Deliver at 39 weeks / Deliver earlier in term or late preterm / Admit for control, then decide
- *It depends on:* glucose control, kidney or eye disease, high blood pressure, estimated weight, previous stillbirth, fetal testing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Endocrine Society: preexisting diabetes and pregnancy; ACOG: medically indicated late-preterm and early-term deliveries
- *Documents:* [Preexisting Diabetes and Pregnancy: An Endocrine Society and European Society of Endocrinology…](https://doi.org/10.1210/clinem/dgaf288) (2025); [Medically Indicated Late-Preterm and Early-Term Deliveries: ACOG Committee Opinion, Number 831](https://doi.org/10.1097/aog.0000000000004447) (2021)
- <sub>`obstet-147`, checked by an AI acting as a specialist</sub>

**Do an emergency cesarean for a poor fetal tracing during ketoacidosis?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Correct ketoacidosis first and reassess tracing / Emergency cesarean / Expedited birth once the mother is stable
- *It depends on:* acid and potassium levels, hours of treatment, weeks of pregnancy, tracing pattern, maternal stability, other cause such as bleeding
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: pregestational diabetes mellitus; ADA: diabetes in pregnancy
- <sub>`obstet-148`, checked by an AI acting as a specialist</sub>

**Use an automated insulin pump in pregnancy with type 1 diabetes?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Automated pump with pregnancy targets / Pump with manual settings and sensor / Injections with sensor
- *It depends on:* pump cleared for pregnancy or not, time in pregnancy glucose range, low glucose spells, past ketoacidosis, current method, training support
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: preexisting diabetes and pregnancy; ADA: diabetes in pregnancy
- *Documents:* [Preexisting Diabetes and Pregnancy: An Endocrine Society and European Society of Endocrinology…](https://doi.org/10.1210/clinem/dgaf288) (2025); [Closed-Loop Insulin Delivery in Type 1 Diabetes in Pregnancy: The CIRCUIT Randomized Clinical…](https://doi.org/10.1001/jama.2025.19578) (2025)
- <sub>`obstet-149`, checked by an AI acting as a specialist</sub>

**Cut insulin as soon as the placenta is delivered?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Restart below the pre-pregnancy dose / Stop insulin and check glucose in type 2 / Keep an infusion until eating
- *It depends on:* diabetes type, dose before pregnancy, current infusion rate, eating, breastfeeding, recent low glucose
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: diabetes in pregnancy; ACOG: pregestational diabetes mellitus
- *Documents:* [15. Management of Diabetes in Pregnancy: Standards of Care in Diabetes-2027](https://doi.org/10.2337/dc27-s015) (2027)
- *Also faced in:* [Endocrinology and diabetes](endocrinology-and-diabetes.md)
- <sub>`obstet-150`, checked by an AI acting as a specialist</sub>

**Raise insulin ahead of time when giving steroids for the baby?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Raise insulin on a set plan / Intravenous insulin with hourly checks / Withhold late preterm steroids
- *It depends on:* weeks of pregnancy, insulin dose or pump, current glucose, ketones, steroid timing, hospital glucose team
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: pregestational diabetes mellitus; SMFM: late preterm antenatal steroids
- *Documents:* [Society for Maternal-Fetal Medicine Consult Series #58: Use of antenatal corticosteroids for…](https://doi.org/10.1016/j.ajog.2021.07.023) (2021)
- <sub>`obstet-151`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Extremely preterm birth</b> (3)</summary>

**Monitor the baby and offer cesarean for distress at 22 to 24 weeks?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* No monitoring or cesarean for the baby / Monitor and offer cesarean / Monitor but plan vaginal birth only
- *It depends on:* exact weeks, estimated weight, parents' choice of active care, breech position, mother's health and future births, newborn unit level
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACOG/SMFM: periviable birth
- <sub>`obstet-152`, checked by an AI acting as a specialist</sub>

**Plan active newborn resuscitation or comfort care for birth at 22 to 23 weeks?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Active treatment / Comfort care / Trial of treatment with review / Transfer to a specialist center first
- *It depends on:* exact weeks, estimated weight, fetal sex, steroids given, single or twin, parental values
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACOG/SMFM: periviable birth; AAP: periviable birth
- <sub>`obstet-017`, checked by an AI acting as a specialist</sub>

**Wait before clamping the cord, milk it, or clamp at once in a very preterm birth?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Wait at least a minute while keeping warm / Clamp at once for bleeding or resuscitation / Milk the cord only in more mature preterm babies
- *It depends on:* weeks of pregnancy, breathing at birth, mother's bleeding, placenta intact, twins sharing a placenta, bedside resuscitation equipment
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: delayed umbilical cord clamping; AAP: neonatal resuscitation
- *Documents:* [ACOG Clinical Practice Update: An Update to Clinical Guidance for Delayed Umbilical Cord…](https://doi.org/10.1097/aog.0000000000006020) (2025); [Part 5: Neonatal Resuscitation: 2025 American Heart Association and American Academy of…](https://doi.org/10.1161/cir.0000000000001367) (2025)
- *Also faced in:* [Pediatrics and newborn care](pediatrics-and-newborn-care.md)
- <sub>`obstet-153`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Falls after epidural</b> (1)</summary>

**Let a patient walk to the bathroom alone after an epidural or a hard birth?**

- *When:* Monitor · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Walk alone / Walk with a nurse / Use a lift aid or commode / Stay in bed and recheck
- *It depends on:* leg strength test, feeling in the legs, blood loss, dizziness on sitting, magnesium or opioid given, past falls
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AWHONN: preventing falls in obstetric patients
- <sub>`obstet-368`, draft</sub>

</details>

<details>
<summary><b>Fetal genetic conditions</b> (3)</summary>

**Which test first for fetal chromosome conditions: maternal blood DNA, serum screen or amniocentesis?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Maternal blood cell-free DNA / First-trimester serum and ultrasound screen / Diagnostic testing / No testing
- *It depends on:* parental wishes, maternal age, previous affected child, ultrasound findings, twins, weeks of pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: screening for fetal chromosomal abnormalities; SMFM: cell-free DNA screening
- *Documents:* [Society for Maternal-Fetal Medicine Consult Series #74: Cell-free DNA screening for…](https://doi.org/10.1002/pmf2.70139) (2025); [Guideline No. 456: Prenatal Screening for Fetal Chromosomal Anomalies](https://doi.org/10.1016/j.jogc.2024.102694) (2024)
- <sub>`obstet-018`, checked by an AI acting as a specialist</sub>

**Do placental sampling now or wait for amniocentesis to diagnose a fetal genetic condition?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Placental sampling now / Amniocentesis from 15 weeks / No invasive test, examine the newborn
- *It depends on:* weeks of pregnancy, condition suspected, placenta position, single baby or twins, blood-borne infection, state law time limits
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: prenatal diagnostic testing
- *Documents:* [Practice Bulletin No. 162: Prenatal Diagnostic Testing for Genetic Disorders](https://doi.org/10.1097/aog.0000000000001405) (2016)
- <sub>`obstet-154`, checked by an AI acting as a specialist</sub>

**Which next step when the fetal DNA blood test gives no result?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Detailed ultrasound plus offer of diagnostic testing / Repeat the blood test / Serum and ultrasound screening / Stop testing by choice
- *It depends on:* laboratory reason, fetal DNA fraction, weeks of pregnancy, body mass index, ultrasound findings, parental wishes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SMFM: cell-free DNA screening; ACOG: screening for fetal chromosomal abnormalities
- *Documents:* [Society for Maternal-Fetal Medicine Consult Series #74: Cell-free DNA screening for…](https://doi.org/10.1002/pmf2.70139) (2025)
- <sub>`obstet-155`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Fetal growth restriction</b> (5)</summary>

**Prescribe aspirin or heparin in a pregnancy that follows a growth-restricted baby?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Aspirin when preeclampsia risk factors exist / Growth scans without drugs / Heparin plus aspirin for antiphospholipid syndrome
- *It depends on:* preeclampsia risk factors, antiphospholipid antibodies, placental pathology, weeks at earlier delivery, bleeding risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SMFM: fetal growth restriction; SOGC: fetal growth restriction
- *Documents:* [Society for Maternal-Fetal Medicine Consult Series #52: Diagnosis and management of fetal…](https://doi.org/10.1016/j.ajog.2020.05.010) (2020); [Guideline No. 442: Fetal Growth Restriction: Screening, Diagnosis, and Management in Singleton…](https://doi.org/10.1016/j.jogc.2023.05.022) (2023)
- <sub>`obstet-156`, checked by an AI acting as a specialist</sub>

**Offer amniocentesis when growth restriction appears before 32 weeks?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Amniocentesis with microarray and cytomegalovirus test / Detailed scan and surveillance alone / Genetic counseling before deciding
- *It depends on:* weeks at onset, fetal anomaly, extra fluid, Doppler result, preeclampsia signs, parental wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SMFM: fetal growth restriction
- *Documents:* [Society for Maternal-Fetal Medicine Consult Series #52: Diagnosis and management of fetal…](https://doi.org/10.1016/j.ajog.2020.05.010) (2020)
- <sub>`obstet-157`, checked by an AI acting as a specialist</sub>

**Treat a baby below the tenth centile as growth-restricted or as small and healthy?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Start growth-restriction surveillance / Repeat growth and Doppler in two to three weeks / Correct the dates and return to routine care
- *It depends on:* weight and abdomen centiles, umbilical artery Doppler, certainty of dates, growth since last scan, parental size, blood pressure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SMFM: fetal growth restriction; SOGC: fetal growth restriction
- *Documents:* [Society for Maternal-Fetal Medicine Consult Series #52: Diagnosis and management of fetal…](https://doi.org/10.1016/j.ajog.2020.05.010) (2020); [Guideline No. 442: Fetal Growth Restriction: Screening, Diagnosis, and Management in Singleton…](https://doi.org/10.1016/j.jogc.2023.05.022) (2023)
- <sub>`obstet-158`, checked by an AI acting as a specialist</sub>

**Deliver a growth-restricted baby now, or continue with closer testing?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Deliver now / Admit for daily testing / Outpatient testing once or twice weekly
- *It depends on:* estimated weight centile, umbilical artery Doppler, weeks of pregnancy, heart rate testing, fluid level, preeclampsia
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SMFM: fetal growth restriction; ACOG: fetal growth restriction
- *Documents:* [Society for Maternal-Fetal Medicine Consult Series #52: Diagnosis and management of fetal…](https://doi.org/10.1016/j.ajog.2020.05.010) (2020); [Medically Indicated Late-Preterm and Early-Term Deliveries: ACOG Committee Opinion, Number 831](https://doi.org/10.1097/aog.0000000000004447) (2021); [Guideline No. 442: Fetal Growth Restriction: Screening, Diagnosis, and Management in Singleton…](https://doi.org/10.1016/j.jogc.2023.05.022) (2023)
- <sub>`obstet-019`, checked by an AI acting as a specialist</sub>

**Induce labor or go straight to cesarean for a growth-restricted baby?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Induce with continuous monitoring / Planned cesarean / Contraction stress test, then decide
- *It depends on:* umbilical end-diastolic flow, weeks of pregnancy, fetal heart tracing, cervix readiness, estimated weight, previous cesarean
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SMFM: fetal growth restriction
- *Documents:* [Society for Maternal-Fetal Medicine Consult Series #52: Diagnosis and management of fetal…](https://doi.org/10.1016/j.ajog.2020.05.010) (2020)
- <sub>`obstet-159`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Fetal heart defects</b> (5)</summary>

**Order a fetal echocardiogram for risk factors alone when the anatomy scan looks normal?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Fetal echocardiogram / Rely on the detailed anatomy scan / Heart scan after birth
- *It depends on:* diabetes before pregnancy, parent or sibling heart defect, IVF, shared placenta, drug exposure, quality of heart views
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: diagnosis and treatment of fetal cardiac disease; SMFM: pregnancies from in vitro fertilization
- *Documents:* [Diagnosis and treatment of fetal cardiac disease: a scientific statement from the American…](https://doi.org/10.1161/01.cir.0000437597.44550.5d) (2014); [Society for Maternal-Fetal Medicine Consult Series #60: Management of pregnancies resulting…](https://doi.org/10.1016/j.ajog.2021.11.001) (2022)
- <sub>`obstet-160`, checked by an AI acting as a specialist</sub>

**Is this fetal heart view on the anatomy scan suspicious enough for a fetal echocardiogram?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Fetal echocardiogram referral / Repeat views at a second visit / Report as normal
- *It depends on:* four-chamber and outflow views, image quality, maternal diabetes, family heart defect, weeks of pregnancy, other fetal findings
- *AI:* ● recommends. Today: authorized product, such as Fetal EchoScan
- *Guidance to check:* AIUM: fetal echocardiography; AHA: diagnosis and treatment of fetal cardiac disease
- *Documents:* [Diagnosis and treatment of fetal cardiac disease: a scientific statement from the American…](https://doi.org/10.1161/01.cir.0000437597.44550.5d) (2014)
- <sub>`obstet-020`, checked by an AI acting as a specialist</sub>

**Plan birth at a heart center when the fetus has a heart defect?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Birth at a heart center / Local birth with planned transfer / Birth with a rescue team in the room
- *It depends on:* defect type, need for prostaglandin, narrowed atrial opening, other anomalies, distance to center, parental goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: diagnosis and treatment of fetal cardiac disease
- *Documents:* [Diagnosis and treatment of fetal cardiac disease: a scientific statement from the American…](https://doi.org/10.1161/01.cir.0000437597.44550.5d) (2014)
- *Also faced in:* [Pediatrics and newborn care](pediatrics-and-newborn-care.md)
- <sub>`obstet-163`, checked by an AI acting as a specialist</sub>

**Give the mother steroids for fetal heart block linked to anti-Ro antibodies?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Serial scans without steroids / Steroids after specialist counseling / Deliver at a pacing center
- *It depends on:* degree of block, fetal heart rate, hydrops or weak heart, weeks of pregnancy, maternal diabetes, infection risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SMFM: systemic lupus erythematosus in pregnancy; AHA: fetal and neonatal arrhythmias
- *Documents:* [Society for Maternal-Fetal Medicine Consult Series #64: Systemic lupus erythematosus in…](https://doi.org/10.1016/j.ajog.2022.09.001) (2023); [Pharmacological Management of Cardiac Arrhythmias in the Fetal and Neonatal Periods: A…](https://doi.org/10.1161/cir.0000000000001206) (2024)
- <sub>`obstet-161`, checked by an AI acting as a specialist</sub>

**Treat the mother with rhythm drugs or deliver for a lasting fast fetal heartbeat?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Rhythm drug through the mother / Deliver and treat the newborn / Watch closely when episodes are brief
- *It depends on:* weeks of pregnancy, fetal hydrops, rhythm type, share of time in fast rhythm, maternal ECG, maternal kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: fetal and neonatal arrhythmias
- *Documents:* [Pharmacological Management of Cardiac Arrhythmias in the Fetal and Neonatal Periods: A…](https://doi.org/10.1161/cir.0000000000001206) (2024)
- *Also faced in:* [Pediatrics and newborn care](pediatrics-and-newborn-care.md)
- <sub>`obstet-162`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Fetal monitoring before labor</b> (2)</summary>

**Which step next when a nonstress test is not reactive?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Extend the tracing / Do a biophysical profile / Move to the labor unit for continuous monitoring
- *It depends on:* weeks of pregnancy, length of tracing so far, drugs given to the mother, decelerations, reason for testing, baby's movement
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: antepartum fetal surveillance
- <sub>`obstet-350`, draft</sub>

**Do fetal testing weekly, twice weekly or daily for this high-risk pregnancy?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Weekly / Twice weekly / Daily or in hospital / Stop testing and plan birth
- *It depends on:* reason for testing, weeks of pregnancy, growth trend, fluid level, blood flow studies, change in the mother's condition
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: outpatient antenatal fetal surveillance
- *Documents:* [Indications for Outpatient Antenatal Fetal Surveillance: ACOG Committee Opinion, Number 828](https://doi.org/10.1097/AOG.0000000000004407) (2021)
- <sub>`obstet-349`, draft</sub>

</details>

<details>
<summary><b>Fetal monitoring in labor</b> (3)</summary>

**Is the monitor tracing the baby's heart rate or the mother's?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Compare with a pulse oximeter on the mother / Confirm with ultrasound / Place a scalp electrode if safe
- *It depends on:* mother's pulse, sudden change in baseline, rises with pushing, signal gaps, twins, position of the sensor
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AWHONN: fetal heart monitoring
- <sub>`obstet-358`, draft</sub>

**Run fluid into the womb for repeated cord-type heart rate dips?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Start the fluid infusion / Change position and reassess / Prepare for operative birth
- *It depends on:* pattern and depth of dips, waters broken, dilation, bleeding, uterine scar, response to position change
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: intrapartum fetal heart rate monitoring
- *Documents:* [ACOG Clinical Practice Guideline No. 10:Intrapartum Fetal Heart Rate Monitoring:…](https://doi.org/10.1097/aog.0000000000006049) (2025)
- <sub>`obstet-359`, draft</sub>

**Go up the chain of command when nurse and physician disagree about a fetal tracing?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Ask for bedside review now / Call the charge nurse and second obstetrician / Call the chief on duty
- *It depends on:* what each sees in the tracing, how long it has lasted, steps tried, physician at the bedside or not, pace of labor
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AWHONN: fetal heart monitoring; Joint Commission: preventing infant death during delivery
- <sub>`obstet-360`, draft</sub>

</details>

<details>
<summary><b>Fetal structural defects</b> (6)</summary>

**Add fetal MRI to the workup when the fetal brain ventricles look wide?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Expert brain scan, amniocentesis and infection tests / Same workup plus fetal MRI / Repeat scan alone when tests are declined
- *It depends on:* ventricle width, one or both sides, other brain findings, weeks of pregnancy, brain ultrasound expertise, parental plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SMFM: mild fetal ventriculomegaly
- *Documents:* [Mild fetal ventriculomegaly: diagnosis, evaluation, and management](https://doi.org/10.1016/j.ajog.2018.04.039) (2018)
- <sub>`obstet-164`, checked by an AI acting as a specialist</sub>

**Act on a single soft marker at the anatomy scan?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* No further workup / Offer fetal DNA blood test / Tests for infection and cystic fibrosis / Discuss amniocentesis
- *It depends on:* marker type, earlier screening test and result, other scan findings, fetal growth, infection exposure, parental wishes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SMFM: isolated soft ultrasound markers
- *Documents:* [Society for Maternal-Fetal Medicine Consult Series #57: Evaluation and management of isolated…](https://doi.org/10.1016/j.ajog.2021.06.079) (2021)
- <sub>`obstet-165`, checked by an AI acting as a specialist</sub>

**Is an unusual finding on routine fetal ultrasound real enough for a specialist scan?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Detailed specialist ultrasound / Repeat routine scan / Report as normal
- *It depends on:* structure involved, views obtained, image quality, maternal body size, screening results, weeks of pregnancy
- *AI:* ● recommends. Today: authorized product, such as Sonio Suspect
- *Guidance to check:* AIUM: standard obstetric ultrasound; ACOG: ultrasound in pregnancy
- <sub>`obstet-021`, checked by an AI acting as a specialist</sub>

**End the pregnancy or deliver now when a mother becomes ill with fetal hydrops?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Deliver now / End the pregnancy / Treat the fetal cause under close inpatient watch
- *It depends on:* blood pressure, oxygen level and lung fluid, weeks of pregnancy, treatable fetal cause, fetal condition, patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SMFM: nonimmune hydrops fetalis
- *Documents:* [Society for Maternal-Fetal Medicine Consult Series #75: Evaluation and management of…](https://doi.org/10.1002/pmf2.70208) (2026)
- <sub>`obstet-166`, checked by an AI acting as a specialist</sub>

**Refer for balloon treatment before birth in severe diaphragmatic hernia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fetal center assessment for balloon placement / Expectant care and birth at a center with heart-lung bypass / Comfort care at birth / End the pregnancy
- *It depends on:* lung-to-head ratio, side of hernia, liver position, other anomalies, weeks of pregnancy, ability to live near the center
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* North American Fetal Therapy Network: diaphragmatic hernia balloon treatment
- *Documents:* [Fetoscopic Endoluminal Tracheal Occlusion for Severe, Left-Sided Congenital Diaphragmatic…](https://doi.org/10.1097/aog.0000000000005491) (2024)
- <sub>`obstet-167`, checked by an AI acting as a specialist</sub>

**Refer for repair before birth when the fetus has open spina bifida?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fetal center assessment for prenatal repair / Repair after birth with planned cesarean / End the pregnancy
- *It depends on:* weeks of pregnancy, level of the defect, hindbrain herniation on MRI, other anomalies or abnormal chromosomes, past uterine surgery and body mass index, ability to stay near the center
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: maternal-fetal surgery for myelomeningocele; SOGC: neural tube defects
- *Documents:* [Guideline No. 410: Prevention, Screening, Diagnosis, and Pregnancy Management for Fetal Neural…](https://doi.org/10.1016/j.jogc.2020.11.003) (2021); [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guideline on the…](https://doi.org/10.1093/neuros/nyz262) (2019)
- *Also faced in:* [Neurosurgery and spine](neurosurgery-and-spine.md)
- <sub>`obstet-168`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Gestational diabetes</b> (7)</summary>

**Test for diabetes at the first visit or wait until 24 to 28 weeks?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Test for existing diabetes now / Wait until 24 to 28 weeks / Early glucose drink test
- *It depends on:* body mass index, past gestational diabetes, A1c or fasting glucose, previous large baby, family history, polycystic ovaries
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: gestational and pregestational diabetes screening; USPSTF: gestational diabetes screening
- *Documents:* [ACOG Clinical Practice Update: Screening for Gestational and Pregestational Diabetes in…](https://doi.org/10.1097/aog.0000000000005612) (2024); [Screening for Gestational Diabetes: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2021.11922) (2021)
- <sub>`obstet-169`, checked by an AI acting as a specialist</sub>

**Which test to use for gestational diabetes at 24 to 28 weeks?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Two-step glucose drink test / One-step glucose drink test / A week of home glucose checks
- *It depends on:* weight-loss surgery, vomiting after the drink, weeks of pregnancy, ability to return fasting, clinic protocol, earlier high glucose
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: gestational and pregestational diabetes screening; ADA: diabetes in pregnancy
- *Documents:* [ACOG Clinical Practice Update: Screening for Gestational and Pregestational Diabetes in…](https://doi.org/10.1097/aog.0000000000005612) (2024)
- <sub>`obstet-170`, checked by an AI acting as a specialist</sub>

**Induce now or await labor at term with gestational diabetes?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Await labor with testing / Induce at 39 weeks / Induce earlier for poor control
- *It depends on:* diet or drug treatment, glucose control, weeks of pregnancy, estimated weight, high blood pressure, cervix readiness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: medically indicated late-preterm and early-term deliveries; SOGC: diabetes in pregnancy
- *Documents:* [Medically Indicated Late-Preterm and Early-Term Deliveries: ACOG Committee Opinion, Number 831](https://doi.org/10.1097/aog.0000000000004447) (2021); [Guideline No. 393-Diabetes in Pregnancy](https://doi.org/10.1016/j.jogc.2019.03.008) (2019)
- <sub>`obstet-171`, checked by an AI acting as a specialist</sub>

**Offer cesarean for a suspected large baby when the mother has diabetes?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Planned cesarean / Induce labor / Await labor
- *It depends on:* estimated weight, scan error range, glucose control, past shoulder dystocia, previous vaginal births, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: macrosomia
- *Documents:* [Macrosomia: ACOG Practice Bulletin, Number 216](https://doi.org/10.1097/aog.0000000000003606) (2020)
- <sub>`obstet-172`, checked by an AI acting as a specialist</sub>

**Start insulin or metformin when diet has not controlled gestational diabetes?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Insulin / Metformin / Glyburide when insulin and metformin are unsuitable / Continue diet with closer glucose checks
- *It depends on:* fasting and post-meal glucose log, weeks of pregnancy, fetal abdominal size, patient preference, kidney function, hypoglycemia risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: gestational diabetes mellitus; SMFM: drug treatment of gestational diabetes
- *Documents:* [SMFM Statement: Pharmacological treatment of gestational diabetes](https://doi.org/10.1016/j.ajog.2018.01.041) (2018); [Guideline No. 393-Diabetes in Pregnancy](https://doi.org/10.1016/j.jogc.2019.03.008) (2019)
- *Also faced in:* [Endocrinology and diabetes](endocrinology-and-diabetes.md)
- <sub>`obstet-064`, checked by an AI acting as a specialist</sub>

**Who follows up when a patient misses the pregnancy glucose test, and how?**

- *When:* Monitor · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Call and rebook this week / Do it at the next visit / Offer another testing method
- *It depends on:* weeks of pregnancy, diabetes risk factors, reason it was missed, next visit date, ability to travel or tolerate the drink
- *AI:* ■ acts. Today: early research
- *Guidance to check:* ACOG: screening for diabetes in pregnancy; ADA: diabetes in pregnancy
- <sub>`obstet-348`, draft</sub>

**Test for lasting diabetes before going home after birth, or weeks later?**

- *When:* Hand over and follow up · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Glucose test before discharge / Glucose test at the postpartum visit / A1c when no glucose test is possible
- *It depends on:* chance of returning, early pregnancy glucose, insulin needed, preterm birth, breastfeeding, insurance end date
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: gestational and pregestational diabetes screening; ADA: diabetes in pregnancy
- *Documents:* [ACOG Clinical Practice Update: Screening for Gestational and Pregestational Diabetes in…](https://doi.org/10.1097/aog.0000000000005612) (2024)
- <sub>`obstet-173`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Gynecology referrals</b> (1)</summary>

**Which new gynecology referral gets the next urgent clinic slot?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Urgent slot this week / Soon slot with tests booked first / Routine visit / Written advice to the referrer
- *It depends on:* bleeding after menopause, scan findings, hemoglobin, pain severity, cancer risk, wait so far
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: postmenopausal bleeding; Local policy
- <sub>`obstet-339`, draft</sub>

</details>

<details>
<summary><b>Heart disease in pregnancy</b> (3)</summary>

**Get same-day heart tests for breathlessness late in pregnancy or after birth?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* ECG, natriuretic peptide and echocardiogram today / CT for lung clot / Clinic review within days
- *It depends on:* resting heart rate and oxygen level, breathless lying flat, blood pressure, chest pain, preeclampsia, known heart disease
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* SMFM: heart symptoms in pregnancy and postpartum; ACOG: pregnancy and heart disease
- *Documents:* [Society for Maternal-Fetal Medicine Special Statement: Checklists for triage and work-up of…](https://doi.org/10.1002/pmf2.70120) (2025); [ACOG Practice Bulletin No. 212: Pregnancy and Heart Disease](https://doi.org/10.1097/aog.0000000000003243) (2019)
- *Also faced in:* [Cardiology](cardiology.md)
- <sub>`obstet-022`, checked by an AI acting as a specialist</sub>

**Move a pregnant patient with heart disease to a hospital with a cardiac team?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Deliver at expert cardiac center / Shared care locally / Local care with cardiology review
- *It depends on:* lesion type, valve narrowing, pumping function, prior cardiac event, functional class, mechanical valve
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACOG: pregnancy and heart disease; AHA: cardiovascular care in pregnancy
- *Documents:* [ACOG Practice Bulletin No. 212: Pregnancy and Heart Disease](https://doi.org/10.1097/aog.0000000000003243) (2019); [Society for Maternal-Fetal Medicine Consult Series #73: Diagnosis and management of right and…](https://doi.org/10.1002/pmf2.70059) (2025)
- <sub>`obstet-023`, checked by an AI acting as a specialist</sub>

**Plan vaginal birth with an epidural or cesarean when the mother has heart disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaginal birth with early epidural and assisted pushing / Planned cesarean / Early birth after stabilizing the heart
- *It depends on:* pumping function, valve or aorta problem, stability today, blood thinner timing, obstetric reasons, cardiac team on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SMFM: heart failure in pregnancy; ACOG: pregnancy and heart disease
- *Documents:* [Society for Maternal-Fetal Medicine Consult Series #73: Diagnosis and management of right and…](https://doi.org/10.1002/pmf2.70059) (2025); [ACOG Practice Bulletin No. 212: Pregnancy and Heart Disease](https://doi.org/10.1097/aog.0000000000003243) (2019); [2025 ACC/AHA/HRS/ISACHD/SCAI Guideline for the Management of Adults With Congenital Heart…](https://doi.org/10.1161/cir.0000000000001402) (2026)
- *Also faced in:* [Cardiology](cardiology.md)
- <sub>`obstet-174`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Heavy periods in teenagers</b> (3)</summary>

**Admit a teenager who is bleeding heavily, or treat at home?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Admit for hormones and possible transfusion / Start hormones and see within days / Transfer to a children's center with hematology
- *It depends on:* pulse and blood pressure, hemoglobin, pads soaked per hour, known bleeding disorder, pregnancy test, reliable follow-up
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: bleeding disorders in adolescents with heavy menstrual bleeding; NASPAG: heavy menstrual bleeding in adolescents
- <sub>`obstet-175`, checked by an AI acting as a specialist</sub>

**Test a teenager with heavy periods for a bleeding disorder before starting hormones?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Draw blood count, ferritin and von Willebrand tests and start treatment the same day / Wait for results before hormones / Treat now and test only if bleeding persists / Refer to hematology
- *It depends on:* bleeding since first period, hemoglobin and ferritin, family bleeding history, nosebleeds or bruising, bleeding after dental work, need for transfusion
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACOG: bleeding disorders in adolescents with heavy menstrual bleeding; NASPAG: heavy menstrual bleeding in adolescents
- *Also faced in:* [Hematology and transfusion](hematology-and-transfusion.md)
- <sub>`obstet-065`, checked by an AI acting as a specialist</sub>

**Which way to stop periods in a teenager with disability or before cancer treatment?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Progestin tablets or injection / Hormonal intrauterine device / Continuous combined pill, patch or ring / Hormone-blocking injection
- *It depends on:* teen's own wishes, clot risk and mobility, bone health, need for contraception, platelet forecast, anesthesia risk for a device
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: menstrual suppression; NASPAG: menstrual suppression
- <sub>`obstet-176`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hysterectomy decisions and complications</b> (4)</summary>

**What next for flank pain or watery vaginal leakage days after hysterectomy?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* CT urogram plus cystoscopy now / Dye test and bladder catheter / Ureter stent or early repair with urology / Review in clinic if leak is excluded
- *It depends on:* fluid creatinine, kidney function, fever, days since surgery, difficult dissection or heavy bleeding, kidney swelling on scan
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUGS: urogenital fistula after hysterectomy
- *Documents:* [Perioperative Strategies to Prevent Urogenital Fistula After Hysterectomy for Benign…](https://doi.org/10.1097/spv.0000000000001957) (2027)
- <sub>`obstet-177`, checked by an AI acting as a specialist</sub>

**Keep or remove healthy ovaries at hysterectomy for a noncancerous condition?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep ovaries and remove tubes / Remove ovaries and tubes / Remove ovaries with estrogen until usual menopause age
- *It depends on:* age and menopause, gene or family risk, endometriosis or pelvic pain, heart and bone risk, able to take estrogen, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: ovary and tube removal at benign hysterectomy; The Menopause Society: hormone therapy
- <sub>`obstet-178`, checked by an AI acting as a specialist</sub>

**Operate now when the vaginal closure opens after hysterectomy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Moist cover, antibiotics and surgery now / Vaginal repair the same day if no bowel injury / Watch a small partial opening with pelvic rest
- *It depends on:* bowel seen in the vagina, bowel color, pain or fever, bleeding, size of opening, trigger such as intercourse
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`obstet-179`, checked by an AI acting as a specialist</sub>

**Which route for a hysterectomy for a noncancerous condition?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaginal / Laparoscopic or robotic / Open abdominal / Avoid surgery with medicine or a smaller procedure
- *It depends on:* uterine size and descent, cesareans and adhesions, endometriosis, cancer or sarcoma risk if tissue is cut up, body mass index, surgeon skill
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: route of hysterectomy for benign disease; AAGL: route of hysterectomy
- <sub>`obstet-180`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hysteroscopy setting</b> (1)</summary>

**Do this hysteroscopy in the office, or in the operating room?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Office with pain plan / Operating room with sedation or anesthesia / Office look first and staged removal
- *It depends on:* size and site of the lesion, past births, narrowed cervix, pain or trauma history, heart or lung disease, patient wish
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: hysteroscopy for intrauterine pathology; AAGL: office hysteroscopy
- <sub>`obstet-378`, draft</sub>

</details>

<details>
<summary><b>Induction of labor</b> (2)</summary>

**Go ahead with an induction booked before 39 weeks when the medical reason is unclear?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Go ahead / Hold and call the obstetrician to clarify / Rebook at or after 39 weeks
- *It depends on:* dating certainty, recorded reason, latest blood pressure and fetal tests, past stillbirth, lung maturity expectation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: medically indicated late-preterm and early-term delivery; Joint Commission: early elective delivery measure
- *Documents:* [Medically Indicated Late-Preterm and Early-Term Deliveries: ACOG Committee Opinion, Number 831](https://doi.org/10.1097/aog.0000000000004447) (2021)
- <sub>`obstet-351`, draft</sub>

**Start oxytocin now, or wait longer after the last cervical ripening dose?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start oxytocin now / Wait the full interval / Remove the insert first / Give another ripening dose
- *It depends on:* which ripening drug and when, contraction frequency, cervical change, fetal tracing, uterine scar
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: cervical ripening in pregnancy
- *Documents:* [Cervical Ripening in Pregnancy: ACOG Clinical Practice Guideline No. 9](https://doi.org/10.1097/aog.0000000000005951) (2025)
- <sub>`obstet-352`, draft</sub>

</details>

<details>
<summary><b>Induction scheduling</b> (1)</summary>

**Which booked induction should come in first when the labor unit is short of beds or nurses?**

- *When:* Choose treatment · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Bring in now / Move to later today with a check-in call / Rebook with repeat testing / Send to a partner hospital
- *It depends on:* medical reason for induction, weeks of pregnancy, latest fetal and maternal tests, cervix readiness, staffed beds now
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: timing of medically indicated delivery
- <sub>`obstet-337`, draft</sub>

</details>

<details>
<summary><b>Infection around birth</b> (5)</summary>

**Treat a single raised temperature in labor as infection of the womb?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Start antibiotics now / Recheck in 30 minutes / Search for another source
- *It depends on:* temperature on repeat, fetal heart rate, white cell count, hours since membranes ruptured, epidural, foul discharge
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: intraamniotic infection; SMFM: sepsis during pregnancy and the puerperium
- <sub>`obstet-024`, checked by an AI acting as a specialist</sub>

**Give labor antibiotics when the group B strep result is unknown?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Start penicillin now / Rapid gene test, then decide / No antibiotic at term without risk factors / Cefazolin, clindamycin or vancomycin by allergy and lab result
- *It depends on:* weeks of pregnancy, hours since waters broke, temperature, positive result in past pregnancy, earlier baby with the disease, rapid test on site, penicillin allergy and its severity
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: prevention of group B streptococcal disease in newborns
- *Documents:* [Prevention of Group B Streptococcal Early-Onset Disease in Newborns: ACOG Committee Opinion,…](https://doi.org/10.1097/aog.0000000000003668) (2020)
- <sub>`obstet-181`, checked by an AI acting as a specialist</sub>

**Scan and drain, or keep to drugs, for breast infection that is not settling during breastfeeding?**

- *When:* Choose treatment · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Pain relief and normal feeding without antibiotics / Antibiotics and recheck in two days / Ultrasound with needle drainage / Admit for intravenous antibiotics
- *It depends on:* days of symptoms, soft lump on exam, fever and pulse, nipple damage, antibiotic already used, skin thinning
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ABM: mastitis spectrum; ACOG: breastfeeding challenges
- *Documents:* [Breastfeeding Challenges: ACOG Committee Opinion, Number 820](https://doi.org/10.1097/aog.0000000000004253) (2021)
- <sub>`obstet-182`, checked by an AI acting as a specialist</sub>

**What next when fever persists after two days of antibiotics for womb infection after birth?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Broaden antibiotics to cover missing germs / CT or MRI for abscess or pelvic vein clot / Empty retained tissue / Add heparin when pelvic vein clot is likely
- *It depends on:* cesarean or vaginal birth, wound and breast exam, belly tenderness, ultrasound for retained tissue, blood cultures, current antibiotics
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SMFM: sepsis during pregnancy and the puerperium
- *Documents:* [Society for Maternal-Fetal Medicine Consult Series #67: Maternal sepsis](https://doi.org/10.1016/j.ajog.2023.05.019) (2023)
- <sub>`obstet-183`, checked by an AI acting as a specialist</sub>

**Stop antibiotics once the baby is born after a womb infection in labor?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop after a vaginal birth / One more dose after cesarean, then stop / Continue for lasting fever, sepsis or positive blood culture
- *It depends on:* vaginal or cesarean birth, temperature since birth, blood culture result, signs of sepsis, retained tissue, body mass index
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: intraamniotic infection
- <sub>`obstet-334`, draft</sub>

</details>

<details>
<summary><b>Infections in pregnancy</b> (10)</summary>

**Treat a flu-like illness in pregnancy by phone, or bring the patient in tonight?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antiviral by phone / Same-day clinic visit with test and antiviral / Emergency department
- *It depends on:* breathlessness, chest pain or confusion, able to drink, weeks of pregnancy, asthma or heart disease, home oxygen reading
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: influenza in pregnancy; CDC: influenza antivirals
- *Documents:* [ACOG Committee Opinion No. 753: Assessment and Treatment of Pregnant Women With Suspected or…](https://doi.org/10.1097/aog.0000000000002872) (2018)
- <sub>`obstet-184`, checked by an AI acting as a specialist</sub>

**Start serial scans for fetal anemia after parvovirus contact?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Antibody test first / Weekly artery Doppler scans / Fetal center for transfusion / No scans when immune
- *It depends on:* parvovirus antibody results, weeks of pregnancy, days since contact, rash or joint pain, fetal hydrops
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: viral and parasitic infections in pregnancy; SMFM: fetus at risk for anemia
- *Documents:* [Practice bulletin no. 151: Cytomegalovirus, parvovirus B19, varicella zoster, and…](https://doi.org/10.1097/01.aog.0000466430.19823.53) (2015); [Society for Maternal-Fetal Medicine (SMFM) Clinical Guideline #8: the fetus at risk for…](https://doi.org/10.1016/j.ajog.2015.01.059) (2015)
- <sub>`obstet-193`, checked by an AI acting as a specialist</sub>

**Do a cesarean for genital herpes near birth?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cesarean now / Vaginal birth when no sores or symptoms / Wait with antiviral when very preterm
- *It depends on:* sores or warning pain now, first or repeat episode, weeks since first episode, membranes ruptured, antiviral taken, prematurity
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: genital herpes in pregnancy; CDC: sexually transmitted infections treatment
- *Documents:* [Management of Genital Herpes in Pregnancy: ACOG Practice Bulletinacog Practice Bulletin,…](https://doi.org/10.1097/aog.0000000000003840) (2020); [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021)
- *Also faced in:* [Infectious disease](infectious-disease.md)
- <sub>`obstet-185`, checked by an AI acting as a specialist</sub>

**Give antibiotics after a pregnant patient eats food recalled for Listeria?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch for symptoms without tests / Blood culture and intravenous ampicillin / Oral amoxicillin while cultures grow
- *It depends on:* fever or muscle aches, date eaten, weeks of pregnancy, blood culture access, immune suppression, fetal condition
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: listeria exposure in pregnancy; CDC: listeria
- <sub>`obstet-186`, checked by an AI acting as a specialist</sub>

**Plan cesarean and intravenous zidovudine for birth when the mother has HIV?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaginal birth on usual HIV drugs / Vaginal birth with added zidovudine / Cesarean at 38 weeks with zidovudine
- *It depends on:* viral load near birth, HIV drugs taken reliably, weeks of pregnancy, membranes ruptured or labor begun, obstetric reasons for cesarean
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: perinatal HIV guidelines; ACOG: labor and delivery management with HIV
- *Documents:* [What's New in the Guidelines (perinatal HIV guidelines, June 25, 2026)](https://clinicalinfo.hiv.gov/en/node/9453) (2026)
- *Also faced in:* [Infectious disease](infectious-disease.md)
- <sub>`obstet-187`, checked by an AI acting as a specialist</sub>

**Start an antiviral in late pregnancy for hepatitis B to protect the baby?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Tenofovir from the third trimester / No antiviral, newborn vaccine and immune globulin only / Refer to hepatology for active liver disease
- *It depends on:* hepatitis B DNA level, e antigen, liver enzymes, weeks of pregnancy, HIV coinfection, plan for newborn vaccine and immune globulin
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: viral hepatitis in pregnancy; AASLD: hepatitis B
- *Documents:* [AGA Clinical Practice Update on Pregnancy-Related Gastrointestinal and Liver Disease: Expert…](https://doi.org/10.1053/j.gastro.2024.06.014) (2024); [AASLD ISDA Practice Guideline on treatment of chronic hepatitis B](https://doi.org/10.1097/hep.0000000000001549) (2026)
- *Also faced in:* [Gastroenterology and liver](gastroenterology-and-liver.md)
- <sub>`obstet-188`, checked by an AI acting as a specialist</sub>

**Start toxoplasmosis treatment before the reference laboratory confirms new infection?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start spiramycin now / Wait for the reference result / Pyrimethamine combination after 18 weeks if the fetus is infected
- *It depends on:* antibody pattern and avidity, weeks of pregnancy, exposure date, fetal scan, sulfa allergy or G6PD deficiency, reference test delay
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: viral and parasitic infections in pregnancy; CDC: toxoplasmosis
- *Documents:* [Practice bulletin no. 151: Cytomegalovirus, parvovirus B19, varicella zoster, and…](https://doi.org/10.1097/01.aog.0000466430.19823.53) (2015)
- <sub>`obstet-189`, checked by an AI acting as a specialist</sub>

**Start valacyclovir after a new cytomegalovirus infection in early pregnancy?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Valacyclovir, then amniocentesis / Amniocentesis later without the drug / Scans alone
- *It depends on:* date of infection, antibody avidity, weeks of pregnancy, kidney function, fetal scan, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SMFM: cytomegalovirus in pregnancy; SOGC: cytomegalovirus infection in pregnancy
- *Documents:* [Guideline No. 420: Cytomegalovirus Infection in Pregnancy](https://doi.org/10.1016/j.jogc.2021.05.015) (2021); [Cytomegalovirus Infection in Pregnancy: A Comparative Review of Guidelines](https://doi.org/10.1097/ogx.0000000000001450) (2025)
- <sub>`obstet-190`, checked by an AI acting as a specialist</sub>

**Treat bacteria in the urine in pregnancy when there are no symptoms?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Short antibiotic course / Repeat culture first / No treatment for a low count
- *It depends on:* colony count and species, repeat culture, group B strep, weeks of pregnancy, drug allergy, kidney disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* USPSTF: asymptomatic bacteriuria screening; ACOG: urinary tract infections in pregnancy
- *Documents:* [Screening for Asymptomatic Bacteriuria in Adults: US Preventive Services Task Force…](https://doi.org/10.1001/jama.2019.13069) (2019); [Urinary Tract Infections in Pregnant Individuals](https://doi.org/10.1097/aog.0000000000005269) (2023)
- <sub>`obstet-191`, checked by an AI acting as a specialist</sub>

**Treat for syphilis today on a first positive test in pregnancy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Penicillin today / Confirm first, then treat / Admit for treatment with fetal monitoring / Allergy testing, then penicillin
- *It depends on:* rapid or laboratory result, past treatment and titers, weeks of pregnancy, partner infection, penicillin allergy, chance of return
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: sexually transmitted infections treatment; ACOG: syphilis in pregnancy
- *Documents:* [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021); [CDC Laboratory Recommendations for Syphilis Testing, United States, 2024](https://doi.org/10.15585/mmwr.rr7301a1) (2024)
- <sub>`obstet-192`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Infertility</b> (16)</summary>

**Admit for severe ovarian overstimulation, or drain fluid and manage at home?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home care with daily checks / Outpatient fluid drainage with clot prevention / Hospital admission / ICU care for lung, kidney or clot problems
- *It depends on:* breathing and oxygen level, urine output, blood concentration, creatinine and potassium, abdominal swelling, pregnancy test
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASRM: ovarian hyperstimulation syndrome
- <sub>`obstet-194`, checked by an AI acting as a specialist</sub>

**Start fertility tests now, or keep trying first?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Test both partners now / Keep trying to the usual time limit / Refer straight to a fertility specialist
- *It depends on:* woman's age, months trying, cycle regularity, endometriosis or past pelvic infection, past cancer treatment, known sperm problem
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASRM: infertility definition and evaluation; ACOG: infertility workup
- *Documents:* [Fertility evaluation of infertile women: a committee opinion](https://doi.org/10.1016/j.fertnstert.2026.08.686) (2026)
- <sub>`obstet-195`, checked by an AI acting as a specialist</sub>

**Test embryos for chromosome number before transfer in IVF?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Transfer untested embryo / Biopsy and test all embryos / Test only for a known parental rearrangement or single-gene risk
- *It depends on:* age, number of embryos, previous miscarriages, failed transfers, known parental chromosome rearrangement, cost and patient values
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASRM: preimplantation genetic testing for aneuploidy
- <sub>`obstet-066`, checked by an AI acting as a specialist</sub>

**Which test to check whether the tubes are open?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* X-ray dye test / Ultrasound with contrast / Laparoscopy with dye / Skip the test and go to IVF
- *It depends on:* past pelvic infection or ectopic pregnancy, endometriosis signs, iodine allergy, cavity concern, IVF already planned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASRM: fertility evaluation of infertile women
- *Documents:* [Fertility evaluation of infertile women: a committee opinion](https://doi.org/10.1016/j.fertnstert.2026.08.686) (2026)
- <sub>`obstet-196`, checked by an AI acting as a specialist</sub>

**Start fertility treatment now, or wait for weight loss first, in severe obesity?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start treatment now / Lose weight for an agreed short time, then start / Collect and freeze embryos now, transfer after weight loss
- *It depends on:* age, ovarian reserve tests, body mass index, diabetes or high blood pressure, sedation risk at egg collection, obesity drug and its stopping time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASRM: obesity and reproduction
- <sub>`obstet-321`, draft</sub>

**Freeze eggs now for later use when there is no medical reason?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Freeze eggs / Freeze embryos / Try to conceive now / No treatment
- *It depends on:* age, ovarian reserve tests, number of eggs hoped for, partner or donor sperm plans, cost, understanding of success rates
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASRM: planned oocyte cryopreservation
- *Documents:* [Evidence-based outcomes after oocyte cryopreservation for donor oocyte in vitro fertilization…](https://doi.org/10.1016/j.fertnstert.2021.02.024) (2021)
- <sub>`obstet-197`, checked by an AI acting as a specialist</sub>

**Offer insemination with ovarian stimulation or go straight to IVF for unexplained infertility?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stimulation with insemination for three to four cycles / IVF now / Continue trying with timed intercourse
- *It depends on:* age, years trying, ovarian reserve test, semen analysis, tubal patency, insurance and cost
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASRM: unexplained infertility
- *Documents:* [Evidence-based treatments for couples with unexplained infertility: a guideline](https://doi.org/10.1016/j.fertnstert.2019.10.014) (2020)
- <sub>`obstet-067`, checked by an AI acting as a specialist</sub>

**Remove or block a fluid-filled tube before IVF?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove the tube / Block the tube near the uterus / Drain it at egg collection / Attempt repair for natural conception
- *It depends on:* tube visible on ultrasound, one or both sides, dense scar tissue, past ectopic pregnancy, surgical risk, ovarian reserve
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASRM: tubal surgery and IVF
- <sub>`obstet-198`, checked by an AI acting as a specialist</sub>

**Transfer one embryo or two in an IVF cycle?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* One embryo / Two embryos / Freeze all and transfer later
- *It depends on:* age, embryo quality, tested embryo, failed cycles, twin pregnancy risk, frozen embryos left
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASRM: number of embryos to transfer
- *Documents:* [Guidance on the limits to the number of embryos to transfer: a committee opinion](https://doi.org/10.1016/j.fertnstert.2021.06.050) (2021)
- <sub>`obstet-025`, checked by an AI acting as a specialist</sub>

**Treat a mildly raised thyroid test before fertility treatment?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Start levothyroxine / Repeat the test before deciding / No treatment and recheck in early pregnancy
- *It depends on:* thyroid-stimulating hormone level, thyroid antibodies, free thyroid hormone, past miscarriage, IVF planned, heart rhythm problem
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASRM: subclinical hypothyroidism in infertility; ATA: thyroid disease in pregnancy
- *Documents:* [Subclinical hypothyroidism in the infertile female population: a guideline](https://doi.org/10.1016/j.fertnstert.2023.12.038) (2024)
- <sub>`obstet-199`, checked by an AI acting as a specialist</sub>

**Use own eggs or donor eggs when ovarian reserve is very low?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* IVF with own eggs / Donor eggs / Keep trying without IVF / Stop treatment or consider adoption
- *It depends on:* age, eggs collected in past cycles, ovarian reserve tests, embryo quality, parental values, cost
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASRM: ovarian reserve testing
- *Documents:* [Testing and interpreting measures of ovarian reserve: a committee opinion](https://doi.org/10.1016/j.fertnstert.2020.09.134) (2020)
- <sub>`obstet-200`, checked by an AI acting as a specialist</sub>

**What to change after repeated failed embryo transfers?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Check the uterine cavity and repeat transfer / Test chromosomes of parents or embryos / Donor eggs or a gestational carrier / Stop treatment
- *It depends on:* number and quality of embryos transferred, embryo test results, age, cavity findings, thyroid and clotting tests, lining thickness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASRM: recurrent implantation failure
- *Documents:* [Recurrent implantation failure: a committee opinion](https://doi.org/10.1016/j.fertnstert.2026.03.026) (2026)
- <sub>`obstet-201`, checked by an AI acting as a specialist</sub>

**Refer for a uterus transplant, or plan a gestational carrier, when there is no working womb?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Gestational carrier / Referral to a uterus transplant program / Adoption or fostering / No treatment
- *It depends on:* cause of womb loss or absence, age and egg supply, kidney health and past cancer, ability to take anti-rejection drugs, state law on carriers, cost
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASRM: uterus transplantation
- *Documents:* [American Society for Reproductive Medicine position statement on uterus transplantation: a…](https://doi.org/10.1016/j.fertnstert.2018.06.017) (2018)
- <sub>`obstet-322`, draft</sub>

**Freeze all embryos and change the trigger drug because of ovarian overstimulation risk?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Agonist trigger and freeze all / Standard trigger plus cabergoline and freeze all / Standard trigger with fresh transfer / Cancel the cycle
- *It depends on:* follicle count, estradiol level, ovarian reserve test, polycystic ovaries, past overstimulation, egg donor
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASRM: ovarian hyperstimulation syndrome
- *Documents:* [Prevention of moderate and severe ovarian hyperstimulation syndrome: a guideline](https://doi.org/10.1016/j.fertnstert.2023.11.013) (2024)
- <sub>`obstet-026`, checked by an AI acting as a specialist</sub>

**Inject sperm into each egg when the semen test is normal?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Standard insemination in the dish / Inject all eggs / Split eggs between both methods
- *It depends on:* past fertilization failure, number of eggs, previously frozen eggs, embryo testing planned, unexplained infertility, added cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASRM: sperm injection for nonmale factor infertility
- *Documents:* [Intracytoplasmic sperm injection for nonmale factor indications: a Committee opinion](https://doi.org/10.1016/j.fertnstert.2026.03.032) (2026)
- <sub>`obstet-202`, checked by an AI acting as a specialist</sub>

**Cancel this IVF cycle when too few follicles grow, or carry on?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Go on to egg collection / Change to insemination / Cancel and change the plan
- *It depends on:* number of follicles, age and ovarian reserve, past cycles, cost and cover, sperm quality, patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASRM: poor response to ovarian stimulation
- <sub>`obstet-380`, draft</sub>

</details>

<details>
<summary><b>Inherited gynecologic cancer risk</b> (4)</summary>

**Offer preventive hysterectomy and ovary removal to a patient with Lynch syndrome?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hysterectomy with tubes and ovaries removed / Hysterectomy keeping ovaries for lower-risk genes / Yearly lining biopsy and symptom watch
- *It depends on:* gene involved, age, childbearing complete, family ages at cancer, colon surgery planned, willingness to have yearly lining biopsy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SGO: hereditary gynecologic cancer; ACOG: Lynch syndrome
- *Documents:* [Cancer surveillance in Lynch syndrome: A scoping review of international and national…](https://doi.org/10.1016/j.gim.2026.102610) (2026)
- *Also faced in:* [Genetics and rare disease](genetics-and-rare-disease.md)
- <sub>`obstet-203`, checked by an AI acting as a specialist</sub>

**Remove the tubes during another pelvic or abdominal operation to lower ovarian cancer risk?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove both tubes and keep ovaries / Leave the tubes / Gene testing first if family history suggests it
- *It depends on:* childbearing complete, type of operation planned, family or gene risk, adhesions, consent before surgery, extra operating time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: opportunistic salpingectomy; SOGC: opportunistic salpingectomy
- <sub>`obstet-204`, checked by an AI acting as a specialist</sub>

**When should a BRCA carrier have the tubes and ovaries removed?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove tubes and ovaries by the advised age / Remove tubes now and ovaries later / Defer after specialist counseling
- *It depends on:* gene involved, age, childbearing plans, family age at diagnosis, menopause symptoms and hormone options, breast cancer history
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SGO: hereditary gynecologic cancer; NCCN: genetic/familial high-risk assessment
- *Documents:* [Genetic/Familial High-Risk Assessment guidelines](https://www.nccn.org)
- *Also faced in:* [Genetics and rare disease](genetics-and-rare-disease.md)
- <sub>`obstet-027`, checked by an AI acting as a specialist</sub>

**Start hormone replacement after preventive removal of the ovaries in a gene carrier?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Estrogen until usual menopause age, progestin if uterus remains / Nonhormonal treatment / Vaginal estrogen only
- *It depends on:* breast cancer history, age, uterus in place, clot history, symptoms and bone density, breast tissue removed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SGO: hereditary gynecologic cancer; The Menopause Society: hormone therapy
- *Documents:* [The 2022 hormone therapy position statement of The North American Menopause Society](https://doi.org/10.1097/gme.0000000000002028) (2022)
- <sub>`obstet-205`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Labor and birth</b> (22)</summary>

**Admit in early labor, or send home until contractions strengthen?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with a plan for return / Walk and re-examine in one to two hours / Admit for rest and pain relief / Admit to the labor unit
- *It depends on:* dilation on repeat exam, contraction pattern, pain and tiredness, membranes intact or broken, fetal heart tracing, distance from hospital
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: approaches to limit intervention during labor and birth
- *Documents:* [ACOG Committee Opinion No. 766: Approaches to Limit Intervention During Labor and Birth](https://doi.org/10.1097/aog.0000000000003074) (2019)
- <sub>`obstet-207`, checked by an AI acting as a specialist</sub>

**Listen to the baby's heart at intervals, or monitor without a break in labor?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Intermittent listening / Continuous monitoring / Wireless continuous monitoring for free movement
- *It depends on:* pregnancy risk factors, oxytocin or epidural use, fetal growth, fever or bleeding, one-to-one nurse available, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: approaches to limit intervention during labor and birth; ACOG: intrapartum fetal heart rate monitoring
- *Documents:* [ACOG Committee Opinion No. 766: Approaches to Limit Intervention During Labor and Birth](https://doi.org/10.1097/aog.0000000000003074) (2019); [ACOG Clinical Practice Guideline No. 10:Intrapartum Fetal Heart Rate Monitoring:…](https://doi.org/10.1097/aog.0000000000006049) (2025)
- <sub>`obstet-208`, checked by an AI acting as a specialist</sub>

**Support a planned home birth, or advise hospital birth?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Home birth with a certified midwife and transfer plan / Birth center or hospital midwife care / Hospital birth because of added risk
- *It depends on:* previous cesarean, twins or breech, medical conditions, midwife certification, transfer time, patient values
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACOG: planned home birth
- <sub>`obstet-206`, checked by an AI acting as a specialist</sub>

**How fast must this unplanned cesarean start: within minutes or within the hour?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Immediate cesarean by the fastest safe anesthetic / Cesarean within about 30 minutes / Correct the cause, recheck, then go within the hour
- *It depends on:* fetal heart tracing and trend, cause such as cord or bleeding, mother's stability, epidural working, last meal, team on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: intrapartum fetal heart rate monitoring; ACOG/AAP: guidelines for perinatal care
- *Documents:* [ACOG Clinical Practice Guideline No. 10:Intrapartum Fetal Heart Rate Monitoring:…](https://doi.org/10.1097/aog.0000000000006049) (2025)
- <sub>`obstet-209`, checked by an AI acting as a specialist</sub>

**Plan birth at a higher-level maternity hospital when several maternal conditions add up?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Birth at the local hospital / Shared care with birth booked at the higher-level hospital / Move all care there now
- *It depends on:* heart, lung or kidney disease, placenta problem or past uterine surgery, severe obesity, bleeding disorder or sickle cell disease, twins or expected early birth, distance and ability to travel
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACOG/SMFM: levels of maternal care
- *Documents:* [Levels of Maternal Care: Obstetric Care Consensus No, 9](https://doi.org/10.1097/AOG.0000000000003383) (2019)
- <sub>`obstet-319`, draft</sub>

**Call the induction failed and do a cesarean, or keep going before active labor starts?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue oxytocin with membranes broken / Pause to rest, then restart / Cesarean for failed induction
- *It depends on:* hours of oxytocin since membranes broke, dilation, fetal heart tracing, fever, previous births, patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: first and second stage labor management
- *Documents:* [First and Second Stage Labor Management: ACOG Clinical Practice Guideline No. 8](https://doi.org/10.1097/aog.0000000000005447) (2024)
- <sub>`obstet-210`, checked by an AI acting as a specialist</sub>

**Do a cesarean for labor that has stopped progressing?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue oxytocin / Rupture membranes or measure contractions / Cesarean
- *It depends on:* dilation, hours without change, contraction strength, ruptured membranes, fetal heart tracing, infection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: first and second stage labor management
- *Documents:* [First and Second Stage Labor Management: ACOG Clinical Practice Guideline No. 8](https://doi.org/10.1097/aog.0000000000005447) (2024)
- <sub>`obstet-030`, checked by an AI acting as a specialist</sub>

**Induce at 39 weeks when mother and baby are healthy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Offer induction / Await labor / Membrane sweep and await labor
- *It depends on:* cervix readiness score, first or later birth, certainty of dates, patient preference, unit capacity, prior cesarean
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACOG: induction of labor; SMFM: elective induction at 39 weeks
- *Documents:* [Management of Full-Term Nulliparous Individuals Without a Medical Indication for Delivery:…](https://doi.org/10.1097/aog.0000000000005783) (2025)
- <sub>`obstet-028`, checked by an AI acting as a specialist</sub>

**Induce at 41 weeks, or wait toward 42 weeks with testing?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Induce at 41 weeks / Wait with fetal testing once or twice a week / Membrane sweep and short wait
- *It depends on:* certainty of dates, cervix readiness score, fluid level, fetal heart testing, first or later birth, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: late-term and postterm pregnancy; ACOG: full-term first pregnancy without a medical reason for delivery
- *Documents:* [Management of Full-Term Nulliparous Individuals Without a Medical Indication for Delivery:…](https://doi.org/10.1097/aog.0000000000005783) (2025)
- <sub>`obstet-211`, checked by an AI acting as a specialist</sub>

**Offer cesarean, induction or waiting when a very large baby is suspected without diabetes?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Await labor / Induce from 39 weeks / Planned cesarean at 39 weeks
- *It depends on:* estimated weight and its error, mother's height and weight, previous shoulder dystocia, previous births, weeks of pregnancy, patient values
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: macrosomia
- *Documents:* [Macrosomia: ACOG Practice Bulletin, Number 216](https://doi.org/10.1097/aog.0000000000003606) (2020)
- <sub>`obstet-212`, checked by an AI acting as a specialist</sub>

**Turn a breech baby, plan cesarean or attempt vaginal breech birth?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Attempt to turn the baby / Planned cesarean / Vaginal breech birth in selected cases
- *It depends on:* weeks of pregnancy, breech type, fluid level, placenta position, previous births, clinician skill
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: external cephalic version; SOGC: vaginal breech birth
- *Documents:* [ACOG Committee Opinion No. 745: Mode of Term Singleton Breech Delivery](https://doi.org/10.1097/aog.0000000000002755) (2018)
- <sub>`obstet-029`, checked by an AI acting as a specialist</sub>

**Use vacuum or forceps, or go to cesarean, when pushing is prolonged or the baby is distressed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vacuum or forceps / Cesarean / Continue pushing with position change
- *It depends on:* head position and station, estimated weight, weeks of pregnancy, fetal heart tracing, operator skill, anesthesia
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: operative vaginal birth; SOGC: assisted vaginal birth
- *Documents:* [Operative Vaginal Birth: ACOG Practice Bulletin, Number 219](https://doi.org/10.1097/aog.0000000000003764) (2020); [First and Second Stage Labor Management: ACOG Clinical Practice Guideline No. 8](https://doi.org/10.1097/aog.0000000000005447) (2024)
- <sub>`obstet-031`, checked by an AI acting as a specialist</sub>

**What to do when a patient with capacity refuses an urgent cesarean advised for the baby?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Respect refusal and give the safest vaginal birth / Explore fears and offer a changed plan / Bring a second clinician and ethics advice while care continues
- *It depends on:* decision capacity, understanding of risk, reason for refusal, fetal heart tracing, time available, interpreter or trusted person present
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACOG: refusal of medically recommended treatment during pregnancy
- <sub>`obstet-213`, checked by an AI acting as a specialist</sub>

**Agree to a planned cesarean that a patient asks for without a medical reason?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Planned cesarean at 39 weeks or later / Address fear and pain relief, then decide / Plan vaginal birth / Refer to a colleague willing to do it
- *It depends on:* reason for the request, fear or past birth trauma, number of children wanted, weeks of pregnancy, surgical and anesthesia risk, understanding of the risks
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACOG: cesarean delivery on maternal request
- *Documents:* [Birth outcomes following cesarean delivery on maternal request: a population-based cohort study](https://doi.org/10.1503/cmaj.202262) (2021)
- <sub>`obstet-325`, draft</sub>

**Reduce or stop oxytocin when contractions come too often?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lower the rate / Stop and give a relaxant / Continue with close watch
- *It depends on:* contractions per ten minutes, fetal heart tracing, current infusion rate, labor progress, previous cesarean, epidural timing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: intrapartum fetal heart rate monitoring; AWHONN: oxytocin and contraction monitoring
- *Documents:* [ACOG Clinical Practice Guideline No. 10:Intrapartum Fetal Heart Rate Monitoring:…](https://doi.org/10.1097/aog.0000000000006049) (2025)
- <sub>`obstet-032`, checked by an AI acting as a specialist</sub>

**Which cervical ripening method at term, and can it start at home?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Misoprostol or dinoprostone in hospital / Balloon catheter in hospital / Balloon plus drug together / Balloon at home for low-risk patients
- *It depends on:* cervix readiness score, previous uterine scar, membranes intact, contraction rate, fetal growth and heart tracing, distance from hospital
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: cervical ripening
- *Documents:* [Cervical Ripening in Pregnancy: ACOG Clinical Practice Guideline No. 9](https://doi.org/10.1097/aog.0000000000005951) (2025)
- <sub>`obstet-214`, checked by an AI acting as a specialist</sub>

**Break the waters now, or wait until the baby's head is lower?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Break the waters now / Wait for the head to come down / Continue oxytocin alone
- *It depends on:* station of the head, cervical dilation, position of the baby, group B strep or HIV status, fetal tracing, extra fluid
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: first and second stage labor management
- *Documents:* [First and Second Stage Labor Management: ACOG Clinical Practice Guideline No. 8](https://doi.org/10.1097/aog.0000000000005447) (2024)
- <sub>`obstet-353`, draft</sub>

**Raise the oxytocin at this check, or hold the rate where it is?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Raise one step / Hold the rate / Lower the rate / Take an oxytocin break
- *It depends on:* contraction frequency and strength, cervical change, fetal tracing, current rate and time at it, uterine scar, pressure catheter reading
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: first and second stage labor management; ISMP: high-alert medications
- <sub>`obstet-354`, draft</sub>

**Start pushing at full dilation, or rest until the urge comes, with an epidural?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start pushing now / Rest and reassess soon / Change position and turn the epidural rate down with anesthesia
- *It depends on:* first birth or not, station and position of the head, fetal tracing, fever, exhaustion, urge to push
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: first and second stage labor management
- *Documents:* [First and Second Stage Labor Management: ACOG Clinical Practice Guideline No. 8](https://doi.org/10.1097/aog.0000000000005447) (2024)
- <sub>`obstet-356`, draft</sub>

**Allow light food in labor, clear fluids only, or nothing by mouth?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Light food / Clear fluids only / Nothing by mouth with fluid by vein
- *It depends on:* chance of cesarean, body size and airway, opioid use, diabetes, stage of labor, nausea
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: limiting intervention in labor; ASA: obstetric anesthesia practice
- <sub>`obstet-357`, draft</sub>

**Act now on an unclear fetal heart tracing in labor?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Reposition, give fluids and stop oxytocin / Scalp stimulation and reassess / Saline into the uterus for repeated cord-type drops / Expedite birth
- *It depends on:* baseline variability, accelerations, deceleration pattern and duration, contraction rate, labor progress, bleeding or fever
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACOG: intrapartum fetal heart rate monitoring; AWHONN: fetal heart monitoring
- *Documents:* [ACOG Clinical Practice Guideline No. 10:Intrapartum Fetal Heart Rate Monitoring:…](https://doi.org/10.1097/aog.0000000000006049) (2025)
- <sub>`obstet-033`, checked by an AI acting as a specialist</sub>

**When to do the next vaginal exam in labor, especially once the waters have broken?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Examine now / Wait for a change in signs / Recheck at the usual interval
- *It depends on:* time since last exam, change in contractions or pressure, waters broken and for how long, fever, epidural, fetal tracing
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: first and second stage labor management; AWHONN: labor nursing care
- <sub>`obstet-355`, draft</sub>

</details>

<details>
<summary><b>Labor unit staffing</b> (1)</summary>

**Who gets one-to-one nursing when the labor unit is short of nurses?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Assign one-to-one / Pair with a low-risk patient / Call in the backup nurse / Pause elective inductions
- *It depends on:* stage of labor, oxytocin or magnesium running, fetal tracing, bleeding, recent epidural, nurse skill mix
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AWHONN: perinatal nurse staffing
- <sub>`obstet-340`, draft</sub>

</details>

<details>
<summary><b>Maternal early warning</b> (1)</summary>

**Call the obstetrician to the bedside for abnormal vital signs after birth?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Repeat the reading within minutes / Call for bedside review now / Call the rapid response team
- *It depends on:* heart rate, blood pressure, breathing rate, oxygen level, urine output, confusion or headache, repeat reading
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACOG: preparing for clinical emergencies in obstetrics; AIM: maternal safety bundles
- <sub>`obstet-361`, draft</sub>

</details>

<details>
<summary><b>Maternal transfer</b> (2)</summary>

**Accept a maternal transfer when labor beds or newborn intensive care beds are nearly full?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Accept now / Accept and move a stable patient out / Direct to another suitable center while advising by phone
- *It depends on:* reason for transfer, weeks of pregnancy, stability for travel, beds and staff now, distance to other centers
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG/SMFM: levels of maternal care; CMS: EMTALA
- <sub>`obstet-341`, draft</sub>

**Is it safe to transfer this laboring patient now, or should the birth happen here first?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Transfer now with a skilled escort / Deliver here and then transfer / Stay and bring in a specialist team or video support
- *It depends on:* cervical dilation and pace of change, past births, travel time, bleeding or blood pressure, skills on board, newborn care here
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CMS: EMTALA; ACOG/SMFM: levels of maternal care
- <sub>`obstet-342`, draft</sub>

</details>

<details>
<summary><b>Menopause symptoms</b> (6)</summary>

**Offer vaginal hormones for dryness and pain after breast cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Moisturizer and lubricant / Low-dose vaginal estrogen / Vaginal prasterone / Ask oncology about changing the cancer drug
- *It depends on:* receptor status, aromatase inhibitor use, response to moisturizers, recurrence risk, urinary infections, patient values
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: urogenital symptoms after estrogen-dependent breast cancer; The Menopause Society: genitourinary syndrome of menopause
- *Documents:* [Management of genitourinary syndrome of menopause in women with or at high risk for breast…](https://doi.org/10.1097/gme.0000000000002974) (2027)
- *Also faced in:* [Oncology](oncology.md)
- <sub>`obstet-215`, checked by an AI acting as a specialist</sub>

**Start hormone therapy more than ten years after menopause or after age 60?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Low-dose skin estrogen after risk review / Nonhormonal drug / Vaginal treatment only / No drug
- *It depends on:* heart attack, stroke or clot history, blood pressure and cholesterol, breast cancer risk, fracture risk, symptom burden, dementia concern
- *AI:* ● recommends. Today: early research
- *Guidance to check:* The Menopause Society: hormone therapy; FDA: menopausal hormone therapy labels
- *Documents:* [The 2022 hormone therapy position statement of The North American Menopause Society](https://doi.org/10.1097/gme.0000000000002028) (2022); [FDA Requests Labeling Changes Related to Safety Information to Clarify the Benefit/Risk…](https://www.fda.gov/drugs/drug-alerts-and-statements/fda-requests-labeling-changes-related-safety-information-clarify-benefitrisk-considerations) (2025)
- <sub>`obstet-216`, checked by an AI acting as a specialist</sub>

**Which form of menopausal hormones: skin or tablet, and with which progestogen?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Skin estrogen with micronized progesterone / Tablet estrogen with a progestogen / Estrogen with a hormonal intrauterine device / Estrogen alone after hysterectomy
- *It depends on:* uterus present, clot or migraine history, triglycerides and liver disease, breast cancer risk, need for contraception, sleep
- *AI:* ● recommends. Today: early research
- *Guidance to check:* The Menopause Society: hormone therapy; FDA: menopausal hormone therapy labels
- *Documents:* [The 2022 hormone therapy position statement of The North American Menopause Society](https://doi.org/10.1097/gme.0000000000002028) (2022)
- <sub>`obstet-217`, checked by an AI acting as a specialist</sub>

**Which nonhormonal treatment for hot flashes when estrogen is unsuitable or declined?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fezolinetant or elinzanetant / Low-dose antidepressant / Gabapentin or oxybutynin / Cognitive behavioral therapy or hypnosis
- *It depends on:* breast cancer and tamoxifen use, liver tests, sleep disturbance, mood symptoms, blood pressure, cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* The Menopause Society: nonhormone therapy; FDA: fezolinetant label
- *Documents:* [The 2023 nonhormone therapy position statement of The North American Menopause Society](https://doi.org/10.1097/gme.0000000000002200) (2023)
- <sub>`obstet-034`, checked by an AI acting as a specialist</sub>

**Continue, taper or stop hormone therapy after age 65?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue with yearly review / Lower the dose or change to skin estrogen / Stop / Vaginal estrogen only
- *It depends on:* symptoms on past breaks, dose and route, new clot, stroke or cancer, bone density, years of use, preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* The Menopause Society: hormone therapy
- *Documents:* [The 2022 hormone therapy position statement of The North American Menopause Society](https://doi.org/10.1097/gme.0000000000002028) (2022)
- <sub>`obstet-218`, checked by an AI acting as a specialist</sub>

**Investigate bleeding on hormone therapy, or adjust the hormones and wait?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Ultrasound of the lining / Office biopsy / Change the progestogen and review / Hysteroscopy
- *It depends on:* months since starting, cyclic or continuous regimen, missed progestogen, lining thickness, obesity or tamoxifen, heavy or repeated bleeding
- *AI:* ● recommends. Today: early research
- *Guidance to check:* The Menopause Society: hormone therapy; ACOG: endometrial evaluation in postmenopausal bleeding
- *Documents:* [The 2022 hormone therapy position statement of The North American Menopause Society](https://doi.org/10.1097/gme.0000000000002028) (2022)
- <sub>`obstet-219`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Midwife and obstetrician care</b> (1)</summary>

**Move a patient from midwife to obstetrician care when a new risk appears?**

- *When:* Risk and prognosis · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Stay with the midwife / Consult and share care / Transfer care fully / Move to hospital now
- *It depends on:* the new finding, weeks of pregnancy or stage of labor, distance to hospital, midwife's scope, patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACNM: collaborative management; ACOG/SMFM: levels of maternal care
- <sub>`obstet-363`, draft</sub>

</details>

<details>
<summary><b>Miscarriage</b> (5)</summary>

**Diagnose miscarriage on this scan, or repeat the scan first?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Repeat scan in 7 to 14 days / Diagnose loss and offer options / Second reader today
- *It depends on:* embryo length, sac size, heartbeat, certainty of dates, earlier scan, bleeding
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACOG: early pregnancy loss; Society of Radiologists in Ultrasound: first-trimester ultrasound
- <sub>`obstet-035`, checked by an AI acting as a specialist</sub>

**Empty the uterus at once for infection with retained tissue after a miscarriage or abortion?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Broad antibiotics and evacuation within hours / Antibiotics and transfer if evacuation is unavailable / Antibiotics alone if the uterus is empty / Hysterectomy if shock persists
- *It depends on:* temperature and pulse, blood pressure and lactate, foul discharge or uterine tenderness, tissue seen on ultrasound, weeks of pregnancy, procedure or pills used
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: early pregnancy loss; SMFM: sepsis during pregnancy and the puerperium
- *Documents:* [Society for Maternal-Fetal Medicine Consult Series #67: Maternal sepsis](https://doi.org/10.1016/j.ajog.2023.05.019) (2023)
- <sub>`obstet-220`, checked by an AI acting as a specialist</sub>

**Empty the uterus tonight for heavy bleeding in a miscarriage?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove tissue from the cervix, then reassess / Suction procedure now / Misoprostol with observation if stable / Transfuse during transfer to the operating room
- *It depends on:* pads per hour, pulse and blood pressure, hemoglobin, tissue at the cervix, weeks of pregnancy, anticoagulant or bleeding disorder
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: early pregnancy loss; ACEP: early pregnancy complaints
- *Documents:* [Early Pregnancy Loss (EPL): Emergency Dept. Management: combined mifepristone and misoprostol](https://www.acep.org/siteassets/sites/acep/media/by-medical-focus/early-pregnancy-loss/emergency-dept.-management---protocol---combined-mifepristone-and-misoprostol.pdf) (2026)
- <sub>`obstet-221`, checked by an AI acting as a specialist</sub>

**Give vaginal progesterone for bleeding in early pregnancy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No progesterone, repeat scan / Vaginal progesterone until the end of the first trimester / Continue progesterone already started for IVF
- *It depends on:* number of past losses, pregnancy seen in the uterus, heartbeat, weeks of pregnancy, amount of bleeding, assisted conception
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: early pregnancy loss
- <sub>`obstet-222`, checked by an AI acting as a specialist</sub>

**Wait, give medicine or empty the uterus for a confirmed early pregnancy loss?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Wait for natural passage / Mifepristone plus misoprostol, or misoprostol alone if unavailable / Suction procedure
- *It depends on:* bleeding and blood count, infection signs, uterine size, patient preference, mifepristone access, ability to return
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: early pregnancy loss; Society of Family Planning: medication management for early pregnancy loss
- *Documents:* [Society of Family Planning Clinical Recommendation: Medication management for early pregnancy…](https://doi.org/10.1016/j.contraception.2024.110805) (2025); [Early Pregnancy Loss (EPL): Emergency Dept. Management: combined mifepristone and misoprostol](https://www.acep.org/siteassets/sites/acep/media/by-medical-focus/early-pregnancy-loss/emergency-dept.-management---protocol---combined-mifepristone-and-misoprostol.pdf) (2026)
- <sub>`obstet-036`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Molar pregnancy and placental tumor</b> (3)</summary>

**How to empty the uterus, and where, in a suspected molar pregnancy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Suction under ultrasound guidance / Hysterectomy if childbearing is complete / Stabilize thyroid or lungs, then evacuate at a larger hospital
- *It depends on:* uterine size, vaginal bleeding, thyroid and blood pressure problems, breathlessness, childbearing complete, blood bank available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SOGC: gestational trophoblastic disease
- *Documents:* [Guideline No. 408: Management of Gestational Trophoblastic Diseases](https://doi.org/10.1016/j.jogc.2020.03.001) (2021)
- <sub>`obstet-223`, checked by an AI acting as a specialist</sub>

**Start chemotherapy when hormone levels stall or rise after a molar pregnancy?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Methotrexate or dactinomycin / Second suction for disease confined to the uterus / Repeat levels before deciding / Hysterectomy
- *It depends on:* hCG trend over weeks, new pregnancy excluded, tissue seen in uterus, chest X-ray, risk score, contraception, false-positive test
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* SOGC: gestational trophoblastic disease
- *Documents:* [Guideline No. 408: Management of Gestational Trophoblastic Diseases](https://doi.org/10.1016/j.jogc.2020.03.001) (2021); [Practical Guidelines for the Treatment of Gestational Trophoblastic Disease: Collaboration of…](https://doi.org/10.1200/jco-24-02326) (2025)
- <sub>`obstet-224`, checked by an AI acting as a specialist</sub>

**Use one drug or several for cancer arising from placental tissue?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Single drug / Multiple-drug chemotherapy at an expert center / Gentle low-dose start for very heavy disease / Immunotherapy or surgery after resistance
- *It depends on:* risk score, brain or liver spread, time since pregnancy, hCG level, earlier drug failure, placental site or epithelioid type
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* SOGC: gestational trophoblastic disease
- *Documents:* [Guideline No. 408: Management of Gestational Trophoblastic Diseases](https://doi.org/10.1016/j.jogc.2020.03.001) (2021); [Practical Guidelines for the Treatment of Gestational Trophoblastic Disease: Collaboration of…](https://doi.org/10.1200/jco-24-02326) (2025)
- <sub>`obstet-225`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Obstetric triage</b> (1)</summary>

**Which waiting patient in obstetric triage should be seen first?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* See at once / Place in the next free room / Keep waiting with a timed recheck
- *It depends on:* weeks of pregnancy, vital signs, bleeding, contractions or urge to push, baby's movement, time since arrival
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AWHONN: Maternal Fetal Triage Index; ACOG: hospital-based obstetric triage
- *Documents:* [Interrater Reliability Testing of the Maternal Fetal Triage Index](https://doi.org/10.1111/1552-6909.12762) (2015)
- <sub>`obstet-336`, draft</sub>

</details>

<details>
<summary><b>Ovarian cancer</b> (5)</summary>

**Give heated chemotherapy into the abdomen at the end of ovarian cancer surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgery without heated chemotherapy / Heated cisplatin during surgery after initial chemotherapy / Heated chemotherapy within a trial
- *It depends on:* surgery before or after chemotherapy, disease left behind, kidney function, age and fitness, bowel joins made, center experience
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: neoadjuvant chemotherapy in ovarian cancer
- *Documents:* [Neoadjuvant Chemotherapy for Newly Diagnosed, Advanced Ovarian Cancer: ASCO Guideline Clinical…](https://doi.org/10.1200/op-24-00999) (2025)
- <sub>`obstet-226`, checked by an AI acting as a specialist</sub>

**How much to remove when a teenager or young adult has a germ cell or borderline ovarian tumor?**

- *When:* Choose treatment · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Remove one ovary and tube, stage and keep the uterus / Cyst removal only in selected borderline tumors / Remove both ovaries and uterus
- *It depends on:* tumor markers, frozen section, other ovary, spread seen, childbearing wish, tumor type
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: ovarian cancer
- <sub>`obstet-227`, checked by an AI acting as a specialist</sub>

**Operate again when ovarian cancer returns more than six months after platinum?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Platinum combination, with or without bevacizumab / Second surgery, then platinum chemotherapy / Watch if a tumor marker rise is the only sign
- *It depends on:* time since platinum, number and place of deposits, full removal at first surgery, fluid in the abdomen, fitness, earlier drugs
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASCO: systemic treatment of recurrent ovarian cancer
- *Documents:* [Systemic Treatment of Ovarian Cancer Recurrence: ASCO Living Guideline, Version 2026.1.0](https://doi.org/10.1200/jco-26-01591) (2026)
- *Also faced in:* [Oncology](oncology.md)
- <sub>`obstet-228`, checked by an AI acting as a specialist</sub>

**Operate first or give chemotherapy first for advanced ovarian cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgery first / Chemotherapy, then surgery / Laparoscopy to decide
- *It depends on:* disease spread on CT, laparoscopy findings, frailty, albumin, chance of full removal, stage
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASCO/SGO: neoadjuvant chemotherapy in ovarian cancer; NCCN: ovarian cancer
- *Documents:* [Neoadjuvant Chemotherapy for Newly Diagnosed, Advanced Ovarian Cancer: ASCO Guideline Clinical…](https://doi.org/10.1200/op-24-00999) (2025); [ASCO neoadjuvant chemotherapy in ovarian cancer guideline: A SGO endorsement](https://doi.org/10.1016/j.ygyno.2025.12.004) (2026)
- <sub>`obstet-037`, checked by an AI acting as a specialist</sub>

**Which drug next when ovarian cancer returns within six months of platinum?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Mirvetuximab if folate receptor high, or trastuzumab deruxtecan if HER2-positive / Pembrolizumab with paclitaxel if PD-L1 positive / Relacorilant with nab-paclitaxel / Chemotherapy with or without bevacizumab
- *It depends on:* folate receptor level, PD-L1 and HER2 results, previous bevacizumab, number of prior regimens, bowel involvement, eye or lung disease, fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: systemic treatment of recurrent ovarian cancer; FDA: relacorilant label
- *Documents:* [Consensus Statement from the Society of Gynecologic Oncology of Canada on Folate Receptor α…](https://doi.org/10.3390/curroncol33060330) (2026); [Systemic Treatment of Ovarian Cancer Recurrence: ASCO Living Guideline, Version 2026.1.0](https://doi.org/10.1200/jco-26-01591) (2026); [Immunotherapy Approved for Platinum-resistant Gynecologic Cancers](https://www.aacr.org/patients-caregivers/progress-against-cancer/immunotherapy-approved-for-platinum-resistant-gynecologic-cancers/) (2026)
- <sub>`obstet-038`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Ovarian torsion</b> (2)</summary>

**Go to surgery for suspected ovarian torsion when Doppler still shows blood flow?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Laparoscopy now / Repeat ultrasound within hours / CT or MRI for another cause
- *It depends on:* sudden pain with vomiting, ovarian size, cyst, side of pain, pregnancy, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: adnexal torsion in adolescents; SOGC: adnexal torsion
- <sub>`obstet-039`, checked by an AI acting as a specialist</sub>

**Untwist and keep a dusky twisted ovary, or remove it?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Untwist and keep the ovary / Untwist and remove a benign cyst / Remove the ovary and tube
- *It depends on:* age and menopausal status, ovary appearance after untwisting, mass with cancer features, childbearing wish, other ovary present, tumor markers
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: adnexal torsion in adolescents; SOGC: adnexal torsion
- <sub>`obstet-229`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pelvic inflammatory disease</b> (2)</summary>

**Drain a pelvic abscess now, or give intravenous antibiotics first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Intravenous antibiotics and review in two to three days / Antibiotics plus image-guided drainage / Emergency surgery / Remove the device too if no improvement
- *It depends on:* sepsis or suspected rupture, abscess size, response after two to three days, menopause status, intrauterine device in place, pregnancy test
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: sexually transmitted infections treatment
- *Documents:* [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021)
- <sub>`obstet-230`, checked by an AI acting as a specialist</sub>

**Start antibiotics for mild pelvic tenderness before infection tests return?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Outpatient antibiotics now / Hospital admission for intravenous antibiotics / Antibiotics now plus ultrasound for abscess or another cause
- *It depends on:* tenderness on exam, sexual exposure, pregnancy test, fever, able to keep tablets down, recent intrauterine device, ovarian mass or abscess signs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: sexually transmitted infections treatment
- *Documents:* [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021)
- <sub>`obstet-040`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pelvic organ prolapse</b> (5)</summary>

**Add an anti-leak sling at prolapse surgery for someone who doesn't leak now?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Prolapse repair alone, sling later if needed / Repair plus sling in one operation / Stress test with prolapse reduced, then decide
- *It depends on:* leak on stress test with prolapse held up, vaginal or abdominal repair, past leakage, bladder emptying, wish to avoid second surgery, mesh concerns
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACOG/AUGS: pelvic organ prolapse
- *Documents:* [Pelvic Organ Prolapse: ACOG Practice Bulletin, Number 214](https://doi.org/10.1097/aog.0000000000003519) (2019)
- <sub>`obstet-231`, checked by an AI acting as a specialist</sub>

**Fit a pessary or operate for bothersome vaginal prolapse?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch if symptoms are mild / Pelvic floor therapy or pessary / Vaginal repair with own tissue or closure / Abdominal mesh suspension
- *It depends on:* symptom burden, compartment and stage, sexual activity, surgical risk, previous repair, hidden urine leakage
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG/AUGS: pelvic organ prolapse; FDA: transvaginal mesh for prolapse
- *Documents:* [Pelvic Organ Prolapse: ACOG Practice Bulletin, Number 214](https://doi.org/10.1097/aog.0000000000003519) (2019); [Nonoperative Management of Pelvic Organ Prolapse](https://doi.org/10.1097/aog.0000000000005121) (2023)
- <sub>`obstet-041`, checked by an AI acting as a specialist</sub>

**Which operation for a dropped uterus or vaginal top?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaginal suspension with own tissue / Keyhole mesh suspension to the sacrum / Suspension keeping the uterus / Vaginal closure if intercourse is no longer wanted
- *It depends on:* age and activity, earlier failed repair, wish to keep uterus or have children, sexual activity, surgical risk, view on mesh
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG/AUGS: pelvic organ prolapse; FDA: transvaginal mesh for prolapse
- *Documents:* [Pelvic Organ Prolapse: ACOG Practice Bulletin, Number 214](https://doi.org/10.1097/aog.0000000000003519) (2019)
- <sub>`obstet-232`, checked by an AI acting as a specialist</sub>

**Remove vaginal mesh that is exposed or painful?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaginal estrogen and review / Trim the exposed part / Full or partial removal at a specialist center / Watch if no symptoms
- *It depends on:* size of exposure, symptoms, organ involved on cystoscopy, mesh type, infection, estrogen use, specialist access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG/AUGS: mesh and graft complications; FDA: transvaginal mesh for prolapse
- <sub>`obstet-233`, checked by an AI acting as a specialist</sub>

**What to do about bleeding or a sore under a vaginal pessary?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove for weeks with vaginal estrogen, then refit / Change size or type / Ultrasound or biopsy for the bleeding / Offer surgery instead
- *It depends on:* uterus present, sore healed after pessary removed, pessary type and last change, estrogen suitable, discharge or fistula signs, dementia or lost follow-up
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG/AUGS: pelvic organ prolapse
- *Documents:* [Pelvic Organ Prolapse: ACOG Practice Bulletin, Number 214](https://doi.org/10.1097/aog.0000000000003519) (2019)
- <sub>`obstet-234`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Perinatal depression</b> (1)</summary>

**Which treatment for moderate or severe depression in the weeks after birth?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antidepressant such as sertraline with therapy / Zuranolone course / Psychotherapy alone / Emergency psychiatric assessment
- *It depends on:* symptom score and severity, thoughts of self-harm or harming the baby, past bipolar disorder or psychosis, breastfeeding, past drug response, help at home
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: treatment of perinatal mental health conditions; FDA: zuranolone label
- *Documents:* [Canadian Network for Mood and Anxiety Treatments 2024 Clinical Practice Guideline for the…](https://doi.org/10.1177/07067437241303031) (2025); [Zuranolone and Brexanolone for the Treatment of Postpartum Depression](https://doi.org/10.1097/aog.0000000000006093) (2026); [ZURZUVAE (zuranolone) capsules prescribing information](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/217369s004lbl.pdf) (2026)
- *Also faced in:* [Psychiatry and addiction](psychiatry-and-addiction.md)
- <sub>`obstet-235`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Perineal tears</b> (4)</summary>

**Vaginal birth or cesarean after an earlier tear through the anal sphincter?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaginal birth with tear prevention / Planned cesarean / Pelvic floor testing before deciding
- *It depends on:* leakage of stool or gas now, sphincter scan or pressure tests, wound breakdown last time, estimated weight, more births planned, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: obstetric lacerations at vaginal delivery; SOGC: obstetrical anal sphincter injuries
- *Documents:* [ACOG Practice Bulletin No. 198: Prevention and Management of Obstetric Lacerations at Vaginal…](https://doi.org/10.1097/aog.0000000000002841) (2018)
- <sub>`obstet-236`, checked by an AI acting as a specialist</sub>

**Repair a deep birth tear in the delivery room, or move to the operating room?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Delivery room repair with good pain relief / Operating room repair under anesthesia / Pack and call a specialist surgeon
- *It depends on:* sphincter or bowel lining torn, bleeding, pain relief working, lighting and exposure, repair skill, baby with parents
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: obstetric lacerations at vaginal delivery
- *Documents:* [ACOG Practice Bulletin No. 198: Prevention and Management of Obstetric Lacerations at Vaginal…](https://doi.org/10.1097/aog.0000000000002841) (2018)
- <sub>`obstet-237`, checked by an AI acting as a specialist</sub>

**Cut an episiotomy as the baby's head is being born?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No cut, with warm compress and slow birth of the head / Angled cut away from the anus / Change position and ease pushing first
- *It depends on:* fetal heart tracing, vacuum or forceps in use, tightness of the tissue, past sphincter tear, estimated weight, patient consent
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: obstetric lacerations at vaginal delivery
- *Documents:* [ACOG Practice Bulletin No. 198: Prevention and Management of Obstetric Lacerations at Vaginal…](https://doi.org/10.1097/aog.0000000000002841) (2018)
- <sub>`obstet-331`, draft</sub>

**Drain a painful vulvar or vaginal swelling after birth, or watch it?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ice, pain relief and marked rechecks / Open and drain in the operating room / Embolization when bleeding is deep or returns / Bladder catheter with close watch
- *It depends on:* growth over minutes, pulse and blood pressure, hemoglobin trend, pressure in the rectum, ability to pass urine, clotting problem
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: postpartum hemorrhage
- <sub>`obstet-238`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Permanent contraception</b> (1)</summary>

**Is the signed consent valid for tonight's tubal procedure under federal funding rules?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Go ahead tonight / Delay until the wait has passed / Use another method before discharge
- *It depends on:* date signed, due date and early birth, payer, age at signing, interpreter used, patient's wish today
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* HHS: Medicaid sterilization consent; ACOG: access to postpartum sterilization
- <sub>`obstet-374`, draft</sub>

</details>

<details>
<summary><b>Placenta accreta</b> (4)</summary>

**Add MRI when ultrasound is unclear about an abnormally attached placenta?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat ultrasound by an expert / Add MRI read by an expert / Plan as accreta on risk factors alone
- *It depends on:* number of past cesareans, placenta previa, ultrasound signs, placenta on the back wall, reader's experience, weeks of pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG/SMFM: placenta accreta spectrum; SOGC: placenta accreta spectrum
- <sub>`obstet-239`, checked by an AI acting as a specialist</sub>

**Plan birth at an accreta center when a low placenta lies over a cesarean scar?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transfer care to accreta center / Repeat imaging first / Local birth with blood bank ready
- *It depends on:* number of prior cesareans, placental position, ultrasound signs, MRI result, bleeding, distance to center
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACOG/SMFM: placenta accreta spectrum
- <sub>`obstet-042`, checked by an AI acting as a specialist</sub>

**Remove the uterus, leave the placenta in place, or cut out the affected part in known accreta?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cesarean hysterectomy with placenta left attached / Leave the placenta in place and follow closely / Remove the affected uterine wall and repair
- *It depends on:* depth and spread of attachment, bladder involvement, wish for future pregnancy, bleeding now, surgeon experience, ability to attend long follow-up
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG/SMFM: placenta accreta spectrum; SOGC: placenta accreta spectrum
- *Documents:* [Guidelines on Placenta Accreta Spectrum Disorders: A Systematic Review](https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2836561) (2025)
- <sub>`obstet-240`, checked by an AI acting as a specialist</sub>

**What next when accreta is found unexpectedly on opening the abdomen for cesarean?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pause, cover the uterus and call for expert help / Close and transfer when mother and baby are stable / Deliver away from the placenta and remove the uterus / Deliver, leave the placenta and transfer
- *It depends on:* bleeding now, fetal distress, placenta position, surgeons and blood on site, distance to an accreta center, baby already delivered
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SMFM: placenta accreta emergency checklist; ACOG/SMFM: placenta accreta spectrum
- *Documents:* [Society for Maternal-Fetal Medicine Special Statement: Emergency checklist, planning…](https://doi.org/10.1016/j.ajog.2023.09.001) (2024)
- <sub>`obstet-241`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Polycystic ovary syndrome</b> (5)</summary>

**How to protect the womb lining when periods are months apart in polycystic ovary syndrome?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Combined pill / Progestin tablets every few months / Hormonal intrauterine device / Sample the lining first
- *It depends on:* months since last bleed, lining thickness, body mass index, diabetes, contraception need, clot risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASRM: polycystic ovary syndrome; ACOG: polycystic ovary syndrome
- *Documents:* [Recommendations From the 2023 International Evidence-based Guideline for the Assessment and…](https://doi.org/10.1210/clinem/dgad463) (2023)
- <sub>`obstet-242`, checked by an AI acting as a specialist</sub>

**Which blood sugar test to use in polycystic ovary syndrome?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Two-hour glucose drink test / A1c or fasting glucose / Defer testing after a recent normal result at low risk
- *It depends on:* body mass index, family diabetes, past gestational diabetes, ethnicity, pregnancy plans, last result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASRM: polycystic ovary syndrome; ADA: diabetes screening
- *Documents:* [Recommendations From the 2023 International Evidence-based Guideline for the Assessment and…](https://doi.org/10.1210/clinem/dgad463) (2023)
- <sub>`obstet-243`, checked by an AI acting as a specialist</sub>

**Diagnose polycystic ovary syndrome in a teenager with irregular periods and acne?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Diagnose and treat / Label as at risk, treat symptoms and recheck later / Test for other hormone disorders
- *It depends on:* years since first period, cycle length, hair growth, androgen levels, thyroid and prolactin results, pregnancy test
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASRM: polycystic ovary syndrome
- *Documents:* [Recommendations From the 2023 International Evidence-based Guideline for the Assessment and…](https://doi.org/10.1210/clinem/dgad463) (2023)
- <sub>`obstet-043`, checked by an AI acting as a specialist</sub>

**What next when ovulation tablets fail in polycystic ovary syndrome?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Low-dose gonadotropin injections with ultrasound / Laparoscopic ovarian surgery / IVF or lab maturation of eggs
- *It depends on:* ovulation on tablets or not, age, body mass index, twin risk accepted, other infertility factors, cost
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASRM: polycystic ovary syndrome
- *Documents:* [Recommendations From the 2023 International Evidence-based Guideline for the Assessment and…](https://doi.org/10.1210/clinem/dgad463) (2023)
- <sub>`obstet-244`, checked by an AI acting as a specialist</sub>

**Which drug first to bring on ovulation in polycystic ovary syndrome?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Letrozole / Clomiphene with or without metformin / Weight treatment before ovulation drugs
- *It depends on:* pregnancy test, partner semen test, body mass index, tubal risk, ultrasound monitoring available, past drug response
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASRM: polycystic ovary syndrome; ACOG: polycystic ovary syndrome
- *Documents:* [Recommendations From the 2023 International Evidence-based Guideline for the Assessment and…](https://doi.org/10.1210/clinem/dgad463) (2023)
- <sub>`obstet-245`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Postmenopausal bleeding</b> (3)</summary>

**Look inside the uterus when bleeding returns after a normal or inadequate biopsy?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hysteroscopy with directed biopsy / Repeat office biopsy / Saline ultrasound first / Observe after one normal biopsy and thin lining
- *It depends on:* time since biopsy, enough tissue taken, lining thickness or polyp on scan, tamoxifen or estrogen use, obesity or diabetes, Lynch syndrome
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAGL: hysteroscopic biopsy for abnormal and postmenopausal bleeding; ACOG: endometrial evaluation in postmenopausal bleeding
- *Documents:* [Visually Directed Hysteroscopic Biopsy in the Evaluation of Abnormal Uterine Bleeding and…](https://doi.org/10.1016/j.jmig.2026.06.018) (2026)
- <sub>`obstet-246`, checked by an AI acting as a specialist</sub>

**Sample a thick womb lining found by chance after menopause without bleeding?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No action, report any bleeding / Office biopsy / Hysteroscopy with directed biopsy
- *It depends on:* lining thickness, fluid or polyp seen, tamoxifen or estrogen use, obesity or diabetes, Lynch syndrome, scan quality
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: endometrial evaluation in postmenopausal bleeding; SOGC: asymptomatic endometrial thickening
- <sub>`obstet-247`, checked by an AI acting as a specialist</sub>

**Ultrasound or biopsy first for a first episode of bleeding after menopause?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Transvaginal ultrasound first / Office biopsy first / Hysteroscopy with sampling
- *It depends on:* lining thickness if scanned, recurrence of bleeding, fibroids or poorly seen lining, tamoxifen or estrogen use, Lynch syndrome, obesity
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: endometrial evaluation in postmenopausal bleeding; AAGL: hysteroscopic biopsy for abnormal and postmenopausal bleeding
- *Documents:* [Visually Directed Hysteroscopic Biopsy in the Evaluation of Abnormal Uterine Bleeding and…](https://doi.org/10.1016/j.jmig.2026.06.018) (2026)
- <sub>`obstet-044`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Postpartum follow-up</b> (2)</summary>

**Book the first check after birth within days, within three weeks or later?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Contact within days / Visit or call by three weeks / Full visit only / Home nurse visit
- *It depends on:* blood pressure problems, mood history, wound or tear, feeding problems, diabetes or heart disease, access to care
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: optimizing postpartum care
- *Documents:* [ACOG Committee Opinion No. 736: Optimizing Postpartum Care](https://doi.org/10.1097/AOG.0000000000002633) (2018)
- <sub>`obstet-370`, draft</sub>

**Who acts when home blood pressure readings stop arriving after birth?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Text and call today / Nurse home visit / Ask an emergency contact to check / Bring in today
- *It depends on:* last readings, severity of preeclampsia, days since birth, drugs started, symptoms reported, phone or cuff problem
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: optimizing postpartum care; AIM: severe hypertension bundle
- <sub>`obstet-371`, draft</sub>

</details>

<details>
<summary><b>Postpartum hemorrhage</b> (11)</summary>

**Call the hemorrhage team on measured blood loss, or wait for changes in pulse and pressure?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Call the full team now / Treat at the bedside and remeasure in minutes / Continue routine checks
- *It depends on:* measured blood loss, rate of loss, pulse divided by blood pressure, uterine tone, starting hemoglobin, vaginal or cesarean birth
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACOG: quantitative blood loss in obstetric hemorrhage; ACOG: postpartum hemorrhage
- *Documents:* [Quantitative Blood Loss in Obstetric Hemorrhage: ACOG COMMITTEE OPINION SUMMARY, Number 794](https://doi.org/10.1097/aog.0000000000003565) (2019)
- <sub>`obstet-248`, checked by an AI acting as a specialist</sub>

**What next for heavy bleeding days to weeks after birth?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Uterus-contracting drugs plus antibiotics / Suction with ultrasound guidance / Scan for an artery fault, then embolization / Watch when light and stable
- *It depends on:* pulse and blood pressure, fever or tenderness, ultrasound for retained tissue, pregnancy test, cesarean or bleeding disorder, breastfeeding
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: postpartum hemorrhage; SOGC: postpartum hemorrhage
- <sub>`obstet-249`, checked by an AI acting as a specialist</sub>

**Crossmatch blood and alert the hemorrhage team before this birth, or keep routine preparation?**

- *When:* Risk and prognosis · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Blood type and antibody screen with routine care / Crossmatch blood and put the team and devices on standby / Move the birth to a hospital with a full blood bank and embolization
- *It depends on:* low placenta or suspected accreta, hemorrhage at a past birth, hemoglobin and platelets, clotting disorder or blood thinner, twins or very large baby, harmful red cell antibody or refusal of blood
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACOG: postpartum hemorrhage
- *Documents:* [Comparison of three antepartum risk assessment tools to predict significant postpartum…](https://doi.org/10.1111/trf.17320) (2023); [Interpretable machine learning predicts postpartum hemorrhage with severe maternal morbidity…](https://doi.org/10.1016/j.ajogmf.2024.101391) (2024)
- <sub>`obstet-315`, draft</sub>

**Give iron tablets, iron by vein or blood for low hemoglobin after birth?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Iron tablets / Iron by vein before discharge / Red cell transfusion
- *It depends on:* hemoglobin, symptoms on standing, bleeding stopped, ferritin, tolerance of tablets, heart disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: anemia in pregnancy; ACOG: postpartum hemorrhage
- <sub>`obstet-250`, checked by an AI acting as a specialist</sub>

**How to return a uterus that has turned inside out after birth?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Push back by hand at once with placenta attached / Relax the uterus with a drug, then push back / Open surgery to pull it back
- *It depends on:* blood pressure and pulse, bleeding, placenta still attached, cervix tightened, anesthesia present, minutes since it happened
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: postpartum hemorrhage
- <sub>`obstet-251`, checked by an AI acting as a specialist</sub>

**Move from drugs to a device or surgery when bleeding after birth continues?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Intrauterine balloon or vacuum device / Explore and repair in operating room / Embolization if stable / Compression sutures or hysterectomy
- *It depends on:* measured blood loss, pulse and blood pressure, uterine tone, retained tissue or tear, clotting tests, drugs already given
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: postpartum hemorrhage; SOGC: postpartum hemorrhage
- *Documents:* [ACOG Clinical Practice Update: Use of Nonsurgical Hemorrhage-Control Devices for Postpartum…](https://doi.org/10.1097/aog.0000000000006024) (2025)
- <sub>`obstet-045`, checked by an AI acting as a specialist</sub>

**Remove the placenta by hand now, or wait, when it has not come out?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Wait with an empty bladder and gentle cord pull / Remove by hand with pain relief and one antibiotic dose / Relax the uterus with nitroglycerin first / Ultrasound and surgical team when accreta is suspected
- *It depends on:* minutes since birth, blood loss, epidural or anesthesia, cord intact, past cesarean or accreta signs, cervix open
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: postpartum hemorrhage; SOGC: postpartum hemorrhage
- *Documents:* [Guideline No. 431: Postpartum Hemorrhage and Hemorrhagic Shock](https://doi.org/10.1016/j.jogc.2022.10.002) (2022)
- <sub>`obstet-252`, checked by an AI acting as a specialist</sub>

**Use a balloon or a suction device when drugs do not control bleeding from a soft uterus?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Suction device / Filled balloon / Go straight to surgery or embolization
- *It depends on:* vaginal or cesarean birth, uterus size, retained tissue excluded, cervix dilation, uterine shape or rupture, device and trained staff on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: hemorrhage-control devices for postpartum hemorrhage
- *Documents:* [ACOG Clinical Practice Update: Use of Nonsurgical Hemorrhage-Control Devices for Postpartum…](https://doi.org/10.1097/aog.0000000000006024) (2025)
- <sub>`obstet-253`, checked by an AI acting as a specialist</sub>

**Which drug next when oxytocin has not stopped bleeding after birth?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Tranexamic acid plus methylergonovine / Tranexamic acid plus carboprost / Tranexamic acid plus misoprostol
- *It depends on:* measured blood loss, hours since birth, high blood pressure, asthma, clot history, uterine tone
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: postpartum hemorrhage; SOGC: postpartum hemorrhage
- *Documents:* [Guideline No. 431: Postpartum Hemorrhage and Hemorrhagic Shock](https://doi.org/10.1016/j.jogc.2022.10.002) (2022)
- *Also faced in:* [Anesthesia and pain](anesthesia-and-pain.md)
- <sub>`obstet-046`, checked by an AI acting as a specialist</sub>

**Give fibrinogen early by clotting tests, or follow a fixed blood product ratio?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fixed-ratio massive transfusion / Add fibrinogen concentrate or cryoprecipitate by test result / Give fibrinogen before results when clots do not form
- *It depends on:* fibrinogen level, bedside clotting test on site, measured blood loss, placental separation or amniotic fluid embolism, platelets, products available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: postpartum hemorrhage; SOGC: postpartum hemorrhage
- *Documents:* [Guideline No. 431: Postpartum Hemorrhage and Hemorrhagic Shock](https://doi.org/10.1016/j.jogc.2022.10.002) (2022)
- <sub>`obstet-254`, checked by an AI acting as a specialist</sub>

**Move a patient to the postpartum ward after a heavy bleed, or keep her on the labor unit?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Move to the ward / Stay on the labor unit with close checks / Move to step-down or intensive care
- *It depends on:* measured blood loss, pulse and pressure trend, uterine tone, device still in place, hemoglobin, ward staffing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: postpartum hemorrhage; AWHONN: postpartum care staffing
- <sub>`obstet-344`, draft</sub>

</details>

<details>
<summary><b>Preconception care</b> (3)</summary>

**Give standard or high-dose folic acid before conception?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Standard daily supplement / High-dose supplement / High-dose supplement plus vitamin B12 check
- *It depends on:* previous baby with a neural tube defect, antiseizure drug, diabetes, body mass index, bowel surgery or malabsorption, time until conception
- *AI:* ● recommends. Today: early research
- *Guidance to check:* USPSTF: folic acid to prevent neural tube defects; SOGC: neural tube defects
- *Documents:* [Guideline No. 410: Prevention, Screening, Diagnosis, and Pregnancy Management for Fetal Neural…](https://doi.org/10.1016/j.jogc.2020.11.003) (2021); [Folic Acid Supplementation to Prevent Neural Tube Defects: US Preventive Services Task Force…](https://doi.org/10.1001/jama.2023.12876) (2023)
- <sub>`obstet-255`, checked by an AI acting as a specialist</sub>

**Stop a GLP-1 weight loss drug before a planned pregnancy, and when?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop one to two months ahead / Switch to insulin or metformin for diabetes / Continue with reliable contraception and delay conception
- *It depends on:* drug and its half-life, diabetes, conception timeline, contraceptive type and tirzepatide interaction, weight regain risk, unplanned exposure already
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: preexisting diabetes and pregnancy; FDA: semaglutide label
- *Documents:* [Preexisting Diabetes and Pregnancy: An Endocrine Society and European Society of Endocrinology…](https://doi.org/10.1210/clinem/dgaf288) (2025)
- <sub>`obstet-047`, checked by an AI acting as a specialist</sub>

**Support or advise against another pregnancy after uterine rupture or accreta with the uterus kept?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Support pregnancy with early scans and planned early cesarean at an expert center / Delay, image the scar and review / Avoid pregnancy with reliable contraception / Gestational carrier or adoption
- *It depends on:* site and size of the rupture or repair, months since surgery, scar thickness on imaging, blood lost last time, other children and wishes, access to an expert center
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG/SMFM: placenta accreta spectrum; ACOG: vaginal birth after cesarean
- <sub>`obstet-320`, draft</sub>

</details>

<details>
<summary><b>Preeclampsia</b> (15)</summary>

**Start low-dose aspirin early in pregnancy to prevent preeclampsia?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start aspirin / First-trimester risk testing before deciding / No aspirin
- *It depends on:* previous preeclampsia, chronic hypertension, diabetes or kidney or autoimmune disease, twins, first birth or obesity or age 35 and over, weeks of pregnancy
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* USPSTF: aspirin to prevent preeclampsia; SMFM: preeclampsia risk checklist for low-dose aspirin
- *Documents:* [Society for Maternal-Fetal Medicine Special Statement: Updated checklists for preeclampsia…](https://doi.org/10.1002/pmf2.70212) (2026)
- *Also faced in:* [Primary care and prevention](primary-care-and-prevention.md)
- <sub>`obstet-048`, checked by an AI acting as a specialist</sub>

**Send a patient with headache and high home blood pressure in the week after birth to hospital?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hospital now / Same-day clinic check / Recheck in minutes, then decide
- *It depends on:* blood pressure on repeat, headache or vision change, breathlessness, upper abdominal pain, preeclampsia in pregnancy, days since birth
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: preeclampsia; ACOG: optimizing postpartum care
- *Documents:* [Gestational Hypertension and Preeclampsia: ACOG Practice Bulletin, Number 222](https://doi.org/10.1097/aog.0000000000003891) (2020)
- <sub>`obstet-049`, checked by an AI acting as a specialist</sub>

**Send the placental protein blood test to judge the risk of severe preeclampsia soon?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Send the test and plan stay or transfer with the result / Decide on standard tests and signs alone / Admit now without the test when severe signs exist
- *It depends on:* weeks of pregnancy, blood pressure, urine protein, platelets and liver tests, single or twin, hospital bed level
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACOG: gestational hypertension and preeclampsia; FDA: sFlt-1/PlGF ratio test
- *Documents:* [Gestational Hypertension and Preeclampsia: ACOG Practice Bulletin, Number 222](https://doi.org/10.1097/aog.0000000000003891) (2020)
- <sub>`obstet-256`, checked by an AI acting as a specialist</sub>

**Treat new high blood pressure after 20 weeks as preeclampsia with severe features?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Admit as severe disease / Admit for observation and repeat labs / Outpatient checks twice weekly
- *It depends on:* blood pressure level and repeat, headache or vision change, platelets, liver enzymes, creatinine, placental blood marker ratio
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACOG: gestational hypertension and preeclampsia
- *Documents:* [Gestational Hypertension and Preeclampsia: ACOG Practice Bulletin, Number 222](https://doi.org/10.1097/aog.0000000000003891) (2020)
- <sub>`obstet-050`, checked by an AI acting as a specialist</sub>

**Move a patient with preeclampsia to a higher-level hospital before birth?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stabilize, give magnesium if severe, and transfer before birth / Stay locally with repeat tests and set transfer triggers / Deliver locally when transfer is unsafe, then move mother or baby
- *It depends on:* weeks of pregnancy, oxygen level and breathlessness, platelets and liver enzymes, creatinine, blood pressure control, fetal condition, local ICU and newborn unit
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACOG: gestational hypertension and preeclampsia; ACOG/SMFM: levels of maternal care
- *Documents:* [External Validation of the fullPIERS Risk Prediction Model in a U.S. Cohort of Individuals…](https://doi.org/10.1055/a-2452-8220) (2025); [Levels of Maternal Care: Obstetric Care Consensus No, 9](https://doi.org/10.1097/AOG.0000000000003383) (2019)
- <sub>`obstet-316`, draft</sub>

**Deliver at once, or gain a day or two for steroids, in HELLP syndrome before 34 weeks?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stabilize and deliver now / Give steroids and deliver within one to two days / Move to a specialist hospital, then deliver
- *It depends on:* platelet count and trend, liver enzymes, right upper abdominal pain, blood pressure control, weeks of pregnancy, fetal testing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: gestational hypertension and preeclampsia
- *Documents:* [Gestational Hypertension and Preeclampsia: ACOG Practice Bulletin, Number 222](https://doi.org/10.1097/aog.0000000000003891) (2020)
- <sub>`obstet-257`, checked by an AI acting as a specialist</sub>

**Deliver now or gain time in severe preeclampsia before 34 weeks?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Deliver after stabilizing / Give steroids and deliver in two days / Watch in a specialist hospital
- *It depends on:* weeks of pregnancy, blood pressure control, platelets and liver tests, oxygen level, fetal testing, steroid timing
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACOG: gestational hypertension and preeclampsia
- *Documents:* [Gestational Hypertension and Preeclampsia: ACOG Practice Bulletin, Number 222](https://doi.org/10.1097/aog.0000000000003891) (2020)
- <sub>`obstet-051`, checked by an AI acting as a specialist</sub>

**Watch preeclampsia without severe features before 37 weeks at home or in hospital?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with twice-weekly visits and home readings / Hospital stay until birth / Short admission for tests, then home
- *It depends on:* blood pressure readings, platelets and liver tests, symptoms, fetal growth and testing, home cuff and phone, distance from hospital
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACOG: gestational hypertension and preeclampsia
- *Documents:* [Gestational Hypertension and Preeclampsia: ACOG Practice Bulletin, Number 222](https://doi.org/10.1097/aog.0000000000003891) (2020)
- <sub>`obstet-258`, checked by an AI acting as a specialist</sub>

**What next when a patient seizes again while on magnesium?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat a magnesium bolus / Add a benzodiazepine or another antiseizure drug / Protect the airway and scan the brain once steady
- *It depends on:* magnesium level and pump check, breathing and oxygen, blood pressure, weakness or slow waking, blood sodium and glucose, birth done or not
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: gestational hypertension and preeclampsia
- *Documents:* [Gestational Hypertension and Preeclampsia: ACOG Practice Bulletin, Number 222](https://doi.org/10.1097/aog.0000000000003891) (2020)
- <sub>`obstet-259`, checked by an AI acting as a specialist</sub>

**Which drug first for very high blood pressure that persists in pregnancy or after birth?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Oral nifedipine / Intravenous labetalol / Intravenous hydralazine
- *It depends on:* blood pressure on repeat, pulse, asthma, heart failure, intravenous access, drugs already given
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: gestational hypertension and preeclampsia; ACOG: emergent therapy for severe hypertension in pregnancy
- *Documents:* [ACOG Committee Opinion No. 767: Emergent Therapy for Acute-Onset, Severe Hypertension During…](https://doi.org/10.1097/aog.0000000000003075) (2019)
- <sub>`obstet-052`, checked by an AI acting as a specialist</sub>

**How to run magnesium when kidney function is poor in preeclampsia?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Usual loading dose with a lower infusion / Loading dose alone, then guide by levels / Stop and check a level when reflexes fade
- *It depends on:* creatinine and trend, urine output, knee reflexes, breathing rate, magnesium level, severe features or seizure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: gestational hypertension and preeclampsia
- *Documents:* [Gestational Hypertension and Preeclampsia: ACOG Practice Bulletin, Number 222](https://doi.org/10.1097/aog.0000000000003891) (2020)
- <sub>`obstet-260`, checked by an AI acting as a specialist</sub>

**Stop magnesium sooner than a full day after birth in severe preeclampsia?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue for the usual full day / Stop early when stable and low risk / Extend after a seizure or lasting symptoms
- *It depends on:* hours since birth, magnesium given before birth, seizure or HELLP syndrome, blood pressure trend, headache or vision change, urine output and creatinine
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: gestational hypertension and preeclampsia
- *Documents:* [Gestational Hypertension and Preeclampsia: ACOG Practice Bulletin, Number 222](https://doi.org/10.1097/aog.0000000000003891) (2020)
- <sub>`obstet-332`, draft</sub>

**Lower or stop blood pressure tablets as readings fall in the weeks after birth?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Continue and recheck within days / Lower one drug at a time with home readings / Stop and keep measuring / Change to a long-term drug when pressure stays high
- *It depends on:* home readings, days since birth, dizziness, chronic hypertension before pregnancy, number and dose of drugs, breastfeeding
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: gestational hypertension and preeclampsia; ACOG: optimizing postpartum care
- <sub>`obstet-333`, draft</sub>

**Discharge after a birth with preeclampsia, and how soon to recheck blood pressure?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with remote monitoring / Home with clinic check within days / Stay another day
- *It depends on:* peak and current blood pressure, drug changes in past day, symptoms, home cuff and support, distance, days since birth
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: optimizing postpartum care; ACOG: gestational hypertension and preeclampsia
- *Documents:* [Gestational Hypertension and Preeclampsia: ACOG Practice Bulletin, Number 222](https://doi.org/10.1097/aog.0000000000003891) (2020); [Society for Maternal-Fetal Medicine Special Statement: Quality metrics for hypertensive…](https://doi.org/10.1002/pmf2.70023) (2025)
- <sub>`obstet-053`, checked by an AI acting as a specialist</sub>

**Who should follow heart risk after preeclampsia, and how soon?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Primary care visit within months with yearly checks / Cardiology or postpartum heart clinic / Kidney review when protein or pressure persists
- *It depends on:* preeclampsia severity and week of onset, blood pressure weeks after birth, chronic hypertension or diabetes, body mass index, kidney tests, primary care in place
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SMFM: hypertensive disorders and transition to primary care; ACOG: optimizing postpartum care
- *Documents:* [Society for Maternal-Fetal Medicine Special Statement: Quality metrics for hypertensive…](https://doi.org/10.1002/pmf2.70023) (2025)
- <sub>`obstet-261`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pregnancy dating</b> (2)</summary>

**Change the due date when the early scan disagrees with the last period?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Keep the last-period date / Change to the scan date / Use the IVF transfer date / Repeat the scan first
- *It depends on:* days of difference, weeks at scan, certainty of last period, cycle length, IVF transfer date, earlier scan
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: methods for estimating the due date; SOGC: gestational age by ultrasound
- *Documents:* [Guideline No. 388-Determination of Gestational Age by Ultrasound](https://doi.org/10.1016/j.jogc.2019.04.010) (2019)
- <sub>`obstet-262`, checked by an AI acting as a specialist</sub>

**Which delivery date to plan around when periods are unreliable and no early scan exists?**

- *When:* Diagnose · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Use scan-based date / Repeat scan in weeks before fixing date / Treat dates as uncertain and add fetal surveillance
- *It depends on:* scan measurements, last period recall, cycle regularity, single baby or twins, growth restriction signs, repeat scan growth
- *AI:* ● recommends. Today: authorized product, such as Delivery Date AI
- *Guidance to check:* ACOG: methods for estimating the due date; ACOG: suboptimally dated pregnancies
- *Documents:* [Committee Opinion No. 688: Management of Suboptimally Dated Pregnancies](https://doi.org/10.1097/aog.0000000000001949) (2017)
- <sub>`obstet-054`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Premenstrual disorders</b> (1)</summary>

**Which treatment first for severe premenstrual mood symptoms?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antidepressant daily or in the second half of the cycle / Combined pill with drospirenone / Cognitive behavioral therapy / Hormone-blocking injection for resistant cases
- *It depends on:* symptom diary over two cycles, thoughts of self-harm, need for contraception, clot risk and migraine aura, other mood disorder, past drug response
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: premenstrual disorders
- *Documents:* [Management of Premenstrual Disorders: ACOG Clinical Practice Guideline No. 7](https://doi.org/10.1097/aog.0000000000005426) (2023)
- <sub>`obstet-263`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Prenatal visit plan</b> (2)</summary>

**Do this prenatal visit by video, or in person?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Video visit with home readings / In-person visit / Short nurse visit for tests plus a video visit
- *It depends on:* weeks of pregnancy, tests or vaccines due, home blood pressure cuff, current risks, internet and privacy, travel burden
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: tailored prenatal care
- *Documents:* [Tailored Prenatal Care Delivery for Pregnant Individuals: ACOG Clinical Consensus No. 8](https://doi.org/10.1097/AOG.0000000000005889) (2025)
- <sub>`obstet-346`, draft</sub>

**How far apart should prenatal visits be for this patient?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Usual schedule / Fewer targeted visits with remote checks / Extra visits
- *It depends on:* medical and obstetric risks, weeks of pregnancy, past births, social needs, home monitoring, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: tailored prenatal care
- *Documents:* [Tailored Prenatal Care Delivery for Pregnant Individuals: ACOG Clinical Consensus No. 8](https://doi.org/10.1097/AOG.0000000000005889) (2025)
- <sub>`obstet-347`, draft</sub>

</details>

<details>
<summary><b>Preterm birth</b> (8)</summary>

**Treat a short cervix found at the mid-pregnancy scan with progesterone or a stitch?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaginal progesterone / Cervical stitch / Repeat length in one to two weeks
- *It depends on:* cervical length, previous preterm birth, dilation on exam, twins, weeks of pregnancy, contractions or infection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: prediction and prevention of preterm birth; SMFM: short cervix management
- *Documents:* [SMFM Consult Series #70: Management of short cervix in individuals without a history of…](https://doi.org/10.1016/j.ajog.2024.05.006) (2024); [Prediction and Prevention of Spontaneous Preterm Birth: ACOG Practice Bulletin, Number 234](https://doi.org/10.1097/aog.0000000000004479) (2021)
- <sub>`obstet-055`, checked by an AI acting as a specialist</sub>

**Which prevention to offer in pregnancy after an earlier spontaneous preterm birth?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cervical length scans, stitch only if short / Vaginal progesterone / Planned stitch early in pregnancy
- *It depends on:* weeks at earlier birth, painless dilation before, cervical length now, single baby or twins, earlier stitch, injected progesterone before
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SMFM: withdrawal of injected progesterone; ACOG: prediction and prevention of preterm birth
- *Documents:* [Society for Maternal-Fetal Medicine Statement: Response to the Food and Drug Administration's…](https://doi.org/10.1016/j.ajog.2023.04.012) (2023); [Prediction and Prevention of Spontaneous Preterm Birth: ACOG Practice Bulletin, Number 234](https://doi.org/10.1097/aog.0000000000004479) (2021)
- <sub>`obstet-264`, checked by an AI acting as a specialist</sub>

**Is this preterm labor real enough to admit, treat and transfer?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Cervical length plus fibronectin, then decide / Admit and treat now / Observe and re-examine in hours
- *It depends on:* cervical length, fetal fibronectin, contractions and dilation, previous preterm birth, weeks of pregnancy, distance to newborn ICU
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACOG: management of preterm labor; ACOG: prediction and prevention of preterm birth
- *Documents:* [Prediction and Prevention of Spontaneous Preterm Birth: ACOG Practice Bulletin, Number 234](https://doi.org/10.1097/aog.0000000000004479) (2021)
- <sub>`obstet-056`, checked by an AI acting as a specialist</sub>

**Give antenatal steroids to a patient likely to deliver between 34 and 37 weeks?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give one course / Withhold / Reassess after observation
- *It depends on:* chance of birth within a week, prior steroid course, diabetes, infection, twins, planned cesarean
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SMFM: late preterm antenatal steroids; ACOG: antenatal corticosteroid therapy
- *Documents:* [Society for Maternal-Fetal Medicine Consult Series #58: Use of antenatal corticosteroids for…](https://doi.org/10.1016/j.ajog.2021.07.023) (2021)
- <sub>`obstet-057`, checked by an AI acting as a specialist</sub>

**Place a rescue stitch when the cervix is open and membranes show before 24 weeks?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Rescue stitch / Watch without a stitch / Amniocentesis for infection first / Offer ending the pregnancy
- *It depends on:* dilation, bulging membranes, fever or uterine tenderness, contractions or bleeding, weeks of pregnancy, amniotic fluid test
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: cerclage for cervical insufficiency; SMFM: short cervix management
- <sub>`obstet-265`, checked by an AI acting as a specialist</sub>

**Start magnesium for brain protection before an expected very preterm birth?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start now / Hold until birth is closer / Withhold
- *It depends on:* weeks of pregnancy, hours until birth, kidney function, muscle disease such as myasthenia, dose already given, plan for newborn care
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG/SMFM: magnesium sulfate use in obstetrics
- *Documents:* [Committee Opinion No 652: Magnesium Sulfate Use in Obstetrics](https://doi.org/10.1097/aog.0000000000001267) (2016)
- <sub>`obstet-266`, checked by an AI acting as a specialist</sub>

**Start steroids at 22 to 23 weeks when birth looks near?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start now with active newborn care planned / Wait until parents have decided / Comfort care without steroids
- *It depends on:* exact weeks, family plan for newborn care, hospital's newborn ICU level, hours until birth, infection, estimated weight
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG/SMFM: periviable birth; SMFM: previable and periviable membrane rupture
- *Documents:* [Society for Maternal-Fetal Medicine Consult Series #71: Management of previable and periviable…](https://doi.org/10.1016/j.ajog.2024.07.016) (2024)
- <sub>`obstet-267`, checked by an AI acting as a specialist</sub>

**Which drug, if any, to slow preterm labor?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Nifedipine / Indomethacin / Magnesium / No labor-stopping drug
- *It depends on:* weeks of pregnancy, time needed for steroids or transfer, infection or bleeding, heart disease, blood pressure, magnesium already running
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: management of preterm labor; ACOG/SMFM: magnesium sulfate use in obstetrics
- *Documents:* [Committee Opinion No 652: Magnesium Sulfate Use in Obstetrics](https://doi.org/10.1097/aog.0000000000001267) (2016); [Atosiban versus placebo for threatened preterm birth (APOSTEL 8): a multicentre, randomised…](https://doi.org/10.1016/s0140-6736%2825%2900295-8) (2025)
- <sub>`obstet-268`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Previous cesarean</b> (4)</summary>

**Allow labor after two past cesareans, or a short gap since the last one?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Planned labor with continuous monitoring / Planned repeat cesarean / Labor only if it starts by itself
- *It depends on:* number and type of scars, months since last birth, previous vaginal birth, reason for past cesareans, body mass index, surgical team on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: vaginal birth after cesarean
- *Documents:* [ACOG Practice Bulletin No. 205: Vaginal Birth After Cesarean Delivery](https://doi.org/10.1097/aog.0000000000003078) (2019)
- <sub>`obstet-269`, checked by an AI acting as a specialist</sub>

**Try for vaginal birth after a previous cesarean?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Planned vaginal birth / Repeat cesarean / Transfer to a hospital able to support it
- *It depends on:* type of uterine scar, previous vaginal birth, reason for first cesarean, body mass index, labor type, emergency surgery access
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACOG: vaginal birth after cesarean
- *Documents:* [ACOG Practice Bulletin No. 205: Vaginal Birth After Cesarean Delivery](https://doi.org/10.1097/aog.0000000000003078) (2019)
- <sub>`obstet-058`, checked by an AI acting as a specialist</sub>

**Which week to plan cesarean when the scar runs up the body of the uterus?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Cesarean at 36 to 37 weeks / Earlier cesarean after a past rupture / Up to 39 weeks when only a shallow fibroid was removed
- *It depends on:* vertical or upper scar on surgical record, past rupture or opening, deep fibroid removal, contractions, certainty of dates, steroids given
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: medically indicated late-preterm and early-term deliveries
- *Documents:* [Medically Indicated Late-Preterm and Early-Term Deliveries: ACOG Committee Opinion, Number 831](https://doi.org/10.1097/aog.0000000000004447) (2021)
- <sub>`obstet-270`, checked by an AI acting as a specialist</sub>

**How to induce labor when there is a cesarean scar?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Oxytocin with careful rate rises / Balloon catheter, then oxytocin / Wait for labor when safe / Repeat cesarean
- *It depends on:* scar type, cervix readiness score, previous vaginal birth, reason for induction, contraction rate, surgical team on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: vaginal birth after cesarean
- *Documents:* [ACOG Practice Bulletin No. 205: Vaginal Birth After Cesarean Delivery](https://doi.org/10.1097/aog.0000000000003078) (2019)
- <sub>`obstet-271`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Problems after gynecologic surgery</b> (1)</summary>

**Treat worsening belly pain days after gynecologic laparoscopy as bowel injury until proven otherwise?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* CT with contrast and surgical review today / Return to the operating room now / Observe in hospital with repeat exam in hours
- *It depends on:* pain trend since surgery, pulse and temperature, white cell count and lactate, vomiting or swollen belly, adhesions or heat used at surgery, drain or wound fluid
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`obstet-328`, draft</sub>

</details>

<details>
<summary><b>Problems during uterine procedures</b> (2)</summary>

**Look inside the abdomen or observe when an instrument goes through the womb wall?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop and observe with repeat checks / Laparoscopy now / Open surgery for bowel injury or heavy bleeding / Finish emptying the uterus under direct view
- *It depends on:* instrument used and whether suction or heat was on, bleeding, pulse and blood pressure, belly pain, bowel or fat seen, pregnancy tissue left behind
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`obstet-327`, draft</sub>

**Stop the hysteroscopy when the body has absorbed too much fluid?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop now, check sodium and watch / Finish quickly with minute-by-minute fluid count when below the limit / Stop and treat fluid overload or low sodium in a monitored bed
- *It depends on:* measured fluid deficit, fluid type with or without salt, blood sodium, heart or kidney disease, oxygen level, work left to do
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAGL: hysteroscopic distending media
- *Documents:* [AAGL Practice Report: Practice Guidelines for the Management of Hysteroscopic Distending Media](https://doi.org/10.1016/j.jmig.2012.12.002) (2013)
- <sub>`obstet-326`, draft</sub>

</details>

<details>
<summary><b>Reduced fetal movement</b> (2)</summary>

**Bring in a patient who reports the baby moving less?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fetal monitoring now / Monitoring plus ultrasound / Two-hour movement count, then decide
- *It depends on:* weeks of pregnancy, hours since normal movement, growth restriction, bleeding, hypertension or diabetes, previous stillbirth
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: antepartum fetal surveillance; SOGC: fetal health surveillance
- <sub>`obstet-059`, checked by an AI acting as a specialist</sub>

**Deliver after repeated visits for less movement when all tests are normal?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue with repeat testing / Induce at 39 weeks or later / Induce before 39 weeks after senior review
- *It depends on:* weeks of pregnancy, number of episodes, growth and fluid, placental risk factors, cervix readiness, patient worry
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: antepartum fetal surveillance; SOGC: antenatal fetal health surveillance
- <sub>`obstet-272`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Repeated pregnancy loss</b> (3)</summary>

**Which tests after a second pregnancy loss?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Antibody, thyroid and uterine cavity tests / Same tests plus chromosome test on pregnancy tissue / Add chromosome tests on both parents / Wait until a third loss
- *It depends on:* age, weeks at each loss, placental tissue available, clot history, thyroid or diabetes symptoms, earlier live birth
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASRM: recurrent pregnancy loss
- *Documents:* [Recurrent pregnancy loss: a committee opinion](https://doi.org/10.1016/j.fertnstert.2026.03.001) (2026)
- <sub>`obstet-273`, checked by an AI acting as a specialist</sub>

**Cut a uterine septum after pregnancy loss or infertility?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hysteroscopic division of the septum / Try again without surgery / Confirm the shape with better imaging first
- *It depends on:* number and timing of losses, septum shape on 3D ultrasound or MRI, age, past breech or preterm birth, infertility length
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASRM: uterine septum
- *Documents:* [Evidence-based diagnosis and treatment for uterine septum: a guideline](https://doi.org/10.1016/j.fertnstert.2024.02.033) (2024)
- <sub>`obstet-274`, checked by an AI acting as a specialist</sub>

**Give progesterone in early pregnancy after repeated unexplained losses?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaginal progesterone if bleeding starts / Progesterone from the positive test / No drug, with early scans and support
- *It depends on:* number of past losses, bleeding in this pregnancy, scan findings, IVF or natural cycle, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASRM: recurrent pregnancy loss; ACOG: early pregnancy loss
- *Documents:* [Recurrent pregnancy loss: a committee opinion](https://doi.org/10.1016/j.fertnstert.2026.03.001) (2026)
- <sub>`obstet-275`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Results after triage visit</b> (1)</summary>

**Who acts on a urine or genital culture that returns after discharge from obstetric triage?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Call and treat today / Send to the prenatal clinic with a due time / Confirm current drug covers it and record
- *It depends on:* germ and drug sensitivity, treatment already given, allergy, weeks of pregnancy, working phone number, next visit
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: hospital-based obstetric triage; CDC: sexually transmitted infections
- <sub>`obstet-372`, draft</sub>

</details>

<details>
<summary><b>Rh sensitization</b> (4)</summary>

**Start artery Doppler scans once a harmful red cell antibody is found?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Fetal typing from maternal blood first / Repeat titers monthly / Doppler scans now
- *It depends on:* antibody type, titer and trend, previous affected baby, partner and fetal blood type, weeks of pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: alloimmunization in pregnancy; SMFM: fetal red cell antigen screening
- *Documents:* [Society for Maternal-Fetal Medicine Statement: Evaluation and management of cell-free DNA…](https://doi.org/10.1002/pmf2.70339) (2026); [ACOG Clinical Practice Update: Paternal and Fetal Genotyping in the Management of…](https://doi.org/10.1097/aog.0000000000005630) (2024); [Society for Maternal-Fetal Medicine (SMFM) Clinical Guideline #8: the fetus at risk for…](https://doi.org/10.1016/j.ajog.2015.01.059) (2015)
- <sub>`obstet-276`, checked by an AI acting as a specialist</sub>

**Give Rh immune globulin for bleeding or loss before 12 weeks?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give Rh immune globulin / Withhold after counseling / Test Rh type first when unknown and it causes no delay
- *It depends on:* Rh type, antibody screen, weeks of pregnancy, procedure or medicine planned, product supply, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: Rh D immune globulin in early pregnancy; SMFM: Rh D immune globulin in early pregnancy
- *Documents:* [ACOG Clinical Practice Update: Rh D Immune Globulin Administration After Abortion or Pregnancy…](https://doi.org/10.1097/aog.0000000000005733) (2024); [Society for Maternal-Fetal Medicine Statement: RhD immune globulin after spontaneous or…](https://doi.org/10.1016/j.ajog.2024.02.288) (2024)
- <sub>`obstet-060`, checked by an AI acting as a specialist</sub>

**Skip Rh immune globulin when fetal typing is Rh-negative during a shortage?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Give the usual dose / Skip the pregnancy dose and type the newborn / Save supply for after birth
- *It depends on:* fetal typing result and test limits, product stock, weeks of pregnancy, bleeding event, prior antibodies, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SMFM: fetal red cell antigen screening; SOGC: prevention of Rh D alloimmunization
- *Documents:* [Society for Maternal-Fetal Medicine Statement: Evaluation and management of cell-free DNA…](https://doi.org/10.1002/pmf2.70339) (2026)
- <sub>`obstet-277`, checked by an AI acting as a specialist</sub>

**Transfuse the fetus or deliver when Doppler suggests severe anemia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fetal blood sampling with transfusion / Deliver now / Repeat Doppler within days
- *It depends on:* artery speed, hydrops, weeks of pregnancy, past fetal transfusions, distance to fetal center, steroids given
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* SMFM: fetus at risk for anemia; ACOG: alloimmunization in pregnancy
- *Documents:* [Society for Maternal-Fetal Medicine (SMFM) Clinical Guideline #8: the fetus at risk for…](https://doi.org/10.1016/j.ajog.2015.01.059) (2015)
- <sub>`obstet-278`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Same-day hysterectomy discharge</b> (1)</summary>

**Send home the same day after keyhole hysterectomy, or keep overnight?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home today with a next-day call / Overnight stay / Home with a catheter and early visit
- *It depends on:* operation time and blood loss, pain and nausea control, passed urine, sleep apnea or heart disease, travel time, helper at home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAGL: same-day discharge after minimally invasive hysterectomy; ERAS Society: gynecologic surgery
- <sub>`obstet-379`, draft</sub>

</details>

<details>
<summary><b>Sepsis in pregnancy</b> (3)</summary>

**Treat fever with a fast pulse in a pregnant or postpartum patient as sepsis now?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Start sepsis bundle and antibiotics now / Antibiotics for a local infection with hourly checks / Observe and repeat vital signs
- *It depends on:* pulse and breathing rate, blood pressure, mental state, lactate, likely source, days since birth or surgery
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* SMFM: sepsis during pregnancy and the puerperium; SCCM: sepsis management
- *Documents:* [Society for Maternal-Fetal Medicine Consult Series #67: Maternal sepsis](https://doi.org/10.1016/j.ajog.2023.05.019) (2023)
- <sub>`obstet-068`, checked by an AI acting as a specialist</sub>

**Empty the uterus now for sepsis from womb infection, even before the baby can survive?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotics and prompt emptying of the uterus / Induce birth with drugs when stable enough / Antibiotics while another source is treated / Transfer at once where care cannot be given
- *It depends on:* blood pressure and lactate, evidence of womb infection, weeks of pregnancy, fetal heartbeat, cervix dilation, state law exceptions
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SMFM: sepsis during pregnancy and the puerperium
- *Documents:* [Society for Maternal-Fetal Medicine Consult Series #67: Maternal sepsis](https://doi.org/10.1016/j.ajog.2023.05.019) (2023)
- <sub>`obstet-279`, checked by an AI acting as a specialist</sub>

**Operate for suspected group A strep infection days after birth, or treat with drugs first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Penicillin plus clindamycin and early surgical review / Explore and remove dead tissue or uterus now / CT first when stable / Add immune globulin in toxic shock
- *It depends on:* pain out of proportion, fast pulse and low pressure, gas or swelling on scan, culture result, sore throat contact, response in first hours
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SMFM: sepsis during pregnancy and the puerperium; IDSA: skin and soft tissue infections
- *Documents:* [Society for Maternal-Fetal Medicine Consult Series #67: Maternal sepsis](https://doi.org/10.1016/j.ajog.2023.05.019) (2023)
- <sub>`obstet-280`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Severe pregnancy vomiting</b> (3)</summary>

**Admit for pregnancy vomiting, or give fluids and send home?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fluids with thiamine, then home / Admit for fluids, thiamine and electrolytes / Home on a new oral drug
- *It depends on:* weight loss, able to keep down drink and tablets, potassium and kidney tests, confusion or eye signs, number of visits, home support
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: nausea and vomiting of pregnancy
- *Documents:* [ACOG Practice Bulletin No. 189: Nausea And Vomiting Of Pregnancy](https://doi.org/10.1097/aog.0000000000002456) (2018)
- <sub>`obstet-281`, checked by an AI acting as a specialist</sub>

**Treat a low thyroid-stimulating hormone found during severe pregnancy vomiting?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Recheck in weeks without drugs / Test for Graves disease / Start an antithyroid drug with endocrinology
- *It depends on:* free thyroid hormone level, goiter or eye signs, receptor antibodies, weeks of pregnancy, symptoms before pregnancy, twins or molar pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: thyroid disease in pregnancy; ATA: thyroid disease in pregnancy
- *Documents:* [American Thyroid Association 2026 Guidelines for Thyroid Disease in Preconception, Pregnancy,…](https://doi.org/10.1177/10507256261445624) (2026); [ACOG Practice Bulletin No. 189: Nausea And Vomiting Of Pregnancy](https://doi.org/10.1097/aog.0000000000002456) (2018)
- <sub>`obstet-282`, checked by an AI acting as a specialist</sub>

**Which drug next when vitamin B6 with doxylamine has not controlled the vomiting?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Metoclopramide or promethazine / Ondansetron / Mirtazapine / Steroid course for resistant cases
- *It depends on:* weeks of pregnancy, drugs tried, weight loss, potassium and ECG, constipation or sleepiness, low mood
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: nausea and vomiting of pregnancy; AGA: pregnancy-related gastrointestinal disease
- *Documents:* [AGA Clinical Practice Update on Pregnancy-Related Gastrointestinal and Liver Disease: Expert…](https://doi.org/10.1053/j.gastro.2024.06.014) (2024); [Mirtazapine or ondansetron for hyperemesis gravidarum: a randomized placebo-controlled trial](https://doi.org/10.1016/j.ajog.2025.12.061) (2026); [ACOG Practice Bulletin No. 189: Nausea And Vomiting Of Pregnancy](https://doi.org/10.1097/aog.0000000000002456) (2018)
- <sub>`obstet-283`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Shoulder dystocia</b> (2)</summary>

**Plan vaginal birth or cesarean after a past shoulder dystocia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaginal birth with a prepared team / Planned cesarean / Induction near term when the baby is growing large
- *It depends on:* injury to the earlier baby, earlier birth weight, current estimated weight, diabetes, weeks of pregnancy, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: shoulder dystocia; ACOG: macrosomia
- *Documents:* [Macrosomia: ACOG Practice Bulletin, Number 216](https://doi.org/10.1097/aog.0000000000003606) (2020)
- <sub>`obstet-284`, checked by an AI acting as a specialist</sub>

**Which step next when leg bending and pressure above the pubic bone have not freed the shoulders?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Deliver the back arm / Turn the shoulders from inside / Roll onto hands and knees / Last-resort steps such as pushing the head back for cesarean
- *It depends on:* minutes since the head was born, back arm within reach, epidural or free movement, room for a hand, team present, estimated weight
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: shoulder dystocia
- *Also faced in:* [Emergency medicine](emergency-medicine.md)
- <sub>`obstet-285`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Stillbirth</b> (6)</summary>

**Which tests to offer after a stillbirth to find the cause?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Autopsy, placental and genetic tests plus targeted maternal blood tests / Placental and genetic tests with external exam or imaging, no autopsy / Placental exam alone by parental choice
- *It depends on:* fetal and placental appearance, weeks of pregnancy, growth restriction, maternal diabetes or hypertension, parental wishes on autopsy, previous losses
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG/SMFM: management of stillbirth
- *Documents:* [Management of Stillbirth: Obstetric Care Consensus No, 10](https://doi.org/10.1097/aog.0000000000003719) (2020); [Society for Maternal-Fetal Medicine Special Statement: Checklists for management of…](https://doi.org/10.1002/pmf2.70024) (2025)
- <sub>`obstet-069`, checked by an AI acting as a specialist</sub>

**Start regular fetal testing late in pregnancy when risks such as age, obesity or IVF add up?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Routine visits with advice on fetal movement / Weekly fetal testing until birth / Growth scans, with testing if growth slows / Offer birth at 39 weeks
- *It depends on:* mother's age, body mass index before pregnancy, IVF, high blood pressure or diabetes, fetal growth and placenta findings, weeks of pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: outpatient antenatal fetal surveillance
- *Documents:* [Indications for Outpatient Antenatal Fetal Surveillance: ACOG Committee Opinion, Number 828](https://doi.org/10.1097/AOG.0000000000004407) (2021)
- <sub>`obstet-318`, draft</sub>

**How and when to deliver after a stillbirth is diagnosed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Induce with misoprostol or oxytocin / Surgical emptying in the second trimester / Go home and return within days / Repeat cesarean in selected cases
- *It depends on:* weeks of pregnancy, previous cesarean or other scar, clotting tests, infection or bleeding, wish for autopsy and holding the baby, patient readiness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG/SMFM: management of stillbirth
- *Documents:* [Society for Maternal-Fetal Medicine Special Statement: Checklists for management of…](https://doi.org/10.1002/pmf2.70024) (2025)
- <sub>`obstet-286`, checked by an AI acting as a specialist</sub>

**When to deliver in a pregnancy after an earlier unexplained stillbirth?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Deliver at 39 weeks / Deliver at 37 to 38 weeks after counseling / Await labor with fetal testing
- *It depends on:* weeks at previous loss, cause found or not, fetal growth and testing now, maternal anxiety, diabetes or hypertension, cervix readiness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG/SMFM: management of stillbirth; ACOG: medically indicated late-preterm and early-term deliveries
- *Documents:* [Society for Maternal-Fetal Medicine Special Statement: Checklists for management of…](https://doi.org/10.1002/pmf2.70024) (2025); [Medically Indicated Late-Preterm and Early-Term Deliveries: ACOG Committee Opinion, Number 831](https://doi.org/10.1097/aog.0000000000004447) (2021)
- <sub>`obstet-070`, checked by an AI acting as a specialist</sub>

**When to start fetal testing in the pregnancy after a stillbirth?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Weekly testing from about 32 weeks / Start one to two weeks before the earlier loss / Growth scans with testing only if a problem appears
- *It depends on:* week and cause of the loss, fetal growth now, diabetes or hypertension, antiphospholipid antibodies, parental anxiety, fetal movement
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG/SMFM: management of stillbirth; ACOG: antepartum fetal surveillance
- *Documents:* [Management of Stillbirth: Obstetric Care Consensus No, 10](https://doi.org/10.1097/aog.0000000000003719) (2020); [Society for Maternal-Fetal Medicine Special Statement: Checklists for management of…](https://doi.org/10.1002/pmf2.70024) (2025)
- <sub>`obstet-287`, checked by an AI acting as a specialist</sub>

**Where should a patient recover after a stillbirth: near newborns or on another unit?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Room away from newborns on the same unit / Another ward with obstetric nurse visits / Early discharge with home contact
- *It depends on:* the family's wishes, bleeding or blood pressure problems, staff trained in bereavement care, free rooms, medical needs
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACOG/SMFM: management of stillbirth
- <sub>`obstet-345`, draft</sub>

</details>

<details>
<summary><b>Substance use in pregnancy</b> (1)</summary>

**Which treatment for opioid use disorder found in pregnancy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Buprenorphine / Methadone through a treatment program / Continue current stable medication / Supervised withdrawal only if treatment is refused
- *It depends on:* current opioid and route, withdrawal signs, weeks of pregnancy, past treatment response, other sedatives or alcohol, distance to a treatment program
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: opioid use and opioid use disorder in pregnancy; SAMHSA: opioid use disorder in pregnancy
- <sub>`obstet-288`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Trauma in pregnancy</b> (1)</summary>

**How long to monitor after a car crash or fall in the second half of pregnancy?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Monitor for several hours, then home / Admit for a day of monitoring / Immediate delivery for placental separation with fetal distress
- *It depends on:* contractions, vaginal bleeding or fluid, abdominal pain or tenderness, fetal heart tracing, mechanism and seat belt marks, Rh type
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SOGC: management of the pregnant trauma patient; EAST: trauma in pregnancy
- *Documents:* [Trauma in pregnancy: A systematic review, meta-analysis, and practice management guideline…](https://doi.org/10.1097/ta.0000000000004661) (2025); [Pregnancy in trauma-A Western Trauma Association algorithm](https://doi.org/10.1097/ta.0000000000003740) (2022)
- <sub>`obstet-289`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Twins and more</b> (8)</summary>

**Which follow-up when the first scan can't show if twins share a placenta?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat the scan before 14 weeks / Send images for expert review / Follow as shared placenta until proven otherwise
- *It depends on:* weeks of pregnancy, membrane thickness and shape, number of placentas, fetal sexes, stored early images
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SMFM: twin-twin transfusion syndrome; SOGC: monochorionic twin pregnancies
- *Documents:* [Society for Maternal-Fetal Medicine Consult Series #72: Twin-twin transfusion syndrome and…](https://doi.org/10.1016/j.ajog.2024.07.017) (2024); [Guideline No. 440: Management of Monochorionic Twin Pregnancies](https://doi.org/10.1016/j.jogc.2023.05.018) (2023)
- <sub>`obstet-290`, checked by an AI acting as a specialist</sub>

**Attempt vaginal birth when the first twin is head down and the second is not?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaginal birth with breech extraction / Vaginal birth with an attempt to turn the second twin / Planned cesarean
- *It depends on:* estimated weights and gap, weeks of pregnancy, skill in breech extraction, operating room access, previous cesarean, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: multifetal gestations; SOGC: dichorionic twin pregnancies
- *Documents:* [Multifetal Gestations: Twin, Triplet, and Higher-Order Multifetal Pregnancies: ACOG Practice…](https://doi.org/10.1097/aog.0000000000004397) (2021); [Guideline No. 428: Management of Dichorionic Twin Pregnancies](https://doi.org/10.1016/j.jogc.2022.05.002) (2022)
- <sub>`obstet-291`, checked by an AI acting as a specialist</sub>

**Deliver healthy twins this week or continue the pregnancy?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Deliver now / Continue with regular testing / Admit for daily monitoring until delivery
- *It depends on:* shared placenta or shared sac, weeks of pregnancy, growth gap, blood pressure, earlier laser, position of first twin
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: medically indicated late-preterm and early-term deliveries; ACOG: multifetal gestations
- *Documents:* [Medically Indicated Late-Preterm and Early-Term Deliveries: ACOG Committee Opinion, Number 831](https://doi.org/10.1097/aog.0000000000004447) (2021); [Multifetal Gestations: Twin, Triplet, and Higher-Order Multifetal Pregnancies: ACOG Practice…](https://doi.org/10.1097/aog.0000000000004397) (2021)
- <sub>`obstet-292`, checked by an AI acting as a specialist</sub>

**Deliver the surviving twin or continue the pregnancy after one twin dies?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue with close scans and later brain MRI / Deliver now / Offer ending the pregnancy after counseling
- *It depends on:* shared or separate placenta, weeks of pregnancy, artery Doppler of survivor, fetal heart tracing, maternal illness, time since death
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SOGC: monochorionic twin pregnancies; SMFM: twin-twin transfusion syndrome
- *Documents:* [Society for Maternal-Fetal Medicine Consult Series #72: Twin-twin transfusion syndrome and…](https://doi.org/10.1016/j.ajog.2024.07.017) (2024); [Guideline No. 440: Management of Monochorionic Twin Pregnancies](https://doi.org/10.1016/j.jogc.2023.05.018) (2023)
- <sub>`obstet-293`, checked by an AI acting as a specialist</sub>

**Deliver, treat or keep watching when one twin stops growing?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Closer testing / Deliver both early / Fetal center for laser or selective reduction / Accept loss of the smaller twin to give the other time
- *It depends on:* shared or separate placenta, umbilical flow pattern, weeks of pregnancy, size gap, health of the larger twin, parental wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SOGC: monochorionic twin pregnancies; ACOG: medically indicated late-preterm and early-term deliveries
- *Documents:* [Medically Indicated Late-Preterm and Early-Term Deliveries: ACOG Committee Opinion, Number 831](https://doi.org/10.1097/aog.0000000000004447) (2021); [Guideline No. 440: Management of Monochorionic Twin Pregnancies](https://doi.org/10.1016/j.jogc.2023.05.018) (2023)
- <sub>`obstet-294`, checked by an AI acting as a specialist</sub>

**Place a stitch for a short or open cervix in a twin pregnancy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch without a stitch / Vaginal progesterone / Cervical stitch when the cervix is open / Cervical stitch for a very short closed cervix
- *It depends on:* cervical length, dilation on exam, weeks of pregnancy, infection signs, contractions or bleeding, previous preterm birth
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SMFM: short cervix management; ACOG: multifetal gestations
- *Documents:* [SMFM Consult Series #70: Management of short cervix in individuals without a history of…](https://doi.org/10.1016/j.ajog.2024.05.006) (2024); [Cervical cerclage versus cervical pessary with or without vaginal progesterone for preterm…](https://doi.org/10.1371/journal.pmed.1004526) (2025)
- <sub>`obstet-295`, checked by an AI acting as a specialist</sub>

**Reduce a triplet or larger pregnancy to fewer babies?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Continue all / Reduce to twins / Reduce to one baby
- *It depends on:* number of babies, which share a placenta, weeks of pregnancy, maternal illness, screening results, parental values and state law
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACOG: multifetal pregnancy reduction; SMFM: pregnancies from in vitro fertilization
- *Documents:* [Committee Opinion No. 719: Multifetal Pregnancy Reduction](https://doi.org/10.1097/aog.0000000000002302) (2017); [Society for Maternal-Fetal Medicine Consult Series #60: Management of pregnancies resulting…](https://doi.org/10.1016/j.ajog.2021.11.001) (2022)
- <sub>`obstet-296`, checked by an AI acting as a specialist</sub>

**Refer for laser, drain fluid or keep watching in twin-twin transfusion?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fetal center for laser / Weekly watch / Fluid drainage / Selective reduction
- *It depends on:* stage, weeks of pregnancy, maternal breathlessness or pressure, cervical length, Doppler and heart function, travel to center
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SMFM: twin-twin transfusion syndrome; SOGC: monochorionic twin pregnancies
- *Documents:* [Society for Maternal-Fetal Medicine Consult Series #72: Twin-twin transfusion syndrome and…](https://doi.org/10.1016/j.ajog.2024.07.017) (2024); [Guideline No. 440: Management of Monochorionic Twin Pregnancies](https://doi.org/10.1016/j.jogc.2023.05.018) (2023)
- <sub>`obstet-297`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Urinary incontinence</b> (1)</summary>

**Which treatment for bothersome urine leakage with coughing or exercise?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pelvic floor muscle training / Vaginal pessary or insert / Midurethral sling / Urethral bulking injection or own-tissue sling
- *It depends on:* leak on cough test, urge symptoms as well, urine left after voiding, prolapse, plans for pregnancy, earlier incontinence surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG/AUGS: urinary incontinence in women; AUA/SUFU: female stress urinary incontinence
- *Documents:* [2024 Canadian Urological Association guideline: Female stress urinary incontinence](https://doi.org/10.5489/cuaj.8751) (2024)
- *Also faced in:* [Urology](urology.md)
- <sub>`obstet-298`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Uterine fibroids</b> (5)</summary>

**How to treat severe pain over a fibroid in pregnancy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Rest, fluids and acetaminophen / Short anti-inflammatory course early in pregnancy / Admit for opioid pain relief and monitoring / Look for separation of the placenta or appendicitis first
- *It depends on:* weeks of pregnancy, bleeding or contractions, uterine tenderness, fetal heart tracing, fever and white cell count, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: anti-inflammatory drugs in pregnancy
- <sub>`obstet-299`, checked by an AI acting as a specialist</sub>

**Remove fibroids before trying to conceive or starting IVF?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hysteroscopic removal of a cavity fibroid / Abdominal or laparoscopic removal / Try to conceive without surgery
- *It depends on:* cavity distortion, fibroid size and number, age, bleeding or pain, past pregnancy losses, healing time needed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASRM: fibroids and infertility
- <sub>`obstet-300`, checked by an AI acting as a specialist</sub>

**Start an oral hormone-blocking drug for heavy bleeding from fibroids?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Relugolix or elagolix with added hormones / Hormonal device or tranexamic acid / Hormone-blocking injection before surgery / Go straight to a procedure
- *It depends on:* clot, stroke or smoking history, blood pressure, bone density, liver disease, pregnancy plans, years until menopause
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: symptomatic uterine leiomyomas; FDA: relugolix, estradiol and norethindrone label
- *Documents:* [Management of Symptomatic Uterine Leiomyomas: ACOG Practice Bulletin, Number 228](https://doi.org/10.1097/aog.0000000000004401) (2021)
- <sub>`obstet-301`, checked by an AI acting as a specialist</sub>

**Which procedure for heavy bleeding from fibroids when medicines have failed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fibroid removal by hysteroscope, laparoscope or open surgery / Embolization / Heat ablation or focused ultrasound / Hysterectomy
- *It depends on:* childbearing plans, fibroid size and position, blood count, cancer risk, wish to keep uterus, surgical risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: symptomatic uterine leiomyomas
- *Documents:* [Management of Symptomatic Uterine Leiomyomas: ACOG Practice Bulletin, Number 228](https://doi.org/10.1097/aog.0000000000004401) (2021)
- <sub>`obstet-061`, checked by an AI acting as a specialist</sub>

**Cut up a fibroid uterus inside the body, or bring it out whole?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Morcellation inside a containment bag / Whole removal through the vagina or small incision / Open surgery / Stop and refer to gynecologic oncology
- *It depends on:* age and menopausal status, growth rate, lining sample, MRI features, tamoxifen or past pelvic radiation, uterine size
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: laparoscopic power morcellators; ACOG: uterine morcellation for presumed leiomyomas
- <sub>`obstet-302`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Vaccines in pregnancy</b> (1)</summary>

**Give the RSV vaccine in late pregnancy, or rely on the antibody shot for the baby?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaccinate the mother now / Plan the infant antibody after birth / Neither yet, revisit when in the dosing window
- *It depends on:* weeks of pregnancy, month of the year, RSV vaccine in a past pregnancy, birth planned within two weeks, antibody supply for the newborn, parental preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: RSV immunization in pregnancy; ACOG: maternal immunization
- *Documents:* [Changes to CDC Vaccine Recommendations in 2025 and 2026](https://www.everycrsreport.com/files/2026-12-11_IN12684_d36d9b7b3d570de4f1810db6126a6b93fa773bc3.html) (2026); [Recommended Childhood and Adolescent Immunization Schedule: United States, 2026: Policy…](https://doi.org/10.1542/peds.2025-075754) (2026)
- *Also faced in:* [Primary care and prevention](primary-care-and-prevention.md), [Public health, travel and occupational medicine](public-health-travel-and-occupational-medicine.md)
- <sub>`obstet-303`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Vaginal and vulvar conditions</b> (6)</summary>

**Treat fever, rash and low blood pressure during a period as toxic shock?**

- *When:* Triage · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Remove the tampon, give fluids and antibiotics, call ICU / Same care plus search for a surgical source / Fluids and tests for another cause, with ICU review if pressure stays low
- *It depends on:* blood pressure, tampon or cup in place, widespread red rash, vomiting or diarrhea, confusion, recent birth or wound
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: sepsis management; CDC: toxic shock syndrome
- *Documents:* [Surviving Sepsis Campaign: International Guidelines for Management of Sepsis and Septic Shock…](https://doi.org/10.1097/ccm.0000000000007075) (2026)
- <sub>`obstet-304`, checked by an AI acting as a specialist</sub>

**Treat white itchy vulvar skin as lichen sclerosus, or biopsy first?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Start strong steroid ointment / Biopsy first / Refer to a vulvar specialist
- *It depends on:* ulcer, lump or thick area, response to steroid ointment, age and childhood onset, scarring, past vulvar precancer
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: vulvar skin disorders
- *Documents:* [Diagnosis and Management of Vulvar Skin Disorders: ACOG Practice Bulletin, Number 224](https://doi.org/10.1097/aog.0000000000003944) (2020)
- <sub>`obstet-305`, checked by an AI acting as a specialist</sub>

**Treat the male partner as well when bacterial vaginosis keeps coming back?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat both partners at the same time / Long course, then suppressive gel / Treat the patient alone again / Retest for another cause
- *It depends on:* number of episodes in a year, one regular male partner, partner willing, test-confirmed diagnosis, intrauterine device, past regimens
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: sexual partner therapy for bacterial vaginosis; CDC: sexually transmitted infections treatment
- *Documents:* [Concurrent Sexual Partner Therapy to Prevent Bacterial Vaginosis Recurrence](https://mgaleg.maryland.gov/cmte_testimony/2026/fin/1m1bnuLVjvXpcOeS6vt_ANx8RHlvwahSw.pdf) (2025)
- <sub>`obstet-306`, checked by an AI acting as a specialist</sub>

**Which plan for yeast infections that keep coming back?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Weekly fluconazole for months / Oteseconazole when pregnancy is not possible / Vaginal boric acid for resistant species / Culture before more treatment
- *It depends on:* culture and species, chance of pregnancy, diabetes or SGLT2 inhibitor, immune suppression, interacting drugs, skin disease mimicking yeast
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: sexually transmitted infections treatment; FDA: oteseconazole label
- *Documents:* [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021)
- <sub>`obstet-307`, checked by an AI acting as a specialist</sub>

**Which treatment for burning pain at the vaginal opening when tests find no infection?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pelvic floor therapy with counseling / Local anesthetic or local estrogen / Nerve-pain tablet / Surgical removal of the painful tissue as a late option
- *It depends on:* touch-provoked or constant pain, tight pelvic muscles, skin changes, menopause or breastfeeding, contraceptive pill use, past treatments
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: persistent vulvar pain
- <sub>`obstet-088`, checked by an AI acting as a specialist</sub>

**Drain, marsupialize or biopsy a swollen Bartholin gland?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Warm soaks and review when small and painless / Cut with a drainage catheter / Marsupialization for repeat swelling / Biopsy or removal when cancer is possible
- *It depends on:* pain and signs of abscess, size, first or repeat episode, age over 40 or solid area, fever or immune suppression, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`obstet-329`, draft</sub>

</details>

<details>
<summary><b>Vaginal bleeding in children</b> (1)</summary>

**Examine under anesthesia a girl with vaginal bleeding before puberty?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Office exam and pelvic ultrasound first / Exam under anesthesia with vaginoscopy / Hormone tests for early puberty / Child protection evaluation
- *It depends on:* breast development or growth spurt, foul discharge suggesting foreign body, trauma history, concern for abuse, visible vulvar lesion or mass, bleeding recurrence
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NASPAG: prepubertal bleeding; AAP: evaluation of suspected child sexual abuse
- <sub>`obstet-071`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Vulvar and vaginal cancer</b> (2)</summary>

**Cut out, laser or use cream for vulvar precancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Wide local excision / Laser ablation / Imiquimod cream
- *It depends on:* HPV-related or lichen-related type, suspicion of invasion, site near clitoris or anus, number of areas, immune suppression, pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG/ASCCP: vulvar intraepithelial neoplasia
- <sub>`obstet-308`, checked by an AI acting as a specialist</sub>

**Which groin node surgery, if any, for vulvar cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Sentinel node biopsy / Full groin node removal / No node surgery for the shallowest tumors / Radiation with chemotherapy for fixed nodes or unresectable disease
- *It depends on:* depth of invasion, tumor size, one or several tumors, distance from midline, enlarged groin nodes, fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: vulvar cancer
- *Also faced in:* [Oncology](oncology.md)
- <sub>`obstet-309`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Waters breaking before labor</b> (7)</summary>

**Bring in a late-pregnancy caller who is unsure whether her waters have broken?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Come in now / Put on a pad and call back within the hour / Same-day clinic check
- *It depends on:* weeks of pregnancy, color and amount of fluid, baby's movement, group B strep status, fever, distance from hospital
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: prelabor rupture of membranes
- <sub>`obstet-343`, draft</sub>

**Which test next when the exam cannot show whether the waters have broken?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat speculum exam after lying down / Amniotic protein swab with clinical findings / Ultrasound fluid level / Dye test in rare preterm cases
- *It depends on:* history of a gush, pooling on speculum exam, fluid acidity test, blood or semen present, fluid level on ultrasound, weeks of pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: prelabor rupture of membranes; FDA: rupture of membranes tests
- *Documents:* [Prelabor Rupture of Membranes: ACOG Practice Bulletin, Number 217](https://doi.org/10.1097/aog.0000000000003700) (2020)
- <sub>`obstet-310`, checked by an AI acting as a specialist</sub>

**Deliver at 34 weeks or wait when the waters broke early without labor?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Induce at 34 weeks / Expectant care in hospital toward 37 weeks
- *It depends on:* weeks of pregnancy, fever or uterine tenderness, bleeding, group B strep result, fetal testing, steroids given
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: prelabor rupture of membranes; SOGC: preterm prelabor rupture of membranes
- *Documents:* [Prelabor Rupture of Membranes: ACOG Practice Bulletin, Number 217](https://doi.org/10.1097/aog.0000000000003700) (2020)
- <sub>`obstet-062`, checked by an AI acting as a specialist</sub>

**Give antibiotics to prolong pregnancy when waters broke at 20 to 23 weeks and the patient waits?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give a course now / Hold until 24 weeks / Treat infection and deliver instead when fever or tenderness appears
- *It depends on:* exact weeks, infection signs, bleeding, fluid level, antibiotic allergy, wish for active newborn care
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SMFM: previable and periviable membrane rupture
- *Documents:* [Society for Maternal-Fetal Medicine Consult Series #71: Management of previable and periviable…](https://doi.org/10.1016/j.ajog.2024.07.016) (2024)
- <sub>`obstet-311`, checked by an AI acting as a specialist</sub>

**Start labor now or wait when the waters break at term without contractions?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Induce with oxytocin now / Ripen with a drug, then induce / Wait up to a day with checks
- *It depends on:* hours since waters broke, group B strep result, infection signs, fluid color, baby's position, cervix readiness score
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: prelabor rupture of membranes; SOGC: induction of labour
- *Documents:* [Prelabor Rupture of Membranes: ACOG Practice Bulletin, Number 217](https://doi.org/10.1097/aog.0000000000003700) (2020)
- <sub>`obstet-312`, checked by an AI acting as a specialist</sub>

**Stay in hospital or go home when waters broke early and labor has not begun after 24 weeks?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hospital until birth / Home after days of stability in selected patients / Move to a hospital with newborn intensive care
- *It depends on:* weeks of pregnancy, infection signs, baby's position and cord risk, bleeding, cervix dilation, minutes from hospital
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: prelabor rupture of membranes; SOGC: preterm prelabor rupture of membranes
- *Documents:* [Prelabor Rupture of Membranes: ACOG Practice Bulletin, Number 217](https://doi.org/10.1097/aog.0000000000003700) (2020)
- <sub>`obstet-313`, checked by an AI acting as a specialist</sub>

**Take out the cervical stitch when the waters break before term?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove the stitch now / Leave it in for a short time after discussion / Remove and deliver when infection appears
- *It depends on:* weeks of pregnancy, infection signs, contractions, bleeding, steroids given, vaginal or abdominal stitch
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SMFM: previable and periviable membrane rupture; ACOG: cerclage
- *Documents:* [Society for Maternal-Fetal Medicine Consult Series #71: Management of previable and periviable…](https://doi.org/10.1016/j.ajog.2024.07.016) (2024)
- <sub>`obstet-314`, checked by an AI acting as a specialist</sub>

</details>

## Documents behind this page

273 of 379 decisions name a document. When one of these changes, the decisions that use it need another look.

<details>
<summary>See all 188 documents</summary>

| Document | From | Decisions | How far AI read it |
| :--- | :--- | ---: | :--- |
| [Medically Indicated Late-Preterm and Early-Term Deliveries: ACOG Committee Opinion, Number 831](https://doi.org/10.1097/aog.0000000000004447) (2021) | ACOG/SMFM | 13 | AI read the summary |
| [Gestational Hypertension and Preeclampsia: ACOG Practice Bulletin, Number 222](https://doi.org/10.1097/aog.0000000000003891) (2020) | ACOG | 11 | AI read the summary |
| [2019 ASCCP Risk-Based Management Consensus Guidelines for Abnormal Cervical Cancer Screening Tests and Cancer Precursors](https://doi.org/10.1097/lgt.0000000000000525) (2020) | ASCCP | 7 | AI opened the full text |
| [U.S. Selected Practice Recommendations for Contraceptive Use, 2024](https://doi.org/10.15585/mmwr.rr7303a1) (2024) | CDC | 7 | AI opened the full text |
| [ACOG Clinical Practice Guideline No. 10:Intrapartum Fetal Heart Rate Monitoring: Interpretation and Management](https://doi.org/10.1097/aog.0000000000006049) (2025) | ACOG | 5 | AI read the summary |
| [First and Second Stage Labor Management: ACOG Clinical Practice Guideline No. 8](https://doi.org/10.1097/aog.0000000000005447) (2024) | ACOG | 5 | AI read the summary |
| [Recommendations From the 2023 International Evidence-based Guideline for the Assessment and Management of Polycystic Ovary Syndrome](https://doi.org/10.1210/clinem/dgad463) (2023) | International PCOS Network with ASRM | 5 | AI opened the full text |
| [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021) | CDC | 5 | AI opened the full text |
| [Society for Maternal-Fetal Medicine Consult Series #52: Diagnosis and management of fetal growth restriction: (Replaces Clinical Guideline Number 3, April 2012)](https://doi.org/10.1016/j.ajog.2020.05.010) (2020) | SMFM | 5 | AI read the summary |
| [Society for Maternal-Fetal Medicine Consult Series #67: Maternal sepsis](https://doi.org/10.1016/j.ajog.2023.05.019) (2023) | SMFM | 5 | AI read the summary |
| [The 2022 hormone therapy position statement of The North American Menopause Society](https://doi.org/10.1097/gme.0000000000002028) (2022) | The Menopause Society | 5 | AI read the summary |
| [ACOG Practice Bulletin No. 205: Vaginal Birth After Cesarean Delivery](https://doi.org/10.1097/aog.0000000000003078) (2019) | ACOG | 4 | AI read the summary |
| [Guideline No. 440: Management of Monochorionic Twin Pregnancies](https://doi.org/10.1016/j.jogc.2023.05.018) (2023) | SOGC | 4 | AI read the summary |
| [Guideline No. 468: Clinical Management of Endometriosis](https://doi.org/10.1016/j.jogc.2026.103382) (2026) | SOGC | 4 | AI read the summary |
| [Pelvic Organ Prolapse: ACOG Practice Bulletin, Number 214](https://doi.org/10.1097/aog.0000000000003519) (2019) | ACOG/AUGS | 4 | AI read the summary |
| [Prelabor Rupture of Membranes: ACOG Practice Bulletin, Number 217](https://doi.org/10.1097/aog.0000000000003700) (2020) | ACOG | 4 | AI read the summary |
| [Society for Maternal-Fetal Medicine Consult Series #71: Management of previable and periviable preterm prelabor rupture of membranes](https://doi.org/10.1016/j.ajog.2024.07.016) (2024) | SMFM | 4 | AI read the summary |
| [Society for Maternal-Fetal Medicine Special Statement: Checklists for management of pregnancies complicated by stillbirth](https://doi.org/10.1002/pmf2.70024) (2025) | SMFM | 4 | AI opened the full text |
| [ACOG Clinical Practice Update: Screening for Gestational and Pregestational Diabetes in Pregnancy and Postpartum](https://doi.org/10.1097/aog.0000000000005612) (2024) | ACOG | 3 | AI read the summary |
| [ACOG Practice Bulletin No. 189: Nausea And Vomiting Of Pregnancy](https://doi.org/10.1097/aog.0000000000002456) (2018) | ACOG | 3 | AI read the summary |
| [ACOG Practice Bulletin No. 198: Prevention and Management of Obstetric Lacerations at Vaginal Delivery](https://doi.org/10.1097/aog.0000000000002841) (2018) | ACOG | 3 | AI read the summary |
| [ACOG Practice Bulletin No. 212: Pregnancy and Heart Disease](https://doi.org/10.1097/aog.0000000000003243) (2019) | ACOG | 3 | AI read the summary |
| [AGA Clinical Practice Update on Pregnancy-Related Gastrointestinal and Liver Disease: Expert Review](https://doi.org/10.1053/j.gastro.2024.06.014) (2024) | AGA | 3 | AI read the summary |
| [Current evaluation of amenorrhea: a committee opinion](https://doi.org/10.1016/j.fertnstert.2024.02.001) (2024) | ASRM | 3 | AI read the summary |
| [Diagnosis and Management of Ectopic Pregnancy: A Comparative Review of Major National Guidelines](https://doi.org/10.1097/ogx.0000000000000832) (2020) | Review of ACOG, SOGC and other guidelines | 3 | AI read the summary |
| [Diagnosis and treatment of fetal cardiac disease: a scientific statement from the American Heart Association](https://doi.org/10.1161/01.cir.0000437597.44550.5d) (2014) | AHA | 3 | AI read the summary |
| [Evidence-based guideline: Premature Ovarian Insufficiency](https://doi.org/10.1016/j.fertnstert.2024.11.007) (2025) | ESHRE/ASRM | 3 | AI read the summary |
| [Guideline No. 408: Management of Gestational Trophoblastic Diseases](https://doi.org/10.1016/j.jogc.2020.03.001) (2021) | SOGC | 3 | AI read the summary |
| [Guideline No. 431: Postpartum Hemorrhage and Hemorrhagic Shock](https://doi.org/10.1016/j.jogc.2022.10.002) (2022) | SOGC | 3 | AI read the summary |
| [Guideline No. 442: Fetal Growth Restriction: Screening, Diagnosis, and Management in Singleton Pregnancies](https://doi.org/10.1016/j.jogc.2023.05.022) (2023) | SOGC | 3 | AI read the summary |
| [Macrosomia: ACOG Practice Bulletin, Number 216](https://doi.org/10.1097/aog.0000000000003606) (2020) | ACOG | 3 | AI read the summary |
| [Medication Abortion Up to 70 Days of Gestation: ACOG Practice Bulletin, Number 225](https://doi.org/10.1097/aog.0000000000004082) (2020) | ACOG/Society of Family Planning | 3 | AI saw it only in search results |
| [Prediction and Prevention of Spontaneous Preterm Birth: ACOG Practice Bulletin, Number 234](https://doi.org/10.1097/aog.0000000000004479) (2021) | ACOG | 3 | AI read the summary |
| [Preexisting Diabetes and Pregnancy: An Endocrine Society and European Society of Endocrinology Joint Clinical Practice Guideline](https://doi.org/10.1210/clinem/dgaf288) (2025) | Endocrine Society/ESE | 3 | AI read the summary |
| [Society for Maternal-Fetal Medicine (SMFM) Clinical Guideline #8: the fetus at risk for anemia--diagnosis and management](https://doi.org/10.1016/j.ajog.2015.01.059) (2015) | SMFM | 3 | AI read the summary |
| [Society for Maternal-Fetal Medicine Consult Series #72: Twin-twin transfusion syndrome and twin anemia-polycythemia sequence](https://doi.org/10.1016/j.ajog.2024.07.017) (2024) | SMFM | 3 | AI read the summary |
| [Visually Directed Hysteroscopic Biopsy in the Evaluation of Abnormal Uterine Bleeding and Postmenopausal Bleeding: A Joint Society Practice Guideline](https://doi.org/10.1016/j.jmig.2026.06.018) (2026) | AAGL/ESGE/Global Community on Hysteroscopy | 3 | AI read the summary |
| [ACOG Clinical Practice Update: Use of Nonsurgical Hemorrhage-Control Devices for Postpartum Hemorrhage Management](https://doi.org/10.1097/aog.0000000000006024) (2025) | ACOG | 2 | AI read the summary |
| [ACOG Committee Opinion No. 766: Approaches to Limit Intervention During Labor and Birth](https://doi.org/10.1097/aog.0000000000003074) (2019) | ACOG | 2 | AI read the summary |
| [ACOG Practice Bulletin No. 199: Use of Prophylactic Antibiotics in Labor and Delivery](https://doi.org/10.1097/aog.0000000000002833) (2018) | ACOG | 2 | AI read the summary |
| [ACOG Practice Bulletin No. 203: Chronic Hypertension in Pregnancy](https://doi.org/10.1097/aog.0000000000003020) (2019) | ACOG | 2 | AI read the summary |
| [Cervical Ripening in Pregnancy: ACOG Clinical Practice Guideline No. 9](https://doi.org/10.1097/aog.0000000000005951) (2025) | ACOG | 2 | AI read the summary |
| [Committee Opinion No 652: Magnesium Sulfate Use in Obstetrics](https://doi.org/10.1097/aog.0000000000001267) (2016) | ACOG/SMFM | 2 | AI read the summary |
| [Diagnosis of Endometriosis](https://doi.org/10.1097/aog.0000000000006181) (2026) | ACOG | 2 | AI read the summary |
| [Early Pregnancy Loss (EPL): Emergency Dept. Management: combined mifepristone and misoprostol](https://www.acep.org/siteassets/sites/acep/media/by-medical-focus/early-pregnancy-loss/emergency-dept.-management---protocol---combined-mifepristone-and-misoprostol.pdf) (2026) | ACEP (Access Bridge protocol) | 2 | AI saw it only in search results |
| [Embracing and implementing the WHO cervical cancer elimination campaign goals: A consensus statement by SGO, ACOG, ASCCP, ASTRO, and ABS on minimum quality care standards for cervical cancer patients in the U.S](https://doi.org/10.1016/j.ygyno.2025.08.007) (2025) | SGO/ACOG/ASCCP/ASTRO/ABS | 2 | AI opened the full text |
| [Endometrial cancer: A Society of Gynecologic Oncology evidence-based review and recommendations, part II](https://doi.org/10.1016/j.ygyno.2026.05.006) (2026) | SGO | 2 | AI read the summary |
| [Fertility evaluation of infertile women: a committee opinion](https://doi.org/10.1016/j.fertnstert.2026.08.686) (2026) | ASRM | 2 | AI read the summary |
| [Guideline No. 393-Diabetes in Pregnancy](https://doi.org/10.1016/j.jogc.2019.03.008) (2019) | SOGC | 2 | AI read the summary |
| [Guideline No. 410: Prevention, Screening, Diagnosis, and Pregnancy Management for Fetal Neural Tube Defects](https://doi.org/10.1016/j.jogc.2020.11.003) (2021) | SOGC | 2 | AI read the summary |
| [Guideline No. 449: Diagnosis and Impact of Endometriosis - A Canadian Guideline](https://doi.org/10.1016/j.jogc.2024.102450) (2024) | SOGC | 2 | AI read the summary |
| [Indications for Outpatient Antenatal Fetal Surveillance: ACOG Committee Opinion, Number 828](https://doi.org/10.1097/AOG.0000000000004407) (2021) | ACOG | 2 | AI read the summary |
| [Levels of Maternal Care: Obstetric Care Consensus No, 9](https://doi.org/10.1097/AOG.0000000000003383) (2019) | ACOG/SMFM | 2 | AI read the summary |
| [Management of Endometrial Hyperplasia: A Comparative Review of Guidelines](https://doi.org/10.3390/cancers17193143) (2025) | Review of ACOG, SOGC and other guidelines | 2 | AI read the summary |
| [Management of Full-Term Nulliparous Individuals Without a Medical Indication for Delivery: ACOG Clinical Practice Update](https://doi.org/10.1097/aog.0000000000005783) (2025) | ACOG | 2 | AI read the summary |
| [Management of Stillbirth: Obstetric Care Consensus No, 10](https://doi.org/10.1097/aog.0000000000003719) (2020) | ACOG/SMFM | 2 | AI read the summary |
| [Management of Symptomatic Uterine Leiomyomas: ACOG Practice Bulletin, Number 228](https://doi.org/10.1097/aog.0000000000004401) (2021) | ACOG | 2 | AI read the summary |
| [Multifetal Gestations: Twin, Triplet, and Higher-Order Multifetal Pregnancies: ACOG Practice Bulletin, Number 231](https://doi.org/10.1097/aog.0000000000004397) (2021) | ACOG | 2 | AI read the summary |
| [Neoadjuvant Chemotherapy for Newly Diagnosed, Advanced Ovarian Cancer: ASCO Guideline Clinical Insights](https://doi.org/10.1200/op-24-00999) (2025) | ASCO | 2 | AI read the summary |
| [O-RADS US v2022: An Update from the American College of Radiology's Ovarian-Adnexal Reporting and Data System US Committee](https://doi.org/10.1148/radiol.230685) (2023) | ACR | 2 | AI read the summary |
| [Pharmacological Management of Cardiac Arrhythmias in the Fetal and Neonatal Periods: A Scientific Statement From the American Heart Association: Endorsed by the Pediatric &amp; Congenital Electrophysiology Society (PACES)](https://doi.org/10.1161/cir.0000000000001206) (2024) | AHA | 2 | AI read the summary |
| [Practical Guidelines for the Treatment of Gestational Trophoblastic Disease: Collaboration of the European Organisation for the Treatment of Trophoblastic Disease (EOTTD)-European Society of Gynaecologic Oncology (ESGO)-Gynecologic Cancer InterGroup (GCIG)-International Society for the Study of Trophoblastic Diseases (ISSTD)](https://doi.org/10.1200/jco-24-02326) (2025) | EOTTD/ESGO/GCIG/ISSTD | 2 | AI read the summary |
| [Practice bulletin no. 151: Cytomegalovirus, parvovirus B19, varicella zoster, and toxoplasmosis in pregnancy](https://doi.org/10.1097/01.aog.0000466430.19823.53) (2015) | ACOG | 2 | AI saw it only in search results |
| [Recurrent pregnancy loss: a committee opinion](https://doi.org/10.1016/j.fertnstert.2026.03.001) (2026) | ASRM | 2 | AI read the summary |
| [SMFM Consult Series #70: Management of short cervix in individuals without a history of spontaneous preterm birth](https://doi.org/10.1016/j.ajog.2024.05.006) (2024) | SMFM | 2 | AI read the summary |
| [Self-collected vaginal specimens for human papillomavirus testing and guidance on screening exit: An update to the American Cancer Society cervical cancer screening guideline](https://doi.org/10.3322/caac.70041) (2026) | ACS | 2 | AI read the summary |
| [Society for Maternal-Fetal Medicine Consult Series #53: Intrahepatic cholestasis of pregnancy: Replaces Consult #13, April 2011](https://doi.org/10.1016/j.ajog.2020.11.002) (2021) | SMFM | 2 | AI read the summary |
| [Society for Maternal-Fetal Medicine Consult Series #58: Use of antenatal corticosteroids for individuals at risk for late preterm delivery: Replaces SMFM Statement #4, Implementation of the use of antenatal corticosteroids in the late preterm birth period in women at risk for preterm delivery, August 2016](https://doi.org/10.1016/j.ajog.2021.07.023) (2021) | SMFM | 2 | AI read the summary |
| [Society for Maternal-Fetal Medicine Consult Series #60: Management of pregnancies resulting from in vitro fertilization](https://doi.org/10.1016/j.ajog.2021.11.001) (2022) | SMFM | 2 | AI read the summary |
| [Society for Maternal-Fetal Medicine Consult Series #73: Diagnosis and management of right and left heart failure during pregnancy and postpartum](https://doi.org/10.1002/pmf2.70059) (2025) | SMFM | 2 | AI read the summary |
| [Society for Maternal-Fetal Medicine Consult Series #74: Cell-free DNA screening for aneuploidies: Updated guidance](https://doi.org/10.1002/pmf2.70139) (2025) | SMFM | 2 | AI read the summary |
| [Society for Maternal-Fetal Medicine Special Statement: Checklist for initial management of amniotic fluid embolism-Updated 2026](https://doi.org/10.1002/pmf2.70364) (2026) | SMFM | 2 | AI opened the full text |
| [Society for Maternal-Fetal Medicine Special Statement: Considerations for management of high-risk pregnancies when abortion care is restricted](https://doi.org/10.1002/pmf2.70376) (2026) | SMFM | 2 | AI opened the full text |
| [Society for Maternal-Fetal Medicine Special Statement: Quality metrics for hypertensive disorders of pregnancy-patient education and transition to primary care](https://doi.org/10.1002/pmf2.70023) (2025) | SMFM | 2 | AI read the summary |
| [Society for Maternal-Fetal Medicine Statement: Evaluation and management of cell-free DNA screening for fetal red cell antigen genotype in alloimmunized and non-alloimmunized pregnancies](https://doi.org/10.1002/pmf2.70339) (2026) | SMFM | 2 | AI read the summary |
| [Society of Family Planning Clinical Recommendation: Management of undesired pregnancy of unknown location and abortion at less than 42 days of gestation](https://doi.org/10.1016/j.contraception.2025.110865) (2025) | Society of Family Planning | 2 | AI saw it only in search results |
| [Systemic Treatment of Ovarian Cancer Recurrence: ASCO Living Guideline, Version 2026.1.0](https://doi.org/10.1200/jco-26-01591) (2026) | ASCO | 2 | AI read the summary |
| [Tailored Prenatal Care Delivery for Pregnant Individuals: ACOG Clinical Consensus No. 8](https://doi.org/10.1097/AOG.0000000000005889) (2025) | ACOG | 2 | AI read the summary |
| [The Use of Hysteroscopy for the Diagnosis and Treatment of Intrauterine Pathology: ACOG Committee Opinion, Number 800](https://doi.org/10.1097/aog.0000000000003712) (2020) | ACOG | 2 | AI read the summary |
| [The role of metabolic and bariatric surgery for obesity management in endometrial intraepithelial neoplasia and endometrial cancer: A Society of Gynecologic Oncology and Society of American Gastrointestinal and Endoscopic Surgeons clinical practice statement](https://doi.org/10.1016/j.ygyno.2026.07.016) (2026) | SGO/SAGES | 2 | AI read the summary |
| [U.S. Medical Eligibility Criteria for Contraceptive Use, 2024](https://www.cdc.gov/mmwr/volumes/73/rr/rr7304a1.htm) (2024) | CDC | 2 | AI saw it only in search results |
| [15. Management of Diabetes in Pregnancy: Standards of Care in Diabetes-2027](https://doi.org/10.2337/dc27-s015) (2027) | ADA | 1 | AI read the summary |
| [2024 Canadian Urological Association guideline: Female stress urinary incontinence](https://doi.org/10.5489/cuaj.8751) (2024) | CUA | 1 | AI saw it only in search results |
| [2025 ACC/AHA/HRS/ISACHD/SCAI Guideline for the Management of Adults With Congenital Heart Disease: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1161/cir.0000000000001402) (2026) | ACC/AHA/HRS/ISACHD/SCAI | 1 | AI read the summary |
| [AAGL Practice Report: Practice Guidelines for the Management of Hysteroscopic Distending Media](https://doi.org/10.1016/j.jmig.2012.12.002) (2013) | AAGL | 1 | AI read the summary |
| [AASLD ISDA Practice Guideline on treatment of chronic hepatitis B](https://doi.org/10.1097/hep.0000000000001549) (2026) | AASLD and IDSA | 1 | AI read the summary |
| [ACOG Clinical Practice Update: An Update to Clinical Guidance for Delayed Umbilical Cord Clamping After Birth in Preterm Neonates](https://doi.org/10.1097/aog.0000000000006020) (2025) | ACOG | 1 | AI read the summary |
| [ACOG Clinical Practice Update: Paternal and Fetal Genotyping in the Management of Alloimmunization in Pregnancy](https://doi.org/10.1097/aog.0000000000005630) (2024) | ACOG | 1 | AI read the summary |
| [ACOG Clinical Practice Update: Rh D Immune Globulin Administration After Abortion or Pregnancy Loss at Less Than 12 Weeks of Gestation](https://doi.org/10.1097/aog.0000000000005733) (2024) | ACOG | 1 | AI read the summary |
| [ACOG Committee Opinion No. 736: Optimizing Postpartum Care](https://doi.org/10.1097/AOG.0000000000002633) (2018) | ACOG | 1 | AI read the summary |
| [ACOG Committee Opinion No. 745: Mode of Term Singleton Breech Delivery](https://doi.org/10.1097/aog.0000000000002755) (2018) | ACOG | 1 | AI read the summary |
| [ACOG Committee Opinion No. 753: Assessment and Treatment of Pregnant Women With Suspected or Confirmed Influenza](https://doi.org/10.1097/aog.0000000000002872) (2018) | ACOG | 1 | AI read the summary |
| [ACOG Committee Opinion No. 767: Emergent Therapy for Acute-Onset, Severe Hypertension During Pregnancy and the Postpartum Period](https://doi.org/10.1097/aog.0000000000003075) (2019) | ACOG | 1 | AI read the summary |
| [ACOG Committee Opinion No. 775: Nonobstetric Surgery During Pregnancy](https://doi.org/10.1097/aog.0000000000003174) (2019) | ACOG | 1 | AI read the summary |
| [ACOG Practice Bulletin No. 206 Summary: Use of Hormonal Contraception in Women With Coexisting Medical Conditions](https://doi.org/10.1097/aog.0000000000003073) (2019) | ACOG | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Clinically Suspected Adnexal Mass, No Acute Symptoms: 2023 Update](https://doi.org/10.1016/j.jacr.2024.02.017) (2024) | ACR | 1 | AI read the summary |
| [ASCO neoadjuvant chemotherapy in ovarian cancer guideline: A SGO endorsement](https://doi.org/10.1016/j.ygyno.2025.12.004) (2026) | SGO | 1 | AI saw it only in search results |
| [American Society for Reproductive Medicine position statement on uterus transplantation: a committee opinion](https://doi.org/10.1016/j.fertnstert.2018.06.017) (2018) | ASRM | 1 | AI read the summary |
| [American Society of Hematology 2018 guidelines for management of venous thromboembolism: venous thromboembolism in the context of pregnancy](https://doi.org/10.1182/bloodadvances.2018024802) (2018) | ASH | 1 | AI read the summary |
| [American Thyroid Association 2026 Guidelines for Thyroid Disease in Preconception, Pregnancy, and Postpartum](https://doi.org/10.1177/10507256261445624) (2026) | ATA | 1 | AI read the summary |
| [Anemia in Pregnancy: ACOG Practice Bulletin, Number 233](https://doi.org/10.1097/AOG.0000000000004477) (2021) | ACOG | 1 | AI read the summary |
| [Atosiban versus placebo for threatened preterm birth (APOSTEL 8): a multicentre, randomised controlled trial](https://doi.org/10.1016/s0140-6736%2825%2900295-8) (2025) | Trial | 1 | AI read the summary |
| [Birth outcomes following cesarean delivery on maternal request: a population-based cohort study](https://doi.org/10.1503/cmaj.202262) (2021) | CMAJ | 1 | AI read the summary |
| [Breastfeeding Challenges: ACOG Committee Opinion, Number 820](https://doi.org/10.1097/aog.0000000000004253) (2021) | ACOG | 1 | AI read the summary |
| [CDC Laboratory Recommendations for Syphilis Testing, United States, 2024](https://doi.org/10.15585/mmwr.rr7301a1) (2024) | CDC | 1 | AI opened the full text |
| [Canadian Network for Mood and Anxiety Treatments 2024 Clinical Practice Guideline for the Management of Perinatal Mood, Anxiety, and Related Disorders: Guide de pratique 2024 du Canadian Network for Mood and Anxiety Treatments pour le traitement des troubles de l'humeur, des troubles anxieux et des troubles connexes périnatals](https://doi.org/10.1177/07067437241303031) (2025) | CANMAT | 1 | AI opened the full text |
| [Cancer surveillance in Lynch syndrome: A scoping review of international and national guidelines](https://doi.org/10.1016/j.gim.2026.102610) (2026) | Genetics in Medicine review | 1 | AI read the summary |
| [Cervical cerclage versus cervical pessary with or without vaginal progesterone for preterm birth prevention in twin pregnancies and a short cervix: A two-by-two factorial randomised clinical trial](https://doi.org/10.1371/journal.pmed.1004526) (2025) | Trial | 1 | AI read the summary |
| [Changes to CDC Vaccine Recommendations in 2025 and 2026](https://www.everycrsreport.com/files/2026-12-11_IN12684_d36d9b7b3d570de4f1810db6126a6b93fa773bc3.html) (2026) | CRS | 1 | AI opened the full text |
| [Chronic Pelvic Pain: ACOG Practice Bulletin, Number 218](https://doi.org/10.1097/aog.0000000000003716) (2020) | ACOG | 1 | AI read the summary |
| [Closed-Loop Insulin Delivery in Type 1 Diabetes in Pregnancy: The CIRCUIT Randomized Clinical Trial](https://doi.org/10.1001/jama.2025.19578) (2025) | Trial | 1 | AI read the summary |
| [Committee Opinion No. 688: Management of Suboptimally Dated Pregnancies](https://doi.org/10.1097/aog.0000000000001949) (2017) | ACOG | 1 | AI read the summary |
| [Committee Opinion No. 719: Multifetal Pregnancy Reduction](https://doi.org/10.1097/aog.0000000000002302) (2017) | ACOG | 1 | AI read the summary |
| [Comparison of three antepartum risk assessment tools to predict significant postpartum hemorrhage in livebirths](https://doi.org/10.1111/trf.17320) (2023) | Transfusion | 1 | AI read the summary |
| [Concurrent Sexual Partner Therapy to Prevent Bacterial Vaginosis Recurrence](https://mgaleg.maryland.gov/cmte_testimony/2026/fin/1m1bnuLVjvXpcOeS6vt_ANx8RHlvwahSw.pdf) (2025) | ACOG | 1 | AI saw it only in search results |
| [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guideline on the Incidence of Shunt-Dependent Hydrocephalus in Infants With Myelomeningocele After Prenatal Versus Postnatal Repair](https://doi.org/10.1093/neuros/nyz262) (2019) | CNS | 1 | AI read the summary |
| [Consensus Statement from the Society of Gynecologic Oncology of Canada on Folate Receptor α Testing in Ovarian Cancer](https://doi.org/10.3390/curroncol33060330) (2026) | Society of Gynecologic Oncology of Canada | 1 | AI read the summary |
| [Critical Care in Pregnancy](https://www.guidelinecentral.com/guideline/41860/) (2019) | ACOG | 1 | AI saw it only in search results |
| [Cytomegalovirus Infection in Pregnancy: A Comparative Review of Guidelines](https://doi.org/10.1097/ogx.0000000000001450) (2025) | Review of guidelines | 1 | AI read the summary |
| [Development and validation of risk prediction model for venous thromboembolism in postpartum women: multinational cohort study](https://doi.org/10.1136/bmj.i6253) (2016) | BMJ | 1 | AI read the summary |
| [Diagnosis and Management of Vulvar Skin Disorders: ACOG Practice Bulletin, Number 224](https://doi.org/10.1097/aog.0000000000003944) (2020) | ACOG | 1 | AI read the summary |
| [Endometrial cancer: A Society of Gynecologic Oncology evidence-based review and recommendations: Part I](https://doi.org/10.1016/j.ygyno.2026.04.004) (2026) | SGO | 1 | AI read the summary |
| [Evidence-based diagnosis and treatment for uterine septum: a guideline](https://doi.org/10.1016/j.fertnstert.2024.02.033) (2024) | ASRM | 1 | AI read the summary |
| [Evidence-based outcomes after oocyte cryopreservation for donor oocyte in vitro fertilization and planned oocyte cryopreservation: a guideline](https://doi.org/10.1016/j.fertnstert.2021.02.024) (2021) | ASRM | 1 | AI read the summary |
| [Evidence-based treatments for couples with unexplained infertility: a guideline](https://doi.org/10.1016/j.fertnstert.2019.10.014) (2020) | ASRM | 1 | AI read the summary |
| [External Validation of the fullPIERS Risk Prediction Model in a U.S. Cohort of Individuals with Preeclampsia](https://doi.org/10.1055/a-2452-8220) (2025) | Am J Perinatol | 1 | AI read the summary |
| [FDA Requests Labeling Changes Related to Safety Information to Clarify the Benefit/Risk Considerations for Menopausal Hormone Therapies](https://www.fda.gov/drugs/drug-alerts-and-statements/fda-requests-labeling-changes-related-safety-information-clarify-benefitrisk-considerations) (2025) | FDA | 1 | AI saw it only in search results |
| [Fetoscopic Endoluminal Tracheal Occlusion for Severe, Left-Sided Congenital Diaphragmatic Hernia: The North American Fetal Therapy Network Fetoscopic Endoluminal Tracheal Occlusion Consortium Experience](https://doi.org/10.1097/aog.0000000000005491) (2024) | NAFTNet | 1 | AI read the summary |
| [Folic Acid Supplementation to Prevent Neural Tube Defects: US Preventive Services Task Force Reaffirmation Recommendation Statement](https://doi.org/10.1001/jama.2023.12876) (2023) | USPSTF | 1 | AI read the summary |
| [Genetic/Familial High-Risk Assessment guidelines](https://www.nccn.org) | NCCN | 1 | AI saw it only in search results |
| [Guidance on the limits to the number of embryos to transfer: a committee opinion](https://doi.org/10.1016/j.fertnstert.2021.06.050) (2021) | ASRM | 1 | AI read the summary |
| [Guideline No. 388-Determination of Gestational Age by Ultrasound](https://doi.org/10.1016/j.jogc.2019.04.010) (2019) | SOGC | 1 | AI read the summary |
| [Guideline No. 420: Cytomegalovirus Infection in Pregnancy](https://doi.org/10.1016/j.jogc.2021.05.015) (2021) | SOGC | 1 | AI read the summary |
| [Guideline No. 428: Management of Dichorionic Twin Pregnancies](https://doi.org/10.1016/j.jogc.2022.05.002) (2022) | SOGC | 1 | AI read the summary |
| [Guideline No. 445: Management of Chronic Pelvic Pain](https://doi.org/10.1016/j.jogc.2023.102283) (2024) | SOGC | 1 | AI read the summary |
| [Guideline No. 452: Diagnosis and Management of Intrahepatic Cholestasis of Pregnancy](https://doi.org/10.1016/j.jogc.2024.102618) (2024) | SOGC | 1 | AI read the summary |
| [Guideline No. 453: Endometrial Ablation in the Management of Abnormal Uterine Bleeding](https://doi.org/10.1016/j.jogc.2024.102641) (2024) | SOGC | 1 | AI read the summary |
| [Guideline No. 456: Prenatal Screening for Fetal Chromosomal Anomalies](https://doi.org/10.1016/j.jogc.2024.102694) (2024) | SOGC | 1 | AI read the summary |
| [Guidelines on Placenta Accreta Spectrum Disorders: A Systematic Review](https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2836561) (2025) | JAMA Network Open (review of guidelines) | 1 | AI saw it only in search results |
| [Immunotherapy Approved for Platinum-resistant Gynecologic Cancers](https://www.aacr.org/patients-caregivers/progress-against-cancer/immunotherapy-approved-for-platinum-resistant-gynecologic-cancers/) (2026) | AACR (news of FDA approval) | 1 | AI saw it only in search results |
| [Increasing Access to Intrauterine Devices and Contraceptive Implants: ACOG Committee Statement No. 5](https://doi.org/10.1097/aog.0000000000005127) (2023) | ACOG | 1 | AI read the summary |
| [Interpretable machine learning predicts postpartum hemorrhage with severe maternal morbidity in a lower-risk laboring obstetric population](https://doi.org/10.1016/j.ajogmf.2024.101391) (2024) | Am J Obstet Gynecol MFM | 1 | AI read the summary |
| [Interrater Reliability Testing of the Maternal Fetal Triage Index](https://doi.org/10.1111/1552-6909.12762) (2015) | JOGNN (reliability study) | 1 | AI read the summary |
| [Intracytoplasmic sperm injection for nonmale factor indications: a Committee opinion](https://doi.org/10.1016/j.fertnstert.2026.03.032) (2026) | ASRM | 1 | AI read the summary |
| [Intravenous Ferumoxytol Compared With Oral Ferrous Sulfate for Iron Deficiency Anemia in Pregnancy: A Randomized Controlled Trial](https://doi.org/10.1097/AOG.0000000000006245) (2026) | Trial | 1 | AI read the summary |
| [Management of Genital Herpes in Pregnancy: ACOG Practice Bulletinacog Practice Bulletin, Number 220](https://doi.org/10.1097/aog.0000000000003840) (2020) | ACOG | 1 | AI read the summary |
| [Management of Premenstrual Disorders: ACOG Clinical Practice Guideline No. 7](https://doi.org/10.1097/aog.0000000000005426) (2023) | ACOG | 1 | AI read the summary |
| [Management of genitourinary syndrome of menopause in women with or at high risk for breast cancer: an update of the consensus recommendations from The Menopause Society and The International Society for the Study of Women's Sexual Health](https://doi.org/10.1097/gme.0000000000002974) (2027) | Menopause Society/ISSWSH | 1 | AI saw it only in search results |
| [Mild fetal ventriculomegaly: diagnosis, evaluation, and management](https://doi.org/10.1016/j.ajog.2018.04.039) (2018) | SMFM | 1 | AI read the summary |
| [Mirtazapine or ondansetron for hyperemesis gravidarum: a randomized placebo-controlled trial](https://doi.org/10.1016/j.ajog.2025.12.061) (2026) | Trial | 1 | AI read the summary |
| [Nonoperative Management of Pelvic Organ Prolapse](https://doi.org/10.1097/aog.0000000000005121) (2023) | Review (Obstetrics &amp; Gynecology) | 1 | AI read the summary |
| [O-RADS MRI Risk Stratification System: Guide for Assessing Adnexal Lesions from the ACR O-RADS Committee](https://doi.org/10.1148/radiol.204371) (2022) | ACR | 1 | AI read the summary |
| [Operative Vaginal Birth: ACOG Practice Bulletin, Number 219](https://doi.org/10.1097/aog.0000000000003764) (2020) | ACOG | 1 | AI read the summary |
| [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart Association Guidelines for Cardiopulmonary Resuscitation and Emergency Cardiovascular Care](https://doi.org/10.1161/cir.0000000000001380) (2025) | AHA | 1 | AI read the summary |
| [Part 5: Neonatal Resuscitation: 2025 American Heart Association and American Academy of Pediatrics Guidelines for Cardiopulmonary Resuscitation and Emergency Cardiovascular Care](https://doi.org/10.1161/cir.0000000000001367) (2025) | AHA/AAP | 1 | AI read the summary |
| [Perioperative Strategies to Prevent Urogenital Fistula After Hysterectomy for Benign Indications](https://doi.org/10.1097/spv.0000000000001957) (2027) | AUGS | 1 | AI read the summary |
| [Practice Bulletin No. 162: Prenatal Diagnostic Testing for Genetic Disorders](https://doi.org/10.1097/aog.0000000000001405) (2016) | ACOG | 1 | AI read the summary |
| [Pregnancy in trauma-A Western Trauma Association algorithm](https://doi.org/10.1097/ta.0000000000003740) (2022) | WTA | 1 | AI read the summary |
| [Prevention of Group B Streptococcal Early-Onset Disease in Newborns: ACOG Committee Opinion, Number 797](https://doi.org/10.1097/aog.0000000000003668) (2020) | ACOG | 1 | AI read the summary |
| [Prevention of moderate and severe ovarian hyperstimulation syndrome: a guideline](https://doi.org/10.1016/j.fertnstert.2023.11.013) (2024) | ASRM | 1 | AI read the summary |
| [Quantitative Blood Loss in Obstetric Hemorrhage: ACOG COMMITTEE OPINION SUMMARY, Number 794](https://doi.org/10.1097/aog.0000000000003565) (2019) | ACOG | 1 | AI read the summary |
| [Recommended Childhood and Adolescent Immunization Schedule: United States, 2026: Policy Statement](https://doi.org/10.1542/peds.2025-075754) (2026) | AAP | 1 | AI saw it only in search results |
| [Recurrent implantation failure: a committee opinion](https://doi.org/10.1016/j.fertnstert.2026.03.026) (2026) | ASRM | 1 | AI read the summary |
| [SMFM Consult Series #46: Evaluation and management of polyhydramnios](https://doi.org/10.1016/j.ajog.2018.07.016) (2018) | SMFM | 1 | AI read the summary |
| [SMFM Statement: Pharmacological treatment of gestational diabetes](https://doi.org/10.1016/j.ajog.2018.01.041) (2018) | SMFM | 1 | AI saw it only in search results |
| [Screening for Asymptomatic Bacteriuria in Adults: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2019.13069) (2019) | USPSTF | 1 | AI read the summary |
| [Screening for Gestational Diabetes: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2021.11922) (2021) | USPSTF | 1 | AI read the summary |
| [Society for Maternal-Fetal Medicine Consult Series #57: Evaluation and management of isolated soft ultrasound markers for aneuploidy in the second trimester: (Replaces Consults #10, Single umbilical artery, October 2010; #16, Isolated echogenic bowel diagnosed on second-trimester ultrasound, August 2011; #17, Evaluation and management of isolated renal pelviectasis on second-trimester ultrasound, December 2011; #25, Isolated fetal choroid plexus cysts, April 2013; #27, Isolated echogenic intracardiac focus, August 2013)](https://doi.org/10.1016/j.ajog.2021.06.079) (2021) | SMFM | 1 | AI read the summary |
| [Society for Maternal-Fetal Medicine Consult Series #63: Cesarean scar ectopic pregnancy](https://doi.org/10.1016/j.ajog.2022.06.024) (2022) | SMFM | 1 | AI read the summary |
| [Society for Maternal-Fetal Medicine Consult Series #64: Systemic lupus erythematosus in pregnancy](https://doi.org/10.1016/j.ajog.2022.09.001) (2023) | SMFM | 1 | AI read the summary |
| [Society for Maternal-Fetal Medicine Consult Series #75: Evaluation and management of non-immune hydrops fetalis](https://doi.org/10.1002/pmf2.70208) (2026) | SMFM | 1 | AI read the summary |
| [Society for Maternal-Fetal Medicine Special Statement: Checklists for triage and work-up of persons with symptoms suggestive of cardiovascular disease in pregnancy and postpartum](https://doi.org/10.1002/pmf2.70120) (2025) | SMFM | 1 | AI read the summary |
| [Society for Maternal-Fetal Medicine Special Statement: Emergency checklist, planning worksheet, and system preparedness bundle for placenta accreta spectrum](https://doi.org/10.1016/j.ajog.2023.09.001) (2024) | SMFM | 1 | AI read the summary |
| [Society for Maternal-Fetal Medicine Special Statement: Updated checklists for preeclampsia risk-factor screening to guide recommendations for prophylactic low-dose aspirin](https://doi.org/10.1002/pmf2.70212) (2026) | SMFM | 1 | AI read the summary |
| [Society for Maternal-Fetal Medicine Statement: Response to the Food and Drug Administration's withdrawal of 17-alpha hydroxyprogesterone caproate](https://doi.org/10.1016/j.ajog.2023.04.012) (2023) | SMFM | 1 | AI read the summary |
| [Society for Maternal-Fetal Medicine Statement: RhD immune globulin after spontaneous or induced abortion at less than 12 weeks of gestation](https://doi.org/10.1016/j.ajog.2024.02.288) (2024) | SMFM | 1 | AI read the summary |
| [Society of Family Planning Clinical Recommendation: Medication abortion between 14 0/7 and 27 6/7 weeks of gestation: Jointly developed with the Society for Maternal-Fetal Medicine](https://doi.org/10.1016/j.ajog.2023.09.097) (2025) | Society of Family Planning/SMFM | 1 | AI read the summary |
| [Society of Family Planning Clinical Recommendation: Medication management for early pregnancy loss](https://doi.org/10.1016/j.contraception.2024.110805) (2025) | Society of Family Planning | 1 | AI saw it only in search results |
| [Subclinical hypothyroidism in the infertile female population: a guideline](https://doi.org/10.1016/j.fertnstert.2023.12.038) (2024) | ASRM | 1 | AI read the summary |
| [Surgical management of cervical cancer: A Society of Gynecologic Oncology evidence-based review](https://doi.org/10.1016/j.ygyno.2026.10.034) (2026) | SGO | 1 | AI read the summary |
| [Surviving Sepsis Campaign: International Guidelines for Management of Sepsis and Septic Shock 2026](https://doi.org/10.1097/ccm.0000000000007075) (2026) | SCCM/ESICM | 1 | AI saw it only in search results |
| [Testing and interpreting measures of ovarian reserve: a committee opinion](https://doi.org/10.1016/j.fertnstert.2020.09.134) (2020) | ASRM | 1 | AI read the summary |
| [The 2023 nonhormone therapy position statement of The North American Menopause Society](https://doi.org/10.1097/gme.0000000000002200) (2023) | The Menopause Society | 1 | AI read the summary |
| [Trauma in pregnancy: A systematic review, meta-analysis, and practice management guideline from the Eastern Association for the Surgery of Trauma](https://doi.org/10.1097/ta.0000000000004661) (2025) | EAST | 1 | AI read the summary |
| [Urinary Tract Infections in Pregnant Individuals](https://doi.org/10.1097/aog.0000000000005269) (2023) | ACOG | 1 | AI read the summary |
| [What's New in the Guidelines (perinatal HIV guidelines, June 25, 2026)](https://clinicalinfo.hiv.gov/en/node/9453) (2026) | HHS | 1 | AI saw it only in search results |
| [ZURZUVAE (zuranolone) capsules prescribing information](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/217369s004lbl.pdf) (2026) | FDA | 1 | AI opened the full text |
| [Zuranolone and Brexanolone for the Treatment of Postpartum Depression](https://doi.org/10.1097/aog.0000000000006093) (2026) | ACOG | 1 | AI read the summary |

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Offer systemic hormone therapy for severe hot flashes? ([Endocrinology and diabetes](endocrinology-and-diabetes.md))
- Which protection after chickenpox exposure in a pregnant or immune-suppressed person without immunity? ([Infectious disease](infectious-disease.md))
- Add immunotherapy or induction chemotherapy to chemoradiation for locally advanced cervical cancer? ([Oncology](oncology.md))
- Give chemotherapy or observe after complete surgery for stage I ovarian cancer? ([Oncology](oncology.md))
- Is relapse risk after radical hysterectomy for cervical cancer high enough to add radiation? ([Oncology](oncology.md))
- Offer a PARP inhibitor after first-line chemotherapy for advanced ovarian cancer? ([Oncology](oncology.md))
- Which first drugs for metastatic or recurrent endometrial cancer? ([Oncology](oncology.md))
- Which second drug when cervical cancer grows after chemotherapy and immunotherapy? ([Oncology](oncology.md))
- Which treatment after surgery for early endometrial cancer once the molecular class is known? ([Oncology](oncology.md))
- Which treatment when low-grade serous ovarian cancer returns? ([Oncology](oncology.md))
- Does this Pap slide hold abnormal cells that need a pathologist's review? ([Pathology and laboratory](pathology-and-laboratory.md))
- Which cervical screening test and interval for an average-risk patient aged 21 to 65? ([Primary care and prevention](primary-care-and-prevention.md))
- Admit a new mother with sudden confusion, elation or strange beliefs? ([Psychiatry and addiction](psychiatry-and-addiction.md))
