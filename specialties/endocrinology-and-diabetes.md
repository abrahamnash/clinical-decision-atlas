# Endocrinology and diabetes

[← Nephrology](nephrology.md) · [All specialties](README.md) · [Hematology and transfusion →](hematology-and-transfusion.md)

[Studies, code and data for this specialty](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/landscape/specialties/endocrinology-and-diabetes.md)

**299 decisions across 62 clinical problems.** Open a problem to see its decisions, in order of care.

■ AI acts, a clinician checks samples: 5 · ● AI recommends, the clinician decides: 172 · ▲ AI informs, the clinician decides: 122

AI might help with 284 of these. The other 15 rest on human judgment.

> **Research only. No clinician has reviewed it. Never use it for patient care.** AI wrote it. Each decision says how far it has been checked.

<details>
<summary><b>Acromegaly</b> (4)</summary>

**Do a glucose suppression test when growth factor is slightly high for age?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Repeat growth factor in weeks / Glucose suppression test / Pituitary MRI now / Reassure and stop
- *It depends on:* growth factor against age range, repeat result from the same laboratory, face or hand changes, oral estrogen or pregnancy, diabetes, liver disease or poor nutrition
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: acromegaly
- <sub>`endocr-064`, checked by an AI acting as a specialist</sub>

**Operate first or start with a drug for newly found acromegaly?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pituitary surgery / Injected somatostatin drug for months then surgery / Injected or oral drug when surgery is not an option
- *It depends on:* tumor size and side invasion, vision, heart failure or severe sleep apnea, fitness for surgery, access to an expert surgeon, preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Pituitary Society: acromegaly; FDA: paltusotine label
- *Documents:* [Crinetics Announces FDA Approval of PALSONIFY (paltusotine) for the Treatment of Acromegaly in…](https://crinetics.com/crinetics-announces-fda-approval-of-palsonify-paltusotine-for-the-treatment-of-acromegaly-in-adults/) (2025)
- <sub>`endocr-065`, checked by an AI acting as a specialist</sub>

**Which treatment for acromegaly that persists after pituitary surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Injected somatostatin drug / Oral paltusotine or octreotide / Cabergoline or pegvisomant / Repeat surgery or radiation
- *It depends on:* growth factor level after surgery, residual tumor on MRI, closeness to optic nerves, glucose control, earlier drug response, preference for pills or injections
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Pituitary Society: acromegaly; FDA: paltusotine label
- *Documents:* [Crinetics Announces FDA Approval of PALSONIFY (paltusotine) for the Treatment of Acromegaly in…](https://crinetics.com/crinetics-announces-fda-approval-of-palsonify-paltusotine-for-the-treatment-of-acromegaly-in-adults/) (2025); [Pituitary Society Delphi consensus on the role of radiotherapy for pituitary adenomas](https://doi.org/10.1007/s11102-026-01759-6) (2026)
- <sub>`endocr-049`, checked by an AI acting as a specialist</sub>

**Which next step when acromegaly stays active on a somatostatin drug?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add cabergoline / Add or switch to pegvisomant / Switch to pasireotide / Radiation while drugs continue
- *It depends on:* growth factor level, tumor growth or size, glucose control, liver enzymes, closeness to optic nerves, pregnancy wish
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Pituitary Society: acromegaly; Pituitary Society: radiotherapy for pituitary adenomas
- *Documents:* [Pituitary Society Delphi consensus on the role of radiotherapy for pituitary adenomas](https://doi.org/10.1007/s11102-026-01759-6) (2026)
- <sub>`endocr-066`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Adrenal cancer</b> (2)</summary>

**Which treatment when adrenal cancer comes back after surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat surgery or local treatment with mitotane / Mitotane alone / Platinum chemotherapy plus mitotane / Trial or comfort-focused care
- *It depends on:* time since first surgery, number and site of tumors, chance of complete removal, cortisol excess, current mitotane level, fitness and wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: adrenocortical carcinoma treatment (NCI PDQ)
- <sub>`endocr-067`, checked by an AI acting as a specialist</sub>

**Is vomiting and weakness on mitotane from too little steroid or too much mitotane?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give stress-dose steroid and raise replacement / Pause mitotane and check the level / Do both and admit
- *It depends on:* mitotane blood level, hydrocortisone dose, blood pressure, sodium and potassium, confusion or unsteady walking, new spread
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: mitotane label
- <sub>`endocr-068`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Adrenal insufficiency</b> (8)</summary>

**Inject steroid at home or go to hospital when vomiting stops steroid tablets in adrenal insufficiency?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Inject at home then go to hospital / Inject at home with urgent phone review once settled / Repeat the tablet after one vomit and call / Ambulance now when no kit is available
- *It depends on:* number of vomits and time since last dose, dizziness or confusion, injection kit and trained helper, cause of adrenal failure, distance from hospital, pregnancy or young age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Endocrine Society: primary adrenal insufficiency
- *Documents:* [Diagnosis and Treatment of Primary Adrenal Insufficiency: An Endocrine Society Clinical…](https://doi.org/10.1210/jc.2015-1710) (2016)
- <sub>`endocr-069`, checked by an AI acting as a specialist</sub>

**Move a vomiting patient with known adrenal failure to the front of the triage line?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Take straight in for injected steroid and fluid / Give the patient's own injection in triage / See next with close rechecks
- *It depends on:* blood pressure, drowsiness, emergency injection already given, alert card, fever or injury, glucose
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Endocrine Society: Primary adrenal insufficiency
- <sub>`endocr-299`, draft</sub>

**Order a corticotropin stimulation test when morning cortisol is neither clearly low nor normal?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Stimulation test / Repeat morning cortisol / Start replacement now and test later / No more testing
- *It depends on:* morning cortisol and time drawn, adrenocorticotropic hormone level, oral estrogen or low albumin, recent steroid or opioid use, weeks since pituitary surgery, illness or low blood pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Endocrine Society: primary adrenal insufficiency
- *Documents:* [Diagnosis and Treatment of Primary Adrenal Insufficiency: An Endocrine Society Clinical…](https://doi.org/10.1210/jc.2015-1710) (2016)
- <sub>`endocr-070`, checked by an AI acting as a specialist</sub>

**Test for adrenal failure in a tired patient on long-term opioids or on inhaled, skin or joint steroids?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Morning cortisol now / Reduce the causal drug and recheck / Start stress cover while testing / Look for another cause first
- *It depends on:* steroid dose and months of use, opioid dose and duration, drugs that slow steroid breakdown, weight loss or dizziness, round face or thin skin, blood pressure and sodium
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Endocrine Society: glucocorticoid-induced adrenal insufficiency
- *Documents:* [European Society of Endocrinology and Endocrine Society Joint Clinical Guideline: Diagnosis…](https://doi.org/10.1210/clinem/dgae250) (2024)
- <sub>`endocr-071`, checked by an AI acting as a specialist</sub>

**Which test finds the cause once primary adrenal insufficiency is confirmed?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* 21-hydroxylase antibodies first / Adrenal CT now for suspected bleeding, infection or cancer / Very-long-chain fatty acids in an antibody-negative male / Gene panel in a child
- *It depends on:* age and sex, other autoimmune disease, tuberculosis or fungal exposure, anticoagulant use or clotting disorder, known cancer, antibody result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: primary adrenal insufficiency
- *Documents:* [Diagnosis and Treatment of Primary Adrenal Insufficiency: An Endocrine Society Clinical…](https://doi.org/10.1210/jc.2015-1710) (2016)
- <sub>`endocr-072`, checked by an AI acting as a specialist</sub>

**Do the adrenal stimulation test today when steroids were taken recently?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Test today / Hold the steroid safely and rebook / Treat first and test later
- *It depends on:* which steroid and when, estrogen pills, time of day, how ill the patient is, drug supply
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* Endocrine Society: Primary adrenal insufficiency
- <sub>`endocr-298`, draft</sub>

**How much extra steroid cover does this patient need for illness, surgery or labor?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* No change / Increase oral dose / Inject steroid and send to hospital / Give injected steroid through surgery or labor
- *It depends on:* type of stress, fever, vomiting or diarrhea, blood pressure, usual replacement dose, steroid injection kit at home, cause of adrenal failure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Endocrine Society: primary adrenal insufficiency; Endocrine Society: glucocorticoid-induced adrenal insufficiency
- *Documents:* [Diagnosis and Treatment of Primary Adrenal Insufficiency: An Endocrine Society Clinical…](https://doi.org/10.1210/jc.2015-1710) (2016); [European Society of Endocrinology and Endocrine Society Joint Clinical Guideline: Diagnosis…](https://doi.org/10.1210/clinem/dgae250) (2024)
- <sub>`endocr-001`, checked by an AI acting as a specialist</sub>

**Raise steroid replacement in the last third of pregnancy with adrenal insufficiency?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Keep the dose with close review / Raise hydrocortisone / Raise fludrocortisone / Raise both
- *It depends on:* weeks of pregnancy, current steroid and dose, dizziness or poor weight gain, blood pressure, sodium and potassium, vomiting
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: primary adrenal insufficiency
- *Documents:* [Diagnosis and Treatment of Primary Adrenal Insufficiency: An Endocrine Society Clinical…](https://doi.org/10.1210/jc.2015-1710) (2016)
- <sub>`endocr-073`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Adrenal mass found by chance</b> (5)</summary>

**Biopsy an adrenal mass in a patient who already has cancer?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Rule out adrenaline tumor then biopsy / PET scan instead / Remove the gland / Watch on the next cancer scan
- *It depends on:* metanephrine result, whether the result changes treatment, other spread, CT density, PET uptake, bleeding risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: incidental adrenal mass; AAES: adrenalectomy
- *Documents:* [European Society of Endocrinology clinical practice guidelines on the management of adrenal…](https://doi.org/10.1093/ejendo/lvad066) (2023); [Management of Incidental Adrenal Masses: A White Paper of the ACR Incidental Findings Committee](https://doi.org/10.1016/j.jacr.2017.05.001) (2017)
- <sub>`endocr-074`, checked by an AI acting as a specialist</sub>

**Which hormone tests or repeat imaging does an adrenal mass found by chance need?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Hormone tests only / Hormone tests plus further imaging / Urgent surgical review / No more workup
- *It depends on:* size, density on non-contrast CT, blood pressure, potassium, cancer history, features of cortisol excess
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: incidental adrenal mass; AAES: adrenalectomy
- *Documents:* [European Society of Endocrinology clinical practice guidelines on the management of adrenal…](https://doi.org/10.1093/ejendo/lvad066) (2023); [Management of Incidental Adrenal Masses: A White Paper of the ACR Incidental Findings Committee](https://doi.org/10.1016/j.jacr.2017.05.001) (2017)
- *Also faced in:* [Radiology](radiology.md), [Urology](urology.md)
- <sub>`endocr-002`, checked by an AI acting as a specialist</sub>

**Remove the adrenal gland or treat the effects of mild cortisol excess?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove the gland / Treat blood pressure, glucose and bone loss with yearly review / Cortisol-lowering drug or trial
- *It depends on:* cortisol after dexamethasone, adrenocorticotropic hormone level, one or both sides, blood pressure and diabetes control, bone density or fracture, age and surgical risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAES: adrenalectomy
- *Documents:* [European Society of Endocrinology clinical practice guidelines on the management of adrenal…](https://doi.org/10.1093/ejendo/lvad066) (2023); [American Association of Endocrine Surgeons Guidelines for Adrenalectomy: Executive Summary](https://doi.org/10.1001/jamasurg.2022.3544) (2022)
- <sub>`endocr-075`, checked by an AI acting as a specialist</sub>

**Rescan, image further or remove a dense adrenal mass with normal hormone tests?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat scan in months / Second type of scan now / Remove the gland / Stop follow-up
- *It depends on:* size, CT density and evenness, growth on old scans, known cancer, age or pregnancy, metanephrine and cortisol results
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: incidental adrenal mass; AAES: adrenalectomy
- *Documents:* [European Society of Endocrinology clinical practice guidelines on the management of adrenal…](https://doi.org/10.1093/ejendo/lvad066) (2023); [Management of Incidental Adrenal Masses: A White Paper of the ACR Incidental Findings Committee](https://doi.org/10.1016/j.jacr.2017.05.001) (2017)
- <sub>`endocr-076`, checked by an AI acting as a specialist</sub>

**Who arranges hormone tests for an adrenal mass mentioned only in a scan report?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* The ordering doctor orders tests now / Radiology tracking staff refer to endocrinology / Send primary care a request with a due date
- *It depends on:* finding told to the patient, size and density, high blood pressure or low potassium, who ordered the scan, primary doctor named
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Incidental findings; AAES: Adrenal masses
- <sub>`endocr-302`, draft</sub>

</details>

<details>
<summary><b>Aggressive pituitary tumor</b> (1)</summary>

**Start temozolomide when a pituitary tumor keeps growing after surgery and radiation?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Temozolomide / Repeat surgery or radiation first / Raise or combine hormone-blocking drugs / Immune therapy or trial after temozolomide fails
- *It depends on:* growth rate, tumor cell division rate, sight and nerve threat, radiation already given, hormone excess, spread outside the pituitary, blood counts
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Revised European Society of Endocrinology Clinical Practice Guideline for the management of…](https://doi.org/10.1093/ejendo/lvaf100) (2025)
- <sub>`endocr-263`, draft</sub>

</details>

<details>
<summary><b>Androgen excess in women</b> (1)</summary>

**Image the ovaries and adrenals for rapid hair growth with voice change or very high testosterone?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Pelvic ultrasound and adrenal CT now / Repeat testosterone by a precise method first / Treat as polycystic ovary syndrome and review
- *It depends on:* speed of onset, voice deepening or clitoral enlargement, total testosterone level, adrenal androgen level, age and menopause status, cortisol excess signs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: hirsutism in premenopausal women
- <sub>`endocr-077`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Arginine vasopressin deficiency</b> (3)</summary>

**Use a copeptin test or a water deprivation test to explain passing large volumes of dilute urine?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Copeptin after salt infusion or arginine / Supervised water deprivation / Baseline copeptin alone / Desmopressin trial with sodium checks
- *It depends on:* 24-hour urine volume, sodium, urine concentration, lithium use or high calcium, heavy drinking habit or psychiatric illness, local copeptin access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: hypopituitarism
- *Documents:* [Hormonal Replacement in Hypopituitarism in Adults: An Endocrine Society Clinical Practice…](https://doi.org/10.1210/jc.2016-2118) (2016)
- <sub>`endocr-078`, checked by an AI acting as a specialist</sub>

**How to give desmopressin and fluid when a known vasopressin-deficient patient cannot drink or take pills?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Injected desmopressin with matched fluid / Nasal form when alert / Critical care with hourly fluid matching and sodium checks
- *It depends on:* last dose and usual form, sodium now, hourly urine output, consciousness, missing thirst sense, steroid replacement needs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Endocrine Society: hypopituitarism
- *Documents:* [Hormonal Replacement in Hypopituitarism in Adults: An Endocrine Society Clinical Practice…](https://doi.org/10.1210/jc.2016-2118) (2016)
- <sub>`endocr-079`, checked by an AI acting as a specialist</sub>

**Give desmopressin for high urine output after pituitary surgery, or keep observing?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Observe and match intake / Give one dose and reassess / Schedule regular doses
- *It depends on:* hourly urine volume, sodium trend, urine concentration, fluids given in surgery, thirst and alertness, day after surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: hypopituitarism
- *Documents:* [Hormonal Replacement in Hypopituitarism in Adults: An Endocrine Society Clinical Practice…](https://doi.org/10.1210/jc.2016-2118) (2016)
- <sub>`endocr-003`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Checkpoint inhibitor hormone toxicity</b> (3)</summary>

**Send for ketones and same-day insulin when glucose jumps on a checkpoint inhibitor?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency department now / Same-day insulin start with ketone check / Adjust type 2 drugs with close glucose checks
- *It depends on:* glucose, thirst or vomiting, ketones and bicarbonate, recent steroids, known type 2 diabetes, C-peptide
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: immune-related adverse events
- *Documents:* [Management of Immune-Related Adverse Events in Patients Treated With Immune Checkpoint…](https://doi.org/10.1200/jco.21.01440) (2021)
- <sub>`endocr-080`, checked by an AI acting as a specialist</sub>

**Give steroids and hold immunotherapy for suspected pituitary inflammation from a checkpoint inhibitor?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Replacement-dose hydrocortisone and continue immunotherapy / High-dose steroids and hold immunotherapy / Stress-dose hydrocortisone and admit
- *It depends on:* headache or visual change, morning cortisol, sodium, blood pressure, thyroid and sex hormone levels, pituitary MRI
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: immune-related adverse events
- *Documents:* [Management of Immune-Related Adverse Events in Patients Treated With Immune Checkpoint…](https://doi.org/10.1200/jco.21.01440) (2021)
- <sub>`endocr-050`, checked by an AI acting as a specialist</sub>

**Treat, watch or test further when thyroid levels change on a checkpoint inhibitor?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch and repeat in weeks / Beta blocker for symptoms / Start levothyroxine once cortisol is safe / Test for Graves disease
- *It depends on:* thyroid hormone and thyroid-stimulating hormone, palpitations or fatigue, weeks since starting, morning cortisol, receptor antibodies, heart disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: immune-related adverse events
- *Documents:* [Management of Immune-Related Adverse Events in Patients Treated With Immune Checkpoint…](https://doi.org/10.1200/jco.21.01440) (2021)
- <sub>`endocr-081`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Chronic hypoparathyroidism</b> (4)</summary>

**Switch from calcium and active vitamin D to parathyroid hormone replacement in chronic hypoparathyroidism?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue calcium and active vitamin D / Start palopegteriparatide / Add a thiazide for high urine calcium
- *It depends on:* calcium swings and admissions, daily calcium and vitamin D dose, urine calcium, kidney stones or falling eGFR, symptoms, cost and coverage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: palopegteriparatide label
- <sub>`endocr-051`, checked by an AI acting as a specialist</sub>

**Treat or leave alone low calcium caused by a calcium receptor gene change?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No treatment while well / Lowest dose of active vitamin D, with a thiazide if urine calcium is high / Refer for a trial or early access to encaleret
- *It depends on:* symptoms or seizures, blood calcium, urine calcium, kidney stones or kidney calcium, magnesium, trial or early access open
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASBMR: hypoparathyroidism
- *Documents:* [FDA Accepts NDA for Encaleret for Autosomal Dominant Hypocalcemia Type 1](https://www.hcplive.com/view/fda-accepts-nda-encaleret-autosomal-dominant-hypocalcemia-type-1) (2026)
- <sub>`endocr-082`, checked by an AI acting as a specialist</sub>

**Change calcium and active vitamin D during pregnancy or breastfeeding in hypoparathyroidism?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep doses and test often / Raise doses for falling calcium / Lower doses as breastfeeding begins
- *It depends on:* weeks of pregnancy or breastfeeding, calcium every few weeks, magnesium, cramps or tingling, urine calcium, thiazide or hormone replacement use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASBMR: hypoparathyroidism
- <sub>`endocr-083`, checked by an AI acting as a specialist</sub>

**Lower the dose, add a thiazide or switch when urine calcium is high in hypoparathyroidism?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Lower calcium or active vitamin D / Add a thiazide with less salt / Switch to parathyroid hormone replacement
- *It depends on:* blood calcium and symptoms, 24-hour urine calcium, kidney stones or falling eGFR, salt intake, magnesium and potassium, calcium and active vitamin D doses
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASBMR: hypoparathyroidism; FDA: palopegteriparatide label
- <sub>`endocr-084`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Congenital adrenal hyperplasia</b> (3)</summary>

**Start steroids in a newborn with a positive adrenal hyperplasia screen before confirmation?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Draw confirmatory blood then start steroids / Repeat screen and check electrolytes daily / Admit and treat as salt-wasting crisis
- *It depends on:* screening hormone level, age in days and prematurity, sodium and potassium, genital appearance, weight loss or vomiting, time until confirmatory result
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Endocrine Society: congenital adrenal hyperplasia
- *Documents:* [Congenital Adrenal Hyperplasia Due to Steroid 21-Hydroxylase Deficiency: An Endocrine Society…](https://doi.org/10.1210/jc.2018-01865) (2018)
- <sub>`endocr-052`, checked by an AI acting as a specialist</sub>

**Treat late-onset congenital adrenal hyperplasia with steroids or leave it alone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No treatment / Low-dose steroid / Contraceptive pill or anti-androgen with contraception
- *It depends on:* early pubic hair or fast bone age, acne or hair growth, wish for pregnancy or past losses, cortisol response, age, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: congenital adrenal hyperplasia
- *Documents:* [Congenital Adrenal Hyperplasia Due to Steroid 21-Hydroxylase Deficiency: An Endocrine Society…](https://doi.org/10.1210/jc.2018-01865) (2018)
- <sub>`endocr-085`, checked by an AI acting as a specialist</sub>

**Add crinecerfont to steroids in classic congenital adrenal hyperplasia?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue and adjust steroids alone / Add crinecerfont then lower steroid dose / Improve missed doses first / Trial of another new drug
- *It depends on:* age (4 years or older), steroid dose for body size, androstenedione level, weight, bone or growth harm, interacting drugs, missed doses
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: crinecerfont label
- *Documents:* [Congenital Adrenal Hyperplasia Due to Steroid 21-Hydroxylase Deficiency: An Endocrine Society…](https://doi.org/10.1210/jc.2018-01865) (2018)
- <sub>`endocr-086`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Congenital high insulin</b> (1)</summary>

**Operate on the pancreas when diazoxide fails in a baby with high-insulin low glucose?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transfer for gene test and special PET scan / Remove a single spot / Somatostatin drug with frequent or tube feeds / Remove most of the pancreas when drugs fail
- *It depends on:* gene result in baby and parents, one spot or whole gland on special PET scan, glucose infusion rate, response to octreotide, fluid overload or lung pressure, expert center access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Pediatric Endocrine Society: low glucose in newborns and children
- *Documents:* [International Guidelines for the Diagnosis and Management of Hyperinsulinism](https://doi.org/10.1159/000531766) (2024)
- <sub>`endocr-262`, draft</sub>

</details>

<details>
<summary><b>Congenital hypothyroidism</b> (3)</summary>

**Repeat the thyroid screen in a preterm or sick newborn whose first screen was normal?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat at two to four weeks / Repeat sooner with a blood hormone test / No repeat
- *It depends on:* weeks at birth and weight, age at first sample, transfusion, iodine or dopamine exposure, twin of same sex, planned discharge date
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: congenital hypothyroidism
- <sub>`endocr-087`, checked by an AI acting as a specialist</sub>

**Treat or keep retesting a newborn whose second thyroid test is borderline?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Start levothyroxine and reassess later / Repeat in one to two weeks / Image the thyroid to help decide
- *It depends on:* TSH and free thyroid hormone on repeat, age in days, prematurity or illness, thyroid ultrasound or scan, iodine exposure, family history
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: congenital hypothyroidism
- <sub>`endocr-088`, checked by an AI acting as a specialist</sub>

**Try stopping levothyroxine around age three in congenital hypothyroidism?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue for life / Stop for weeks and retest / Halve the dose and retest
- *It depends on:* thyroid absent or misplaced on imaging, current dose per body weight, TSH rises on treatment, prematurity at birth, growth and development, family able to retest
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: congenital hypothyroidism
- <sub>`endocr-089`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cushing syndrome</b> (8)</summary>

**Sample the petrosal sinuses before pituitary surgery for Cushing syndrome with a small or unseen tumor?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Petrosal sinus sampling / Straight to pituitary surgery / Hormone tests plus body CT instead / Search the body for another source first
- *It depends on:* size of pituitary tumor on MRI, adrenocorticotropic hormone level, dynamic test results, speed of onset, potassium, age and access to an expert center
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Pituitary Society: Cushing disease
- *Documents:* [Consensus on diagnosis and management of Cushing's disease: a guideline update](https://doi.org/10.1016/s2213-8587%2821%2900235-7) (2021)
- <sub>`endocr-090`, checked by an AI acting as a specialist</sub>

**Test for cortisol excess, and which first test suits this patient?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Overnight dexamethasone test / Late-night salivary cortisol repeated / 24-hour urine cortisol repeated / Do not test
- *It depends on:* purple stretch marks or muscle weakness, steroid exposure, estrogen use, sleep pattern or night work, eGFR, unexplained bone loss or adrenal mass, diabetes or blood pressure uncontrolled on several drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Pituitary Society: Cushing disease; Endocrine Society: diagnosis of Cushing syndrome
- *Documents:* [Consensus on diagnosis and management of Cushing's disease: a guideline update](https://doi.org/10.1016/s2213-8587%2821%2900235-7) (2021); [Consensus on biomarker utility for ACTH-dependent Cushing syndrome: a Pituitary Society…](https://doi.org/10.1210/clinem/dgag279) (2026); [Summary of Revisions: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S6/173035/Summary-of-Revisions-Standards-of-Care-in-Diabetes) (2027)
- <sub>`endocr-005`, checked by an AI acting as a specialist</sub>

**Treat, retest or watch mildly raised cortisol in someone with heavy drinking, depression or severe obesity?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat the other condition and retest in months / Repeat a different cortisol test now / Second-line test at a specialist center / Go on to find the source
- *It depends on:* number and type of abnormal tests, purple stretch marks or muscle weakness, alcohol intake, depression severity, sleep loss or night work, oral estrogen
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Pituitary Society: Cushing disease
- *Documents:* [Consensus on diagnosis and management of Cushing's disease: a guideline update](https://doi.org/10.1016/s2213-8587%2821%2900235-7) (2021); [Consensus on biomarker utility for ACTH-dependent Cushing syndrome: a Pituitary Society…](https://doi.org/10.1210/clinem/dgag279) (2026)
- <sub>`endocr-091`, checked by an AI acting as a specialist</sub>

**Give clot prevention around surgery for Cushing syndrome, and continue it after discharge?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Heparin injections in hospital only / Continue for weeks after discharge / Early walking and stockings without a drug
- *It depends on:* past clot, severity of cortisol excess, estrogen use, mobility, bleeding risk of the operation, child or adult
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Pituitary Society: Cushing disease
- *Documents:* [Consensus on diagnosis and management of Cushing's disease: a guideline update](https://doi.org/10.1016/s2213-8587%2821%2900235-7) (2021)
- <sub>`endocr-092`, checked by an AI acting as a specialist</sub>

**Which drug to control cortisol in Cushing syndrome that surgery has not cured?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Osilodrostat or metyrapone / Ketoconazole or levoketoconazole / Pasireotide or cabergoline / Mifepristone for high glucose
- *It depends on:* severity and speed needed, visible pituitary tumor, liver enzymes, heart rhythm interval on ECG and potassium, diabetes, pregnancy plans or impulse control disorder
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Pituitary Society: Cushing disease
- *Documents:* [Consensus on diagnosis and management of Cushing's disease: a guideline update](https://doi.org/10.1016/s2213-8587%2821%2900235-7) (2021)
- <sub>`endocr-093`, checked by an AI acting as a specialist</sub>

**Which next step when Cushing disease persists or returns after pituitary surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat pituitary surgery / Cortisol-lowering drug / Radiation with a drug as a bridge / Remove both adrenal glands
- *It depends on:* tumor visible on MRI, severity of cortisol excess, first surgeon experience, wish for pregnancy, pituitary function, tumor in the cavernous sinus
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Pituitary Society: Cushing disease; Pituitary Society: radiotherapy for pituitary adenomas
- *Documents:* [Consensus on diagnosis and management of Cushing's disease: a guideline update](https://doi.org/10.1016/s2213-8587%2821%2900235-7) (2021); [Pituitary Society Delphi consensus on the role of radiotherapy for pituitary adenomas](https://doi.org/10.1007/s11102-026-01759-6) (2026)
- *Also faced in:* [Neurosurgery and spine](neurosurgery-and-spine.md)
- <sub>`endocr-094`, checked by an AI acting as a specialist</sub>

**Which urgent step for life-threatening cortisol excess with infection, psychosis or very low potassium?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fast-acting oral cortisol blocker / Etomidate infusion in ICU / Emergency removal of both adrenal glands
- *It depends on:* cortisol level, able to swallow, sepsis, potassium and heart rhythm, clot, fitness for surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Pituitary Society: Cushing disease
- *Documents:* [Consensus on diagnosis and management of Cushing's disease: a guideline update](https://doi.org/10.1016/s2213-8587%2821%2900235-7) (2021)
- <sub>`endocr-095`, checked by an AI acting as a specialist</sub>

**Start steroids at once after pituitary surgery for Cushing disease, or wait for cortisol results?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start hydrocortisone in every patient / Hold steroids and check cortisol every few hours / Start at the first symptoms or low cortisol
- *It depends on:* cortisol every few hours, blood pressure, nausea or drowsiness, steroid given during surgery, cortisol-lowering drug before surgery, overnight monitoring available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Pituitary Society: Cushing disease
- *Documents:* [Consensus on diagnosis and management of Cushing's disease: a guideline update](https://doi.org/10.1016/s2213-8587%2821%2900235-7) (2021)
- <sub>`endocr-264`, draft</sub>

</details>

<details>
<summary><b>Delayed puberty</b> (3)</summary>

**Test chromosomes in a short girl with late puberty, or a tall boy with small firm testes?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Chromosome test now / Hormone tests first / Clinical review in months
- *It depends on:* height against parents, breast or testicular size, follicle-stimulating hormone, heart or kidney defect, learning difficulty, family wishes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Pediatric Endocrine Society: Turner syndrome
- *Documents:* [Clinical practice guidelines for the care of girls and women with Turner syndrome](https://doi.org/10.1093/ejendo/lvae050) (2024)
- <sub>`endocr-096`, checked by an AI acting as a specialist</sub>

**Bring on puberty with testosterone or with fertility hormones in a boy with permanent pituitary-type deficiency?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Testosterone / Gonadotropin injections / Follicle-stimulating hormone first then both
- *It depends on:* testicular size and undescended testes, age, wish to father children later, sense of smell, tolerance of frequent injections, cost
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Pubertal induction and transition to adult sex hormone replacement in patients with congenital…](https://doi.org/10.1530/eje-22-0073) (2022)
- <sub>`endocr-097`, checked by an AI acting as a specialist</sub>

**Wait, test further or give a short sex hormone course for late puberty in a healthy teenager?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Recheck in six months / Short low-dose sex hormone course / Pituitary MRI and gene tests / Treat an underlying illness first
- *It depends on:* age and sex, breast or testicular stage, bone age, family pattern, luteinizing and follicle-stimulating hormone, sense of smell or weight loss
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`endocr-098`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Diabetes before pregnancy</b> (4)</summary>

**Advise delaying conception until A1c and medicines are safer for pregnancy?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Delay with effective contraception / Proceed while changing drugs now / Refer to high-risk pregnancy clinic
- *It depends on:* A1c, age and fertility, current drugs, eye disease, kidney disease, folic acid use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: Standards of Care, pregnancy; ACOG: pregestational diabetes
- *Documents:* [15. Management of Diabetes in Pregnancy: Standards of Care in Diabetes-2027](https://doi.org/10.2337/dc27-s015) (2027); [Preexisting Diabetes and Pregnancy: An Endocrine Society and European Society of Endocrinology…](https://doi.org/10.1210/clinem/dgaf288) (2025)
- <sub>`endocr-006`, checked by an AI acting as a specialist</sub>

**Treat eye or kidney damage first, or go ahead with trying for pregnancy?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Go ahead with planned checks / Delay for eye treatment / Delay for kidney or heart specialist advice / Discuss surrogacy or not conceiving
- *It depends on:* retinal exam result and date, eGFR and urine albumin, blood pressure, A1c and speed of fall, age and fertility, known heart disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: Standards of Care, pregnancy; ACOG: pregestational diabetes
- *Documents:* [15. Management of Diabetes in Pregnancy: Standards of Care in Diabetes-2027](https://doi.org/10.2337/dc27-s015) (2027)
- <sub>`endocr-099`, checked by an AI acting as a specialist</sub>

**Change to an automated pump before conception in type 1 diabetes, or stay on injections?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Start a pregnancy-cleared automated system / Glucose sensor with injections / Keep the current pump and tighten settings / Delay conception until settled
- *It depends on:* A1c and time in range, severe lows, whether the system allows pregnancy targets, time before trying, comfort with devices, coverage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care, pregnancy
- *Documents:* [15. Management of Diabetes in Pregnancy: Standards of Care in Diabetes-2027](https://doi.org/10.2337/dc27-s015) (2027); [Preexisting Diabetes and Pregnancy: An Endocrine Society and European Society of Endocrinology…](https://doi.org/10.1210/clinem/dgaf288) (2025)
- <sub>`endocr-100`, checked by an AI acting as a specialist</sub>

**Stop the statin and ACE inhibitor when trying to conceive, or at the first positive test?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop or swap both before trying / Keep the ACE inhibitor until a positive test / Stop the statin only / Keep the statin for very high risk
- *It depends on:* contraception stopped or not, urine albumin and kidney function, blood pressure, very high cholesterol or heart disease, cycle regularity and access to early testing, drug substitutes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: pregestational diabetes; FDA: ACE inhibitor and statin labels
- *Documents:* [15. Management of Diabetes in Pregnancy: Standards of Care in Diabetes-2027](https://doi.org/10.2337/dc27-s015) (2027)
- <sub>`endocr-101`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Diabetes from other causes</b> (6)</summary>

**Which diabetes screening test for a person with cystic fibrosis aged 10 or over?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Yearly glucose tolerance test / A1c first with glucose test if raised / Short-term glucose sensor / Test now for symptoms or decline
- *It depends on:* age, weight or lung function decline, modulator use, pregnancy, steroid course or tube feeding, tolerance of glucose drink
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care, diagnosis and classification; Diabetes Canada: cystic fibrosis-related diabetes
- *Documents:* [2. Diagnosis and Classification of Diabetes: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S27/173031/2-Diagnosis-and-Classification-of-Diabetes) (2027); [Cystic Fibrosis-related Diabetes: A First Canadian Clinical Practice Guideline](https://doi.org/10.1016/j.jcjd.2024.09.001) (2025)
- <sub>`endocr-102`, checked by an AI acting as a specialist</sub>

**Replace insulin with a sulfonylurea once a gene test shows single-gene diabetes?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch to a sulfonylurea with close checks / Stop all glucose drugs (glucokinase type outside pregnancy) / Continue insulin / Add a GLP-1 drug
- *It depends on:* gene involved, years on insulin, C-peptide, A1c, pregnancy or plans, kidney or liver findings
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care, diagnosis and classification
- *Documents:* [2. Diagnosis and Classification of Diabetes: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S27/173031/2-Diagnosis-and-Classification-of-Diabetes) (2027)
- <sub>`endocr-103`, checked by an AI acting as a specialist</sub>

**Start insulin or pills for diabetes caused by chronic pancreatitis or pancreas surgery?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Metformin first with close checks when some pancreas works / Long-acting insulin with or without metformin / Full insulin plan with glucagon at home / Automated insulin pump
- *It depends on:* amount of pancreas left, C-peptide, weight loss, past acute pancreatitis, enzyme treatment for fat malabsorption, severe lows
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care, diagnosis and classification
- *Documents:* [2. Diagnosis and Classification of Diabetes: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S27/173031/2-Diagnosis-and-Classification-of-Diabetes) (2027)
- <sub>`endocr-104`, checked by an AI acting as a specialist</sub>

**Try a sulfonylurea before the gene result in a baby with diabetes under 6 months old?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Insulin until the gene result / Supervised sulfonylurea trial in hospital / Urgent transfer to a specialist center
- *It depends on:* age in days, ketoacidosis, birth weight, seizures or developmental delay, pancreas on ultrasound, days until gene result
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: Standards of Care, diagnosis and classification
- *Documents:* [2. Diagnosis and Classification of Diabetes: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S27/173031/2-Diagnosis-and-Classification-of-Diabetes) (2027)
- <sub>`endocr-105`, checked by an AI acting as a specialist</sub>

**Which drug for diabetes that appears after an organ transplant?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Insulin / GLP-1 drug / SGLT2 inhibitor / DPP-4 inhibitor or metformin
- *It depends on:* organ and months since transplant, steroid and tacrolimus dose, kidney function, urinary infections, weight and heart disease, glucose level
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care, glycemic treatment
- *Documents:* [Summary of Revisions: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S6/173035/Summary-of-Revisions-Standards-of-Care-in-Diabetes) (2027); [New 2027 American Diabetes Association Standards of Care in Diabetes Guideline](https://www.guidelinecentral.com/insights/dec-2026-ada-diabetes-guideline-spotlight/) (2026)
- <sub>`endocr-106`, checked by an AI acting as a specialist</sub>

**Keep a cancer drug that raises glucose by blocking PI3K, or hold it?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue and start metformin / Hold until glucose falls then lower the dose / Add an SGLT2 inhibitor with ketone checks / Hold and send for emergency fluids and insulin if ketoacidosis or very high glucose / Stop for good
- *It depends on:* glucose level and ketones, cancer response, days on drug, past diabetes and A1c, kidney function and oral intake, other options for the cancer
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: alpelisib and inavolisib labels
- <sub>`endocr-107`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Diabetes in children and teens</b> (9)</summary>

**Keep a child with high glucose in class, send to the nurse's office or send home?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stay in class with water and a recheck / Treat in the nurse's office under the school plan / Send home or to hospital with a parent
- *It depends on:* ketone result, vomiting, pump working, insulin order on file, how the child feels, parent reached
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* ADA: Diabetes care in school
- <sub>`endocr-281`, draft</sub>

**Start yearly eye, kidney and nerve checks now in this child with diabetes, or wait?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start all checks now / Start at the set age and duration / Start urine albumin first / Check sooner because control is poor
- *It depends on:* type of diabetes, years since diagnosis, age and puberty, A1c history, blood pressure, contraception or pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care, children and adolescents
- *Documents:* [ISPAD Clinical Practice Consensus Guidelines 2024: Type 2 Diabetes in Children and Adolescents](https://doi.org/10.1159/000543033) (2024); [14. Children and Adolescents: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S334/173039/14-Children-and-Adolescents-Standards-of-Care-in) (2027)
- <sub>`endocr-108`, checked by an AI acting as a specialist</sub>

**Admit a child with new type 1 diabetes but no ketoacidosis, or start insulin as an outpatient?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Admit to start insulin and teaching / Day-unit start with daily contact / Home start after same-day teaching / Transfer to a children's center
- *It depends on:* ketones and blood pH, vomiting or dehydration, age under 5, family able to inject and check tonight, distance from hospital, diabetes team open today
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: Standards of Care, children and adolescents
- <sub>`endocr-252`, draft</sub>

**Which drug to add when metformin is not enough in a teen with type 2 diabetes?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add a GLP-1 drug / Add an SGLT2 inhibitor / Add daily or once-weekly basal insulin / Refer for weight-loss surgery
- *It depends on:* age (10 or older), A1c and ketones, past ketoacidosis, family thyroid cancer syndrome, urine albumin, pregnancy risk and injection comfort
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care, children and adolescents; FDA: insulin icodec label
- *Documents:* [ISPAD Clinical Practice Consensus Guidelines 2024: Type 2 Diabetes in Children and Adolescents](https://doi.org/10.1159/000543033) (2024); [FDA approves Awiqli, a once-weekly basal insulin, for children with type 2 diabetes](https://www.healio.com/news/endocrinology/20261023/fda-approves-awiqli-a-onceweekly-basal-insulin-for-children-with-type-2-diabetes) (2026)
- <sub>`endocr-109`, checked by an AI acting as a specialist</sub>

**Give mealtime insulin before or after food in a toddler who eats unpredictably?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Full dose before eating / Part before and rest after / Dose after the meal / Use an automated pump
- *It depends on:* starting glucose and trend, usual share of meal eaten, past severe lows, pump or injections, age, caregiver confidence
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care, children and adolescents
- *Documents:* [14. Children and Adolescents: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S334/173039/14-Children-and-Adolescents-Standards-of-Care-in) (2027)
- <sub>`endocr-110`, checked by an AI acting as a specialist</sub>

**Give small-dose glucagon at home to a child with vomiting and falling glucose?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Small sips of sugar and recheck / Small-dose glucagon by phone guidance / Full rescue glucagon and call 911 / Go to the emergency department now
- *It depends on:* glucose level and trend, ketones, able to keep sugar down, alertness, insulin given in past hours, distance from hospital
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: Standards of Care, children and adolescents
- *Documents:* [14. Children and Adolescents: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S334/173039/14-Children-and-Adolescents-Standards-of-Care-in) (2027)
- <sub>`endocr-111`, checked by an AI acting as a specialist</sub>

**Move this young adult to an adult diabetes clinic now, or wait?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Transfer now with a booked visit / Joint visits or overlap period / Delay until stable
- *It depends on:* age and life changes, A1c and recent ketoacidosis, self-care skills, mental health, insurance change, adult clinic appointment in hand
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* ADA: Standards of Care, children and adolescents
- *Documents:* [14. Children and Adolescents: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S334/173039/14-Children-and-Adolescents-Standards-of-Care-in) (2027)
- <sub>`endocr-112`, checked by an AI acting as a specialist</sub>

**Which plan after a teen with type 1 diabetes has repeated ketoacidosis?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Adult-supervised insulin with frequent contact / Urgent mental health or eating disorder care / Change to automated pump or simpler plan / Child protection referral
- *It depends on:* missed insulin and why, depression or eating disorder, family conflict or neglect, insulin access and cost, pump failures, who supervises doses
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: Standards of Care, children and adolescents
- *Documents:* [14. Children and Adolescents: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S334/173039/14-Children-and-Adolescents-Standards-of-Care-in) (2027)
- <sub>`endocr-113`, checked by an AI acting as a specialist</sub>

**Share a teenager's glucose sensor data with parents all day, or set limits?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Share all alerts / Share only dangerous lows and highs / Stop sharing with a weekly review together
- *It depends on:* age and skill, recent severe lows, family conflict, school nurse access, teenager's wish, driving
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ADA: Children and adolescents
- <sub>`endocr-280`, draft</sub>

</details>

<details>
<summary><b>Diabetes in older adults</b> (4)</summary>

**Relax the A1c target in an older adult with frailty or limited life expectancy?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Keep the current target / Relax the target and reduce drugs / Drop A1c targets and treat symptoms only
- *It depends on:* frailty, cognitive state, past low glucose episodes, life expectancy, current drugs, patient priorities
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* VA/DoD: diabetes mellitus; ADA: Standards of Care, older adults
- *Documents:* [13. Older Adults: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S311/173026/13-Older-Adults-Standards-of-Care-in-Diabetes-2027) (2027)
- <sub>`endocr-007`, checked by an AI acting as a specialist</sub>

**Replace correction-only insulin in a nursing home resident with another plan?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Once-daily basal insulin / Non-insulin drug / Stop insulin and routine checks (type 2 only) / Keep short-term during illness
- *It depends on:* diabetes type, number of fingersticks and lows, meal intake, kidney function, life expectancy and goals, staff skills
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGS: Beers Criteria; ADA: Standards of Care, older adults
- *Documents:* [13. Older Adults: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S311/173026/13-Older-Adults-Standards-of-Care-in-Diabetes-2027) (2027)
- <sub>`endocr-114`, checked by an AI acting as a specialist</sub>

**Simplify several daily insulin injections in an older adult who makes dosing errors?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Morning basal insulin plus non-insulin drugs / Keep the plan with caregiver dosing / Fixed simple mealtime doses / Automated pump with caregiver support
- *It depends on:* diabetes type, C-peptide or insulin deficiency, memory and eyesight, recent lows, caregiver visits, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care, older adults
- *Documents:* [13. Older Adults: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S311/173026/13-Older-Adults-Standards-of-Care-in-Diabetes-2027) (2027)
- <sub>`endocr-115`, checked by an AI acting as a specialist</sub>

**Stop a GLP-1 drug or SGLT2 inhibitor in a frail older adult who is losing weight?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop the drug / Lower the dose and add protein and exercise / Continue for heart or kidney benefit / Look for another cause first
- *It depends on:* amount and speed of weight loss, appetite and muscle strength, falls or dehydration, heart failure or kidney benefit, A1c, cancer warning signs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care, older adults
- *Documents:* [13. Older Adults: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S311/173026/13-Older-Adults-Standards-of-Care-in-Diabetes-2027) (2027)
- <sub>`endocr-116`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Diabetic foot ulcer</b> (12)</summary>

**Admit a person with an infected diabetic foot ulcer or treat as an outpatient?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Outpatient antibiotics and offloading / Admit for intravenous antibiotics / Urgent surgical or vascular review
- *It depends on:* depth of ulcer, spreading redness, fever or low blood pressure, foot pulses or toe pressure, exposed bone, ability to stay off the foot
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* IDSA: diabetic foot infection; ADA: Standards of Care, foot care
- *Documents:* [IWGDF/IDSA Guidelines on the Diagnosis and Treatment of Diabetes-related Foot Infections…](https://doi.org/10.1093/cid/ciad527) (2023)
- <sub>`endocr-008`, checked by an AI acting as a specialist</sub>

**Which foot clinic referral should be seen today, this week or at the next list?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* See today or send to the emergency department / See within days / Book routine nail and callus care
- *It depends on:* spreading redness, depth, blackened skin, weak pulse, hot swollen foot without a wound, fever
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: Retinopathy, neuropathy and foot care
- <sub>`endocr-286`, draft</sub>

**Refer a foot ulcer for artery imaging and repair now, or try wound care first?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Urgent vascular referral now / Toe pressure first then decide / Wound care with early healing check / Wound care only by goals of care
- *It depends on:* toe pressure or skin oxygen, pulses and Doppler waveforms, weeks without healing, ulcer depth and infection, kidney function, walking ability and life expectancy
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* SVS: diabetic foot; ADA: Standards of Care, foot care
- *Documents:* [12. Retinopathy, Neuropathy, and Foot Care: Standards of Care in Diabetes-2027](https://doi.org/10.2337/dc27-s012) (2027)
- <sub>`endocr-117`, checked by an AI acting as a specialist</sub>

**Is a new foot ulcer likely enough to book foot checks every one to three months?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Yearly foot check / Check every three to six months / Check every one to three months in a foot clinic
- *It depends on:* lost feeling on testing, weak pulses, foot shape change, past ulcer or amputation, kidney failure, poor sight
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ADA: Retinopathy, neuropathy and foot care; IWGDF: Foot ulcer prevention
- *Documents:* [Guidelines on the prevention of foot ulcers in persons with diabetes (IWGDF 2023 update)](https://doi.org/10.1002/dmrr.3651) (2024)
- <sub>`endocr-285`, draft</sub>

**Add oxygen therapy, a special dressing or vacuum therapy to an ulcer that will not heal?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Recheck off-loading, blood flow and infection first / Sucrose octasulfate dressing / Topical or hyperbaric oxygen / Vacuum therapy after surgery
- *It depends on:* weeks of good standard care, off-loading worn, blood flow or repaired artery, infection cleared, wound after surgery, travel and coverage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care, foot care; IWGDF: foot ulcer healing treatments
- *Documents:* [Guidelines on interventions to enhance healing of foot ulcers in people with diabetes (IWGDF…](https://doi.org/10.1002/dmrr.3644) (2024)
- <sub>`endocr-118`, checked by an AI acting as a specialist</sub>

**Call a surgeon tonight for a deep diabetic foot infection, or start antibiotics and wait?**

- *When:* Choose treatment · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Surgery tonight plus antibiotics / Antibiotics with surgical review by morning / Urgent CT or MRI with surgeon aware / Transfer to a center with foot surgery
- *It depends on:* gas or abscess on exam or scan, skin death or severe pain, fever or low blood pressure, compartment swelling, foot blood flow, speed of spread
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: diabetic foot infection
- *Documents:* [IWGDF/IDSA Guidelines on the Diagnosis and Treatment of Diabetes-related Foot Infections…](https://doi.org/10.1093/cid/ciad527) (2023)
- <sub>`endocr-119`, checked by an AI acting as a specialist</sub>

**Cut the toe tendon for a tip-of-toe ulcer from a bent toe, or keep padding it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Tendon release in clinic / Padding and toe device / Fitted footwear only / Refer for bone surgery
- *It depends on:* toe flexible or fixed, ulcer depth and bone infection, blood flow to toe, past ulcers, anticoagulant use, footwear worn
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IWGDF: foot ulcer off-loading
- *Documents:* [Guidelines on offloading foot ulcers in persons with diabetes (IWGDF 2023 update)](https://doi.org/10.1002/dmrr.3647) (2024)
- <sub>`endocr-120`, checked by an AI acting as a specialist</sub>

**Which off-loading for a sole ulcer: cast, fixed boot, removable boot or surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Non-removable cast or knee-high boot / Removable boot / Fitted shoe with felt padding / Tendon or bone surgery after failure
- *It depends on:* ulcer site, infection, blood flow to foot, balance and falls risk, willingness to wear it always, other foot condition
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care, foot care; IWGDF: foot ulcer off-loading
- *Documents:* [Guidelines on offloading foot ulcers in persons with diabetes (IWGDF 2023 update)](https://doi.org/10.1002/dmrr.3647) (2024)
- <sub>`endocr-121`, checked by an AI acting as a specialist</sub>

**Does this person qualify for therapeutic shoes, or need a different request?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Certify shoes and inserts / Book the missing foot exam / Request custom shoes for severe shape change
- *It depends on:* foot shape change, past ulcer or callus with nerve loss, poor blood flow, certifying doctor visit, last pair date
- *AI:* ■ acts. Today: early research
- *Guidance to check:* CMS: Therapeutic shoes for diabetes
- <sub>`endocr-289`, draft</sub>

**Change the total contact cast this week, or leave it longer?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Change within days / Change weekly / Leave up to two weeks / Remove now and inspect
- *It depends on:* swelling going down, wound drainage, looseness or rubbing, new pain or fever, days since first cast
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Retinopathy, neuropathy and foot care
- <sub>`endocr-287`, draft</sub>

**Which follow-up plan once a diabetic foot ulcer has healed?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Foot clinic every one to three months with pressure-relieving shoes / Add home skin temperature checks / Tendon or bone surgery for lasting deformity
- *It depends on:* past ulcers or amputation, loss of feeling, blood flow, foot shape or callus, shoes worn, kidney failure, able to check own feet
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care, foot care; IWGDF: foot ulcer prevention
- *Documents:* [Guidelines on the prevention of foot ulcers in persons with diabetes (IWGDF 2023 update)](https://doi.org/10.1002/dmrr.3651) (2024)
- <sub>`endocr-265`, draft</sub>

**Phone, send a home nurse or rebook when a foot ulcer patient misses a wound visit?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Phone today and rebook this week / Send a home nurse to look / Ask for a photo and triage it
- *It depends on:* days since last dressing, cast or boot still on, infection at last visit, transport, lives alone, past amputation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`endocr-288`, draft</sub>

</details>

<details>
<summary><b>Diabetic ketoacidosis</b> (9)</summary>

**Admit this patient with diabetic ketoacidosis to ICU or manage on a step-down unit or ward?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ICU / Step-down unit / Ward or emergency department pathway with subcutaneous insulin
- *It depends on:* blood pH and ketones, consciousness, potassium, pregnancy or older age, heart or kidney failure, nursing capacity
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: hyperglycemic crises in adults
- *Documents:* [Hyperglycemic Crises in Adults With Diabetes: A Consensus Report](https://doi.org/10.2337/dci24-0032) (2024)
- <sub>`endocr-009`, checked by an AI acting as a specialist</sub>

**Check ketones when a patient on an SGLT2 inhibitor is unwell but glucose is near normal?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Blood ketones and blood gas now / Home blood ketone test with sick-day plan and callback / Basic blood panel first, ketones if bicarbonate is low
- *It depends on:* SGLT2 inhibitor use, nausea or vomiting, fasting or low carbohydrate intake, bicarbonate, anion gap, recent surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: SGLT2 inhibitor labeling and ketoacidosis; ADA: hyperglycemic crises in adults
- *Documents:* [Hyperglycemic Crises in Adults With Diabetes: A Consensus Report](https://doi.org/10.2337/dci24-0032) (2024)
- <sub>`endocr-010`, checked by an AI acting as a specialist</sub>

**Is acidosis that lingers after treatment unfinished ketoacidosis or an effect of saline?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Continue insulin with dextrose until ketones clear / Switch to injected insulin / Change to balanced fluid / Look for sepsis or another acid
- *It depends on:* blood ketone level, anion gap and chloride, lactate, kidney function, volume of saline given, signs of infection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: hyperglycemic crises in adults
- *Documents:* [Hyperglycemic Crises in Adults With Diabetes: A Consensus Report](https://doi.org/10.2337/dci24-0032) (2024); [Hyperglycemic crises in adults: A look at the 2024 consensus report](https://doi.org/10.3949/ccjm.92a.24089) (2025)
- <sub>`endocr-122`, checked by an AI acting as a specialist</sub>

**Give long-acting insulin early, while the insulin infusion is still running?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give the usual home dose early / Give a reduced dose early / Wait until acidosis clears
- *It depends on:* home basal insulin and last dose, kidney function, expected hours on infusion, potassium, age or frailty, planned surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: hyperglycemic crises in adults
- *Documents:* [Hyperglycemic Crises in Adults With Diabetes: A Consensus Report](https://doi.org/10.2337/dci24-0032) (2024)
- <sub>`endocr-123`, checked by an AI acting as a specialist</sub>

**Give small fluid boluses instead of the usual volume in ketoacidosis with heart failure?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Usual volume with close checks / Small boluses with reassessment / Slow infusion plus insulin / Vasopressor and ICU care
- *It depends on:* blood pressure and perfusion, ejection fraction, oxygen need or lung fluid, urine output, bedside heart ultrasound, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: hyperglycemic crises in adults
- *Documents:* [Hyperglycemic Crises in Adults With Diabetes: A Consensus Report](https://doi.org/10.2337/dci24-0032) (2024)
- <sub>`endocr-124`, checked by an AI acting as a specialist</sub>

**Is ketoacidosis resolved enough to switch from intravenous to subcutaneous insulin?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch with overlapping basal insulin / Continue the infusion / Continue infusion and add dextrose
- *It depends on:* anion gap, bicarbonate, ketones, ability to eat, timing of basal insulin, trigger controlled
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: hyperglycemic crises in adults
- *Documents:* [Hyperglycemic Crises in Adults With Diabetes: A Consensus Report](https://doi.org/10.2337/dci24-0032) (2024); [Hyperglycemic crises in adults: A look at the 2024 consensus report](https://doi.org/10.3949/ccjm.92a.24089) (2025)
- <sub>`endocr-011`, checked by an AI acting as a specialist</sub>

**Repeat blood chemistry every two hours or every four during ketoacidosis treatment?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Every two hours / Every four hours / Every two hours until potassium is steady, then four
- *It depends on:* starting potassium, acid level, speed of improvement, kidney function, drip rate just changed, child or adult
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: Hyperglycemic crises
- *Documents:* [Hyperglycemic Crises in Adults With Diabetes: A Consensus Report](https://doi.org/10.2337/dci24-0032) (2024)
- <sub>`endocr-276`, draft</sub>

**Restart an SGLT2 inhibitor after an episode of ketoacidosis?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Do not restart / Restart later with specialist advice and ketone plan / Use a GLP-1 drug instead
- *It depends on:* trigger such as surgery or fasting, diabetes type and C-peptide, heart failure or kidney disease benefit, alcohol or low-carbohydrate diet, ability to check ketones, other drug options
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: SGLT2 inhibitor labeling and ketoacidosis; ADA: hyperglycemic crises in adults
- *Documents:* [Hyperglycemic Crises in Adults With Diabetes: A Consensus Report](https://doi.org/10.2337/dci24-0032) (2024)
- <sub>`endocr-125`, checked by an AI acting as a specialist</sub>

**Which plan before discharge after a third ketoacidosis admission in a year?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Social work and free insulin supply / Mental health or addiction care before leaving / Supervised once-daily basal insulin / Diabetes team visit within days
- *It depends on:* missed insulin and reason, cost or housing problems, depression or substance use, pump failures, cannabis or stomach paralysis, follow-up attendance
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: hyperglycemic crises in adults
- *Documents:* [Hyperglycemic Crises in Adults With Diabetes: A Consensus Report](https://doi.org/10.2337/dci24-0032) (2024)
- <sub>`endocr-126`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Diabetic nerve damage</b> (3)</summary>

**Is sudden thigh pain and leg weakness diabetic nerve root damage, or a spine or cancer cause?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Emergency spine MRI / Nerve conduction studies and neurology visit / Pelvis and spine imaging for cancer / Pain control and early review
- *It depends on:* speed of onset, one or both sides, weight loss, bladder or bowel change, back pain or cancer history, reflexes and sensation level
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: low back pain imaging
- <sub>`endocr-127`, checked by an AI acting as a specialist</sub>

**Try a second drug, capsaicin patch or spinal stimulator for lasting diabetic nerve pain?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Combine two drug classes / High-strength capsaicin patch / Spinal cord stimulator trial / Pain program without new treatment
- *It depends on:* drugs and doses already tried, sleep and mood, A1c and infection risk, anticoagulant use, kidney function, surgery fitness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care, neuropathy; AAN: painful diabetic neuropathy
- *Documents:* [12. Retinopathy, Neuropathy, and Foot Care: Standards of Care in Diabetes-2027](https://doi.org/10.2337/dc27-s012) (2027); [Evidence-Based Clinical Practice Guidelines on Epidural Stimulation for Chronic Pain: A…](https://doi.org/10.1016/j.neurom.2026.08.009) (2026)
- *Also faced in:* [Anesthesia and pain](anesthesia-and-pain.md)
- <sub>`endocr-128`, checked by an AI acting as a specialist</sub>

**Slow the drop in glucose when severe nerve pain starts after rapid A1c improvement?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep the pace and treat pain / Ease the glucose target for a time / Look for another nerve cause / Eye exam and standing blood pressure now
- *It depends on:* A1c fall over three months, time from treatment change to pain, insulin or GLP-1 drug started, dizziness on standing, eye disease worsening, weight loss
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care, neuropathy
- *Documents:* [12. Retinopathy, Neuropathy, and Foot Care: Standards of Care in Diabetes-2027](https://doi.org/10.2337/dc27-s012) (2027)
- <sub>`endocr-129`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Early ovarian failure</b> (1)</summary>

**Give replacement hormones or a contraceptive pill when the ovaries stop working before age 40?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Estrogen with progestogen until the usual age of menopause / Combined contraceptive pill / Nonhormonal symptom, bone and heart care when estrogen is unsafe
- *It depends on:* age, past breast or other hormone-sensitive cancer, clot or migraine history, wish for pregnancy or contraception, bone density, uterus present
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASRM: premature ovarian insufficiency
- *Documents:* [Evidence-based guideline: Premature Ovarian Insufficiency](https://doi.org/10.1016/j.fertnstert.2024.11.007) (2025)
- <sub>`endocr-260`, draft</sub>

</details>

<details>
<summary><b>Early puberty</b> (3)</summary>

**Investigate early puberty with hormone tests and brain MRI, or observe?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Observe and recheck every few months / Bone age and baseline luteinizing hormone / Add brain MRI / Refer to pediatric endocrinology now
- *It depends on:* age and sex, growth speed, bone age, order of changes, headache or visual symptoms, steroid cream exposure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: central precocious puberty; Pediatric Endocrine Society: precocious puberty
- *Documents:* [Central precocious puberty: an Endocrine Society clinical practice guideline](https://doi.org/10.1210/clinem/dgag168) (2026)
- <sub>`endocr-012`, checked by an AI acting as a specialist</sub>

**Start puberty-blocking injections or watch a girl aged 6 to 8 with proven early central puberty?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch every few months / Start a monthly blocker / Start a longer-acting injection or implant
- *It depends on:* age at onset, speed of change, bone age and predicted height, luteinizing hormone level, distress or developmental delay, family wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Endocrine Society: central precocious puberty
- *Documents:* [Central precocious puberty: an Endocrine Society clinical practice guideline](https://doi.org/10.1210/clinem/dgag168) (2026)
- <sub>`endocr-130`, checked by an AI acting as a specialist</sub>

**Stop puberty-blocking injections now or continue in a child treated for early puberty?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop now / Continue to a planned review / Stop and check that puberty restarts
- *It depends on:* current age, bone age, height gained and predicted height, readiness for periods, years on treatment, side effects
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Endocrine Society: central precocious puberty
- *Documents:* [Central precocious puberty: an Endocrine Society clinical practice guideline](https://doi.org/10.1210/clinem/dgag168) (2026)
- <sub>`endocr-131`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Endocrine referral triage</b> (1)</summary>

**See this new endocrine referral today, within two weeks, routinely or by e-consult?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Send for same-day care / Visit within two weeks / E-consult advice to the referring doctor / Routine visit with tests done first
- *It depends on:* sight loss or severe headache, calcium or sodium level, ketones or fast weight loss, pregnancy, thyroid levels and heart rhythm, tests already done
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`endocr-257`, draft</sub>

</details>

<details>
<summary><b>Endocrine tumor syndrome type 1</b> (2)</summary>

**Offer gene testing for multiple endocrine neoplasia type 1?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Gene panel after counseling / Test only the known family variant / Yearly blood checks without a gene test / Do not test
- *It depends on:* age at high calcium from parathyroid disease, number of glands, gastrin or pancreas tumors, pituitary tumor, close relative with a variant, child age and family wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AACE: multiple endocrine neoplasia type 1
- *Documents:* [American Association of Clinical Endocrinology Consensus Statement on Management of Multiple…](https://doi.org/10.1016/j.eprac.2025.02.001) (2025)
- <sub>`endocr-132`, checked by an AI acting as a specialist</sub>

**Remove or watch a pancreas tumor in multiple endocrine neoplasia type 1?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch with MRI / Remove the tumor sparing the pancreas / Remove part of the pancreas / Hormone-blocking drug first
- *It depends on:* tumor size, growth rate, hormone excess, number of tumors, spread on receptor PET, diabetes risk after surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AACE: multiple endocrine neoplasia type 1
- *Documents:* [American Association of Clinical Endocrinology Consensus Statement on Management of Multiple…](https://doi.org/10.1016/j.eprac.2025.02.001) (2025)
- <sub>`endocr-133`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Fatty liver disease</b> (1)</summary>

**Order a liver stiffness test for an adult with type 2 diabetes or obesity?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat the fibrosis score later / Liver stiffness test / Enhanced liver fibrosis blood test / Refer to liver specialist
- *It depends on:* fibrosis score from age and blood tests, platelet count, liver enzymes, alcohol intake, body mass index, diabetes duration
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ADA: Standards of Care, comorbidities; AASLD: metabolic dysfunction-associated steatotic liver disease
- *Documents:* [AASLD Practice Guidance on the clinical assessment and management of nonalcoholic fatty liver…](https://doi.org/10.1097/hep.0000000000000323) (2023)
- <sub>`endocr-013`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Gender incongruence</b> (4)</summary>

**Start gender-affirming hormones in an adult with gender incongruence?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start hormones after informed consent / Address a medical risk first then start / Refer for further assessment
- *It depends on:* persistent gender incongruence, capacity to consent, fertility wishes, clot or stroke history, hormone-sensitive cancer, mental health stability
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Endocrine Society: gender-dysphoric and gender-incongruent persons
- <sub>`endocr-053`, checked by an AI acting as a specialist</sub>

**Start puberty suppression in an adolescent with gender incongruence in early puberty?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start puberty suppression / Continue assessment and support without a drug / Refer to a specialist multidisciplinary center
- *It depends on:* pubertal stage, duration and consistency of gender incongruence, mental health assessment, capacity and parental consent, bone density and fertility counseling, state law
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Endocrine Society: gender-dysphoric and gender-incongruent persons
- *Also faced in:* [Pediatrics and newborn care](pediatrics-and-newborn-care.md)
- <sub>`endocr-134`, checked by an AI acting as a specialist</sub>

**Hold or continue estrogen before surgery in a transgender woman?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue with usual clot prevention / Hold for weeks before surgery / Switch to a skin form and continue
- *It depends on:* type and length of surgery, past clot, estrogen form and dose, smoking, mobility after surgery, distress if stopped
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* WPATH: transgender and gender diverse health
- <sub>`endocr-135`, checked by an AI acting as a specialist</sub>

**Which form of estrogen for a transgender woman with clot risk?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Skin patch or gel / Tablet / Patch with an anticoagulant after specialist advice / Pause estrogen until clot treatment is under way
- *It depends on:* past clot or clotting disorder, age, smoking, body mass index, heart disease or migraine with aura, current dose and form
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Endocrine Society: gender-dysphoric and gender-incongruent persons
- <sub>`endocr-136`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Graves disease</b> (11)</summary>

**Send home, observe or treat a newborn whose mother has Graves antibodies?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Discharge with thyroid tests booked in days / Stay for observation and tests / Start methimazole and a beta blocker with specialist advice
- *It depends on:* mother's antibody level late in pregnancy, antithyroid drug taken, baby's heart rate and weight, irritability or poor feeding, cord or day 3 to 5 thyroid tests, follow-up certain
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATA: thyroid disease in pregnancy
- *Documents:* [American Thyroid Association 2026 Guidelines for Thyroid Disease in Preconception, Pregnancy,…](https://doi.org/10.1177/10507256261445624) (2026)
- <sub>`endocr-137`, checked by an AI acting as a specialist</sub>

**Stop the antithyroid drug and get an urgent blood count for fever or sore throat?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop the drug and get a count today / Emergency department now if feverish and unwell / Restart only after a normal count
- *It depends on:* temperature, sore throat or mouth ulcers, drug and dose, weeks since starting, last neutrophil count, access to same-day testing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATA: hyperthyroidism; FDA: methimazole and propylthiouracil labeling
- *Documents:* [2016 American Thyroid Association Guidelines for Diagnosis and Management of Hyperthyroidism…](https://doi.org/10.1089/thy.2016.0229) (2016)
- <sub>`endocr-014`, checked by an AI acting as a specialist</sub>

**Change Graves treatment before a planned pregnancy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch to propylthiouracil before conception / Stop the drug if relapse looks unlikely / Surgery before pregnancy / Radioactive iodine then contraception for months
- *It depends on:* current drug and dose, receptor antibody level, months of stable tests, age and time to conceive, goiter size, eye disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATA: thyroid disease in pregnancy; ACOG: thyroid disease in pregnancy
- *Documents:* [American Thyroid Association 2026 Guidelines for Thyroid Disease in Preconception, Pregnancy,…](https://doi.org/10.1177/10507256261445624) (2026); [New thyroid disease in pregnancy guideline addresses drug regimens, screening for dysfunction](https://www.healio.com/news/endocrinology/20261009/new-thyroid-disease-in-pregnancy-guideline-addresses-drug-regimens-screening-for-dysfunction) (2026)
- <sub>`endocr-138`, checked by an AI acting as a specialist</sub>

**Choose antithyroid drugs, radioactive iodine or surgery for Graves disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antithyroid drug / Radioactive iodine / Thyroid surgery
- *It depends on:* eye disease, goiter size, pregnancy plans, antibody level, age and heart disease, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATA: hyperthyroidism
- *Documents:* [2016 American Thyroid Association Guidelines for Diagnosis and Management of Hyperthyroidism…](https://doi.org/10.1089/thy.2016.0229) (2016)
- <sub>`endocr-015`, checked by an AI acting as a specialist</sub>

**Give steroid cover with radioactive iodine, or avoid iodine, when Graves affects the eyes?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Radioactive iodine with oral steroid cover / Antithyroid drug instead / Surgery instead / Radioactive iodine alone if eyes are inactive
- *It depends on:* activity and severity of eye disease, smoking, receptor antibody level, diabetes or steroid risk, other treatments acceptable, how soon thyroid levels can be corrected
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATA: hyperthyroidism; ATA: thyroid eye disease
- *Documents:* [2016 American Thyroid Association Guidelines for Diagnosis and Management of Hyperthyroidism…](https://doi.org/10.1089/thy.2016.0229) (2016); [Management of Thyroid Eye Disease: A Consensus Statement by the American Thyroid Association…](https://doi.org/10.1089/thy.2022.0251) (2022)
- <sub>`endocr-139`, checked by an AI acting as a specialist</sub>

**Keep a child with Graves disease on methimazole, or move to surgery or radioactive iodine?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue methimazole for years / Thyroid surgery by a high-volume surgeon / Radioactive iodine in an older child
- *It depends on:* age, goiter size, receptor antibody level, years on drug, side effects or missed doses, eye disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATA: hyperthyroidism
- *Documents:* [2016 American Thyroid Association Guidelines for Diagnosis and Management of Hyperthyroidism…](https://doi.org/10.1089/thy.2016.0229) (2016)
- <sub>`endocr-140`, checked by an AI acting as a specialist</sub>

**Stop, continue or switch the antithyroid drug when pregnancy is confirmed in Graves disease?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Switch methimazole to propylthiouracil / Stop the drug and test often / Continue the current drug
- *It depends on:* weeks of pregnancy, current drug and dose, thyroid hormone levels, antibody level, months on treatment, goiter size
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATA: thyroid disease in pregnancy
- *Documents:* [American Thyroid Association 2026 Guidelines for Thyroid Disease in Preconception, Pregnancy,…](https://doi.org/10.1177/10507256261445624) (2026); [New thyroid disease in pregnancy guideline addresses drug regimens, screening for dysfunction](https://www.healio.com/news/endocrinology/20261009/new-thyroid-disease-in-pregnancy-guideline-addresses-drug-regimens-screening-for-dysfunction) (2026)
- <sub>`endocr-054`, checked by an AI acting as a specialist</sub>

**Delay thyroid surgery until hormone levels settle in Graves disease, or go ahead with rapid preparation?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Delay until levels are normal on drugs, with iodine drops before surgery / Rapid iodine, beta blocker and steroid preparation / Choose another treatment
- *It depends on:* free thyroid hormone levels, heart rate, drug reaction or intolerance, urgency such as pregnancy or airway, vitamin D and calcium, heart disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATA: hyperthyroidism
- *Documents:* [2016 American Thyroid Association Guidelines for Diagnosis and Management of Hyperthyroidism…](https://doi.org/10.1089/thy.2016.0229) (2016)
- <sub>`endocr-141`, checked by an AI acting as a specialist</sub>

**Go ahead with today's radioactive iodine dose, or postpone it?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Give it today / Postpone until iodine or the drug clears / Switch to another treatment / Repeat the pregnancy test first
- *It depends on:* pregnancy test result, breastfeeding, contrast scan in recent weeks, antithyroid drug stopped, eye disease, toddlers at home
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* ATA: Hyperthyroidism
- *Documents:* [2016 American Thyroid Association Guidelines for Diagnosis and Management of Hyperthyroidism…](https://doi.org/10.1089/thy.2016.0229) (2016)
- <sub>`endocr-297`, draft</sub>

**Stop antithyroid drugs after a full course for Graves disease, or carry on at low dose?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and recheck in weeks / Continue at low dose / Move to radioactive iodine or surgery
- *It depends on:* receptor antibody level, TSH, goiter size, months on treatment, pregnancy plans, side effects and preference
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ATA: hyperthyroidism
- *Documents:* [2016 American Thyroid Association Guidelines for Diagnosis and Management of Hyperthyroidism…](https://doi.org/10.1089/thy.2016.0229) (2016)
- <sub>`endocr-142`, checked by an AI acting as a specialist</sub>

**Stop the antithyroid drug when liver tests rise during Graves treatment?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue and repeat within days / Stop and see liver specialist urgently / Stop and plan radioactive iodine or surgery / Switch drug with close checks
- *It depends on:* size of enzyme rise, bilirubin, jaundice or itch, methimazole or propylthiouracil, liver tests before treatment, viral hepatitis or other drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATA: hyperthyroidism; FDA: methimazole and propylthiouracil labeling
- *Documents:* [2016 American Thyroid Association Guidelines for Diagnosis and Management of Hyperthyroidism…](https://doi.org/10.1089/thy.2016.0229) (2016)
- <sub>`endocr-143`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>High calcium</b> (6)</summary>

**Admit for intravenous treatment of high calcium or investigate as an outpatient?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Admit for fluids and calcium-lowering drugs / Same-day fluids and early review / Outpatient workup
- *It depends on:* corrected or ionized calcium, confusion, kidney function, dehydration, known cancer, speed of rise
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Endocrine Society: hypercalcemia of malignancy
- *Documents:* [Treatment of Hypercalcemia of Malignancy in Adults: An Endocrine Society Clinical Practice…](https://doi.org/10.1210/clinem/dgac621) (2023)
- <sub>`endocr-016`, checked by an AI acting as a specialist</sub>

**Test for inherited benign high calcium before sending someone for parathyroid surgery?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Collect 24-hour urine calcium first / Order calcium receptor gene tests / Go ahead to surgical referral
- *It depends on:* urine calcium to creatinine clearance ratio, vitamin D level, kidney function, family with high calcium or failed neck surgery, age, lithium or thiazide use
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAES: primary hyperparathyroidism
- *Documents:* [Evaluation and Management of Primary Hyperparathyroidism: Summary Statement and Guidelines…](https://doi.org/10.1002/jbmr.4677) (2022)
- <sub>`endocr-145`, checked by an AI acting as a specialist</sub>

**Which workup first when calcium is high and parathyroid hormone is low?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Cancer tests first: hormone-related peptide, blood protein and imaging / Active and stored vitamin D levels plus chest imaging / Stop supplements and drugs, then repeat
- *It depends on:* calcium level and speed of rise, weight loss or known cancer, lung or skin signs of sarcoidosis, vitamin D, calcium or antacid use, kidney function, vitamin A or thiazide use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: hypercalcemia of malignancy
- *Documents:* [Treatment of Hypercalcemia of Malignancy in Adults: An Endocrine Society Clinical Practice…](https://doi.org/10.1210/clinem/dgac621) (2023)
- <sub>`endocr-144`, checked by an AI acting as a specialist</sub>

**Repeat a mildly high calcium before starting a workup, or order hormone tests now?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat with albumin or free calcium / Order parathyroid hormone now with the repeat / Stop calcium and thiazide, then repeat
- *It depends on:* albumin, tourniquet or dehydration at the draw, past calcium results, thiazide or lithium, symptoms, kidney stones
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Fifth International Workshop (ASBMR): Primary hyperparathyroidism
- <sub>`endocr-300`, draft</sub>

**Add calcitonin to a bisphosphonate or denosumab for severe high calcium?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fluids plus bisphosphonate or denosumab / Add calcitonin for the first days / Dialysis for kidney or heart failure
- *It depends on:* calcium level, drowsiness or confusion, kidney function, heart failure and fluid tolerance, cause, ECG
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Endocrine Society: hypercalcemia of malignancy
- *Documents:* [Treatment of Hypercalcemia of Malignancy in Adults: An Endocrine Society Clinical Practice…](https://doi.org/10.1210/clinem/dgac621) (2023)
- <sub>`endocr-146`, checked by an AI acting as a specialist</sub>

**Give steroids when high calcium comes from excess active vitamin D?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Get the biopsy first, then steroids / Start steroids now / Add a bisphosphonate or denosumab / Stop vitamin D and calcium, avoid sun and watch
- *It depends on:* cause such as sarcoidosis or lymphoma, biopsy still needed, calcium level, active vitamin D level, infection or tuberculosis risk, diabetes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: hypercalcemia of malignancy
- *Documents:* [Treatment of Hypercalcemia of Malignancy in Adults: An Endocrine Society Clinical Practice…](https://doi.org/10.1210/clinem/dgac621) (2023)
- <sub>`endocr-147`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hypothyroidism</b> (10)</summary>

**Treat or recheck abnormal thyroid tests found during a serious illness in hospital?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Recheck weeks after recovery / Start levothyroxine now for clear primary failure / Test cortisol and pituitary hormones
- *It depends on:* TSH level and direction, free thyroid hormone, illness severity and recovery phase, drugs such as dopamine or amiodarone, past thyroid disease or neck scar, pituitary disease signs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATA: hypothyroidism
- *Documents:* [Guidelines for the treatment of hypothyroidism: prepared by the american thyroid association…](https://doi.org/10.1089/thy.2014.0028) (2014)
- <sub>`endocr-148`, checked by an AI acting as a specialist</sub>

**Start levothyroxine for a mildly raised TSH found in early pregnancy?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat the test in weeks / Start levothyroxine / No treatment with later check
- *It depends on:* TSH against pregnancy range, free thyroid hormone, thyroid peroxidase antibodies, weeks of pregnancy, past thyroid treatment, repeat result, patient view of small benefit
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATA: thyroid disease in pregnancy; ACOG: thyroid disease in pregnancy
- *Documents:* [American Thyroid Association 2026 Guidelines for Thyroid Disease in Preconception, Pregnancy,…](https://doi.org/10.1177/10507256261445624) (2026); [New thyroid disease in pregnancy guideline addresses drug regimens, screening for dysfunction](https://www.healio.com/news/endocrinology/20261009/new-thyroid-disease-in-pregnancy-guideline-addresses-drug-regimens-screening-for-dysfunction) (2026)
- <sub>`endocr-149`, checked by an AI acting as a specialist</sub>

**Give a steroid before levothyroxine when low thyroid comes from the pituitary?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Test cortisol first, then levothyroxine / Start hydrocortisone, then levothyroxine / Levothyroxine alone once normal cortisol is proven
- *It depends on:* morning cortisol, sodium and blood pressure, headache or vision change, known pituitary disease, steroid use, severity of hypothyroidism
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Endocrine Society: hypopituitarism
- *Documents:* [Hormonal Replacement in Hypopituitarism in Adults: An Endocrine Society Clinical Practice…](https://doi.org/10.1210/jc.2016-2118) (2016)
- <sub>`endocr-150`, checked by an AI acting as a specialist</sub>

**Raise levothyroxine as soon as pregnancy is confirmed, or wait for the blood test?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Raise now and test / Test first then adjust / No change
- *It depends on:* current dose, last thyroid test, cause of hypothyroidism, weeks of pregnancy, missed doses, time to get results
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATA: thyroid disease in pregnancy; ACOG: thyroid disease in pregnancy
- *Documents:* [American Thyroid Association 2026 Guidelines for Thyroid Disease in Preconception, Pregnancy,…](https://doi.org/10.1177/10507256261445624) (2026); [New thyroid disease in pregnancy guideline addresses drug regimens, screening for dysfunction](https://www.healio.com/news/endocrinology/20261009/new-thyroid-disease-in-pregnancy-guideline-addresses-drug-regimens-screening-for-dysfunction) (2026)
- <sub>`endocr-017`, checked by an AI acting as a specialist</sub>

**Start levothyroxine at a full weight-based dose, or low and go slow?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Full weight-based dose / Low dose raised every few weeks / Test cortisol before starting
- *It depends on:* age, coronary disease or arrhythmia, TSH level and time hypothyroid, body weight, pregnancy, possible adrenal failure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATA: hypothyroidism
- *Documents:* [Guidelines for the treatment of hypothyroidism: prepared by the american thyroid association…](https://doi.org/10.1089/thy.2014.0028) (2014)
- <sub>`endocr-151`, checked by an AI acting as a specialist</sub>

**Give thyroid hormone by vein when a hospital patient cannot swallow, or wait?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Wait a few days and restart by mouth / Give it through the feeding tube / Give it by vein
- *It depends on:* days already missed, expected days without swallowing, feeding tube, severe low thyroid signs, heart disease, thyroid removed
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* ATA: Hypothyroidism treatment
- *Documents:* [Guidelines for the treatment of hypothyroidism: prepared by the american thyroid association…](https://doi.org/10.1089/thy.2014.0028) (2014)
- <sub>`endocr-294`, draft</sub>

**Take levothyroxine before breakfast, at bedtime or well apart from calcium and iron?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Empty stomach before breakfast / Bedtime after the last meal / Keep the time and move calcium or iron
- *It depends on:* TSH swings, calcium or iron tablets, coffee habit, shift work, other morning medicines, missed doses
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATA: Hypothyroidism treatment
- *Documents:* [Guidelines for the treatment of hypothyroidism: prepared by the american thyroid association…](https://doi.org/10.1089/thy.2014.0028) (2014)
- <sub>`endocr-295`, draft</sub>

**Add T3 to levothyroxine for lasting tiredness when TSH is normal?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stay on levothyroxine and look for other causes / Time-limited trial of added T3 / Adjust levothyroxine within the normal TSH range
- *It depends on:* TSH within range, other causes such as anemia, sleep apnea or low mood, heart rhythm and bone disease, age, pregnancy plans, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATA: hypothyroidism
- *Documents:* [Guidelines for the treatment of hypothyroidism: prepared by the american thyroid association…](https://doi.org/10.1089/thy.2014.0028) (2014)
- <sub>`endocr-152`, checked by an AI acting as a specialist</sub>

**Find a cause or raise the dose when TSH stays high on levothyroxine?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Correct timing and missed doses then retest / Raise the dose / Test for poor absorption / Supervised or liquid dosing
- *It depends on:* missed doses, timing with food, iron, calcium or acid blockers, new drugs or estrogen, celiac or stomach disease, dose per body weight, brand change
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATA: hypothyroidism
- *Documents:* [Guidelines for the treatment of hypothyroidism: prepared by the american thyroid association…](https://doi.org/10.1089/thy.2014.0028) (2014)
- <sub>`endocr-153`, checked by an AI acting as a specialist</sub>

**Recheck TSH at six weeks, or sooner, after a thyroid dose change?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Recheck at six to eight weeks / Recheck at four weeks / Check free T4 earlier instead
- *It depends on:* pregnancy, size of the change, heart symptoms, pituitary cause, new interacting drug, brand change
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATA: Hypothyroidism treatment
- *Documents:* [Guidelines for the treatment of hypothyroidism: prepared by the american thyroid association…](https://doi.org/10.1089/thy.2014.0028) (2014)
- <sub>`endocr-296`, draft</sub>

</details>

<details>
<summary><b>Inpatient diabetes</b> (12)</summary>

**Which ward patients should the hospital glucose team see first this morning?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* See those with lows or ketones first / Order by predicted risk of a low / Give remote advice for stable patients and visit the rest
- *It depends on:* recent lows, predicted chance of a low today, ketones, insulin pump in use, tube feeding or steroids, surgery today
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Endocrine Society: Inpatient hyperglycemia
- <sub>`endocr-266`, draft</sub>

**Cut tonight's insulin in a ward patient who looks likely to have a low glucose?**

- *When:* Risk and prognosis · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Keep the dose with a night glucose check / Cut long-acting insulin / Cut mealtime or correction insulin / Stop the sulfonylurea
- *It depends on:* low glucose earlier in this stay, insulin type and dose, meals eaten or fasting order, eGFR, body weight and frailty, steroid dose falling
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Endocrine Society: hyperglycemia in hospitalized adults; ADA: Standards of Care, hospital care
- *Documents:* [Predicting the Risk of Inpatient Hypoglycemia With Machine Learning Using Electronic Health…](https://doi.org/10.2337/dc19-1743) (2020); [Development and prospective evaluation of a real-time deep learning model for inpatient…](https://doi.org/10.1038/s41746-026-02874-1) (2026)
- <sub>`endocr-245`, draft</sub>

**Add daytime insulin for high glucose caused by steroids in a hospital patient?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add morning intermediate-acting insulin / Raise mealtime and correction insulin / Monitor without change
- *It depends on:* steroid type and timing, glucose pattern by time of day, known diabetes, current insulin dose, kidney function, planned steroid taper
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care, hospital care; Endocrine Society: hyperglycemia in hospitalized adults
- *Documents:* [Management of Hyperglycemia in Hospitalized Adult Patients in Non-Critical Care Settings: An…](https://doi.org/10.1210/clinem/dgac278) (2022)
- <sub>`endocr-055`, checked by an AI acting as a specialist</sub>

**Postpone surgery, start an insulin infusion or correct and proceed when morning glucose is high?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Correct with injected insulin and proceed / Start an insulin infusion and proceed / Postpone elective surgery / Treat ketoacidosis first
- *It depends on:* glucose and ketones, diabetes type, A1c, urgency and length of surgery, infection or implant risk, SGLT2 inhibitor use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Society for Ambulatory Anesthesia: glucose around surgery; ADA: Standards of Care, hospital care
- *Documents:* [16. Diabetes Care in the Hospital: Standards of Care in Diabetes-2027](https://doi.org/10.2337/dc27-s016) (2027); [Management of Hyperglycemia in Hospitalized Adult Patients in Non-Critical Care Settings: An…](https://doi.org/10.1210/clinem/dgac278) (2022)
- <sub>`endocr-154`, checked by an AI acting as a specialist</sub>

**Use a DPP-4 inhibitor or other home drug instead of insulin for mild high glucose in hospital?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* DPP-4 inhibitor with correction insulin / Continue selected home drugs / Basal insulin / Correction insulin only for a short time
- *It depends on:* glucose level, home drugs and A1c, eating normally, kidney function, heart failure or acute illness, vomiting or planned surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: hyperglycemia in hospitalized adults; ADA: Standards of Care, hospital care
- *Documents:* [Management of Hyperglycemia in Hospitalized Adult Patients in Non-Critical Care Settings: An…](https://doi.org/10.1210/clinem/dgac278) (2022)
- <sub>`endocr-155`, checked by an AI acting as a specialist</sub>

**Reduce, hold or continue basal insulin tonight when the patient will be fasting for a procedure?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give the full dose / Give a reduced dose / Hold with close checks (type 2 only)
- *It depends on:* diabetes type, basal dose, recent glucose values, kidney function, length of fast, tube feeding or dextrose
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care, hospital care; Endocrine Society: hyperglycemia in hospitalized adults
- *Documents:* [16. Diabetes Care in the Hospital: Standards of Care in Diabetes-2027](https://doi.org/10.2337/dc27-s016) (2027); [Management of Hyperglycemia in Hospitalized Adult Patients in Non-Critical Care Settings: An…](https://doi.org/10.1210/clinem/dgac278) (2022)
- <sub>`endocr-018`, checked by an AI acting as a specialist</sub>

**Give correction insulin for high glucose at bedtime, or wait until morning?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Give a reduced bedtime dose / Recheck in a few hours first / Wait and change tomorrow's scheduled insulin
- *It depends on:* glucose now and its trend, last rapid insulin dose and time, eating overnight, kidney function, past overnight lows, steroids
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: Inpatient hyperglycemia
- <sub>`endocr-270`, draft</sub>

**Dose ward insulin from a glucose sensor, or from fingersticks only?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fingersticks only / Sensor for trends with fingersticks for dosing / Sensor dosing after matching checks
- *It depends on:* risk of severe lows, shock or swelling, interfering drugs, time since sensor placed, agreement with fingersticks, staff training
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: hyperglycemia in hospitalized adults; ADA: Standards of Care, hospital care
- *Documents:* [Management of Individuals With Diabetes at High Risk for Hypoglycemia: An Endocrine Society…](https://doi.org/10.1210/clinem/dgac596) (2023); [Management of Hyperglycemia in Hospitalized Adult Patients in Non-Critical Care Settings: An…](https://doi.org/10.1210/clinem/dgac278) (2022)
- <sub>`endocr-157`, checked by an AI acting as a specialist</sub>

**Check glucose with meals, every few hours or overnight too in this ward patient?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Check before meals and at bedtime / Check every four to six hours / Add an overnight check / Use a sensor with spot checks
- *It depends on:* eating or fasting, tube feeding pattern, insulin type, steroids, lows overnight, sensor already worn
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Diabetes care in the hospital
- *Documents:* [16. Diabetes Care in the Hospital: Standards of Care in Diabetes-2027](https://doi.org/10.2337/dc27-s016) (2027)
- <sub>`endocr-268`, draft</sub>

**Stop fingerstick checks when a ward patient's glucose has stayed normal?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop the checks / Cut to one or two checks a day / Keep checking until steroids or feeding change
- *It depends on:* days of normal readings, diabetes diagnosis, steroid dose, insulin or sulfonylurea given, feeding changes due
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: Inpatient hyperglycemia
- <sub>`endocr-269`, draft</sub>

**Send a patient home on insulin, or back on the pre-admission diabetes drugs?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Return to home drugs / Home drugs plus basal insulin / Add a GLP-1 or SGLT2 drug / Full insulin plan with early visit
- *It depends on:* admission A1c, insulin dose in hospital, steroid taper, kidney function, lows in hospital, ability to inject and check
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care, hospital care
- *Documents:* [16. Diabetes Care in the Hospital: Standards of Care in Diabetes-2027](https://doi.org/10.2337/dc27-s016) (2027)
- <sub>`endocr-158`, checked by an AI acting as a specialist</sub>

**Who gets the diabetes educator's last bedside visit before the weekend?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Visit the patient newly starting insulin / Visit the patient with repeat admissions / Teach two together or by video / Delay one discharge
- *It depends on:* new to insulin, going home today, able to read and see the pen, past admission for ketoacidosis, helper at home, video visit possible
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Diabetes care in the hospital
- <sub>`endocr-267`, draft</sub>

</details>

<details>
<summary><b>Insulin pump and supplies</b> (1)</summary>

**Keep a wearable pump in use when its recall notice matches the patient's device?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Keep using it with extra checks / Switch to injections until replaced / Update the software or change the affected part
- *It depends on:* serial or lot number, fault named in the notice, backup insulin at home, recent unexplained highs or lows, replacement date
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* FDA: Medical device recalls
- <sub>`endocr-290`, draft</sub>

</details>

<details>
<summary><b>Insulin safety</b> (3)</summary>

**Release an order for concentrated insulin, or stop to confirm the dose first?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Release after an independent double check / Call the prescriber and the patient's pharmacy / Change to standard insulin for the hospital stay
- *It depends on:* home pen or vial checked, dose written in units, syringe type used at home, recent glucose, eating now, pharmacy supply
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISMP: Insulin safety
- <sub>`endocr-273`, draft</sub>

**Use or discard insulin that got warm or was left out?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Discard and open a new one / Use it and replace it as soon as possible / Use it within the allowed room temperature time
- *It depends on:* hours out, highest temperature, opened or sealed, cloudy or clumped, other supply within reach, glucose rising
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* FDA: Insulin storage in an emergency
- <sub>`endocr-274`, draft</sub>

**Move to a new injection site, or change dose first, when glucose swings on the same insulin?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Rest the lumpy area and lower the first dose / Watch an injection and correct technique / Change the dose after technique is checked
- *It depends on:* lumps under the skin, needle length and reuse, missed doses, pen priming, timing with meals, insulin expiry
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Pharmacologic treatment of glycemia
- <sub>`endocr-275`, draft</sub>

</details>

<details>
<summary><b>Long-term steroid use</b> (3)</summary>

**Give a steroid injection kit and alert card to someone on long-term steroid tablets?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Alert card and sick-day teaching only / Add an injection kit with training / Test the adrenal glands first
- *It depends on:* daily dose and months of use, past adrenal crisis, morning cortisol, vomiting illness or planned surgery, distance from hospital, helper able to inject
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: glucocorticoid-induced adrenal insufficiency
- *Documents:* [European Society of Endocrinology and Endocrine Society Joint Clinical Guideline: Diagnosis…](https://doi.org/10.1210/clinem/dgae250) (2024)
- <sub>`endocr-254`, draft</sub>

**Raise the dose, slow the taper or test when aches and fatigue appear while steroids come down?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Return to the last tolerated dose and taper slower / Hold the dose and check morning cortisol / Treat a flare of the original disease / Stress-dose steroid for suspected crisis
- *It depends on:* current dose against normal body output, speed of taper, flare of the original disease, blood pressure and sodium, vomiting or weight loss, morning cortisol
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Endocrine Society: glucocorticoid-induced adrenal insufficiency
- *Documents:* [European Society of Endocrinology and Endocrine Society Joint Clinical Guideline: Diagnosis…](https://doi.org/10.1210/clinem/dgae250) (2024)
- <sub>`endocr-159`, checked by an AI acting as a specialist</sub>

**Stop steroids, taper slowly or test the adrenal glands after long-term use?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop without taper / Slow taper / Morning cortisol before stopping / Stay on replacement dose
- *It depends on:* dose and duration, underlying disease control, withdrawal symptoms, morning cortisol, inhaled or injected steroids, planned surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: glucocorticoid-induced adrenal insufficiency
- *Documents:* [European Society of Endocrinology and Endocrine Society Joint Clinical Guideline: Diagnosis…](https://doi.org/10.1210/clinem/dgae250) (2024)
- <sub>`endocr-019`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Low calcium after neck surgery</b> (2)</summary>

**Start calcium and vitamin D tablets before symptoms when calcium may fall after thyroid removal?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Tablets for everyone going home / Tablets only when parathyroid hormone is low / Stay overnight with repeat calcium / No tablets when hormone is normal
- *It depends on:* parathyroid hormone just after surgery, calcium trend, glands removed or reimplanted, Graves disease or neck node surgery, past weight-loss surgery, distance from hospital
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATA: hypoparathyroidism after thyroid surgery; ATA: ambulatory thyroid surgery
- *Documents:* [The American Thyroid Association Multidisciplinary Consensus Statement on Ambulatory Thyroid…](https://doi.org/10.1177/10507256261442596) (2026)
- <sub>`endocr-249`, draft</sub>

**Give intravenous calcium or oral calcium for low calcium after thyroid surgery?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Intravenous calcium with ECG monitoring / Oral calcium and active vitamin D / Recheck in hours
- *It depends on:* calcium level, tingling or spasm, ECG interval, parathyroid hormone, magnesium, ability to swallow
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATA: hypoparathyroidism after thyroid surgery
- <sub>`endocr-020`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Low glucose in hospital</b> (2)</summary>

**Treat a low glucose on the ward with juice, gel, vein dextrose or glucagon?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Juice or glucose tablets by mouth / Glucose through the feeding tube / Dextrose by vein / Glucagon by injection or nose
- *It depends on:* awake and able to swallow, fasting order, vein access, how low, insulin still working, feeding tube in place
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ADA: Diabetes care in the hospital
- *Documents:* [16. Diabetes Care in the Hospital: Standards of Care in Diabetes-2027](https://doi.org/10.2337/dc27-s016) (2027)
- <sub>`endocr-271`, draft</sub>

**Call the doctor now or keep repeating the protocol when a low glucose returns after treatment?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call the doctor now for a dextrose drip / Repeat treatment and recheck in fifteen minutes / Call the rapid response team
- *It depends on:* number of repeat lows, insulin or sulfonylurea cause, time the drug peaks, kidney or liver failure, drowsiness, eating
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: Diabetes care in the hospital
- <sub>`endocr-272`, draft</sub>

</details>

<details>
<summary><b>Low glucose without diabetes</b> (4)</summary>

**Arrange a supervised fast for suspected insulin-producing tumor in a person without diabetes?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Supervised fast / Mixed-meal test / Drug screen and history first / No further testing
- *It depends on:* symptoms confirmed with low glucose, relief with sugar, timing with meals, past stomach surgery, drug exposure, insulin and C-peptide
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: adult hypoglycemic disorders
- <sub>`endocr-021`, checked by an AI acting as a specialist</sub>

**Which scan next when a fast proves insulin excess but CT shows no tumor?**

- *When:* Choose tests · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Endoscopic ultrasound / GLP-1 or somatostatin receptor PET scan / Calcium stimulation with vein sampling / Recheck antibodies and drug screen
- *It depends on:* insulin antibodies and sulfonylurea screen, MRI result, multiple endocrine neoplasia type 1, past stomach surgery, fitness for surgery, local expertise
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: adult hypoglycemic disorders
- <sub>`endocr-160`, checked by an AI acting as a specialist</sub>

**Draw insulin and drug-screen blood before giving sugar to an adult with an unexplained low?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Draw the sample then give sugar at once / Give sugar first when drowsy or without vein access / Give sugar and book a supervised fast
- *It depends on:* alertness or seizure, vein access already in place, measured glucose, insulin or sulfonylurea in the home, alcohol, sepsis or liver failure, past weight-loss surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Endocrine Society: adult hypoglycemic disorders
- <sub>`endocr-258`, draft</sub>

**Remove, ablate or medicate a proven insulinoma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgery / Ultrasound-guided ablation / Diazoxide or somatostatin drug / Everolimus or radioligand treatment for spread
- *It depends on:* tumor site and closeness to the pancreatic duct, single or many tumors, spread, age and frailty, severity of low glucose, heart failure or fluid retention
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Endocrine Society: adult hypoglycemic disorders
- <sub>`endocr-161`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Low pituitary function</b> (4)</summary>

**Test pituitary hormones after a head injury, brain radiation or heavy bleeding at birth?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Morning cortisol and thyroid hormone now / Full pituitary panel months later / Yearly tests after radiation / Test only if symptoms appear
- *It depends on:* injury severity or radiation dose, time since event, low sodium or low blood pressure, failure to make milk or no periods, fatigue and weight change, growth in a child
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Endocrine Society: hypopituitarism
- *Documents:* [Hormonal Replacement in Hypopituitarism in Adults: An Endocrine Society Clinical Practice…](https://doi.org/10.1210/jc.2016-2118) (2016)
- <sub>`endocr-162`, checked by an AI acting as a specialist</sub>

**Start growth hormone in an adult with proven deficiency, or continue it after growth ends?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start and review benefit / Stop and retest after growth ends / Do not treat
- *It depends on:* stimulation test result, number of other missing hormones, childhood or adult onset, active cancer or tumor regrowth, diabetes, fatigue and bone density
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Endocrine Society: hypopituitarism
- *Documents:* [Hormonal Replacement in Hypopituitarism in Adults: An Endocrine Society Clinical Practice…](https://doi.org/10.1210/jc.2016-2118) (2016)
- <sub>`endocr-163`, checked by an AI acting as a specialist</sub>

**Call the specialist tonight for rising sodium on the ward after pituitary surgery?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call endocrinology or neurosurgery now / Give the missed desmopressin and recheck / Offer water and repeat sodium in a few hours
- *It depends on:* sodium trend, hourly urine, drinking freely, desmopressin missed, confusion, days since surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Endocrine Society: Hypopituitarism in adults
- <sub>`endocr-301`, draft</sub>

**Bring back a patient with headache and nausea one week after pituitary surgery for a sodium check?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Same-day sodium and cortisol / Emergency department now / Fluid limit at home with a repeat tomorrow only if today's sodium is near normal
- *It depends on:* day after surgery, sodium trend, confusion, fluid intake, steroid doses taken, nose fluid leak or fever
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Endocrine Society: hypopituitarism
- *Documents:* [Hormonal Replacement in Hypopituitarism in Adults: An Endocrine Society Clinical Practice…](https://doi.org/10.1210/jc.2016-2118) (2016)
- <sub>`endocr-164`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Low testosterone</b> (3)</summary>

**Order a pituitary MRI for a man with low testosterone and low pituitary signals?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Pituitary MRI / Prolactin and iron tests first / Treat obesity or stop the causal drug and retest
- *It depends on:* testosterone level, luteinizing hormone, prolactin, headache or visual change, age and obesity, opioid or anabolic steroid use, iron tests
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: testosterone therapy in men; AUA: testosterone deficiency
- *Documents:* [Testosterone Therapy in Men With Hypogonadism: An Endocrine Society Clinical Practice Guideline](https://www.endocrine.org/clinical-practice-guidelines/testosterone-therapy) (2018)
- <sub>`endocr-165`, checked by an AI acting as a specialist</sub>

**Start testosterone in a man with symptoms and a low result?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat test and find cause / Start testosterone / Fertility-sparing treatment / Treat obesity or sleep apnea first
- *It depends on:* two morning levels, luteinizing hormone, wish for fertility, prostate cancer risk, hematocrit, blood pressure or recent heart event, obesity or opioid use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: testosterone therapy in men; AUA: testosterone deficiency
- *Documents:* [Testosterone Therapy in Men With Hypogonadism: An Endocrine Society Clinical Practice Guideline](https://www.endocrine.org/clinical-practice-guidelines/testosterone-therapy) (2018)
- *Also faced in:* [Urology](urology.md)
- <sub>`endocr-022`, checked by an AI acting as a specialist</sub>

**Treat or wait for recovery in a man with low testosterone after stopping anabolic steroids?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Wait with support and repeat tests / Clomiphene or gonadotropin injections / Bridge with testosterone and taper / Mental health care now
- *It depends on:* months since stopping, luteinizing hormone, sperm count, wish for children, depression or suicidal thoughts, chance of restarting
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: testosterone deficiency
- <sub>`endocr-166`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Menopause symptoms</b> (1)</summary>

**Offer systemic hormone therapy for severe hot flashes?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Estrogen with progestogen if uterus present / Estrogen through the skin when clot or heart risk is raised / Nonhormonal drug / No drug for now
- *It depends on:* age and years since menopause, uterus present, breast cancer history, clot or stroke history, heart disease risk, liver disease, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* The Menopause Society: hormone therapy; ACOG: menopausal symptoms
- *Documents:* [Updated clinical recommendations for cardiovascular risk assessment to facilitate hormone…](https://doi.org/10.1097/gme.0000000000002953) (2027)
- *Also faced in:* [Obstetrics and gynecology](obstetrics-and-gynecology.md), [Primary care and prevention](primary-care-and-prevention.md)
- <sub>`endocr-023`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Myxedema coma</b> (1)</summary>

**Give intravenous thyroid hormone and steroids for suspected myxedema coma before results return?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat with both now / Give steroids and await thyroid tests / Treat infection, cold and weak breathing first while urgent tests return
- *It depends on:* low temperature, consciousness, slow pulse, past thyroid disease, low sodium or carbon dioxide retention, possible adrenal failure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATA: hypothyroidism
- *Documents:* [Guidelines for the treatment of hypothyroidism: prepared by the american thyroid association…](https://doi.org/10.1089/thy.2014.0028) (2014)
- <sub>`endocr-024`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Osteoporosis</b> (16)</summary>

**Which tests look for a hidden cause before osteoporosis treatment starts?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Basic blood tests with vitamin D and urine calcium / Add myeloma, celiac, thyroid or cortisol tests by clue / Refer to a bone clinic
- *It depends on:* bone density lower than expected for age, fracture without a fall, anemia or raised protein, calcium and phosphate, weight loss or diarrhea, steroid or cortisol signs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* BHOF: osteoporosis treatment
- *Documents:* [The clinician's guide to prevention and treatment of osteoporosis](https://doi.org/10.1007/s00198-021-05900-y) (2022)
- <sub>`endocr-167`, checked by an AI acting as a specialist</sub>

**Does this CT done for another reason show a spine fracture or low bone density needing workup?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Start osteoporosis workup / MRI to exclude cancer or infection / Compare old imaging / No action
- *It depends on:* vertebral height loss, bone attenuation on CT, age 50 or over, injury history, cancer history, steroid use
- *AI:* ● recommends. Today: authorized product, such as Nanox.AI HealthOST
- *Guidance to check:* ACR: osteoporosis imaging
- <sub>`endocr-056`, checked by an AI acting as a specialist</sub>

**Start an osteoporosis drug in a frail person over 80 with other serious illness?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* One yearly infusion / Oral bisphosphonate / Fall prevention and nutrition without a drug / Denosumab with a plan for every dose
- *It depends on:* life expectancy against time to benefit, recent hip or spine fracture, swallowing and sitting upright, eGFR, falls, pill burden and wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACP: osteoporosis treatment; Endocrine Society: osteoporosis in postmenopausal women
- *Documents:* [Pharmacologic Treatment of Primary Osteoporosis or Low Bone Mass to Prevent Fractures in…](https://doi.org/10.7326/m22-1034) (2023); [Pharmacological Management of Osteoporosis in Postmenopausal Women: An Endocrine Society…](https://doi.org/10.1210/clinem/dgaa048) (2020)
- <sub>`endocr-168`, checked by an AI acting as a specialist</sub>

**Start a bone drug in type 2 diabetes when the fracture score is just under the treatment line?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start a bone drug / Look for a silent spine fracture first / Swap drugs that weaken bone or cause lows and rescan / Fall prevention and rescan later
- *It depends on:* hip bone density and fracture score, past low-force fracture, years with diabetes and insulin use, falls or low glucose, pioglitazone or steroid use, eGFR
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* BHOF: osteoporosis treatment; ADA: Standards of Care, comorbidities
- <sub>`endocr-247`, draft</sub>

**Start a bone-building drug first, or a bisphosphonate, after a recent fragility fracture?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Bone-building drug then maintenance / Bisphosphonate / Denosumab
- *It depends on:* fracture site and number, bone density score, time since fracture, kidney function, heart attack or stroke history, cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: osteoporosis in postmenopausal women; ACP: osteoporosis treatment
- *Documents:* [Goal-directed osteoporosis treatment: ASBMR/BHOF task force position statement 2024](https://doi.org/10.1093/jbmr/zjae119) (2024); [Pharmacologic Treatment of Primary Osteoporosis or Low Bone Mass to Prevent Fractures in…](https://doi.org/10.7326/m22-1034) (2023); [Pharmacological Management of Osteoporosis in Postmenopausal Women: An Endocrine Society…](https://doi.org/10.1210/clinem/dgaa048) (2020)
- <sub>`endocr-025`, checked by an AI acting as a specialist</sub>

**Treat a man with osteoporosis and low testosterone with testosterone, a bone drug or both?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bone drug alone / Testosterone plus a bone drug / Testosterone alone if fracture risk is low
- *It depends on:* fracture history and bone density, symptoms and repeat testosterone, prostate cancer or high red cell count, wish for children, cause of low testosterone, heart or clot history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: osteoporosis in men; Endocrine Society: testosterone therapy in men
- <sub>`endocr-169`, checked by an AI acting as a specialist</sub>

**Treat low bone density before menopause with a drug, or find the cause and watch?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat the cause and recheck / Estrogen if periods have stopped early / Bone drug with contraception after fractures
- *It depends on:* low-force fractures, periods and estrogen level, recent pregnancy or breastfeeding, plans for children, eating disorder or steroid use, bone density for age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* BHOF: osteoporosis treatment; ISCD: adult bone density testing
- *Documents:* [The clinician's guide to prevention and treatment of osteoporosis](https://doi.org/10.1007/s00198-021-05900-y) (2022)
- <sub>`endocr-170`, checked by an AI acting as a specialist</sub>

**Which bone-building drug when fracture risk is very high and there is heart disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Teriparatide or abaloparatide / Romosozumab after a heart risk review if no event in the past year / Zoledronic acid or denosumab instead
- *It depends on:* heart attack or stroke and when, spine or hip as weakest site, high calcium or parathyroid disease, past bone radiation or cancer, eGFR, daily or monthly injections
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Endocrine Society: osteoporosis in postmenopausal women; FDA: romosozumab label
- *Documents:* [Pharmacological Management of Osteoporosis in Postmenopausal Women: An Endocrine Society…](https://doi.org/10.1210/clinem/dgaa048) (2020); [The clinician's guide to prevention and treatment of osteoporosis](https://doi.org/10.1007/s00198-021-05900-y) (2022)
- <sub>`endocr-171`, checked by an AI acting as a specialist</sub>

**Give today's zoledronic acid infusion, or postpone it?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Give it today / Correct calcium or vitamin D first / Postpone until dental work heals / Choose a drug that suits the kidneys
- *It depends on:* creatinine clearance, calcium, vitamin D, dental work planned, fluids drunk today, fever or infection
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* BHOF: Osteoporosis treatment; FDA: Zoledronic acid labeling
- <sub>`endocr-292`, draft</sub>

**Change osteoporosis treatment after a fracture or bone loss while on a drug?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fix missed doses and causes, then continue / Switch to an infusion or denosumab / Switch to a bone-building drug
- *It depends on:* months on treatment and missed doses, fracture site and force, bone density change beyond test error, bone turnover markers, new cause of bone loss, falls
- *AI:* ● recommends. Today: early research
- *Guidance to check:* BHOF: osteoporosis treatment; ASBMR: goal-directed osteoporosis treatment
- *Documents:* [The clinician's guide to prevention and treatment of osteoporosis](https://doi.org/10.1007/s00198-021-05900-y) (2022); [Goal-directed osteoporosis treatment: ASBMR/BHOF task force position statement 2024](https://doi.org/10.1093/jbmr/zjae119) (2024)
- <sub>`endocr-172`, checked by an AI acting as a specialist</sub>

**Pause the bisphosphonate after several years of treatment, or continue?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Pause and recheck bone density later / Continue / Switch to another agent
- *It depends on:* years on treatment, hip bone density score, fractures before or during treatment, age, steroid or aromatase inhibitor use, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: osteoporosis in postmenopausal women; ACP: osteoporosis treatment
- *Documents:* [The clinician's guide to prevention and treatment of osteoporosis](https://doi.org/10.1007/s00198-021-05900-y) (2022); [Pharmacologic Treatment of Primary Osteoporosis or Low Bone Mass to Prevent Fractures in…](https://doi.org/10.7326/m22-1034) (2023)
- *Also faced in:* [Primary care and prevention](primary-care-and-prevention.md)
- <sub>`endocr-057`, checked by an AI acting as a specialist</sub>

**Stop or switch the osteoporosis drug after an atypical thigh bone fracture?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop the bisphosphonate and watch / Stop denosumab and give a planned follow-on drug / Start teriparatide
- *It depends on:* drug and years taken, denosumab or bisphosphonate, other thigh on imaging, spine or hip fracture risk, healing or surgery planned, vitamin D level
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASBMR: atypical femur fracture; BHOF: osteoporosis treatment
- *Documents:* [The clinician's guide to prevention and treatment of osteoporosis](https://doi.org/10.1007/s00198-021-05900-y) (2022)
- *Also faced in:* [Orthopedics and sports medicine](orthopedics-and-sports-medicine.md)
- <sub>`endocr-173`, checked by an AI acting as a specialist</sub>

**Which drug should follow a finished course of a bone-building drug?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Oral or intravenous bisphosphonate / Denosumab / Another bone-building course if risk stays very high
- *It depends on:* bone density after the course, distance from target, fractures during treatment, eGFR, ability to keep to six-monthly injections, swallowing or stomach trouble
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASBMR: goal-directed osteoporosis treatment
- *Documents:* [Goal-directed osteoporosis treatment: ASBMR/BHOF task force position statement 2024](https://doi.org/10.1093/jbmr/zjae119) (2024)
- <sub>`endocr-174`, checked by an AI acting as a specialist</sub>

**Repeat bone density at one, two or more years in a person on treatment?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat at one year / Repeat at two years / Wait longer when stable / Scan now after a fracture
- *It depends on:* drug and start date, new fracture, steroids, last change against machine error, same scanner available
- *AI:* ■ acts. Today: early research
- *Guidance to check:* BHOF: Osteoporosis treatment
- *Documents:* [The clinician's guide to prevention and treatment of osteoporosis](https://doi.org/10.1007/s00198-021-05900-y) (2022)
- <sub>`endocr-293`, draft</sub>

**How should denosumab be stopped or delayed without causing rebound spine fractures?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give the next dose on time / Stop and start a bisphosphonate / Switch to another agent
- *It depends on:* time since last injection, years on drug, past spine fracture, kidney function, dental surgery planned, tolerance of bisphosphonates
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: osteoporosis in postmenopausal women; FDA: denosumab labeling
- *Documents:* [The clinician's guide to prevention and treatment of osteoporosis](https://doi.org/10.1007/s00198-021-05900-y) (2022)
- <sub>`endocr-026`, checked by an AI acting as a specialist</sub>

**Who recalls a patient whose six-monthly denosumab injection is overdue?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Nurse phones and books this week / Pharmacist or home service gives it / Doctor visit to choose another bone drug
- *It depends on:* weeks overdue, past spine fracture, years on the drug, calcium and vitamin D status, where it was given last
- *AI:* ● recommends. Today: early research
- *Guidance to check:* BHOF: Osteoporosis treatment
- <sub>`endocr-291`, draft</sub>

</details>

<details>
<summary><b>Other causes of overactive thyroid</b> (8)</summary>

**Which test best finds why the thyroid is overactive?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Receptor antibody blood test / Uptake and scan / Ultrasound with blood flow / No more tests when Graves signs are plain
- *It depends on:* eye signs or diffuse goiter, nodules on exam, pregnancy or breastfeeding, neck pain, amiodarone or iodine contrast, recent birth
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATA: hyperthyroidism
- *Documents:* [2016 American Thyroid Association Guidelines for Diagnosis and Management of Hyperthyroidism…](https://doi.org/10.1089/thy.2016.0229) (2016)
- <sub>`endocr-175`, checked by an AI acting as a specialist</sub>

**Scan the pituitary or order a gene test when thyroid hormone is high but TSH is not low?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat by another lab method first / Thyroid receptor gene test / Pituitary MRI / Test close relatives
- *It depends on:* repeat result by another lab method, biotin, amiodarone or missed levothyroxine doses, thyroid levels in relatives, headache or vision change, alpha subunit level, heart rate
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATA: hyperthyroidism
- <sub>`endocr-259`, draft</sub>

**Is an overactive thyroid in early pregnancy Graves disease or a passing effect of pregnancy hormone?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Supportive care and repeat tests in weeks / Receptor antibody test now / Start an antithyroid drug
- *It depends on:* weeks of pregnancy, vomiting severity, goiter or eye signs, receptor antibody result, free thyroid hormone level, symptoms before pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATA: thyroid disease in pregnancy
- *Documents:* [American Thyroid Association 2026 Guidelines for Thyroid Disease in Preconception, Pregnancy,…](https://doi.org/10.1177/10507256261445624) (2026)
- <sub>`endocr-176`, checked by an AI acting as a specialist</sub>

**Repeat thyroid tests off biotin, or treat results that do not fit the patient?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop biotin and repeat / Run by another lab method / Measure thyroglobulin for hidden hormone use / Accept the result and look for the cause
- *It depends on:* biotin supplement dose and last use, symptoms and heart rate, pattern of TSH and hormones, lab method, access to thyroid tablets, past results
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: biotin interference with lab tests
- <sub>`endocr-177`, checked by an AI acting as a specialist</sub>

**Give steroids or an anti-inflammatory for a painful inflamed thyroid?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Anti-inflammatory drug / Steroid course / Beta blocker and watch / Ultrasound and drainage if infection is suspected
- *It depends on:* pain severity, response to anti-inflammatory drugs, heart rate, kidney disease or ulcer history, diabetes, signs of bacterial infection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATA: hyperthyroidism
- *Documents:* [2016 American Thyroid Association Guidelines for Diagnosis and Management of Hyperthyroidism…](https://doi.org/10.1089/thy.2016.0229) (2016)
- <sub>`endocr-178`, checked by an AI acting as a specialist</sub>

**Treat or watch abnormal thyroid levels in the year after birth?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch and repeat in weeks / Beta blocker for symptoms / Antithyroid drug if Graves is confirmed / Levothyroxine in the low phase
- *It depends on:* months since birth, high or low hormone phase, receptor antibodies, breastfeeding, palpitations or low mood, planning another pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATA: thyroid disease in pregnancy
- *Documents:* [American Thyroid Association 2026 Guidelines for Thyroid Disease in Preconception, Pregnancy,…](https://doi.org/10.1177/10507256261445624) (2026)
- <sub>`endocr-179`, checked by an AI acting as a specialist</sub>

**Which lasting treatment for an overactive nodule or multinodular goiter?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Radioactive iodine / Surgery / Heat ablation of a single nodule / Long-term low-dose methimazole
- *It depends on:* goiter size and pressure symptoms, age and heart disease, suspicious nodule, iodine uptake, one nodule or several, wish to avoid lifelong tablets
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATA: hyperthyroidism
- *Documents:* [2016 American Thyroid Association Guidelines for Diagnosis and Management of Hyperthyroidism…](https://doi.org/10.1089/thy.2016.0229) (2016)
- <sub>`endocr-180`, checked by an AI acting as a specialist</sub>

**Which treatment for an overactive thyroid caused by amiodarone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Methimazole for iodine overload type / Steroids for thyroid damage type / Both together when type is unclear / Early thyroid surgery for failing heart
- *It depends on:* heart function and rhythm, need for amiodarone, nodules or goiter, blood flow on ultrasound, receptor antibodies, severity of hormone excess
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATA: hyperthyroidism
- *Documents:* [2016 American Thyroid Association Guidelines for Diagnosis and Management of Hyperthyroidism…](https://doi.org/10.1089/thy.2016.0229) (2016)
- <sub>`endocr-181`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pheochromocytoma</b> (6)</summary>

**Which gene test to offer after a diagnosis of pheochromocytoma or paraganglioma?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Inherited gene panel after counseling / Test only the known family variant / Tumor gene test plus inherited panel / Defer until the patient is ready
- *It depends on:* age, family history, known family variant, tumor site and number, spread, insurance and privacy concerns
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Endocrine Society: pheochromocytoma and paraganglioma
- <sub>`endocr-182`, checked by an AI acting as a specialist</sub>

**Repeat, scan or stop after a mildly raised metanephrine result?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat lying down after stopping interfering drugs / Clonidine suppression test / CT or MRI now / No more testing
- *It depends on:* size of the rise, sample drawn sitting or lying, antidepressant or stimulant use, sleep apnea or acute illness, spells or adrenal mass, family gene variant
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: pheochromocytoma and paraganglioma
- <sub>`endocr-183`, checked by an AI acting as a specialist</sub>

**Stop yearly checks about ten years after pheochromocytoma removal when return looks unlikely?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue yearly metanephrines for life, the default for inherited, large, young-onset or outside-adrenal tumors / Add regular MRI when risk is high / Stop routine checks with advice on symptoms
- *It depends on:* inherited gene variant, age at surgery, tumor size, adrenal or outside the adrenal, pathology risk score, metanephrines since surgery
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* European Society of Endocrinology: long-term follow-up after pheochromocytoma surgery; Endocrine Society: pheochromocytoma and paraganglioma
- *Documents:* [Who can safely discontinue lifelong follow-up among patients with sporadic pheochromocytoma…](https://doi.org/10.1111/joim.70080) (2026); [European Society of Endocrinology Clinical Practice Guideline for long-term follow-up of…](https://doi.org/10.1530/EJE-16-0033) (2016)
- <sub>`endocr-250`, draft</sub>

**Operate now or stabilize first in a pheochromocytoma crisis with shock or organ failure?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stabilize with alpha blockade then planned surgery / Mechanical heart support then surgery / Emergency removal for bleeding or collapse despite support
- *It depends on:* blood pressure swings, heart function on ultrasound, tumor bleeding, response to alpha blockade, need for mechanical heart support, chance to move to an expert center
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Endocrine Society: pheochromocytoma and paraganglioma
- <sub>`endocr-184`, checked by an AI acting as a specialist</sub>

**Remove a pheochromocytoma during pregnancy or block it until delivery?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Alpha blockade then surgery in mid-pregnancy / Alpha blockade until planned delivery then surgery / Cesarean and removal together
- *It depends on:* weeks of pregnancy at diagnosis, blood pressure on alpha blockade, tumor size and site, spread, fetal growth, surgical team experience
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Endocrine Society: pheochromocytoma and paraganglioma
- <sub>`endocr-185`, checked by an AI acting as a specialist</sub>

**Is blood pressure blockade adequate to go ahead with pheochromocytoma surgery?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Proceed to surgery / Increase alpha blocker / Add beta blocker after alpha blockade / Postpone
- *It depends on:* seated and standing blood pressure, heart rate, days of alpha blockade, salt and fluid intake, heart function, tumor hormone type
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Endocrine Society: pheochromocytoma and paraganglioma
- <sub>`endocr-027`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pituitary apoplexy</b> (1)</summary>

**Operate urgently or treat with steroids and observe in pituitary apoplexy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroids and urgent surgery / Steroids with close visual checks / Transfer to a pituitary center
- *It depends on:* visual acuity and fields, eye movement weakness, consciousness, cortisol and blood pressure, MRI compression, time from onset
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Endocrine Society: hypopituitarism
- *Documents:* [Hormonal Replacement in Hypopituitarism in Adults: An Endocrine Society Clinical Practice…](https://doi.org/10.1210/jc.2016-2118) (2016)
- *Also faced in:* [Neurosurgery and spine](neurosurgery-and-spine.md)
- <sub>`endocr-028`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pituitary mass found by chance</b> (3)</summary>

**Give radiation or watch when tumor remains or regrows after surgery for a hormone-silent pituitary tumor?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch with MRI / Focused or divided-dose radiation / Repeat surgery
- *It depends on:* growth rate, distance from optic nerves, tumor cell type and division rate, chance of a safe second operation, pituitary function, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Pituitary Society: radiotherapy for pituitary adenomas; CNS: nonfunctioning pituitary adenoma
- *Documents:* [Pituitary Society Delphi consensus on the role of radiotherapy for pituitary adenomas](https://doi.org/10.1007/s11102-026-01759-6) (2026)
- <sub>`endocr-186`, checked by an AI acting as a specialist</sub>

**Operate on or watch a large pituitary tumor that makes no hormone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with MRI and visual fields / Pituitary surgery / Treat hormone deficits first then decide
- *It depends on:* visual field test, contact with the optic nerves, hormone deficits, growth on scans, age and frailty, pregnancy plans
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Pituitary Society: pituitary incidentaloma; CNS: nonfunctioning pituitary adenoma
- *Documents:* [Pituitary incidentaloma: a Pituitary Society international consensus guideline statement](https://doi.org/10.1038/s41574-025-01134-8) (2025)
- <sub>`endocr-187`, checked by an AI acting as a specialist</sub>

**Stop, space out or repeat MRI for a small pituitary lesion found by chance?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat MRI in a year / Space out scans when stable / Stop scans for a tiny lesion / Rescan early for new symptoms
- *It depends on:* lesion size, solid or cystic, change since last scan, hormone results, distance from optic nerves, age or inherited syndrome
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Pituitary Society: pituitary incidentaloma; AACE: multiple endocrine neoplasia type 1
- *Documents:* [Pituitary incidentaloma: a Pituitary Society international consensus guideline statement](https://doi.org/10.1038/s41574-025-01134-8) (2025)
- <sub>`endocr-188`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Polycystic ovary syndrome</b> (1)</summary>

**Which first treatment for irregular periods and excess hair in polycystic ovary syndrome?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Combined hormonal contraceptive / Cyclic progestogen or hormonal IUD when estrogen is unsafe / Metformin plus lifestyle program / Add an anti-androgen with contraception
- *It depends on:* pregnancy wish, clot or migraine-with-aura history, body mass index, glucose tolerance, hair growth severity, blood pressure and smoking
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASRM: polycystic ovary syndrome; ACOG: polycystic ovary syndrome
- *Documents:* [Recommendations From the 2023 International Evidence-based Guideline for the Assessment and…](https://doi.org/10.1210/clinem/dgad463) (2023)
- <sub>`endocr-058`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Primary aldosteronism</b> (5)</summary>

**Do adrenal vein sampling before choosing surgery for primary aldosteronism?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* CT plus adrenal vein sampling / Surgery guided by CT in a young patient with clear disease / Adrenal PET scan where available / Drug treatment without sampling
- *It depends on:* willingness and fitness for surgery, age, CT findings, potassium, aldosterone and suppression test results, cortisol after dexamethasone, local expertise
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Endocrine Society: primary aldosteronism
- *Documents:* [Primary Aldosteronism: An Endocrine Society Clinical Practice Guideline](https://doi.org/10.1210/clinem/dgaf284) (2025); [Imaging for localizing and therapeutic management of primary aldosteronism: the primary…](https://doi.org/10.1038/s41574-026-01325-x) (2026)
- <sub>`endocr-029`, checked by an AI acting as a specialist</sub>

**Do an aldosterone suppression test after a positive screen, or skip it?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Suppression test / Go straight to CT and vein sampling / Start drug treatment without more tests
- *It depends on:* aldosterone level, renin level, potassium, wish and fitness for surgery, heart or kidney failure, adrenal mass on scan
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: primary aldosteronism
- *Documents:* [Primary Aldosteronism: An Endocrine Society Clinical Practice Guideline](https://doi.org/10.1210/clinem/dgaf284) (2025)
- <sub>`endocr-189`, checked by an AI acting as a specialist</sub>

**Stop blood pressure drugs before testing aldosterone and renin?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Test on current drugs and interpret / Stop only the aldosterone blocker and retest / Switch to neutral drugs then test
- *It depends on:* drugs that alter renin, blood pressure severity, past stroke or heart failure, potassium, first result on treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: primary aldosteronism
- *Documents:* [Primary Aldosteronism: An Endocrine Society Clinical Practice Guideline](https://doi.org/10.1210/clinem/dgaf284) (2025)
- <sub>`endocr-190`, checked by an AI acting as a specialist</sub>

**Which first drug for primary aldosteronism that will not be treated by surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Spironolactone / Eplerenone / Amiloride or baxdrostat when aldosterone blockers are unsuitable
- *It depends on:* potassium, eGFR, breast tenderness or sexual side effects, pregnancy plans, cost and coverage, blood pressure severity
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: primary aldosteronism; FDA: baxdrostat label
- *Documents:* [Primary Aldosteronism: An Endocrine Society Clinical Practice Guideline](https://doi.org/10.1210/clinem/dgaf284) (2025)
- <sub>`endocr-191`, checked by an AI acting as a specialist</sub>

**Raise the aldosterone blocker when renin stays low on treatment for primary aldosteronism?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Raise the dose / Keep the dose and add another blood pressure drug / Switch to a more selective blocker / Reconsider surgery
- *It depends on:* renin, blood pressure, potassium, eGFR, current dose, side effects
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: primary aldosteronism
- *Documents:* [Primary Aldosteronism: An Endocrine Society Clinical Practice Guideline](https://doi.org/10.1210/clinem/dgaf284) (2025)
- <sub>`endocr-192`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Primary hyperparathyroidism</b> (4)</summary>

**Refer or keep watching when parathyroid hormone is high but calcium stays normal?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Correct vitamin D and repeat / Monitor yearly / Refer for surgery if stones or bone loss
- *It depends on:* repeated ionized calcium, vitamin D level, eGFR, urine calcium, gut absorption or drugs such as lithium or denosumab, stones or fractures
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASBMR: primary hyperparathyroidism
- *Documents:* [Evaluation and Management of Primary Hyperparathyroidism: Summary Statement and Guidelines…](https://doi.org/10.1002/jbmr.4677) (2022)
- <sub>`endocr-193`, checked by an AI acting as a specialist</sub>

**Operate on overactive parathyroid glands during pregnancy, or manage until birth?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fluids and close calcium checks / Surgery in the second trimester / Calcium-lowering drug as a bridge with specialist advice / Surgery after birth with newborn calcium checks
- *It depends on:* calcium level, weeks of pregnancy, kidney stones or pancreatitis, past pregnancy loss, inherited benign high calcium ruled out, gland seen on ultrasound
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASBMR: primary hyperparathyroidism
- *Documents:* [Evaluation and Management of Primary Hyperparathyroidism: Summary Statement and Guidelines…](https://doi.org/10.1002/jbmr.4677) (2022)
- <sub>`endocr-194`, checked by an AI acting as a specialist</sub>

**Refer for parathyroid surgery or monitor when there are no symptoms?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer to surgeon / Monitor calcium and bone density / Drug treatment if unfit for surgery
- *It depends on:* calcium level, age, bone density or fracture, kidney stones, eGFR, urine calcium
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAES: primary hyperparathyroidism
- *Documents:* [Evaluation and Management of Primary Hyperparathyroidism: Summary Statement and Guidelines…](https://doi.org/10.1002/jbmr.4677) (2022)
- <sub>`endocr-030`, checked by an AI acting as a specialist</sub>

**Which drug when parathyroid surgery is not possible or not wanted?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cinacalcet to lower calcium / Bisphosphonate or denosumab for bone / Both together / Monitor without a drug
- *It depends on:* calcium level and symptoms, bone density and fractures, eGFR, vitamin D level, nausea or low calcium risk, reason surgery is ruled out
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASBMR: primary hyperparathyroidism; FDA: cinacalcet label
- *Documents:* [Evaluation and Management of Primary Hyperparathyroidism: Summary Statement and Guidelines…](https://doi.org/10.1002/jbmr.4677) (2022)
- <sub>`endocr-195`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Prolactinoma</b> (6)</summary>

**Start a dopamine drug or offer surgery first for a prolactinoma?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Dopamine drug / Pituitary surgery / Watch a small tumor without symptoms / Sex hormone replacement for a small tumor
- *It depends on:* tumor size and spread to the side, vision, prolactin level, pregnancy plans, past psychosis or impulse control problem, access to an expert surgeon
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Pituitary Society: prolactinoma
- *Documents:* [Diagnosis and management of prolactin-secreting pituitary adenomas: a Pituitary Society…](https://doi.org/10.1038/s41574-023-00886-5) (2023)
- <sub>`endocr-196`, checked by an AI acting as a specialist</sub>

**Treat raised prolactin with a dopamine drug, or look for another cause first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Start a dopamine drug / Stop or switch the causal drug with its prescriber / Pituitary MRI first / Repeat with a test for inactive prolactin
- *It depends on:* prolactin level and repeat, drugs that raise prolactin, pregnancy test, thyroid and kidney function, symptoms, tumor size, visual fields
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Pituitary Society: prolactinoma; Endocrine Society: hyperprolactinemia
- *Documents:* [Diagnosis and management of prolactin-secreting pituitary adenomas: a Pituitary Society…](https://doi.org/10.1038/s41574-023-00886-5) (2023)
- <sub>`endocr-031`, checked by an AI acting as a specialist</sub>

**Use a dopamine drug or urgent surgery for a giant prolactinoma that is taking away sight?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Dopamine drug with vision checks every day or two / Urgent surgery / Drug first then surgery if vision fails to improve
- *It depends on:* speed and depth of visual loss, diluted prolactin result, bleeding into the tumor, change in vision within days of treatment, nose fluid leak, cortisol
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Pituitary Society: prolactinoma
- *Documents:* [Diagnosis and management of prolactin-secreting pituitary adenomas: a Pituitary Society…](https://doi.org/10.1038/s41574-023-00886-5) (2023)
- <sub>`endocr-197`, checked by an AI acting as a specialist</sub>

**Stop or continue the dopamine drug when a woman with a prolactinoma becomes pregnant?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop with symptom checks / Continue throughout / Stop and test visual fields each trimester
- *It depends on:* tumor size before treatment, distance from the optic nerves, months on treatment, headache or visual loss, past surgery, which drug
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Pituitary Society: prolactinoma
- *Documents:* [Diagnosis and management of prolactin-secreting pituitary adenomas: a Pituitary Society…](https://doi.org/10.1038/s41574-023-00886-5) (2023)
- <sub>`endocr-198`, checked by an AI acting as a specialist</sub>

**Stop, lower or swap cabergoline when gambling, spending or mood changes appear?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop the drug and recheck / Lower the dose with family monitoring / Offer surgery / Sex hormone replacement in place of the drug
- *It depends on:* type and harm of the behavior, dose, past psychiatric illness, tumor size and vision, time on drug, support at home
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Pituitary Society: prolactinoma; FDA: cabergoline label
- *Documents:* [Diagnosis and management of prolactin-secreting pituitary adenomas: a Pituitary Society…](https://doi.org/10.1038/s41574-023-00886-5) (2023)
- <sub>`endocr-199`, checked by an AI acting as a specialist</sub>

**Try stopping the dopamine drug after years of normal prolactin?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Lower the dose then stop with prolactin checks / Continue the lowest effective dose / Repeat MRI before deciding
- *It depends on:* years on treatment, current dose, tumor left on MRI, menopause or pregnancy plans, first tumor size, heart valve or impulse side effects
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Pituitary Society: prolactinoma
- *Documents:* [Diagnosis and management of prolactin-secreting pituitary adenomas: a Pituitary Society…](https://doi.org/10.1038/s41574-023-00886-5) (2023)
- <sub>`endocr-200`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Rare bone disease</b> (4)</summary>

**Which bone workup for a child with repeated low-force fractures?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Diet review and mineral blood tests / Add bone density and spine X-ray / Bone gene panel / Child protection review alongside tests
- *It depends on:* number and site of fractures, spine pain or height loss, blue eye whites or family history, diet and vitamin D, steroid use or immobility, injury story
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISCD: pediatric bone density testing
- <sub>`endocr-201`, checked by an AI acting as a specialist</sub>

**Treat as softened bone from low vitamin D before giving any osteoporosis drug?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Replace vitamin D and calcium first / Look for poor absorption or kidney phosphate loss / Bone biopsy if unclear / Osteoporosis drug once levels are corrected
- *It depends on:* vitamin D level, calcium and phosphate, alkaline phosphatase, parathyroid hormone, thigh or hip pain with weak muscles, stomach surgery or poor absorption
- *AI:* ● recommends. Today: early research
- *Guidance to check:* BHOF: osteoporosis treatment
- *Documents:* [The clinician's guide to prevention and treatment of osteoporosis](https://doi.org/10.1007/s00198-021-05900-y) (2022)
- <sub>`endocr-202`, checked by an AI acting as a specialist</sub>

**Keep looking for a hidden tumor or start burosumab when an adult wastes phosphate?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop a causal drug and retest / Whole-body tumor scan and removal / Gene test for an inherited form / Phosphate with active vitamin D, or burosumab
- *It depends on:* phosphate and urine phosphate loss, FGF23 level, age at onset and family history, iron infusion or tenofovir use, whole-body scan result, fractures
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: burosumab label
- *Documents:* [X-Linked Hypophosphatemia Management in Adults: An International Working Group Clinical…](https://doi.org/10.1210/clinem/dgaf170) (2025)
- <sub>`endocr-203`, checked by an AI acting as a specialist</sub>

**Treat Paget disease of bone, or watch without a drug?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Single zoledronic acid infusion / Oral bisphosphonate / Watch alkaline phosphatase without treatment
- *It depends on:* bone pain, site near skull, spine, hip or joint, alkaline phosphatase, surgery planned on that bone, hearing loss, eGFR and vitamin D
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: Paget disease of bone
- *Documents:* [Paget's disease of bone: an endocrine society clinical practice guideline](https://doi.org/10.1210/jc.2014-2910) (2014)
- <sub>`endocr-204`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Remote glucose monitoring</b> (3)</summary>

**Is this overnight sensor low a true low, or pressure on the sensor?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Check a fingerstick, then treat if low / Treat as low at once when symptomatic / Ease pressure and watch the trace
- *It depends on:* fingerstick result, sleeping position, shape and speed of the fall, insulin on board, symptoms, sensor age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Diabetes technology
- <sub>`endocr-278`, draft</sub>

**Does this person meet Medicare rules for a glucose sensor?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Order with the supporting notes / Book the missing visit first / Use a short loan sensor / Appeal the refusal
- *It depends on:* insulin use, past serious lows, visit within the required months, training done, prescription details, plan type
- *AI:* ■ acts. Today: early research
- *Guidance to check:* CMS: Glucose monitor coverage
- <sub>`endocr-279`, draft</sub>

**Which patients on the remote sensor dashboard should the diabetes nurse phone first?**

- *When:* Monitor · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Phone those with most time low / Phone those with very high readings, ketone risk or pregnancy / Phone those whose data stopped / Message stable patients and book routine review
- *It depends on:* time spent low, severe low recently, time high, sensor off for days, pregnancy, last contact date, type 1 diabetes or pump use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Diabetes technology
- <sub>`endocr-277`, draft</sub>

</details>

<details>
<summary><b>Severe fat loss disorder</b> (1)</summary>

**Start leptin replacement in a person with missing body fat and severe insulin resistance?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Diet with standard glucose and triglyceride drugs / Metreleptin for whole-body fat loss / Specialist center or trial for partial fat loss
- *It depends on:* whole-body or partial fat loss, fasting triglycerides and past pancreatitis, A1c and insulin dose, leptin level, past lymphoma or blood disorder, coverage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: metreleptin label
- <sub>`endocr-261`, draft</sub>

</details>

<details>
<summary><b>Severe hypoglycemia</b> (5)</summary>

**Call in an adult with type 2 diabetes now to change drugs before a first severe low?**

- *When:* Risk and prognosis · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Pharmacist or clinic call now to switch to safer drugs / Add a glucose sensor and rescue glucagon / Review at the next planned visit
- *It depends on:* past emergency visits for low glucose, insulin use, sulfonylurea use, kidney disease stage, age, A1c
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ADA: Standards of Care, hypoglycemia; Endocrine Society: diabetes at high risk for hypoglycemia
- *Documents:* [Development and Validation of a Tool to Identify Patients With Type 2 Diabetes at High Risk of…](https://doi.org/10.1001/jamainternmed.2017.3844) (2017); [Pharmacist Intervention for Safer Prescribing in Patients With Type 2 Diabetes at High Risk: A…](https://doi.org/10.1001/jamanetworkopen.2025.59946) (2026)
- <sub>`endocr-246`, draft</sub>

**Which form of rescue glucagon to prescribe, and for whom?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Nasal powder / Ready-to-use injection / Kit that needs mixing if cost decides / Teach oral sugar only when low risk
- *It depends on:* insulin or sulfonylurea use, past severe low, age and weight, who can give it, cost and coverage, adrenaline or insulin-producing tumor
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: diabetes at high risk for hypoglycemia; ADA: Standards of Care, hypoglycemia
- *Documents:* [6. Glycemic Goals, Hypoglycemia, and Hyperglycemic Crises: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S144/173032/6-Glycemic-Goals-Hypoglycemia-and-Hyperglycemic) (2027); [Management of Individuals With Diabetes at High Risk for Hypoglycemia: An Endocrine Society…](https://doi.org/10.1210/clinem/dgac596) (2023); [2027 ADA Diabetes Standards of Medical Care Clinical Guideline Summary](https://www.guidelinecentral.com/guideline/14119/) (2027)
- <sub>`endocr-205`, checked by an AI acting as a specialist</sub>

**Cut insulin ahead of time as kidney function falls or dialysis starts, or wait for lows?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Cut doses now / Add a glucose sensor and adjust by pattern / Change insulin type or timing / Keep doses with weekly review
- *It depends on:* eGFR trend, dialysis days and glucose bath, current insulin type and dose, recent lows, appetite, sensor use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care, kidney disease
- <sub>`endocr-206`, checked by an AI acting as a specialist</sub>

**Relax glucose targets and change treatment after repeated lows the patient cannot feel?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Raise targets and add a glucose sensor with alarms / Move to an automated pump / Structured low-glucose training / Refer for transplant assessment
- *It depends on:* number of severe lows, loss of warning symptoms, insulin or sulfonylurea use, kidney function, glucose sensor data, driving or living alone
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care, hypoglycemia; Endocrine Society: diabetes at high risk for hypoglycemia
- *Documents:* [Management of Individuals With Diabetes at High Risk for Hypoglycemia: An Endocrine Society…](https://doi.org/10.1210/clinem/dgac596) (2023)
- <sub>`endocr-059`, checked by an AI acting as a specialist</sub>

**Admit after a severe low glucose caused by a sulfonylurea, or discharge once glucose recovers?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Admit for observation / Observe for hours then discharge with drug changed / Admit and give octreotide for recurrent lows
- *It depends on:* drug and time taken, kidney function, recurrent lows, age, eating normally, someone at home
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: Standards of Care, hypoglycemia
- *Documents:* [6. Glycemic Goals, Hypoglycemia, and Hyperglycemic Crises: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S144/173032/6-Glycemic-Goals-Hypoglycemia-and-Hyperglycemic) (2027); [Management of Individuals With Diabetes at High Risk for Hypoglycemia: An Endocrine Society…](https://doi.org/10.1210/clinem/dgac596) (2023)
- <sub>`endocr-032`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Short stature in children</b> (3)</summary>

**Test for growth hormone deficiency or keep measuring a short child?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Measure again in months / Screening blood tests and bone age / Growth hormone stimulation test / Refer for genetic testing
- *It depends on:* height centile and growth speed, parents' heights, bone age, pubertal stage, chronic illness or poor weight gain, body proportions
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Pediatric Endocrine Society: growth hormone deficiency and idiopathic short stature
- <sub>`endocr-060`, checked by an AI acting as a specialist</sub>

**Start growth hormone in a short child without hormone deficiency?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start growth hormone / Watch growth / Slow puberty or bone aging in a trial or specialist center / Counseling and support without a drug
- *It depends on:* cause (Turner syndrome, small at birth or unexplained), height and growth rate, bone age, predicted height, child and family wishes, cost and daily injections
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Pediatric Endocrine Society: growth hormone deficiency and idiopathic short stature; Pediatric Endocrine Society: Turner syndrome
- *Documents:* [Clinical practice guidelines for the care of girls and women with Turner syndrome](https://doi.org/10.1093/ejendo/lvae050) (2024)
- <sub>`endocr-207`, checked by an AI acting as a specialist</sub>

**Raise, switch or stop growth hormone when growth is slower than expected?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Fix missed doses or switch to a weekly form / Raise the dose / Recheck the diagnosis / Stop treatment
- *It depends on:* missed injections, growth factor level, bone age, thyroid and celiac tests, height gain in the first year, original diagnosis
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Pediatric Endocrine Society: growth hormone deficiency and idiopathic short stature
- <sub>`endocr-208`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Thyroid cancer</b> (11)</summary>

**Which next step when thyroglobulin rises but neck ultrasound is clear?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat thyroglobulin and ultrasound in months / CT of neck and chest / PET-CT scan / Radioactive iodine scan or trial treatment
- *It depends on:* thyroglobulin level and doubling time, thyroglobulin antibodies, TSH at testing, past radioactive iodine uptake, tumor type, neck exam
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATA: differentiated thyroid cancer
- *Documents:* [2025 American Thyroid Association Management Guidelines for Adult Patients with Differentiated…](https://doi.org/10.1177/10507256251363120) (2025)
- <sub>`endocr-209`, checked by an AI acting as a specialist</sub>

**Offer full treatment or comfort-focused care when anaplastic thyroid cancer is found?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Full treatment with surgery, radiation or gene-matched drug / Short drug trial with a set review date / Comfort-focused care with an airway plan / Clinical trial
- *It depends on:* spread on scans, BRAF result, chance of complete removal, airway and swallowing, daily function, patient wishes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ATA: anaplastic thyroid cancer
- *Documents:* [2021 American Thyroid Association Guidelines for Management of Patients with Anaplastic…](https://doi.org/10.1089/thy.2020.0944) (2021)
- <sub>`endocr-251`, draft</sub>

**Give radioactive iodine after thyroid removal for low or intermediate-risk thyroid cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Monitor thyroglobulin without radioactive iodine / Low-activity remnant ablation / Higher-activity adjuvant treatment
- *It depends on:* tumor size and type, spread outside the thyroid, number and size of involved nodes, thyroglobulin after surgery, gene mutation result, pregnancy plans
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ATA: differentiated thyroid cancer
- *Documents:* [2025 American Thyroid Association Management Guidelines for Adult Patients with Differentiated…](https://doi.org/10.1177/10507256251363120) (2025); [American Thyroid Association 2025 Guidelines: what's new?](https://doi.org/10.1097/moo.0000000000001177) (2026)
- <sub>`endocr-061`, checked by an AI acting as a specialist</sub>

**Give radioactive iodine to a child after thyroid cancer surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Follow thyroglobulin and ultrasound without iodine / Scan first then decide / Give radioactive iodine / More neck surgery first
- *It depends on:* neck node number and extent, lung spread, thyroglobulin after surgery, scan uptake, age and puberty, fertility and later cancer risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATA: thyroid nodules and cancer in children
- *Documents:* [Management Guidelines for Children with Thyroid Nodules and Differentiated Thyroid Cancer](https://doi.org/10.1089/thy.2014.0460) (2015)
- <sub>`endocr-210`, checked by an AI acting as a specialist</sub>

**Offer active surveillance instead of surgery for a very small papillary thyroid cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Active surveillance / Remove one lobe / Thermal ablation
- *It depends on:* tumor size, closeness to windpipe or nerve, neck nodes, age, follow-up reliability, patient anxiety
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATA: differentiated thyroid cancer; NIH: thyroid cancer treatment (NCI PDQ)
- *Documents:* [2025 American Thyroid Association Management Guidelines for Adult Patients with Differentiated…](https://doi.org/10.1177/10507256251363120) (2025); [American Thyroid Association 2025 Guidelines: what's new?](https://doi.org/10.1097/moo.0000000000001177) (2026)
- <sub>`endocr-033`, checked by an AI acting as a specialist</sub>

**Operate on thyroid cancer found in pregnancy, or wait until after birth?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch with ultrasound and operate after birth / Operate in the second trimester / Early surgery for an aggressive tumor
- *It depends on:* weeks of pregnancy, tumor type, growth on ultrasound, neck node spread, airway or nerve threat, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATA: thyroid disease in pregnancy
- *Documents:* [American Thyroid Association 2026 Guidelines for Thyroid Disease in Preconception, Pregnancy,…](https://doi.org/10.1177/10507256261445624) (2026)
- <sub>`endocr-211`, checked by an AI acting as a specialist</sub>

**Operate on, ablate or watch a small neck node with recurrent papillary thyroid cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with ultrasound / Remove the nodes in that area / Alcohol or heat ablation / Radioactive iodine if it takes it up
- *It depends on:* node size and growth, closeness to voice nerve or carotid artery, earlier neck operations, thyroglobulin trend, tumor type, fitness and preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATA: differentiated thyroid cancer
- *Documents:* [2025 American Thyroid Association Management Guidelines for Adult Patients with Differentiated…](https://doi.org/10.1177/10507256251363120) (2025)
- <sub>`endocr-212`, checked by an AI acting as a specialist</sub>

**Place a tracheostomy for a narrowing airway in anaplastic thyroid cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Start tumor treatment with close airway watch / Planned tracheostomy in the operating room / Airway stent / Relieve breathlessness without a tracheostomy
- *It depends on:* noisy breathing and oxygen level, voice cord movement, speed of growth, treatment that may shrink it quickly, surgeon access, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATA: anaplastic thyroid cancer
- *Documents:* [2021 American Thyroid Association Guidelines for Management of Patients with Anaplastic…](https://doi.org/10.1089/thy.2020.0944) (2021)
- <sub>`endocr-213`, checked by an AI acting as a specialist</sub>

**Start a RET-blocking drug for medullary thyroid cancer, or wait for clear growth on scans?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch hormone levels and scans / Operate on or radiate a single site / Start a RET-blocking drug / Start a multikinase drug if RET is negative
- *It depends on:* calcitonin and CEA doubling times, growth on scans, tumor RET result, diarrhea or other hormone symptoms, tumor near airway, ECG interval and blood pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATA: medullary thyroid cancer; FDA: selpercatinib label
- *Documents:* [Revised American Thyroid Association guidelines for the management of medullary thyroid…](https://doi.org/10.1089/thy.2014.0335) (2015)
- <sub>`endocr-214`, checked by an AI acting as a specialist</sub>

**Loosen the TSH target in someone treated for differentiated thyroid cancer?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep TSH suppressed / Move to low-normal / Move to the normal range
- *It depends on:* response to treatment, original recurrence risk, years since surgery, atrial fibrillation, bone density or menopause, whole gland or one lobe removed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATA: differentiated thyroid cancer
- *Documents:* [2025 American Thyroid Association Management Guidelines for Adult Patients with Differentiated…](https://doi.org/10.1177/10507256251363120) (2025)
- <sub>`endocr-216`, checked by an AI acting as a specialist</sub>

**Stop yearly neck ultrasound once low-risk thyroid cancer shows no sign of disease?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop ultrasound and check blood tests only / Space ultrasound out / Keep yearly ultrasound / Return care to primary care
- *It depends on:* years without disease, thyroglobulin and antibody trend, lobe or whole gland removed, original tumor features, last ultrasound result, patient worry
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATA: differentiated thyroid cancer
- *Documents:* [2025 American Thyroid Association Management Guidelines for Adult Patients with Differentiated…](https://doi.org/10.1177/10507256251363120) (2025); [American Thyroid Association 2025 Guidelines: what's new?](https://doi.org/10.1097/moo.0000000000001177) (2026)
- <sub>`endocr-217`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Thyroid eye disease</b> (1)</summary>

**Switch treatment when active thyroid eye disease is not better after weeks of intravenous steroids?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Finish the steroid course / Teprotumumab or veligrotug / Tocilizumab, rituximab or orbital radiation / Urgent orbital decompression for optic nerve compression
- *It depends on:* activity score change, double vision or eye bulging, color vision and optic nerve signs, steroid dose so far and liver tests, diabetes and hearing, inflammatory bowel disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATA: thyroid eye disease; FDA: veligrotug label
- *Documents:* [Management of Thyroid Eye Disease: A Consensus Statement by the American Thyroid Association…](https://doi.org/10.1089/thy.2022.0251) (2022); [Novel approvals list: LUMVOA (veligrotug) for thyroid eye disease](https://www.fda.gov/media/196974/download) (2026)
- <sub>`endocr-062`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Thyroid nodule</b> (8)</summary>

**Order a thyroid ultrasound in a well person who had neck radiation as a child?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Yearly neck exam alone / Ultrasound every few years / Ultrasound now for a lump / Offer the choice after counseling
- *It depends on:* age at radiation, radiation dose and field, years since treatment, lump on neck exam, other inherited risk, worry about false alarms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATA: thyroid nodules and cancer in children
- <sub>`endocr-256`, draft</sub>

**Biopsy a thyroid nodule in a child, or follow it with ultrasound?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Needle biopsy under ultrasound / Repeat ultrasound in months / Thyroid scan first if TSH is low / Remove the lobe
- *It depends on:* ultrasound features, nodule size for gland size, neck nodes, past neck radiation, family cancer syndrome, TSH level
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATA: thyroid nodules and cancer in children
- *Documents:* [Management Guidelines for Children with Thyroid Nodules and Differentiated Thyroid Cancer](https://doi.org/10.1089/thy.2014.0460) (2015)
- <sub>`endocr-218`, checked by an AI acting as a specialist</sub>

**Biopsy this thyroid nodule or follow it with ultrasound?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Fine-needle biopsy / Repeat ultrasound later / No follow-up
- *It depends on:* nodule size, ultrasound features, thyroid-stimulating hormone, neck nodes, radiation history, growth
- *AI:* ● recommends. Today: authorized product, such as Koios DS
- *Guidance to check:* ACR: TI-RADS; ATA: thyroid nodules
- *Also faced in:* [Radiology](radiology.md)
- <sub>`endocr-034`, checked by an AI acting as a specialist</sub>

**Order a radionuclide thyroid scan before needle biopsy when TSH is low?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Radionuclide scan first and skip biopsy if the nodule is overactive / Biopsy now on ultrasound features / Repeat TSH first
- *It depends on:* TSH level, free thyroid hormone levels, nodule size and number, ultrasound suspicion, pregnancy or breastfeeding, recent iodine contrast
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATA: thyroid nodules
- <sub>`endocr-219`, checked by an AI acting as a specialist</sub>

**Operate on a large goiter that narrows the windpipe, or manage without surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Planned surgery / Urgent airway review and surgery / Radioactive iodine to shrink it / Watch with repeat imaging
- *It depends on:* windpipe width on CT, breathlessness or noisy breathing lying flat, extension behind the breastbone, voice cord movement, thyroid levels, fitness for surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATA: goiter surgery
- <sub>`endocr-220`, checked by an AI acting as a specialist</sub>

**Treat a benign thyroid nodule that is growing or pressing, or keep watching?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with ultrasound / Heat ablation, or alcohol for a cyst / Remove one lobe / Repeat biopsy
- *It depends on:* benign result on one or two biopsies, size and growth, swallowing or voice symptoms, solid or cystic, distance from voice nerve, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATA: thyroid nodules
- <sub>`endocr-221`, checked by an AI acting as a specialist</sub>

**Use molecular testing, repeat biopsy or surgery when thyroid biopsy is indeterminate?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Molecular test / Repeat biopsy / Remove one lobe / Watch with ultrasound
- *It depends on:* cytology category, ultrasound suspicion, nodule size, molecular test availability, other lobe disease, patient preference
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ATA: thyroid nodules
- <sub>`endocr-035`, checked by an AI acting as a specialist</sub>

**Which next step when thyroid needle biopsy has twice given too few cells?**

- *When:* Choose treatment · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat needle biopsy with on-site cell check / Core needle biopsy / Watch with ultrasound / Remove one lobe
- *It depends on:* ultrasound suspicion, solid or cystic, nodule growth, on-site cell check available, bleeding risk, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATA: thyroid nodules
- <sub>`endocr-222`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Thyroid storm</b> (3)</summary>

**Treat as thyroid storm now, or as uncomplicated hyperthyroidism?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Full storm treatment and ICU / Beta blocker and antithyroid drug with observation / Treat the trigger in a monitored bed while urgent thyroid tests return
- *It depends on:* temperature, heart rate and rhythm, agitation or confusion, heart failure, vomiting or jaundice, trigger such as infection
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ATA: hyperthyroidism
- *Documents:* [2016 American Thyroid Association Guidelines for Diagnosis and Management of Hyperthyroidism…](https://doi.org/10.1089/thy.2016.0229) (2016); [Management of thyroid emergencies: joint consensus statement on management of thyroid storm](https://doi.org/10.1530/etj-26-0043) (2026)
- <sub>`endocr-036`, checked by an AI acting as a specialist</sub>

**Move to plasma exchange or emergency thyroid surgery when thyroid storm does not settle?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep full drug treatment and add cholestyramine / Plasma exchange as a bridge / Emergency thyroid removal / Transfer to a specialist center
- *It depends on:* hours on full treatment, liver failure or low neutrophils from drugs, absorption by mouth or tube, heart and organ failure, surgical risk, specialist center access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATA: hyperthyroidism
- *Documents:* [Management of thyroid emergencies: joint consensus statement on management of thyroid storm](https://doi.org/10.1530/etj-26-0043) (2026)
- <sub>`endocr-223`, checked by an AI acting as a specialist</sub>

**Which beta blocker, if any, when thyroid storm comes with heart failure?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Short-acting infusion in small steps / Cautious low-dose propranolol / Hold it and support the heart first
- *It depends on:* blood pressure, heart pumping on bedside echo, lung fluid, heart rhythm and rate, asthma, intensive care monitoring
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATA: hyperthyroidism
- *Documents:* [Management of thyroid emergencies: joint consensus statement on management of thyroid storm](https://doi.org/10.1530/etj-26-0043) (2026)
- <sub>`endocr-224`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Type 1 diabetes</b> (16)</summary>

**Offer islet antibody screening to a relative of someone with type 1 diabetes?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Offer antibody screening now / Teach symptoms only / Refer to a screening study
- *It depends on:* closeness of relation, age, symptoms, access to follow-up, family wishes, other autoimmune disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care, diagnosis and classification
- *Documents:* [ISPAD Clinical Practice Consensus Guidelines 2024: Screening, Staging, and Strategies to…](https://doi.org/10.1159/000543035) (2024)
- <sub>`endocr-037`, checked by an AI acting as a specialist</sub>

**Manage high ketones at home or send this child with type 1 diabetes to the emergency department?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Extra insulin and fluids at home with callback / Same-day clinic visit / Emergency department now
- *It depends on:* ketone level, vomiting, glucose trend, pump failure, drowsiness or fast breathing, caregiver skill and distance
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: Standards of Care, children and adolescents
- *Documents:* [14. Children and Adolescents: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S334/173039/14-Children-and-Adolescents-Standards-of-Care-in) (2027)
- <sub>`endocr-038`, checked by an AI acting as a specialist</sub>

**Test for adrenal failure, celiac disease or thyroid change when lows become unexplained?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Morning cortisol today and treat if low / Cortisol, celiac, thyroid and kidney tests together / Adjust doses first and recheck
- *It depends on:* falling insulin needs, weight loss or fatigue, blood pressure and sodium, bowel symptoms, kidney function, recent injection site or exercise change
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: Standards of Care, comorbidities
- <sub>`endocr-225`, checked by an AI acting as a specialist</sub>

**Keep the type 1 label in an adult on insulin whose islet antibodies are negative?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Keep the label and insulin / Measure C-peptide while insulin continues / Send gene test while insulin continues / Repeat antibodies with a wider panel
- *It depends on:* age at diagnosis, ketoacidosis at onset, body weight, C-peptide with matching glucose, years since diagnosis, family history across generations
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ADA: Standards of Care, diagnosis and classification
- *Documents:* [2. Diagnosis and Classification of Diabetes: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S27/173031/2-Diagnosis-and-Classification-of-Diabetes) (2027)
- <sub>`endocr-226`, checked by an AI acting as a specialist</sub>

**Start a statin in an adult under 40 with type 1 diabetes?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start a statin / Improve glucose, smoking and blood pressure first / Repeat the risk estimate each year / Start with reliable contraception
- *It depends on:* years with diabetes, urine albumin and eGFR, LDL cholesterol, smoking and blood pressure, family history of early heart disease, pregnancy plans
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ADA: Standards of Care, cardiovascular disease
- <sub>`endocr-253`, draft</sub>

**Add a GLP-1 drug or pramlintide to insulin in an adult with type 1 diabetes and obesity?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Insulin and weight program alone / Add a GLP-1 drug with insulin cuts / Add pramlintide at meals / Refer for weight-loss surgery
- *It depends on:* body mass index, insulin dose per day, past ketoacidosis or severe lows, heart or kidney disease, eating disorder, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care, obesity and weight management
- *Documents:* [8. Obesity and Weight Management for the Treatment of Diabetes: Standards of Care in…](https://doi.org/10.2337/dc27-s008) (2027)
- <sub>`endocr-227`, checked by an AI acting as a specialist</sub>

**Move from injections to an automated insulin pump system?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stay on injections with a glucose sensor / Start an automated pump / Teach first and review later
- *It depends on:* A1c, time in glucose range, severe lows, ability to use the device, coverage and cost, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care, diabetes technology; Diabetes Canada: insulin delivery devices
- *Documents:* [The American Diabetes Association Releases the Standards of Care in Diabetes-2027](https://diabetes.org/newsroom/press-releases/american-diabetes-association-releases-standards-care-diabetes-2027) (2026); [Management of Individuals With Diabetes at High Risk for Hypoglycemia: An Endocrine Society…](https://doi.org/10.1210/clinem/dgac596) (2023)
- <sub>`endocr-041`, checked by an AI acting as a specialist</sub>

**Offer teplizumab to a child newly diagnosed with type 1 diabetes to preserve insulin production?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Standard insulin care alone / Offer teplizumab / Verapamil off label / Refer to a trial
- *It depends on:* age (8 to 17 years), weeks since diagnosis (within 8), C-peptide level, active or recent viral infection, lymphocyte count, family preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: teplizumab label; ADA: Standards of Care, children and adolescents
- *Documents:* [14. Children and Adolescents: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S334/173039/14-Children-and-Adolescents-Standards-of-Care-in) (2027); [FDA approves Tzield for children with new stage 3 type 1 diabetes](https://medicalxpress.com/news/2026-07-fda-tzield-children-stage-diabetes.html) (2026)
- <sub>`endocr-040`, checked by an AI acting as a specialist</sub>

**Offer teplizumab to delay type 1 diabetes in a person with two antibodies and abnormal glucose?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Offer teplizumab / Monitor glucose without treatment / Refer to a trial
- *It depends on:* number of confirmed antibodies, glucose tolerance result, age (1 year or older), active or recent viral infection, lymphocyte count, family preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: teplizumab label; ADA: Standards of Care, prevention or delay of diabetes
- *Documents:* [FDA Expands Teplizumab-mzwv Approval to Delay Stage 3 Type 1 Diabetes in Children as Young as…](https://www.pharmacytimes.com/view/fda-expands-teplizumab-mzwv-approval-to-delay-stage-3-type-1-diabetes-in-children-as-young-as-1-year) (2026)
- <sub>`endocr-039`, checked by an AI acting as a specialist</sub>

**Refer for an islet or pancreas transplant when severe lows continue on an automated pump?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Optimize the automated system and training first / Refer for islet cell therapy / Refer for pancreas transplant / Refer for combined kidney and pancreas transplant
- *It depends on:* number of severe lows in a year, loss of warning symptoms, kidney function or kidney transplant, insulin dose, heart disease, infection and cancer risk of immune drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: Standards of Care, glycemic treatment; FDA: donislecel label
- *Documents:* [9. Pharmacologic Approaches to Glycemic Treatment: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S209/173038/9-Pharmacologic-Approaches-to-Glycemic-Treatment) (2027)
- <sub>`endocr-228`, checked by an AI acting as a specialist</sub>

**Use inhaled insulin at meals instead of injected rapid insulin in type 1 diabetes?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stay with injected rapid insulin / Switch meals to inhaled insulin / Use inhaled insulin for some meals or corrections only
- *It depends on:* asthma or COPD, lung function test, smoking, age (6 or older), after-meal highs and late lows, insulin sensitivity
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: inhaled insulin label; ADA: Standards of Care, children and adolescents
- *Documents:* [14. Children and Adolescents: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S334/173039/14-Children-and-Adolescents-Standards-of-Care-in) (2027); [Diabetes Dialogue: 2026 Year in Review](https://www.hcplive.com/view/diabetes-dialogue-2026-year-in-review) (2026)
- <sub>`endocr-229`, checked by an AI acting as a specialist</sub>

**Cut insulin, eat more carbohydrate or raise the pump target for planned exercise?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Cut the mealtime dose before / Raise the pump target ahead of time / Eat extra carbohydrate / Postpone when ketones are raised
- *It depends on:* type and length of exercise, time since last mealtime insulin, starting glucose and trend, injections or pump, recent severe low, ketones
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care, health behaviors
- <sub>`endocr-230`, checked by an AI acting as a specialist</sub>

**Which pump or injection settings should change after reviewing two weeks of glucose sensor data?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Change basal rate / Change meal ratio or correction factor / Change behavior first / No change
- *It depends on:* time in range, pattern of lows, meal logging accuracy, basal rate, carbohydrate ratio, exercise
- *AI:* ● recommends. Today: authorized product, such as DreaMed Advisor Pro
- *Guidance to check:* ADA: Standards of Care, diabetes technology
- <sub>`endocr-042`, checked by an AI acting as a specialist</sub>

**Which stopgap when a person with type 1 diabetes cannot get or afford their usual insulin?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch to an equivalent or biosimilar / Emergency pharmacy refill or maker program / Human insulins with teaching / Supply from clinic or emergency department today
- *It depends on:* days of insulin left, ketones and symptoms, insulin types available today, insurance and state emergency refill law, skill with older insulins, past severe lows
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: Standards of Care, glycemic treatment
- <sub>`endocr-231`, checked by an AI acting as a specialist</sub>

**How closely to follow a person with islet antibodies who has no symptoms yet?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat the antibody test to confirm / A1c and home glucose checks every few months / Glucose tolerance test or sensor now / Yearly check with symptom teaching
- *It depends on:* number of confirmed antibodies, age, A1c and glucose tolerance result, family history, symptoms, family worry
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ADA: Standards of Care, diagnosis and classification
- *Documents:* [ISPAD Clinical Practice Consensus Guidelines 2024: Screening, Staging, and Strategies to…](https://doi.org/10.1159/000543035) (2024)
- <sub>`endocr-232`, checked by an AI acting as a specialist</sub>

**Inject insulin by pen and change the pump set when glucose stays high after a correction?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Inject by pen and change the set now / Change the set and correct by pump / Go to the emergency department now
- *It depends on:* blood ketone level, hours since set change, vomiting, glucose trend, pump alarms, pen insulin on hand
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: Standards of Care, diabetes technology
- <sub>`endocr-233`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Type 2 diabetes</b> (20)</summary>

**Advise against a long religious fast such as Ramadan, or change drugs so it is safer?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Advise not to fast this year / Fast with drug timing and doses changed / Trial fast days beforehand / Agree on glucose levels for breaking the fast
- *It depends on:* insulin or sulfonylurea use, recent severe low or ketoacidosis, kidney or heart disease, pregnancy or age, sensor use, patient beliefs
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ADA: Standards of Care, health behaviors
- <sub>`endocr-234`, checked by an AI acting as a specialist</sub>

**Screen this adult without symptoms for type 2 diabetes now, or wait?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Test A1c or fasting glucose now / Repeat at the usual interval / Do not screen
- *It depends on:* age, body mass index, family history, past gestational diabetes, ancestry, date and result of last test
- *AI:* ■ acts. Today: validated tools
- *Guidance to check:* USPSTF: prediabetes and type 2 diabetes screening; ADA: Standards of Care, diagnosis
- *Documents:* [2. Diagnosis and Classification of Diabetes: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S27/173031/2-Diagnosis-and-Classification-of-Diabetes) (2027)
- <sub>`endocr-043`, checked by an AI acting as a specialist</sub>

**Order a yearly heart failure blood test in a person with diabetes and no heart symptoms?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Yearly natriuretic peptide with heart ultrasound if raised / Heart ultrasound now for an abnormal ECG / Test only if symptoms appear
- *It depends on:* age, years with diabetes, blood pressure, past heart disease, urine albumin and eGFR, body mass index, ECG changes
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ADA: heart failure in diabetes
- *Documents:* [Heart Failure: An Underappreciated Complication of Diabetes. A Consensus Report of the…](https://doi.org/10.2337/dci22-0014) (2022)
- <sub>`endocr-255`, draft</sub>

**Test for autoimmune or single-gene diabetes in an adult labelled type 2?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Islet antibodies first / Genetic testing / Keep the type 2 label and treat
- *It depends on:* age at diagnosis, body weight, family history across generations, ketosis, speed of progression to insulin, C-peptide level
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ADA: Standards of Care, diagnosis and classification
- *Documents:* [2. Diagnosis and Classification of Diabetes: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S27/173031/2-Diagnosis-and-Classification-of-Diabetes) (2027)
- <sub>`endocr-044`, checked by an AI acting as a specialist</sub>

**Refer for weight-loss surgery now because lasting remission of type 2 diabetes looks likely?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer for surgery now / GLP-1 drug first with a set review date / Intensive diet program first / Continue current care
- *It depends on:* years since diagnosis, insulin use, number of diabetes drugs, A1c, body mass index, C-peptide, surgical risk and wishes
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ADA: Standards of Care, obesity and weight management; ASMBS: indications for metabolic and bariatric surgery
- *Documents:* [Prognostic Models for Predicting Remission of Diabetes Following Bariatric Surgery: A…](https://doi.org/10.2337/dc21-0166) (2021); [The Diabetes Remission Index: A Novel Prognostic Calculator Model Predicting Diabetes…](https://doi.org/10.1097/SLA.0000000000006656) (2026)
- <sub>`endocr-248`, draft</sub>

**Add pioglitazone for type 2 diabetes with fatty liver disease or a past stroke?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add pioglitazone to a GLP-1 or SGLT2 drug / GLP-1 drug without pioglitazone / SGLT2 inhibitor without pioglitazone
- *It depends on:* heart failure or swelling, fracture risk, bladder cancer history, liver scarring stage, weight, current GLP-1 or SGLT2 drug
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care, glycemic treatment; FDA: pioglitazone label
- *Documents:* [New 2027 American Diabetes Association Standards of Care in Diabetes Guideline](https://www.guidelinecentral.com/insights/dec-2026-ada-diabetes-guideline-spotlight/) (2026)
- <sub>`endocr-235`, checked by an AI acting as a specialist</sub>

**Start an automated insulin pump in type 2 diabetes when injections are not reaching goal?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start an automated pump / Add a glucose sensor and adjust injections / Add a GLP-1 drug first / Once-weekly insulin with caregiver help
- *It depends on:* basal only or several injections, insulin dose per day, missed doses, GLP-1 drug tried, ability to use device, coverage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care, diabetes technology
- *Documents:* [The American Diabetes Association Releases the Standards of Care in Diabetes-2027](https://diabetes.org/newsroom/press-releases/american-diabetes-association-releases-standards-care-diabetes-2027) (2026)
- <sub>`endocr-236`, checked by an AI acting as a specialist</sub>

**Start insulin at diagnosis when A1c is very high, or try non-insulin drugs first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start basal insulin now / Start basal insulin with a GLP-1 drug / Start combination non-insulin drugs / Full insulin plan for suspected type 1
- *It depends on:* A1c, weight loss, ketones, thirst and urination, suspected type 1 diabetes, ability to inject
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care, glycemic treatment
- *Documents:* [9. Pharmacologic Approaches to Glycemic Treatment: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S209/173038/9-Pharmacologic-Approaches-to-Glycemic-Treatment) (2027)
- <sub>`endocr-045`, checked by an AI acting as a specialist</sub>

**Switch daily basal insulin to a once-weekly insulin in an adult with type 2 diabetes?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stay on daily basal insulin / Switch to once-weekly insulin / Add or raise a GLP-1 drug instead
- *It depends on:* missed daily doses, past low glucose episodes, current basal dose, glucose sensor use, irregular meals or planned fasting, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: insulin icodec and insulin efsitora labels; ADA: Standards of Care, glycemic treatment
- *Documents:* [Summary of Revisions: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S6/173035/Summary-of-Revisions-Standards-of-Care-in-Diabetes) (2027); [FDA approves Awiqli, a once-weekly basal insulin, for children with type 2 diabetes](https://www.healio.com/news/endocrinology/20261023/fda-approves-awiqli-a-onceweekly-basal-insulin-for-children-with-type-2-diabetes) (2026); ['It's a huge deal:' Weekly insulin poised to shift type 2 diabetes care](https://www.healio.com/news/endocrinology/20261214/its-a-huge-deal-weekly-insulin-poised-to-shift-type-2-diabetes-care) (2026)
- <sub>`endocr-063`, checked by an AI acting as a specialist</sub>

**Use human NPH or premixed insulin instead of long-acting analog insulin in type 2 diabetes?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Long-acting analog / Bedtime NPH / Twice-daily premixed insulin / Once-weekly insulin
- *It depends on:* out-of-pocket cost, past severe or night lows, meal regularity, kidney function, ability to manage several injections, A1c
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: diabetes at high risk for hypoglycemia; ADA: Standards of Care, glycemic treatment
- *Documents:* [Management of Individuals With Diabetes at High Risk for Hypoglycemia: An Endocrine Society…](https://doi.org/10.1210/clinem/dgac596) (2023)
- <sub>`endocr-237`, checked by an AI acting as a specialist</sub>

**Agree to start insulin, or try another plan first, when a person fears injections?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Show one injection and start today / Try a weekly injection or tablets first / Agree a date to decide with a goal for A1c
- *It depends on:* A1c and symptoms, ketones or weight loss, reason for the fear, needle trial in clinic, other drugs not yet tried, cost
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ADA: Pharmacologic treatment of glycemia
- <sub>`endocr-284`, draft</sub>

**Cut insulin or stop the sulfonylurea when starting a GLP-1 drug?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Keep doses and watch glucose closely / Cut basal insulin / Cut or stop mealtime insulin / Stop the sulfonylurea
- *It depends on:* current A1c, insulin dose and type, recent lows, kidney function, hidden insulin deficiency, eye disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care, glycemic treatment
- *Documents:* [Summary of Revisions: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S6/173035/Summary-of-Revisions-Standards-of-Care-in-Diabetes) (2027)
- <sub>`endocr-238`, checked by an AI acting as a specialist</sub>

**Hold the SGLT2 inhibitor before surgery or during acute illness, and when should it restart?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Hold ahead of surgery and restart once eating / Continue with ketone checks / Delay elective surgery if not held
- *It depends on:* days until surgery, fasting time, oral intake, ketones, insulin deficiency, heart failure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: SGLT2 inhibitor labeling and ketoacidosis; ADA: Standards of Care, hospital care
- *Documents:* [16. Diabetes Care in the Hospital: Standards of Care in Diabetes-2027](https://doi.org/10.2337/dc27-s016) (2027)
- <sub>`endocr-048`, checked by an AI acting as a specialist</sub>

**Raise basal insulin or cover meals when fasting glucose is at goal but A1c stays high?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Raise basal insulin / Add a GLP-1 drug / Add mealtime insulin at the largest meal
- *It depends on:* fasting glucose, after-meal glucose, basal dose per kilogram, overnight lows, current GLP-1 drug use, meal pattern
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care, glycemic treatment
- *Documents:* [9. Pharmacologic Approaches to Glycemic Treatment: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S209/173038/9-Pharmacologic-Approaches-to-Glycemic-Treatment) (2027)
- <sub>`endocr-046`, checked by an AI acting as a specialist</sub>

**Reduce or stop metformin as eGFR falls?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue the same dose / Reduce the dose / Stop and substitute
- *It depends on:* current eGFR, rate of decline, acute illness, liver disease, planned contrast scan, current dose
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: metformin labeling in kidney impairment; ADA: Standards of Care, kidney disease
- <sub>`endocr-047`, checked by an AI acting as a specialist</sub>

**Raise, hold or lower long-acting insulin from this week's home readings?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Raise by the agreed step / Hold the dose / Lower after a low / Check technique and missed doses first
- *It depends on:* fasting readings, any lows, missed doses, current dose for weight, bedtime snacks, kidney function
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ADA: Pharmacologic treatment of glycemia
- *Documents:* [9. Pharmacologic Approaches to Glycemic Treatment: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S209/173038/9-Pharmacologic-Approaches-to-Glycemic-Treatment) (2027)
- <sub>`endocr-283`, draft</sub>

**Stop insulin once glucose settles after starting it for a very high A1c?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and keep other drugs / Taper with sensor or home checks / Swap insulin for a GLP-1 drug / Continue insulin
- *It depends on:* current dose per kilogram, fasting glucose, C-peptide and antibodies, weeks on treatment, ketoacidosis at onset, other drugs on board
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care, glycemic treatment
- *Documents:* [9. Pharmacologic Approaches to Glycemic Treatment: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S209/173038/9-Pharmacologic-Approaches-to-Glycemic-Treatment) (2027)
- <sub>`endocr-239`, checked by an AI acting as a specialist</sub>

**Stop the SGLT2 inhibitor after a genital yeast infection, or treat and carry on?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Treat and continue / Pause until cleared then restart / Stop and use another drug
- *It depends on:* number of infections, severity or fever, heart failure or kidney disease benefit, A1c, foreskin or skin problems, urine blockage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: SGLT2 inhibitor labeling
- <sub>`endocr-240`, checked by an AI acting as a specialist</sub>

**Which measure should guide treatment when A1c cannot be trusted?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Sensor average glucose and time in range / Fructosamine or glycated albumin / Home fingerstick pattern / A1c with a different lab method
- *It depends on:* anemia or recent transfusion, hemoglobin variant, kidney failure or dialysis, pregnancy, liver disease, sensor access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care, glycemic goals
- *Documents:* [The American Diabetes Association Releases the Standards of Care in Diabetes-2027](https://diabetes.org/newsroom/press-releases/american-diabetes-association-releases-standards-care-diabetes-2027) (2026)
- <sub>`endocr-241`, checked by an AI acting as a specialist</sub>

**Repeat A1c in three months, or stretch to six, in a person with type 2 diabetes?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat in three months / Repeat in six months / Use sensor or home readings instead
- *It depends on:* at goal or not, treatment changed recently, lows, sensor data available, pregnancy plans, anemia
- *AI:* ■ acts. Today: early research
- *Guidance to check:* ADA: Glycemic goals
- *Documents:* [6. Glycemic Goals, Hypoglycemia, and Hyperglycemic Crises: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S144/173032/6-Glycemic-Goals-Hypoglycemia-and-Hyperglycemic) (2027)
- <sub>`endocr-282`, draft</sub>

</details>

<details>
<summary><b>Very high glucose without ketones</b> (3)</summary>

**Give preventive or full-dose heparin in very high glucose crisis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Preventive-dose heparin / Stockings or compression only for high bleeding risk / Full dose after a clot is confirmed / Scan first for clot signs
- *It depends on:* signs of leg or lung clot, bleeding risk, kidney function, osmolality, immobility and age, past clot or cancer
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: hyperglycemic crises in adults; ASH: clot prevention in medical inpatients
- *Documents:* [Hyperglycemic Crises in Adults With Diabetes: A Consensus Report](https://doi.org/10.2337/dci24-0032) (2024)
- <sub>`endocr-242`, checked by an AI acting as a specialist</sub>

**Start insulin with the first fluids, or wait until fluid alone stops lowering glucose?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Fluid first then low-rate insulin / Start insulin now for ketones or acidosis / Replace potassium before insulin
- *It depends on:* ketone level and pH, potassium, blood pressure and dehydration, osmolality, glucose fall with fluid, heart or kidney failure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: hyperglycemic crises in adults
- *Documents:* [Hyperglycemic Crises in Adults With Diabetes: A Consensus Report](https://doi.org/10.2337/dci24-0032) (2024)
- *Also faced in:* [Critical care](critical-care.md)
- <sub>`endocr-243`, checked by an AI acting as a specialist</sub>

**Slow or speed up treatment as glucose and sodium change in very high glucose crisis?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep the current rate / Slow fluids or insulin / Change to more dilute fluid / Add dextrose and continue
- *It depends on:* starting and current osmolality, hourly glucose fall, sodium trend, urine output and fluid given, alertness, age and heart disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: hyperglycemic crises in adults
- *Documents:* [Hyperglycemic Crises in Adults With Diabetes: A Consensus Report](https://doi.org/10.2337/dci24-0032) (2024)
- <sub>`endocr-244`, checked by an AI acting as a specialist</sub>

</details>

## Documents behind this page

217 of 299 decisions name a document. When one of these changes, the decisions that use it need another look.

<details>
<summary>See all 89 documents</summary>

| Document | From | Decisions | How far AI read it |
| :--- | :--- | ---: | :--- |
| [2016 American Thyroid Association Guidelines for Diagnosis and Management of Hyperthyroidism and Other Causes of Thyrotoxicosis](https://doi.org/10.1089/thy.2016.0229) (2016) | ATA | 13 | AI read the summary |
| [Hyperglycemic Crises in Adults With Diabetes: A Consensus Report](https://doi.org/10.2337/dci24-0032) (2024) | ADA with EASD, JBDS, AACE and DTS | 12 | AI read the summary |
| [The clinician's guide to prevention and treatment of osteoporosis](https://doi.org/10.1007/s00198-021-05900-y) (2022) | BHOF | 9 | AI opened the full text |
| [14. Children and Adolescents: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S334/173039/14-Children-and-Adolescents-Standards-of-Care-in) (2027) | ADA | 8 | AI saw it only in search results |
| [American Thyroid Association 2026 Guidelines for Thyroid Disease in Preconception, Pregnancy, and Postpartum](https://doi.org/10.1177/10507256261445624) (2026) | ATA | 8 | AI read the summary |
| [Consensus on diagnosis and management of Cushing's disease: a guideline update](https://doi.org/10.1016/s2213-8587%2821%2900235-7) (2021) | Pituitary Society | 8 | AI opened the full text |
| [Guidelines for the treatment of hypothyroidism: prepared by the american thyroid association task force on thyroid hormone replacement](https://doi.org/10.1089/thy.2014.0028) (2014) | ATA | 8 | AI read the summary |
| [Hormonal Replacement in Hypopituitarism in Adults: An Endocrine Society Clinical Practice Guideline](https://doi.org/10.1210/jc.2016-2118) (2016) | Endocrine Society | 8 | AI saw it only in search results |
| [2. Diagnosis and Classification of Diabetes: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S27/173031/2-Diagnosis-and-Classification-of-Diabetes) (2027) | ADA | 7 | AI saw it only in search results |
| [16. Diabetes Care in the Hospital: Standards of Care in Diabetes-2027](https://doi.org/10.2337/dc27-s016) (2027) | ADA | 6 | AI read the summary |
| [2025 American Thyroid Association Management Guidelines for Adult Patients with Differentiated Thyroid Cancer](https://doi.org/10.1177/10507256251363120) (2025) | ATA | 6 | AI read the summary |
| [Diagnosis and management of prolactin-secreting pituitary adenomas: a Pituitary Society international Consensus Statement](https://doi.org/10.1038/s41574-023-00886-5) (2023) | Pituitary Society | 6 | AI read the summary |
| [Management of Individuals With Diabetes at High Risk for Hypoglycemia: An Endocrine Society Clinical Practice Guideline](https://doi.org/10.1210/clinem/dgac596) (2023) | Endocrine Society | 6 | AI read the summary |
| [9. Pharmacologic Approaches to Glycemic Treatment: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S209/173038/9-Pharmacologic-Approaches-to-Glycemic-Treatment) (2027) | ADA | 5 | AI saw it only in search results |
| [Diagnosis and Treatment of Primary Adrenal Insufficiency: An Endocrine Society Clinical Practice Guideline](https://doi.org/10.1210/jc.2015-1710) (2016) | Endocrine Society | 5 | AI read the summary |
| [European Society of Endocrinology and Endocrine Society Joint Clinical Guideline: Diagnosis and Therapy of Glucocorticoid-induced Adrenal Insufficiency](https://doi.org/10.1210/clinem/dgae250) (2024) | European Society of Endocrinology/Endocrine Society | 5 | AI opened the full text |
| [Evaluation and Management of Primary Hyperparathyroidism: Summary Statement and Guidelines from the Fifth International Workshop](https://doi.org/10.1002/jbmr.4677) (2022) | Fifth International Workshop (ASBMR) | 5 | AI read the summary |
| [Management of Hyperglycemia in Hospitalized Adult Patients in Non-Critical Care Settings: An Endocrine Society Clinical Practice Guideline](https://doi.org/10.1210/clinem/dgac278) (2022) | Endocrine Society | 5 | AI read the summary |
| [Primary Aldosteronism: An Endocrine Society Clinical Practice Guideline](https://doi.org/10.1210/clinem/dgaf284) (2025) | Endocrine Society | 5 | AI read the summary |
| [13. Older Adults: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S311/173026/13-Older-Adults-Standards-of-Care-in-Diabetes-2027) (2027) | ADA | 4 | AI saw it only in search results |
| [15. Management of Diabetes in Pregnancy: Standards of Care in Diabetes-2027](https://doi.org/10.2337/dc27-s015) (2027) | ADA | 4 | AI read the summary |
| [European Society of Endocrinology clinical practice guidelines on the management of adrenal incidentalomas, in collaboration with the European Network for the Study of Adrenal Tumors](https://doi.org/10.1093/ejendo/lvad066) (2023) | European Society of Endocrinology | 4 | AI read the summary |
| [New thyroid disease in pregnancy guideline addresses drug regimens, screening for dysfunction](https://www.healio.com/news/endocrinology/20261009/new-thyroid-disease-in-pregnancy-guideline-addresses-drug-regimens-screening-for-dysfunction) (2026) | Healio | 4 | AI opened the full text |
| [Pituitary Society Delphi consensus on the role of radiotherapy for pituitary adenomas](https://doi.org/10.1007/s11102-026-01759-6) (2026) | Pituitary Society | 4 | AI read the summary |
| [Summary of Revisions: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S6/173035/Summary-of-Revisions-Standards-of-Care-in-Diabetes) (2027) | ADA | 4 | AI saw it only in search results |
| [Treatment of Hypercalcemia of Malignancy in Adults: An Endocrine Society Clinical Practice Guideline](https://doi.org/10.1210/clinem/dgac621) (2023) | Endocrine Society | 4 | AI read the summary |
| [12. Retinopathy, Neuropathy, and Foot Care: Standards of Care in Diabetes-2027](https://doi.org/10.2337/dc27-s012) (2027) | ADA | 3 | AI read the summary |
| [6. Glycemic Goals, Hypoglycemia, and Hyperglycemic Crises: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S144/173032/6-Glycemic-Goals-Hypoglycemia-and-Hyperglycemic) (2027) | ADA | 3 | AI saw it only in search results |
| [American Thyroid Association 2025 Guidelines: what's new?](https://doi.org/10.1097/moo.0000000000001177) (2026) | Curr Opin Otolaryngol Head Neck Surg | 3 | AI read the summary |
| [Central precocious puberty: an Endocrine Society clinical practice guideline](https://doi.org/10.1210/clinem/dgag168) (2026) | Endocrine Society | 3 | AI saw it only in search results |
| [Congenital Adrenal Hyperplasia Due to Steroid 21-Hydroxylase Deficiency: An Endocrine Society Clinical Practice Guideline](https://doi.org/10.1210/jc.2018-01865) (2018) | Endocrine Society | 3 | AI read the summary |
| [Goal-directed osteoporosis treatment: ASBMR/BHOF task force position statement 2024](https://doi.org/10.1093/jbmr/zjae119) (2024) | ASBMR/BHOF | 3 | AI opened the full text |
| [Management of Immune-Related Adverse Events in Patients Treated With Immune Checkpoint Inhibitor Therapy: ASCO Guideline Update](https://doi.org/10.1200/jco.21.01440) (2021) | ASCO | 3 | AI read the summary |
| [Management of Incidental Adrenal Masses: A White Paper of the ACR Incidental Findings Committee](https://doi.org/10.1016/j.jacr.2017.05.001) (2017) | ACR | 3 | AI read the summary |
| [Management of thyroid emergencies: joint consensus statement on management of thyroid storm](https://doi.org/10.1530/etj-26-0043) (2026) | Expert consensus (European) | 3 | AI opened the full text |
| [Pharmacologic Treatment of Primary Osteoporosis or Low Bone Mass to Prevent Fractures in Adults: A Living Clinical Guideline From the American College of Physicians](https://doi.org/10.7326/m22-1034) (2023) | ACP | 3 | AI opened the full text |
| [Pharmacological Management of Osteoporosis in Postmenopausal Women: An Endocrine Society Guideline Update](https://doi.org/10.1210/clinem/dgaa048) (2020) | Endocrine Society | 3 | AI read the summary |
| [The American Diabetes Association Releases the Standards of Care in Diabetes-2027](https://diabetes.org/newsroom/press-releases/american-diabetes-association-releases-standards-care-diabetes-2027) (2026) | ADA | 3 | AI saw it only in search results |
| [2021 American Thyroid Association Guidelines for Management of Patients with Anaplastic Thyroid Cancer](https://doi.org/10.1089/thy.2020.0944) (2021) | ATA | 2 | AI read the summary |
| [American Association of Clinical Endocrinology Consensus Statement on Management of Multiple Endocrine Neoplasia Type 1](https://doi.org/10.1016/j.eprac.2025.02.001) (2025) | AACE | 2 | AI opened the full text |
| [Clinical practice guidelines for the care of girls and women with Turner syndrome](https://doi.org/10.1093/ejendo/lvae050) (2024) | Pediatric Endocrine Society and European Society of Endocrinology | 2 | AI opened the full text |
| [Consensus on biomarker utility for ACTH-dependent Cushing syndrome: a Pituitary Society Modified Delphi Panel](https://doi.org/10.1210/clinem/dgag279) (2026) | Pituitary Society | 2 | AI read the summary |
| [Crinetics Announces FDA Approval of PALSONIFY (paltusotine) for the Treatment of Acromegaly in Adults](https://crinetics.com/crinetics-announces-fda-approval-of-palsonify-paltusotine-for-the-treatment-of-acromegaly-in-adults/) (2025) | Crinetics | 2 | AI saw it only in search results |
| [FDA approves Awiqli, a once-weekly basal insulin, for children with type 2 diabetes](https://www.healio.com/news/endocrinology/20261023/fda-approves-awiqli-a-onceweekly-basal-insulin-for-children-with-type-2-diabetes) (2026) | FDA, as reported by Healio | 2 | AI saw it only in search results |
| [Guidelines on offloading foot ulcers in persons with diabetes (IWGDF 2023 update)](https://doi.org/10.1002/dmrr.3647) (2024) | IWGDF | 2 | AI read the summary |
| [Guidelines on the prevention of foot ulcers in persons with diabetes (IWGDF 2023 update)](https://doi.org/10.1002/dmrr.3651) (2024) | IWGDF | 2 | AI read the summary |
| [Hyperglycemic crises in adults: A look at the 2024 consensus report](https://doi.org/10.3949/ccjm.92a.24089) (2025) | Cleveland Clinic Journal of Medicine review | 2 | AI read the summary |
| [ISPAD Clinical Practice Consensus Guidelines 2024: Screening, Staging, and Strategies to Preserve Beta-Cell Function in Children and Adolescents with Type 1 Diabetes](https://doi.org/10.1159/000543035) (2024) | ISPAD | 2 | AI read the summary |
| [ISPAD Clinical Practice Consensus Guidelines 2024: Type 2 Diabetes in Children and Adolescents](https://doi.org/10.1159/000543033) (2024) | ISPAD | 2 | AI opened the full text |
| [IWGDF/IDSA Guidelines on the Diagnosis and Treatment of Diabetes-related Foot Infections (IWGDF/IDSA 2023)](https://doi.org/10.1093/cid/ciad527) (2023) | IWGDF/IDSA | 2 | AI read the summary |
| [Management Guidelines for Children with Thyroid Nodules and Differentiated Thyroid Cancer](https://doi.org/10.1089/thy.2014.0460) (2015) | ATA | 2 | AI read the summary |
| [Management of Thyroid Eye Disease: A Consensus Statement by the American Thyroid Association and the European Thyroid Association](https://doi.org/10.1089/thy.2022.0251) (2022) | ATA/ETA | 2 | AI opened the full text |
| [New 2027 American Diabetes Association Standards of Care in Diabetes Guideline](https://www.guidelinecentral.com/insights/dec-2026-ada-diabetes-guideline-spotlight/) (2026) | Guideline Central summary of ADA | 2 | AI saw it only in search results |
| [Pituitary incidentaloma: a Pituitary Society international consensus guideline statement](https://doi.org/10.1038/s41574-025-01134-8) (2025) | Pituitary Society | 2 | AI read the summary |
| [Preexisting Diabetes and Pregnancy: An Endocrine Society and European Society of Endocrinology Joint Clinical Practice Guideline](https://doi.org/10.1210/clinem/dgaf288) (2025) | Endocrine Society/ESE | 2 | AI read the summary |
| [Testosterone Therapy in Men With Hypogonadism: An Endocrine Society Clinical Practice Guideline](https://www.endocrine.org/clinical-practice-guidelines/testosterone-therapy) (2018) | Endocrine Society | 2 | AI saw it only in search results |
| ['It's a huge deal:' Weekly insulin poised to shift type 2 diabetes care](https://www.healio.com/news/endocrinology/20261214/its-a-huge-deal-weekly-insulin-poised-to-shift-type-2-diabetes-care) (2026) | Healio news | 1 | AI saw it only in search results |
| [2027 ADA Diabetes Standards of Medical Care Clinical Guideline Summary](https://www.guidelinecentral.com/guideline/14119/) (2027) | Guideline Central summary of ADA | 1 | AI saw it only in search results |
| [8. Obesity and Weight Management for the Treatment of Diabetes: Standards of Care in Diabetes-2027](https://doi.org/10.2337/dc27-s008) (2027) | ADA | 1 | AI read the summary |
| [AASLD Practice Guidance on the clinical assessment and management of nonalcoholic fatty liver disease](https://doi.org/10.1097/hep.0000000000000323) (2023) | AASLD | 1 | AI opened the full text |
| [American Association of Endocrine Surgeons Guidelines for Adrenalectomy: Executive Summary](https://doi.org/10.1001/jamasurg.2022.3544) (2022) | American Association of Endocrine Surgeons | 1 | AI read the summary |
| [Cystic Fibrosis-related Diabetes: A First Canadian Clinical Practice Guideline](https://doi.org/10.1016/j.jcjd.2024.09.001) (2025) | Diabetes Canada journal | 1 | AI saw it only in search results |
| [Development and Validation of a Tool to Identify Patients With Type 2 Diabetes at High Risk of Hypoglycemia-Related Emergency Department or Hospital Use](https://doi.org/10.1001/jamainternmed.2017.3844) (2017) | JAMA Internal Medicine, Kaiser Permanente authors | 1 | AI read the summary |
| [Development and prospective evaluation of a real-time deep learning model for inpatient hypoglycemia prediction](https://doi.org/10.1038/s41746-026-02874-1) (2026) | NPJ Digital Medicine study | 1 | AI read the summary |
| [Diabetes Dialogue: 2026 Year in Review](https://www.hcplive.com/view/diabetes-dialogue-2026-year-in-review) (2026) | HCPLive | 1 | AI saw it only in search results |
| [European Society of Endocrinology Clinical Practice Guideline for long-term follow-up of patients operated on for a phaeochromocytoma or a paraganglioma](https://doi.org/10.1530/EJE-16-0033) (2016) | ESE | 1 | AI read the summary |
| [Evidence-Based Clinical Practice Guidelines on Epidural Stimulation for Chronic Pain: A Consensus Report From a Multispecialty Working Group From the North American Neuromodulation Society](https://doi.org/10.1016/j.neurom.2026.08.009) (2026) | North American Neuromodulation Society | 1 | AI read the summary |
| [Evidence-based guideline: Premature Ovarian Insufficiency](https://doi.org/10.1016/j.fertnstert.2024.11.007) (2025) | ESHRE/ASRM | 1 | AI read the summary |
| [FDA Accepts NDA for Encaleret for Autosomal Dominant Hypocalcemia Type 1](https://www.hcplive.com/view/fda-accepts-nda-encaleret-autosomal-dominant-hypocalcemia-type-1) (2026) | HCPLive | 1 | AI saw it only in search results |
| [FDA Expands Teplizumab-mzwv Approval to Delay Stage 3 Type 1 Diabetes in Children as Young as 1 Year](https://www.pharmacytimes.com/view/fda-expands-teplizumab-mzwv-approval-to-delay-stage-3-type-1-diabetes-in-children-as-young-as-1-year) (2026) | FDA, as reported by Pharmacy Times | 1 | AI saw it only in search results |
| [FDA approves Tzield for children with new stage 3 type 1 diabetes](https://medicalxpress.com/news/2026-07-fda-tzield-children-stage-diabetes.html) (2026) | FDA, as reported by Medical Xpress | 1 | AI saw it only in search results |
| [Guidelines on interventions to enhance healing of foot ulcers in people with diabetes (IWGDF 2023 update)](https://doi.org/10.1002/dmrr.3644) (2024) | IWGDF | 1 | AI read the summary |
| [Heart Failure: An Underappreciated Complication of Diabetes. A Consensus Report of the American Diabetes Association](https://doi.org/10.2337/dci22-0014) (2022) | ADA | 1 | AI read the summary |
| [Imaging for localizing and therapeutic management of primary aldosteronism: the primary aldosteronism imaging outcome consensus](https://doi.org/10.1038/s41574-026-01325-x) (2026) | International expert panel | 1 | AI read the summary |
| [International Guidelines for the Diagnosis and Management of Hyperinsulinism](https://doi.org/10.1159/000531766) (2024) | International expert consensus | 1 | AI read the summary |
| [Novel approvals list: LUMVOA (veligrotug) for thyroid eye disease](https://www.fda.gov/media/196974/download) (2026) | FDA | 1 | AI saw it only in search results |
| [Paget's disease of bone: an endocrine society clinical practice guideline](https://doi.org/10.1210/jc.2014-2910) (2014) | Endocrine Society | 1 | AI read the summary |
| [Pharmacist Intervention for Safer Prescribing in Patients With Type 2 Diabetes at High Risk: A Randomized Clinical Trial](https://doi.org/10.1001/jamanetworkopen.2025.59946) (2026) | JAMA Network Open trial | 1 | AI read the summary |
| [Predicting the Risk of Inpatient Hypoglycemia With Machine Learning Using Electronic Health Records](https://doi.org/10.2337/dc19-1743) (2020) | Diabetes Care study | 1 | AI read the summary |
| [Prognostic Models for Predicting Remission of Diabetes Following Bariatric Surgery: A Systematic Review and Meta-analysis](https://doi.org/10.2337/dc21-0166) (2021) | Diabetes Care systematic review | 1 | AI read the summary |
| [Pubertal induction and transition to adult sex hormone replacement in patients with congenital pituitary or gonadal reproductive hormone deficiency: an Endo-ERN clinical practice guideline](https://doi.org/10.1530/eje-22-0073) (2022) | Endo-ERN | 1 | AI saw it only in search results |
| [Recommendations From the 2023 International Evidence-based Guideline for the Assessment and Management of Polycystic Ovary Syndrome](https://doi.org/10.1210/clinem/dgad463) (2023) | International PCOS Network with ASRM | 1 | AI opened the full text |
| [Revised American Thyroid Association guidelines for the management of medullary thyroid carcinoma](https://doi.org/10.1089/thy.2014.0335) (2015) | ATA | 1 | AI read the summary |
| [Revised European Society of Endocrinology Clinical Practice Guideline for the management of aggressive pituitary tumours and pituitary carcinomas](https://doi.org/10.1093/ejendo/lvaf100) (2025) | European Society of Endocrinology | 1 | AI read the summary |
| [The American Thyroid Association Multidisciplinary Consensus Statement on Ambulatory Thyroid Surgery](https://doi.org/10.1177/10507256261442596) (2026) | ATA | 1 | AI read the summary |
| [The Diabetes Remission Index: A Novel Prognostic Calculator Model Predicting Diabetes Remission Before and After Metabolic Procedures](https://doi.org/10.1097/SLA.0000000000006656) (2026) | Annals of Surgery study | 1 | AI read the summary |
| [Updated clinical recommendations for cardiovascular risk assessment to facilitate hormone therapy prescribing: incorporating PREVENT risk calculator and the 2026 multisociety lipid guidelines](https://doi.org/10.1097/gme.0000000000002953) (2027) | The Menopause Society journal | 1 | AI read the summary |
| [Who can safely discontinue lifelong follow-up among patients with sporadic pheochromocytoma and paraganglioma?](https://doi.org/10.1111/joim.70080) (2026) | Journal of Internal Medicine study | 1 | AI read the summary |
| [X-Linked Hypophosphatemia Management in Adults: An International Working Group Clinical Practice Guideline](https://doi.org/10.1210/clinem/dgaf170) (2025) | International working group | 1 | AI read the summary |

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Treat suspected brain swelling in a child with diabetic ketoacidosis before any imaging? ([Critical care](critical-care.md))
- Delay insulin until potassium is replaced in ketoacidosis? ([Emergency medicine](emergency-medicine.md))
- Give concentrated saline for low sodium with confusion or a seizure? ([Emergency medicine](emergency-medicine.md))
- Give stress-dose steroid before cortisol results when low blood pressure persists? ([Emergency medicine](emergency-medicine.md))
- Stop glucose checks and insulin in the last days of life? ([Geriatrics and palliative care](geriatrics-and-palliative-care.md))
- Let an inpatient keep running their own insulin pump and glucose sensor? ([Medication safety and care transitions](medication-safety-and-care-transitions.md))
- Re-lower sodium when correction is going too fast? ([Nephrology](nephrology.md))
- Which bone drug for osteoporosis when eGFR is under 30 or on dialysis? ([Nephrology](nephrology.md))
- Cut insulin as soon as the placenta is delivered? ([Obstetrics and gynecology](obstetrics-and-gynecology.md))
- Start insulin or metformin when diet has not controlled gestational diabetes? ([Obstetrics and gynecology](obstetrics-and-gynecology.md))
- Start a drug or watch slow-growing advanced thyroid cancer that radioiodine cannot treat? ([Oncology](oncology.md))
- Which treatment for metastatic pheochromocytoma or paraganglioma? ([Oncology](oncology.md))
- Which treatment to start first when a fast-growing neck mass is likely anaplastic thyroid cancer? ([Oncology](oncology.md))
- Do these photos show more than mild retinopathy in an adult with diabetes never told of eye disease? ([Ophthalmology](ophthalmology.md))
- Start levothyroxine before confirming tests return in a newborn with an abnormal thyroid screen? ([Pediatrics and newborn care](pediatrics-and-newborn-care.md))
- Add an SGLT2 inhibitor or a GLP-1 drug for heart or kidney protection regardless of A1c? ([Primary care and prevention](primary-care-and-prevention.md))
- Offer a glucose sensor to an adult with type 2 diabetes who does not use insulin? ([Primary care and prevention](primary-care-and-prevention.md))
- Order a bone density scan before age 65 in a postmenopausal woman? ([Primary care and prevention](primary-care-and-prevention.md))
- Start a GLP-1 weight loss drug, or refer for bariatric surgery? ([Primary care and prevention](primary-care-and-prevention.md))
- Start a bone drug for low bone density that is not yet osteoporosis? ([Primary care and prevention](primary-care-and-prevention.md))
- Start levothyroxine when a mildly raised TSH is confirmed on repeat with normal thyroid hormone? ([Primary care and prevention](primary-care-and-prevention.md))
- Test for primary aldosteronism or another secondary cause of hypertension? ([Primary care and prevention](primary-care-and-prevention.md))
- Watch, investigate or treat a low TSH with normal thyroid hormone levels? ([Primary care and prevention](primary-care-and-prevention.md))
