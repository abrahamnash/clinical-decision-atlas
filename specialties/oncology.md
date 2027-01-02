# Oncology

[← Infectious disease](infectious-disease.md) · [All specialties](README.md) · [Dermatology →](dermatology.md)

[Studies, code and data for this specialty](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/landscape/specialties/oncology.md)

**359 decisions across 65 clinical problems.** Open a problem to see its decisions, in order of care.

■ AI acts, a clinician checks samples: 1 · ● AI recommends, the clinician decides: 157 · ▲ AI informs, the clinician decides: 201

AI might help with 347 of these. The other 12 rest on human judgment.

> **Research only. No clinician has reviewed it. Never use it for patient care.** AI wrote it. Each decision says how far it has been checked.

<details>
<summary><b>Adolescent and young adult cancer</b> (1)</summary>

**Send a 15 to 30-year-old with a childhood-type cancer to a pediatric or an adult center?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pediatric cancer center / Adult center with a young adult program / Adult center using the pediatric protocol
- *It depends on:* cancer type, age, open trials at each center, fertility needs, insurance and travel, support at home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: adolescent and young adult oncology
- <sub>`oncolo-068`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Advanced bladder cancer</b> (3)</summary>

**Which first treatment for metastatic or unresectable urothelial cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Enfortumab vedotin plus pembrolizumab / Gemcitabine and cisplatin plus nivolumab / Platinum then avelumab maintenance / Supportive care or immunotherapy alone
- *It depends on:* performance status, nerve damage, diabetes control, kidney function and hearing, autoimmune disease or transplant, cornea or skin disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: bladder cancer; FDA: enfortumab vedotin label
- <sub>`oncolo-069`, checked by an AI acting as a specialist</sub>

**Which treatment when urothelial cancer grows after enfortumab vedotin plus pembrolizumab?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Platinum chemotherapy / Erdafitinib / Trastuzumab deruxtecan / Supportive care alone
- *It depends on:* FGFR3 gene result, HER2 stain, earlier platinum, kidney function, eye disease and phosphate, performance status
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: bladder cancer; FDA: erdafitinib and trastuzumab deruxtecan labels
- <sub>`oncolo-070`, checked by an AI acting as a specialist</sub>

**Hold, reduce or stop enfortumab vedotin for high glucose, rash or nerve damage?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue with treatment of the side effect / Hold then restart at a lower dose / Stop permanently / Hold and admit tonight
- *It depends on:* glucose and ketones, known diabetes, blistering or mouth sores, fever, grade of numbness or weakness, tumor response
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: enfortumab vedotin label
- <sub>`oncolo-071`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Advanced cancer</b> (13)</summary>

**How soon to see a new cancer referral: today, this week or as a routine visit?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Same-day review or admission / Visit within a week / Routine visit with missing tests ordered first
- *It depends on:* likely cancer and speed of growth, airway, spinal cord or bleeding threat, calcium and kidney tests, tissue result ready, scans done, pain and weight loss
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`oncolo-307`, draft</sub>

**Biopsy the first suspected metastasis or treat on scan appearances alone?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Biopsy / Treat as metastatic / Short-interval repeat scan
- *It depends on:* time since first cancer, second cancer possible, biopsy risk, receptor change possible, scan pattern
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: breast cancer; ASCO: biomarkers in metastatic breast cancer
- <sub>`oncolo-001`, checked by an AI acting as a specialist</sub>

**Is expected survival long enough to join an early-phase drug trial?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Join the early-phase trial / Another standard treatment / Symptom-focused care without a trial
- *It depends on:* albumin, LDH, number of metastatic sites, performance status, hemoglobin, patient goals, travel burden
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* Local policy
- *Documents:* [Validation of the Royal Marsden Hospital prognostic score in patients treated in the Phase I…](https://doi.org/10.1002/cncr.26413) (2012)
- <sub>`oncolo-298`, draft</sub>

**Is death within 30 days likely enough to leave out today's cancer treatment?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Treat as planned / Delay and reassess within days / Leave out treatment and start hospice or palliative care
- *It depends on:* blood test trend including albumin and LDH, weight loss, performance status trend, recent hospital stays, tumor likely to respond fast, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: palliative care
- *Documents:* [Dynamic Risk Prediction of 30-Day Mortality in Patients With Advanced Lung Cancer: Comparing…](https://doi.org/10.1200/CCI.22.00054) (2022)
- <sub>`oncolo-299`, draft</sub>

**Raise life expectancy now with a patient who has not asked about it?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Ask how much the person wants to know / Share best, worst and likely time frames / Hold off and return to it at the next visit
- *It depends on:* recent scan change, choices that depend on time left, signals of wanting or avoiding facts, family present, language and culture, plans such as travel
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASCO: patient-clinician communication
- <sub>`oncolo-357`, draft</sub>

**Give more chemotherapy to someone who now spends over half the day in bed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat the reversible cause and reassess / Gentle or targeted drug / Full chemotherapy for a highly sensitive tumor / Comfort-focused care
- *It depends on:* cause of decline, tumor likely to shrink fast, treatment not yet tried, organ function, patient goals, pace of decline
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: palliative care; NCCN: palliative care
- *Documents:* [Palliative Care for Patients With Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco.24.00542) (2024)
- <sub>`oncolo-072`, checked by an AI acting as a specialist</sub>

**Use a gene-matched drug now or finish standard treatment first for a rare gene change?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Gene-matched drug now / Standard treatment first / Join a trial / Confirm the result with a second test
- *It depends on:* gene change and strength of evidence, approved for any tumor or off label, standard options left, organ threat, trial open, insurance cover
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: somatic genomic testing in metastatic or advanced cancer; FDA: tumor-agnostic drug labels
- <sub>`oncolo-073`, checked by an AI acting as a specialist</sub>

**Enroll, retest or exclude when one result just misses the trial's entry rules?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Repeat the test within the window / Ask the study sponsor to clarify the rule / Record a screen failure and start standard treatment
- *It depends on:* which rule was missed, retest allowed, days left in the window, washout dates, cancer growth speed, standard option available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: cancer trial eligibility criteria
- <sub>`oncolo-355`, draft</sub>

**Give this cancer drug at home, at a nearby clinic or at the cancer center?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cancer center / Nearby clinic under the cancer team / Home by a trained nurse
- *It depends on:* reaction risk of the drug, doses already tolerated, caregiver and phone at home, travel burden, trained nurse available, insurer rules
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO/ONS: antineoplastic therapy administration safety
- *Documents:* [Antineoplastic Therapy Administration Safety Standards for Adult and Pediatric Oncology:…](https://doi.org/10.1200/op.24.00216) (2024)
- <sub>`oncolo-316`, draft</sub>

**Keep going with immunotherapy when the first scan shows growth but the patient feels better?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Continue and rescan early / Biopsy a growing lesion / Switch treatment
- *It depends on:* size of change, new lesions, symptoms, performance status, tumor markers, organ threat
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: cutaneous melanoma; NCCN: non-small cell lung cancer
- <sub>`oncolo-002`, checked by an AI acting as a specialist</sub>

**When should the first scan follow the start of a new drug for advanced cancer?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* About two months / About three months / Earlier because of new symptoms
- *It depends on:* drug type and usual speed of response, symptoms, tumor marker trend, harm if growth is missed, scan used at the start, trial schedule
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`oncolo-356`, draft</sub>

**Refer for a clinical trial when standard treatment stops working, or take another path?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer for a matched trial / Next standard treatment / Repeat gene testing first / Symptom care without more cancer drugs
- *It depends on:* cancer type, gene results, prior treatments, performance status, organ function, brain metastases, distance willing to travel
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: palliative care
- *Documents:* [Palliative Care for Patients With Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco.24.00542) (2024)
- <sub>`oncolo-003`, checked by an AI acting as a specialist</sub>

**Stop cancer treatment and move to hospice care?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Another line of treatment / Palliative care alongside treatment / Hospice referral
- *It depends on:* patient goals, performance status trend, chance of benefit from next treatment, symptom burden, family support
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASCO: palliative care; CMS: Medicare hospice benefit
- *Documents:* [Palliative Care for Patients With Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco.24.00542) (2024)
- <sub>`oncolo-004`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Advanced cervical cancer</b> (4)</summary>

**Add immunotherapy or induction chemotherapy to chemoradiation for locally advanced cervical cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Chemoradiation plus pembrolizumab / Short induction chemotherapy then chemoradiation / Chemoradiation alone
- *It depends on:* stage and nodes involved, kidney function, autoimmune disease, anemia, fitness, delay to radiation start
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: pembrolizumab label; NCCN: cervical cancer
- *Documents:* [Embracing and implementing the WHO cervical cancer elimination campaign goals: A consensus…](https://doi.org/10.1016/j.ygyno.2025.08.007) (2025)
- *Also faced in:* [Obstetrics and gynecology](obstetrics-and-gynecology.md)
- <sub>`oncolo-074`, checked by an AI acting as a specialist</sub>

**Which first drugs for metastatic or recurrent cervical cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Platinum and paclitaxel plus pembrolizumab and bevacizumab / Same without bevacizumab / Platinum and paclitaxel plus bevacizumab / Comfort-focused care
- *It depends on:* PD-L1 score, prior pelvic radiation and fistula risk, prior cisplatin, kidney function, autoimmune disease, bleeding
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: pembrolizumab label; NCCN: cervical cancer
- *Documents:* [Embracing and implementing the WHO cervical cancer elimination campaign goals: A consensus…](https://doi.org/10.1016/j.ygyno.2025.08.007) (2025)
- <sub>`oncolo-075`, checked by an AI acting as a specialist</sub>

**Which second drug when cervical cancer grows after chemotherapy and immunotherapy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Tisotumab vedotin / Trastuzumab deruxtecan if HER2 strongly positive / Single-agent chemotherapy / Comfort-focused care
- *It depends on:* HER2 stain level, eye surface disease, nerve damage, bleeding, lung disease, performance status
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: tisotumab vedotin label; NCCN: cervical cancer
- *Documents:* [Embracing and implementing the WHO cervical cancer elimination campaign goals: A consensus…](https://doi.org/10.1016/j.ygyno.2025.08.007) (2025)
- *Also faced in:* [Obstetrics and gynecology](obstetrics-and-gynecology.md)
- <sub>`oncolo-076`, checked by an AI acting as a specialist</sub>

**Which boost when standard brachytherapy cannot be placed for cervical cancer?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Needle-based brachytherapy / Transfer to an expert center within days / External beam boost / Hysterectomy after radiation
- *It depends on:* tumor size and shape after external radiation, blocked canal, anesthesia risk, total treatment days so far, distance to an expert center
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ABS: cervical cancer; ASTRO: radiation for cervical cancer
- <sub>`oncolo-077`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Advanced thyroid and adrenal cancer</b> (4)</summary>

**Give mitotane after surgery for adrenal cortical cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Observation / Mitotane / Mitotane plus platinum chemotherapy / Mitotane plus radiation to the tumor bed
- *It depends on:* Ki-67, tumor stage, margins or rupture, cortisol excess, pregnancy plans, drug interactions, ability to have level checks
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: neuroendocrine and adrenal tumors
- <sub>`oncolo-078`, checked by an AI acting as a specialist</sub>

**Start a drug or watch slow-growing advanced thyroid cancer that radioiodine cannot treat?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch with scans / Gene-matched drug / Multi-target pill / Treat one growing site
- *It depends on:* follicular or medullary type, growth rate or marker doubling time, symptoms or airway threat, RET, BRAF and NTRK results, blood pressure and bleeding risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: systemic treatment of thyroid cancer; ATA: differentiated thyroid cancer
- *Documents:* [Systemic Treatment of Thyroid Cancer: ASCO Guideline](https://doi.org/10.1200/jco-26-00235) (2026)
- *Also faced in:* [Endocrinology and diabetes](endocrinology-and-diabetes.md)
- <sub>`oncolo-079`, checked by an AI acting as a specialist</sub>

**Which treatment for metastatic pheochromocytoma or paraganglioma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with scans and blood pressure drugs / Belzutifan / Radioligand treatment / Chemotherapy or sunitinib
- *It depends on:* growth rate, hormone symptoms and blood pressure control, receptor PET uptake, SDHB variant, hemoglobin and oxygen level, pregnancy possible
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: belzutifan label; NCCN: neuroendocrine and adrenal tumors
- *Documents:* [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026); [The North American Neuroendocrine Tumor Society Consensus Guidelines for Surveillance and…](https://doi.org/10.1097/mpa.0000000000001792) (2021); [FDA approves belzutifan for pheochromocytoma or paraganglioma](https://www.fda.gov/drugs/resources-information-approved-drugs/fda-approves-belzutifan-pheochromocytoma-or-paraganglioma) (2025)
- *Also faced in:* [Endocrinology and diabetes](endocrinology-and-diabetes.md)
- <sub>`oncolo-080`, checked by an AI acting as a specialist</sub>

**Which treatment to start first when a fast-growing neck mass is likely anaplastic thyroid cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* BRAF and MEK inhibitors / Surgery then chemoradiation / Chemoradiation or chemotherapy with immunotherapy / Comfort-focused care
- *It depends on:* noisy breathing or swallowing trouble, rapid BRAF result, whether surgery can clear it, distant spread, performance status, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: systemic treatment of thyroid cancer; ATA: anaplastic thyroid cancer
- *Documents:* [Systemic Treatment of Thyroid Cancer: ASCO Guideline](https://doi.org/10.1200/jco-26-00235) (2026); [2021 American Thyroid Association Guidelines for Management of Patients with Anaplastic…](https://doi.org/10.1089/thy.2020.0944) (2021)
- *Also faced in:* [Endocrinology and diabetes](endocrinology-and-diabetes.md)
- <sub>`oncolo-081`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Anal cancer</b> (2)</summary>

**Which chemotherapy to give with radiation for localized anal cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Mitomycin plus fluoropyrimidine / Cisplatin plus fluoropyrimidine / Radiation alone
- *It depends on:* HIV with low CD4 count or other immunosuppression, blood counts, kidney function, hearing loss or nerve damage, frailty, tumor size and nodes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: systemic therapy for anal cancer; ASTRO: radiation therapy for anal cancer
- *Documents:* [Systemic Therapy for Stage I-III Anal Squamous Cell Carcinoma: ASCO Guideline](https://doi.org/10.1200/jco-24-02120) (2025); [Radiation Therapy for Anal Squamous Cell Carcinoma: An ASTRO Clinical Practice Guideline](https://doi.org/10.1016/j.prro.2025.02.001) (2025)
- <sub>`oncolo-082`, checked by an AI acting as a specialist</sub>

**Which first drug treatment for metastatic or unresectable relapsed anal cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Carboplatin and paclitaxel plus retifanlimab / Carboplatin and paclitaxel alone / Immunotherapy alone / Supportive care
- *It depends on:* performance status, HIV control, autoimmune disease or transplant, nerve damage, earlier platinum, tumor symptoms
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: retifanlimab label; NCCN: anal carcinoma
- *Documents:* [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026)
- <sub>`oncolo-083`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Biliary cancer</b> (3)</summary>

**Which first treatment for advanced biliary cancer once the bile duct is drained?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Gemcitabine and cisplatin plus immunotherapy / Chemotherapy without immunotherapy / Immunotherapy alone / Supportive care
- *It depends on:* bilirubin and infection, performance status, kidney function, mismatch repair status, autoimmune disease or transplant, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: advanced biliary tract cancer; NCCN: biliary tract cancers
- *Documents:* [Treatment of Advanced Biliary Tract Cancer: ASCO Living Guideline, Version 2026.1.0](https://doi.org/10.1200/jco-26-02462) (2026)
- <sub>`oncolo-085`, checked by an AI acting as a specialist</sub>

**Which second-line treatment for advanced biliary cancer after gemcitabine and cisplatin?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Gene-matched or HER2-directed drug / Immunotherapy if mismatch repair-deficient and not yet used / Fluorouracil plus oxaliplatin / Symptom control alone
- *It depends on:* broad gene panel results including FGFR2 and IDH1, HER2 stain, mismatch repair status, earlier immunotherapy, performance status, bilirubin and drainage, nerve damage
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: advanced biliary tract cancer; FDA: lirafugratinib, zenocutuzumab and zanidatamab labels
- *Documents:* [Treatment of Advanced Biliary Tract Cancer: ASCO Living Guideline, Version 2026.1.0](https://doi.org/10.1200/jco-26-02462) (2026); [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026)
- <sub>`oncolo-086`, checked by an AI acting as a specialist</sub>

**Which treatment after complete removal of a bile duct or gallbladder cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Capecitabine / Capecitabine plus chemoradiation / Observation
- *It depends on:* margin status, positive nodes, tumor site, liver function, recovery from surgery, DPYD gene result
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: adjuvant therapy for biliary tract cancer; NCCN: biliary tract cancers
- *Documents:* [Adjuvant Therapy for Resected Biliary Tract Cancer: ASCO Clinical Practice Guideline](https://doi.org/10.1200/jco.18.02178) (2019)
- <sub>`oncolo-087`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Bone metastases</b> (4)</summary>

**Which bone-strengthening drug for bone metastases, and how often?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Zoledronic acid every three months / Monthly denosumab / Pamidronate / No bone drug for now
- *It depends on:* kidney function, calcium and vitamin D, tumor type, dental health, travel burden, life expectancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: bone-modifying agents in metastatic breast cancer; FDA: denosumab label
- <sub>`oncolo-088`, checked by an AI acting as a specialist</sub>

**Give one radiation treatment or a longer course for a painful bone metastasis?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Single treatment / Multiple treatments / Stereotactic radiation / Pain drugs without radiation when life is very short
- *It depends on:* life expectancy, fracture or cord risk needing surgery first, prior radiation to site, travel burden, soft tissue mass, fitness
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASTRO: palliative radiation for bone metastases
- *Documents:* [External Beam Radiation Therapy for Palliation of Symptomatic Bone Metastases: An ASTRO…](https://doi.org/10.1016/j.prro.2024.04.018) (2024)
- <sub>`oncolo-005`, checked by an AI acting as a specialist</sub>

**Radiate a painful bone metastasis again when pain returns after the first course?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat conventional radiation / Stereotactic radiation / Surgery or cement / Pain drugs or bone-seeking radioactive drug
- *It depends on:* relief from first course, weeks since treatment, earlier dose near spinal cord, fracture risk or instability, life expectancy, other causes of pain
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASTRO: palliative radiation for bone metastases
- *Documents:* [External Beam Radiation Therapy for Palliation of Symptomatic Bone Metastases: An ASTRO…](https://doi.org/10.1016/j.prro.2024.04.018) (2024)
- <sub>`oncolo-089`, checked by an AI acting as a specialist</sub>

**Stop, space out or continue the bone drug after two years of treatment?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue / Space the doses out / Stop a bisphosphonate / Stop denosumab with a bisphosphonate to follow
- *It depends on:* bone disease active or quiet, denosumab or bisphosphonate, jaw bone or tooth problems, thigh pain, kidney trend, spine fracture risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: bone-modifying agents in metastatic breast cancer; FDA: denosumab label
- <sub>`oncolo-090`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Brain metastases</b> (6)</summary>

**Scan the brain in HER2-positive or triple-negative metastatic breast cancer without brain symptoms?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Scan only if symptoms appear / One brain MRI now / Brain MRI at set intervals
- *It depends on:* receptor subtype, lung or liver spread, subtle headache or balance change, whether a finding would change drugs, trial entry, access to radiosurgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: advanced HER2-positive breast cancer and brain metastases; NCCN: central nervous system cancers
- *Documents:* [Management of Advanced Human Epidermal Growth Factor Receptor 2-Positive Breast Cancer and…](https://doi.org/10.1200/jco.22.00520) (2022)
- <sub>`oncolo-309`, draft</sub>

**Is a growing spot in a previously radiated brain area tumor regrowth or radiation damage?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Repeat MRI soon / Advanced MRI or PET / Surgical biopsy / Steroid trial
- *It depends on:* months since radiation, dose and volume, perfusion MRI, symptoms, immunotherapy use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: central nervous system cancers; ACR: Appropriateness Criteria on brain tumors
- *Documents:* [ACR Appropriateness Criteria® Brain Tumors](https://doi.org/10.1016/j.jacr.2025.02.036) (2025)
- <sub>`oncolo-006`, checked by an AI acting as a specialist</sub>

**Leave out brain radiation in a very unwell person with brain metastases?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroids and palliative care without radiation / Short whole-brain radiation for symptoms / Radiosurgery to the lesion causing symptoms / Brain-active drug
- *It depends on:* performance status, symptoms from the metastases, cancer control elsewhere, brain-active drug available, expected survival, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO/SNO/ASTRO: treatment of brain metastases; ASTRO: radiation for brain metastases
- *Documents:* [Treatment for Brain Metastases: ASCO-SNO-ASTRO Guideline](https://doi.org/10.1200/jco.21.02314) (2022); [Radiation Therapy for Brain Metastases: An ASTRO Clinical Practice Guideline](https://doi.org/10.1016/j.prro.2022.02.003) (2022)
- <sub>`oncolo-091`, checked by an AI acting as a specialist</sub>

**Use focused radiation, whole-brain radiation, or a brain-active drug for new brain metastases?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stereotactic radiosurgery / Whole-brain radiation / Drug first with close MRI / Surgery
- *It depends on:* number and volume of lesions, symptoms, targetable gene change, disease elsewhere, performance status
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASTRO: radiation for brain metastases; ASCO/SNO/ASTRO: treatment of brain metastases
- *Documents:* [Treatment for Brain Metastases: ASCO-SNO-ASTRO Guideline](https://doi.org/10.1200/jco.21.02314) (2022); [Radiation Therapy for Brain Metastases: An ASTRO Clinical Practice Guideline](https://doi.org/10.1016/j.prro.2022.02.003) (2022)
- <sub>`oncolo-007`, checked by an AI acting as a specialist</sub>

**Which treatment for cancer that has spread to the lining of the brain and spine?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Brain-active systemic drug or drug into the spinal fluid / Radiation to symptomatic sites / Proton radiation to brain and spine / Comfort-focused care
- *It depends on:* performance status, driver gene or HER2 result, disease control elsewhere, bulky or nerve-root sites, blocked spinal fluid flow, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: central nervous system cancers
- <sub>`oncolo-092`, checked by an AI acting as a specialist</sub>

**Add memory protection when whole-brain radiation is needed?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hippocampus-sparing radiation plus memantine / Standard radiation plus memantine / Standard radiation alone
- *It depends on:* expected survival, metastases near the hippocampus, spread to brain lining, kidney function, baseline memory, urgency of starting
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO/SNO/ASTRO: treatment of brain metastases; ASTRO: radiation for brain metastases
- *Documents:* [Treatment for Brain Metastases: ASCO-SNO-ASTRO Guideline](https://doi.org/10.1200/jco.21.02314) (2022); [Radiation Therapy for Brain Metastases: An ASTRO Clinical Practice Guideline](https://doi.org/10.1016/j.prro.2022.02.003) (2022)
- <sub>`oncolo-093`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Brain tumors</b> (9)</summary>

**Is a brighter MRI spot soon after glioblastoma chemoradiation true growth or a treatment effect?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Continue temozolomide and repeat MRI early / Add perfusion MRI or PET / Operate for tissue and relief / Change treatment
- *It depends on:* weeks since radiation ended, inside or outside the radiated area, MGMT methylation, new symptoms, steroid dose, perfusion MRI
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on brain tumors; NCCN: central nervous system cancers
- *Documents:* [ACR Appropriateness Criteria® Brain Tumors](https://doi.org/10.1016/j.jacr.2025.02.036) (2025)
- <sub>`oncolo-310`, draft</sub>

**Give radiation or watch after surgery for a grade 2 meningioma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* MRI follow-up / Radiation to the tumor bed / Radiosurgery to remaining tumor / Second operation
- *It depends on:* extent of removal, brain invasion, gene or methylation risk group, closeness to optic nerves, age, regrowth rate
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: central nervous system cancers
- <sub>`oncolo-094`, checked by an AI acting as a specialist</sub>

**Treat glioblastoma in an older or frail adult with short-course radiation, temozolomide, or both?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Short-course radiation plus temozolomide / Short-course radiation alone / Temozolomide alone / Supportive care
- *It depends on:* age, performance status, MGMT methylation, extent of resection, cognition, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASTRO: radiation therapy for glioblastoma; ASCO/SNO: glioblastoma and other diffuse gliomas in adults
- *Documents:* [Therapy for Diffuse Astrocytic and Oligodendroglial Tumors in Adults: ASCO-SNO Guideline](https://doi.org/10.1200/jco.21.02036) (2022); [Radiation Therapy for WHO Grade 4 Adult-Type Diffuse Glioma: An ASTRO Clinical Practice…](https://doi.org/10.1016/j.prro.2025.05.014) (2025)
- <sub>`oncolo-053`, checked by an AI acting as a specialist</sub>

**Which drug plan with radiation for a fit adult under 70 with new glioblastoma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Temozolomide with and after radiation / Temozolomide plus lomustine if MGMT-methylated / Radiation with a trial drug if MGMT-unmethylated
- *It depends on:* MGMT methylation, performance status, extent of removal, blood counts, IDH result, trial access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO/SNO: diffuse gliomas in adults; ASTRO: radiation for grade 4 diffuse glioma
- *Documents:* [Therapy for Diffuse Astrocytic and Oligodendroglial Tumors in Adults: ASCO-SNO Guideline](https://doi.org/10.1200/jco.21.02036) (2022); [Radiation Therapy for WHO Grade 4 Adult-Type Diffuse Glioma: An ASTRO Clinical Practice…](https://doi.org/10.1016/j.prro.2025.05.014) (2025)
- <sub>`oncolo-095`, checked by an AI acting as a specialist</sub>

**Which treatment after surgery for an IDH-mutant oligodendroglioma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Radiation then three-drug chemotherapy (PCV) / Radiation then temozolomide / Vorasidenib first if grade 2 / MRI follow-up if low risk
- *It depends on:* tumor grade, tumor left behind, age, seizures or deficits, blood counts and liver tests, concern about memory
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO/SNO: diffuse gliomas in adults; FDA: vorasidenib label
- *Documents:* [Therapy for Diffuse Astrocytic and Oligodendroglial Tumors in Adults: ASCO-SNO Guideline](https://doi.org/10.1200/jco.21.02036) (2022)
- <sub>`oncolo-096`, checked by an AI acting as a specialist</sub>

**Which treatment for brain swelling from radiation damage after radiosurgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with MRI if no symptoms / Short steroid course / Bevacizumab / Surgery or laser treatment
- *It depends on:* symptoms, response to steroids, size and mass effect, doubt about live tumor, bleeding or clot risk, immunotherapy use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: central nervous system cancers
- <sub>`oncolo-097`, checked by an AI acting as a specialist</sub>

**Which treatment for returning glioblastoma in a person well enough for more?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat surgery / Repeat radiation, with or without bevacizumab / Lomustine or bevacizumab / Comfort-focused care
- *It depends on:* performance status, size and site of regrowth, months since radiation, steroid need, MGMT methylation, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASTRO: radiation for grade 4 diffuse glioma; NCCN: central nervous system cancers
- *Documents:* [Radiation Therapy for WHO Grade 4 Adult-Type Diffuse Glioma: An ASTRO Clinical Practice…](https://doi.org/10.1016/j.prro.2025.05.014) (2025)
- <sub>`oncolo-098`, checked by an AI acting as a specialist</sub>

**Add tumor-treating electric fields to temozolomide after radiation for glioblastoma?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add the device / Temozolomide alone / Try the device and stop if burdensome
- *It depends on:* willingness to wear the device most of the day, scalp condition, help at home, implanted electronic device, growth on MRI, cost and coverage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO/SNO: diffuse gliomas in adults; ASTRO: radiation for grade 4 diffuse glioma
- *Documents:* [Therapy for Diffuse Astrocytic and Oligodendroglial Tumors in Adults: ASCO-SNO Guideline](https://doi.org/10.1200/jco.21.02036) (2022); [Radiation Therapy for WHO Grade 4 Adult-Type Diffuse Glioma: An ASTRO Clinical Practice…](https://doi.org/10.1016/j.prro.2025.05.014) (2025)
- <sub>`oncolo-099`, checked by an AI acting as a specialist</sub>

**Taper, continue or raise dexamethasone during brain tumor treatment?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Taper to the lowest effective dose / Continue with infection and stomach protection / Raise the dose and rescan / Add bevacizumab to spare steroid
- *It depends on:* new headache or weakness, swelling on scan, weeks on steroid, muscle weakness or high sugar, planned immunotherapy, adrenal suppression
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: central nervous system cancers
- <sub>`oncolo-100`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Breast cancer</b> (19)</summary>

**Add yearly breast MRI to screening mammography?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Mammography alone / Add yearly MRI / Contrast mammography or ultrasound if MRI is not possible / Refer for formal risk assessment
- *It depends on:* modelled risk, BRCA or other gene variant, prior chest radiation, breast density, age
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACR: breast cancer screening in women at higher-than-average risk; NCCN: breast cancer screening and diagnosis
- *Documents:* [ACR Appropriateness Criteria® Female Breast Cancer Screening: 2025 Update](https://doi.org/10.1016/j.jacr.2025.08.044) (2025); [ACR Appropriateness Criteria® Supplemental Breast Cancer Screening Based on Breast Density:…](https://doi.org/10.1016/j.jacr.2025.02.023) (2025)
- <sub>`oncolo-009`, checked by an AI acting as a specialist</sub>

**Offer a preventive drug to a high-risk woman who has never had breast cancer?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Tamoxifen, or raloxifene after menopause / Aromatase inhibitor after menopause / Low-dose tamoxifen for atypia or in-situ disease / No drug, with imaging
- *It depends on:* estimated 5-year risk, abnormal cells on biopsy, menopausal status, clot history, bone density, uterus in place
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* USPSTF: medication use to reduce risk of breast cancer; ASCO: breast cancer risk reduction
- <sub>`oncolo-008`, checked by an AI acting as a specialist</sub>

**Offer inherited gene testing to a person newly diagnosed with breast cancer?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Offer multigene panel / Test BRCA1 and BRCA2 only / No testing now
- *It depends on:* age at diagnosis, tumor type, family history, ancestry, whether result changes surgery or drugs
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASCO/SSO: germline testing in breast cancer; NCCN: genetic/familial high-risk assessment
- *Documents:* [Germline Testing in Patients With Breast Cancer: ASCO-Society of Surgical Oncology Guideline](https://doi.org/10.1200/jco.23.02225) (2024)
- <sub>`oncolo-010`, checked by an AI acting as a specialist</sub>

**Is the risk of distant spread low enough to leave out chemotherapy in hormone-positive early breast cancer?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Hormone therapy alone / Add chemotherapy / Add ovarian suppression without chemotherapy
- *It depends on:* gene recurrence score, node count, tumor size and grade, menopausal status, age, digital pathology risk score
- *AI:* ▲ informs. Today: authorized product, such as ArteraAI Breast
- *Guidance to check:* ASCO: biomarkers for adjuvant therapy in early breast cancer; NCCN: breast cancer
- *Documents:* [Biomarkers for Adjuvant Endocrine and Chemotherapy in Early-Stage Breast Cancer: ASCO…](https://doi.org/10.1200/jco.22.00069) (2022); [ArteraAI Breast, 510(k) K254115](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfPMN/pmn.cfm?ID=K254115) (2026)
- *Also faced in:* [Pathology and laboratory](pathology-and-laboratory.md)
- <sub>`oncolo-054`, checked by an AI acting as a specialist</sub>

**Is a very small node-negative HER2-positive or triple-negative breast cancer risky enough for chemotherapy?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No chemotherapy / Paclitaxel plus trastuzumab if HER2-positive / Short chemotherapy if triple-negative
- *It depends on:* exact tumor size, grade, HER2 and hormone receptor status, age, heart function, other illness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: breast cancer
- <sub>`oncolo-302`, draft</sub>

**Add a CDK4/6 inhibitor to hormone therapy after surgery for early breast cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hormone therapy alone / Add abemaciclib / Add ribociclib / Olaparib first if BRCA altered
- *It depends on:* node count, grade and tumor size, BRCA status, menopausal status, liver and heart rhythm risk, clot history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: hormone receptor-positive early breast cancer; FDA: abemaciclib and ribociclib labeling
- *Documents:* [Medical Therapy for Hormone Receptor-Positive, Human Epidermal Growth Factor Receptor…](https://doi.org/10.1200/jco-26-02034) (2026)
- <sub>`oncolo-013`, checked by an AI acting as a specialist</sub>

**Add a bisphosphonate after menopause to lower the risk of breast cancer returning?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Intravenous zoledronic acid / Oral bisphosphonate / No bone drug
- *It depends on:* recurrence risk, bone density, eGFR, dental state, vitamin D and calcium, natural or drug-induced menopause
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO/OH (CCO): adjuvant bone-modifying agents in breast cancer
- *Documents:* [Use of Adjuvant Bisphosphonates and Other Bone-Modifying Agents in Breast Cancer: ASCO-OH…](https://doi.org/10.1200/jco.21.02647) (2022)
- <sub>`oncolo-101`, checked by an AI acting as a specialist</sub>

**Add a year of olaparib for a BRCA carrier with high-risk hormone-positive early breast cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Olaparib plus hormone therapy / CDK4/6 inhibitor plus hormone therapy / Olaparib first then CDK4/6 inhibitor / Hormone therapy alone
- *It depends on:* BRCA result, nodes and residual disease, grade, blood counts, CDK4/6 inhibitor also possible, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: hormone receptor-positive early breast cancer; FDA: olaparib label
- *Documents:* [Medical Therapy for Hormone Receptor-Positive, Human Epidermal Growth Factor Receptor…](https://doi.org/10.1200/jco-26-02034) (2026)
- <sub>`oncolo-102`, checked by an AI acting as a specialist</sub>

**Add ovarian suppression to hormone therapy for early breast cancer before menopause?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Tamoxifen alone / Ovarian suppression plus aromatase inhibitor / Ovarian suppression plus tamoxifen / Removal of ovaries plus aromatase inhibitor
- *It depends on:* age, chemotherapy given, node status and grade, recurrence score, bone density, mood and hot flashes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: hormone receptor-positive early breast cancer; NCCN: breast cancer
- *Documents:* [Medical Therapy for Hormone Receptor-Positive, Human Epidermal Growth Factor Receptor…](https://doi.org/10.1200/jco-26-02034) (2026)
- <sub>`oncolo-103`, checked by an AI acting as a specialist</sub>

**Give drug treatment before surgery for HER2-positive or triple-negative breast cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drug treatment first / Surgery first / Biopsy node then decide
- *It depends on:* tumor size, node status, receptor subtype, breast conservation wish, heart function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: neoadjuvant therapy for breast cancer; NCCN: breast cancer
- *Documents:* [Use of Immune Checkpoint Inhibitor Pembrolizumab in the Treatment of High-Risk, Early-Stage…](https://doi.org/10.1200/jco.22.00503) (2022)
- <sub>`oncolo-011`, checked by an AI acting as a specialist</sub>

**Give or leave out radiation after lumpectomy for in-situ duct cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Whole breast radiation / Partial breast radiation / No radiation with yearly mammograms
- *It depends on:* grade and cell death, size, margin width, age, found by symptom or screening, tissue recurrence score
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASTRO: partial breast irradiation; Ontario Health: ductal carcinoma in situ
- *Documents:* [Partial Breast Irradiation for Patients With Early-Stage Invasive Breast Cancer or Ductal…](https://doi.org/10.1016/j.prro.2023.11.001) (2024); [Management of Ductal Carcinoma In Situ: An Ontario Health (Cancer Care Ontario) Clinical…](https://doi.org/10.3390/curroncol31120569) (2024)
- <sub>`oncolo-104`, checked by an AI acting as a specialist</sub>

**Leave out chest wall and node radiation when preoperative drugs cleared the armpit nodes?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Chest wall and node radiation / Node radiation with whole breast radiation after lumpectomy / No node radiation
- *It depends on:* tumor and node stage before treatment, nodes left at surgery, receptor subtype, age, mastectomy or lumpectomy, breast reconstruction
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASTRO/ASCO/SSO: postmastectomy radiation therapy
- *Documents:* [Postmastectomy Radiation Therapy: An ASTRO-ASCO-SSO Clinical Practice Guideline](https://doi.org/10.1200/jco-25-01747) (2025)
- <sub>`oncolo-105`, checked by an AI acting as a specialist</sub>

**Skip radiation after lumpectomy in an older woman with small hormone-positive breast cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hormone therapy without radiation / Partial breast radiation / Whole breast radiation / Radiation without hormone therapy
- *It depends on:* age, tumor size and grade, margins, node status, willingness to take hormone therapy, life expectancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: breast cancer; ASTRO: partial breast irradiation
- *Documents:* [Partial Breast Irradiation for Patients With Early-Stage Invasive Breast Cancer or Ductal…](https://doi.org/10.1016/j.prro.2023.11.001) (2024)
- <sub>`oncolo-012`, checked by an AI acting as a specialist</sub>

**Which drug when HER2-positive cancer remains in the breast after preoperative treatment?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Trastuzumab deruxtecan / Trastuzumab emtansine / Trastuzumab with or without pertuzumab
- *It depends on:* amount of cancer left, node status before and after treatment, lung disease, ejection fraction, nerve damage and platelets, HER2 result on the residual tumor
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: fam-trastuzumab deruxtecan label; NCCN: breast cancer
- *Documents:* [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026)
- <sub>`oncolo-106`, checked by an AI acting as a specialist</sub>

**Which drug when triple-negative cancer remains after preoperative chemotherapy and immunotherapy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Finish pembrolizumab alone / Pembrolizumab plus capecitabine / Olaparib with or without pembrolizumab if BRCA altered / Capecitabine alone
- *It depends on:* amount of cancer left, BRCA status, immune side effects so far, DPYD gene result, kidney function, blood counts
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: adjuvant chemotherapy and targeted therapy for early breast cancer; NCCN: breast cancer
- *Documents:* [Use of Immune Checkpoint Inhibitor Pembrolizumab in the Treatment of High-Risk, Early-Stage…](https://doi.org/10.1200/jco.22.00503) (2022)
- <sub>`oncolo-107`, checked by an AI acting as a specialist</sub>

**Which hormone drug to start after surgery for early hormone-positive breast cancer after menopause?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Aromatase inhibitor / Giredestrant / Tamoxifen
- *It depends on:* recurrence risk, bone density, clot history, joint pain, CDK4/6 inhibitor planned, insurance cover
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: hormone receptor-positive early breast cancer; FDA: giredestrant label
- *Documents:* [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026); [FDA approves giredestrant for adjuvant treatment of ER-positive, HER2-negative, Stage I, II,…](https://fda.gov/drugs/cancer-approvals/fda-approves-giredestrant-adjuvant-treatment-er-positive-her2-negative-stage-i-ii-and-iii-breast) (2026)
- <sub>`oncolo-108`, checked by an AI acting as a specialist</sub>

**Which radiation schedule after lumpectomy: one week, three weeks or longer?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Three-week course / One-week course / Longer course when node fields or reconstruction need it
- *It depends on:* age, tumor stage and grade, node radiation needed, breast size, implant or reconstruction, boost needed for margins or young age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: breast cancer; ASTRO: whole breast irradiation
- <sub>`oncolo-109`, checked by an AI acting as a specialist</sub>

**Stop hormone therapy at five years or carry on longer after early breast cancer?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop at five years / Extend to about seven or eight years / Extend to ten years / Switch drug then extend
- *It depends on:* node status and tumor size at diagnosis, side effects so far, bone density, clot risk, gene test for late benefit, life expectancy
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASCO: hormone receptor-positive early breast cancer; ASCO: biomarkers for adjuvant therapy in early breast cancer
- *Documents:* [Medical Therapy for Hormone Receptor-Positive, Human Epidermal Growth Factor Receptor…](https://doi.org/10.1200/jco-26-02034) (2026); [Biomarkers for Adjuvant Endocrine and Chemotherapy in Early-Stage Breast Cancer: ASCO…](https://doi.org/10.1200/jco.22.00069) (2022)
- <sub>`oncolo-110`, checked by an AI acting as a specialist</sub>

**Order tumor markers, scans or a blood tumor DNA test in a well person after breast cancer?**

- *When:* Hand over and follow up · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Yearly mammogram and examination only / Add breast MRI for selected risk / Scan now for symptoms / Blood tumor DNA within a trial
- *It depends on:* new symptoms, stage and residual disease, receptor subtype, time since treatment, breast density, anxiety about recurrence
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: breast cancer follow-up and surveillance
- *Documents:* [Breast Cancer Follow-Up and Surveillance After Primary Treatment: ASCO Guideline Update](https://doi.org/10.1200/jco-26-01700) (2026)
- <sub>`oncolo-111`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cancer blood clots</b> (6)</summary>

**Start a preventive anticoagulant in an outpatient beginning chemotherapy?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* No anticoagulant / Preventive direct oral anticoagulant / Preventive low molecular weight heparin
- *It depends on:* Khorana score, cancer site, platelet count, bleeding risk, kidney function, drug interactions
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASCO: venous thromboembolism in cancer; ASH: venous thromboembolism in patients with cancer
- *Documents:* [Venous Thromboembolism Prophylaxis and Treatment in Patients With Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco.23.00294) (2023); [American Society of Hematology 2021 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2020003442) (2021)
- *Also faced in:* [Hematology and transfusion](hematology-and-transfusion.md)
- <sub>`oncolo-055`, checked by an AI acting as a specialist</sub>

**Stop, change or lower the anticoagulant when a gut or bladder tumor bleeds?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Hold and control the bleeding / Lower the dose / Change oral drug to heparin / Temporary vena cava filter for a very recent clot
- *It depends on:* speed of blood loss, days since the clot, clot in lung or leg, tumor treatable by scope or radiation, platelet count, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: venous thromboembolism in patients with cancer; ASCO: venous thromboembolism in cancer
- *Documents:* [Venous Thromboembolism Prophylaxis and Treatment in Patients With Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco.23.00294) (2023); [American Society of Hematology 2021 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2020003442) (2021)
- <sub>`oncolo-112`, checked by an AI acting as a specialist</sub>

**Use a direct oral anticoagulant or injected heparin for a new clot in someone with cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Direct oral anticoagulant / Low molecular weight heparin / Reduced-dose heparin while platelets are low
- *It depends on:* gut or bladder tumor in place, kidney function, platelet count, drug interactions, vomiting
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: venous thromboembolism in cancer; ASH: venous thromboembolism in patients with cancer
- *Documents:* [Venous Thromboembolism Prophylaxis and Treatment in Patients With Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco.23.00294) (2023); [American Society of Hematology 2021 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2020003442) (2021)
- *Also faced in:* [Hematology and transfusion](hematology-and-transfusion.md)
- <sub>`oncolo-014`, checked by an AI acting as a specialist</sub>

**What next when a new clot forms while already on an anticoagulant for cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fix missed doses or interactions / Change oral drug to heparin / Raise the heparin dose / Filter if anticoagulant is not possible
- *It depends on:* missed doses or poor absorption, drug interactions, dose and weight, tumor growing or pressing on the vein, heparin-induced low platelets, bleeding risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: venous thromboembolism in patients with cancer; ASCO: venous thromboembolism in cancer
- *Documents:* [Venous Thromboembolism Prophylaxis and Treatment in Patients With Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco.23.00294) (2023); [American Society of Hematology 2021 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2020003442) (2021)
- <sub>`oncolo-113`, checked by an AI acting as a specialist</sub>

**Continue, lower or hold the anticoagulant when platelets fall during chemotherapy?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Full dose / Half-dose heparin / Hold and recheck / Full dose with platelet transfusion
- *It depends on:* platelet count and expected low point, days since the clot, clot size and site, bleeding or fall risk, brain metastases, platelet transfusion response
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: venous thromboembolism in cancer; NCCN: cancer-associated venous thromboembolic disease
- *Documents:* [Venous Thromboembolism Prophylaxis and Treatment in Patients With Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco.23.00294) (2023)
- <sub>`oncolo-114`, checked by an AI acting as a specialist</sub>

**Continue, lower or stop the anticoagulant six months after a cancer clot?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue full dose / Continue at a lower dose / Stop and watch
- *It depends on:* cancer active or cured, treatment continuing, bleeding so far, clot that came back, platelet and kidney function, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASH: venous thromboembolism in patients with cancer; ASCO: venous thromboembolism in cancer
- *Documents:* [American Society of Hematology 2021 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2020003442) (2021); [Venous Thromboembolism Prophylaxis and Treatment in Patients With Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco.23.00294) (2023)
- <sub>`oncolo-115`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cancer care coordination</b> (3)</summary>

**How hard to chase a patient who missed an infusion or radiation visit?**

- *When:* Monitor · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Same-day nurse call / Navigator or social worker outreach / Rebook by automated message / Ask family or local services to check on them
- *It depends on:* curable or not, visits missed so far, sick or hospitalized, transport or money trouble, wish to stop treatment, working phone number
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Commission on Cancer: patient navigation standards
- <sub>`oncolo-351`, draft</sub>

**Who gets a free ride or lodging during weeks of daily radiation?**

- *When:* Monitor · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Volunteer ride / Paid taxi or medical transport / Lodging near the center / Gas or parking help
- *It depends on:* distance, visits per week, car or driver, income, mobility, missed visits
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Commission on Cancer: barriers to care standard
- <sub>`oncolo-353`, draft</sub>

**Who follows up a finding unrelated to the cancer on a staging scan?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Oncology team orders the next step / Send to the family doctor with a dated request / Refer to the right specialist / Record it with no follow-up because of the cancer outlook
- *It depends on:* type and size of the finding, cancer outlook, family doctor known, earlier scans, test already booked, patient told
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: incidental findings guidance
- <sub>`oncolo-352`, draft</sub>

</details>

<details>
<summary><b>Cancer drug supply</b> (2)</summary>

**Start treatment now or wait while the insurer decides on cover for the cancer drug?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start now with a manufacturer or hospital-funded supply / Wait for the decision and press for urgent review / Start a covered regimen of similar benefit
- *It depends on:* speed of cancer growth, expected decision date, drug price, manufacturer free supply, covered alternative regimen, patient's money worries
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASCO: prior authorization position statement
- <sub>`oncolo-321`, draft</sub>

**Who gets cisplatin or carboplatin first when the supply runs short?**

- *When:* Choose treatment · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Give to patients treated for cure first / Switch patients with a good alternative / Stretch intervals or round doses within policy / Transfer care to a center with stock
- *It depends on:* chance of cure, benefit over other drugs, cycles left, stock and next delivery, other regimens available
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASCO: drug shortage guidance; SGO: platinum drug shortage guidance
- <sub>`oncolo-322`, draft</sub>

</details>

<details>
<summary><b>Cancer in older adults</b> (4)</summary>

**Order a full geriatric assessment before choosing cancer treatment in someone over 65?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Full assessment before deciding / Short self-report assessment in clinic / Start treatment and assess alongside
- *It depends on:* short screening score, falls, memory, number of medicines, weight loss, urgency of treatment
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASCO: geriatric oncology
- *Documents:* [Practical Assessment and Management of Vulnerabilities in Older Patients Receiving Systemic…](https://doi.org/10.1200/jco.23.00933) (2023)
- <sub>`oncolo-116`, checked by an AI acting as a specialist</sub>

**Is an older adult fit enough for standard-dose combination chemotherapy?**

- *When:* Risk and prognosis · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Full-dose combination / Reduced dose or single drug / No chemotherapy
- *It depends on:* geriatric assessment, falls, kidney function, daily activities, cognition, chemotherapy toxicity score
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASCO: geriatric oncology; NCCN: older adult oncology
- *Documents:* [Practical Assessment and Management of Vulnerabilities in Older Patients Receiving Systemic…](https://doi.org/10.1200/jco.23.00933) (2023)
- <sub>`oncolo-015`, checked by an AI acting as a specialist</sub>

**Will an older adult live long enough to gain from chemotherapy after cancer surgery?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Chemotherapy after surgery / Shorter or single-drug treatment / No chemotherapy and regular follow-up
- *It depends on:* other illnesses, daily function and falls, relapse risk without drugs, expected size of benefit, memory, patient goals
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASCO: geriatric oncology; NCCN: older adult oncology
- *Documents:* [Practical Assessment and Management of Vulnerabilities in Older Patients Receiving Systemic…](https://doi.org/10.1200/jco.23.00933) (2023)
- <sub>`oncolo-300`, draft</sub>

**Go ahead with cancer treatment when dementia clouds a patient's consent?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Patient decides with support / Decision-maker agrees with patient assent / Simpler or shorter treatment / No cancer treatment and symptom care
- *It depends on:* understanding of this choice today, named decision-maker, earlier stated wishes, distress from visits, benefit within life expectancy, someone to manage tablets
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASCO: geriatric oncology; Local policy
- *Documents:* [Practical Assessment and Management of Vulnerabilities in Older Patients Receiving Systemic…](https://doi.org/10.1200/jco.23.00933) (2023)
- <sub>`oncolo-117`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cancer in pregnancy</b> (3)</summary>

**Which staging scans to do now in pregnancy and which to postpone until after birth?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Ultrasound, chest X-ray and MRI without contrast / Add low-dose CT now if it changes treatment / Delay scans until after birth
- *It depends on:* trimester, tumor type and stage, symptoms of spread, whether result changes treatment, fetal dose
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: cancer during pregnancy; ACOG: diagnostic imaging during pregnancy
- *Documents:* [Management of Cancer During Pregnancy: ASCO Guideline](https://doi.org/10.1200/jco-25-02115) (2026)
- <sub>`oncolo-016`, checked by an AI acting as a specialist</sub>

**Start chemotherapy now, wait for the second trimester, or deliver first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Surgery now then chemotherapy from the second trimester / Chemotherapy now if past the first trimester / Deliver then treat if near term / End the pregnancy and treat
- *It depends on:* weeks of pregnancy, tumor type and stage, speed of growth, whether surgery can go first, wish to continue the pregnancy, state law on ending pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: cancer during pregnancy; NCCN: breast cancer
- *Documents:* [Management of Cancer During Pregnancy: ASCO Guideline](https://doi.org/10.1200/jco-25-02115) (2026)
- <sub>`oncolo-118`, checked by an AI acting as a specialist</sub>

**Which timing for the last chemotherapy dose and birth in a pregnant patient with cancer?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Last dose a few weeks before planned term birth / Earlier birth to start needed treatment / Weekly drugs closer to birth with count checks
- *It depends on:* weeks of pregnancy, blood count low point, regimen interval, fetal growth, disease control, labor signs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: cancer during pregnancy
- *Documents:* [Management of Cancer During Pregnancy: ASCO Guideline](https://doi.org/10.1200/jco-25-02115) (2026)
- <sub>`oncolo-119`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cancer survivorship</b> (4)</summary>

**Refer a cancer survivor with lasting fear or low mood, or offer support in clinic?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Support in clinic and recheck / Refer for talking therapy / Talking therapy plus medication / Same-day psychiatric assessment if at risk
- *It depends on:* symptom score, thoughts of self-harm, daily function, past mental illness, tamoxifen use, access to therapy
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASCO: anxiety and depression in adult survivors of cancer
- *Documents:* [Management of Anxiety and Depression in Adult Survivors of Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco.23.00293) (2023)
- <sub>`oncolo-120`, checked by an AI acting as a specialist</sub>

**Which help for tiredness that lasts after cancer treatment ends?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Treat a cause found on tests / Exercise program / Talking therapy or mindfulness / Yoga or acupressure
- *It depends on:* anemia and thyroid tests, sleep, low mood, pain, activity level, medicines that cause drowsiness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO/SIO: fatigue in adult survivors of cancer
- *Documents:* [Management of Fatigue in Adult Survivors of Cancer: ASCO-Society for Integrative Oncology…](https://doi.org/10.1200/jco.24.00541) (2024)
- <sub>`oncolo-121`, checked by an AI acting as a specialist</sub>

**Move cancer follow-up to the family doctor, share it, or keep it in the cancer clinic?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Family doctor with a written plan and fast return route / Shared care / Cancer clinic follow-up
- *It depends on:* relapse risk and years since treatment, late effects to watch, hormone or other drug still taken, family doctor access, written care plan, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Commission on Cancer: survivorship care
- <sub>`oncolo-318`, draft</sub>

**Stop routine scans after years without cancer and rely on visits?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop scans and keep visits / Space the scans out / Keep the current schedule to its planned end
- *It depends on:* cancer type and stage, years since treatment, relapse pattern, salvage treatment possible, scan worry, added radiation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: disease-specific surveillance
- <sub>`oncolo-358`, draft</sub>

</details>

<details>
<summary><b>Cancer symptom calls</b> (4)</summary>

**Bring in a patient whose home chemotherapy pump alarms, leaks or empties early?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Fix by phone with the pump line / Come to the infusion center now / Go to the emergency department now
- *It depends on:* drug in the pump, hours since connection, volume left, skin under the needle, spill at home, distance
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISMP: fluorouracil pump errors; ASCO/ONS: antineoplastic administration safety standards
- <sub>`oncolo-347`, draft</sub>

**Where to send a patient on cancer treatment who phones with new breathlessness?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call an ambulance / Emergency department now / Same-day clinic with tests
- *It depends on:* speed of onset, chest pain or coughing blood, oxygen reading at home, drugs given and when, leg swelling, can they speak full sentences
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ONS: telephone triage for oncology nurses
- <sub>`oncolo-348`, draft</sub>

**See today or adjust by phone when a cancer patient reports worsening pain?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Adjust the plan by phone and call back tomorrow / Same-day clinic visit / Emergency department now
- *It depends on:* site of pain, leg weakness or bladder change, pain score and trend, doses taken, sedation, known bone spread
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ONS: telephone triage for oncology nurses; ASCO: opioids for cancer pain
- <sub>`oncolo-349`, draft</sub>

**Which home symptom reports should the nurse answer first this morning?**

- *When:* Monitor · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Call within the hour / Call today / Send tailored self-care advice and ask again tomorrow
- *It depends on:* symptom and score, change since last report, drug and day of cycle, neutropenic window, past emergency visits, living alone
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: Enhancing Oncology Model
- <sub>`oncolo-350`, draft</sub>

</details>

<details>
<summary><b>Cell-engaging and antibody-drug side effects</b> (4)</summary>

**Bring in a patient who phones with fever at home within days of a bispecific antibody?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency assessment now / Fever drug and dexamethasone at home with hourly checks / Same-day clinic with blood tests and cultures
- *It depends on:* drug and dose number, hours since dose, blood pressure and oxygen at home, confusion, neutrophil count, distance and caregiver
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: tarlatamab label; NCCN: management of immunotherapy-related toxicities
- *Documents:* [Consensus recommendations on the management of toxicity associated with CD3×CD20 bispecific…](https://doi.org/10.1182/blood.2023022432) (2024)
- <sub>`oncolo-122`, checked by an AI acting as a specialist</sub>

**Give the first step-up doses of a bispecific antibody in clinic or in hospital?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Outpatient with same-day observation and next-day check / Overnight observation / Planned admission
- *It depends on:* drug and its label, tumor burden, lung and heart reserve, caregiver for two days, travel time to hospital, clinic hours and tocilizumab stock
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: tarlatamab label
- *Documents:* [FDA approves reduced monitoring time for first two doses of Imdelltra (label change, Amgen…](https://investors.amgen.com/news-releases/news-release-details/fda-approves-reduced-monitoring-time-first-two-doses-imdelltrar) (2026)
- <sub>`oncolo-123`, checked by an AI acting as a specialist</sub>

**Give tocilizumab, steroids or both for cytokine release after a bispecific antibody?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fever care and fluids / Dexamethasone / Tocilizumab / Tocilizumab plus dexamethasone in intensive care
- *It depends on:* temperature, blood pressure and need for vasopressors, oxygen need, confusion score, infection risk, tumor site near the airway
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: tarlatamab label; NCCN: management of immunotherapy-related toxicities
- *Documents:* [Consensus recommendations on the management of toxicity associated with CD3×CD20 bispecific…](https://doi.org/10.1182/blood.2023022432) (2024)
- <sub>`oncolo-124`, checked by an AI acting as a specialist</sub>

**Hold, lower or continue an eye-toxic antibody-drug conjugate when vision blurs?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue with drops and an early eye exam / Hold until the cornea heals / Restart at a lower dose or longer interval / Stop for good
- *It depends on:* eye exam grade, change in sight, one or both eyes, contact lenses and drop use, tumor response, next dose date
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: tisotumab vedotin label; FDA: mirvetuximab soravtansine label
- <sub>`oncolo-125`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Chemotherapy side effects</b> (23)</summary>

**Use mouth cooling, light therapy or mouth care alone to prevent severe mouth sores?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Mouth care alone / Ice chips during short infusions / Low-level light therapy
- *It depends on:* drug and infusion time, head and neck radiation, stem cell transplant planned, oxaliplatin cold sensitivity, dental health, light therapy available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* MASCC/ISOO: mucositis
- *Documents:* [MASCC/ISOO clinical practice guidelines for the management of mucositis secondary to cancer…](https://doi.org/10.1002/cncr.33100) (2020)
- *Also faced in:* [Dental and oral health](dental-and-oral-health.md)
- <sub>`oncolo-126`, checked by an AI acting as a specialist</sub>

**Give due non-live vaccines before, between or after cancer treatment cycles?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Before treatment starts / Between cycles without delaying treatment / Wait months after B-cell-depleting treatment
- *It depends on:* treatment start date, B-cell-depleting antibody planned or given, stem cell or CAR-T treatment, season and outbreak, blood counts, past vaccine record
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: vaccination of adults with cancer
- *Documents:* [Vaccination of Adults With Cancer: ASCO Guideline](https://doi.org/10.1200/JCO.24.00032) (2024)
- <sub>`oncolo-306`, draft</sub>

**Bring in a patient who phones with diarrhea on chemotherapy, or manage it at home?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency department now / Same-day clinic / Home care with next-day call
- *It depends on:* stool count above baseline, oral intake, fever, days since treatment, chemotherapy or checkpoint inhibitor, lives alone
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Ontario Health: symptom management of diarrhea; NCI: adverse event severity grading
- <sub>`oncolo-017`, checked by an AI acting as a specialist</sub>

**Is the risk of an emergency visit high enough to add extra checks during cancer treatment?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Usual visits only / Extra scheduled clinic visits / Home symptom reports with nurse call-back
- *It depends on:* recent emergency visits, treatment type and site radiated, weight loss and albumin, blood counts, pain or poor intake, support at home
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Local policy
- *Documents:* [System for High-Intensity Evaluation During Radiation Therapy (SHIELD-RT): A Prospective…](https://doi.org/10.1200/JCO.20.01688) (2020)
- <sub>`oncolo-297`, draft</sub>

**Start chemotherapy before hepatitis B test results are back?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Send tests and start on time / Wait for results / Start and add antiviral cover until results return
- *It depends on:* urgency of the cancer, rituximab or similar antibody planned, birthplace and exposure risk, liver tests, time to result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: hepatitis B screening before cancer therapy; CDC: hepatitis B screening
- *Documents:* [Hepatitis B Virus Screening and Management for Patients With Cancer Prior to Therapy: ASCO…](https://doi.org/10.1200/jco.20.01757) (2020)
- <sub>`oncolo-127`, checked by an AI acting as a specialist</sub>

**Start fluorouracil or capecitabine before the DPYD gene result is back when treatment is urgent?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Wait for the result / Start at reduced dose pending result / Start in full with early blood checks if it cannot wait / Switch to a regimen without fluoropyrimidine
- *It depends on:* urgency of treatment, test turnaround, curative intent, earlier fluoropyrimidine tolerance, family history of severe toxicity, antidote access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: capecitabine label; FDA: fluorouracil label
- *Documents:* [Safety labeling update for capecitabine and fluorouracil (5-FU) on risks associated with…](https://www.fda.gov/drugs/resources-information-approved-drugs/safety-labeling-update-capecitabine-and-fluorouracil-5-fu-risks-associated-dihydropyrimidine) (2026)
- <sub>`oncolo-056`, checked by an AI acting as a specialist</sub>

**Transfuse, give a stimulating agent or treat iron lack for anemia during chemotherapy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch and recheck / Red cell transfusion / Intravenous iron / Stimulating agent with or without iron
- *It depends on:* hemoglobin and symptoms, curative or palliative aim, iron tests, clot history, heart disease, bleeding or marrow spread
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO/ASH: cancer-associated anemia
- *Documents:* [Management of Cancer-Associated Anemia With Erythropoiesis-Stimulating Agents: ASCO/ASH…](https://doi.org/10.1200/jco.18.02142) (2019)
- <sub>`oncolo-128`, checked by an AI acting as a specialist</sub>

**Which drugs to prevent vomiting with the first cycle, and add olanzapine or not?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Serotonin blocker plus steroid / Add a neurokinin blocker / Add neurokinin blocker and olanzapine / Steroid-sparing combination with olanzapine
- *It depends on:* vomiting risk of the regimen, motion or pregnancy sickness before, age and fall risk, heart rhythm risk, diabetes or steroid harm, checkpoint inhibitor given too
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: antiemetics; NCCN: antiemesis
- *Documents:* [Antiemetics: ASCO Guideline Update](https://doi.org/10.1200/jco.20.01296) (2020)
- <sub>`oncolo-129`, checked by an AI acting as a specialist</sub>

**Offer scalp cooling to keep hair during this chemotherapy?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Offer cooling / Advise against it and plan a wig or head cover / Discuss a low chance of success first
- *It depends on:* regimen and expected hair loss, blood cancer or scalp spread, cold-triggered disease, extra chair time, cost, how much hair matters
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: scalp cooling device clearance; NCCN: breast cancer
- <sub>`oncolo-343`, draft</sub>

**Change the other medicine or the cancer pill when the two interact?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Swap or stop the other medicine / Separate the timing / Adjust the cancer pill dose per its label / Change the cancer pill
- *It depends on:* which drugs and size of effect, acid reducer or liver-enzyme effect, heart rhythm risk, need for the other medicine, tumor control, blood level test available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: drug interaction sections of oral cancer drug labels
- <sub>`oncolo-130`, checked by an AI acting as a specialist</sub>

**Lower the dose, change the drug or treat in full when bilirubin is high before chemotherapy?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Relieve a bile duct blockage first / Lower the dose / Change to a drug less dependent on the liver / Full dose
- *It depends on:* bilirubin and enzyme levels, bile duct blockage or liver metastases, drug cleared by the liver, curative aim, Gilbert syndrome, fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: docetaxel label; FDA: doxorubicin label
- <sub>`oncolo-131`, checked by an AI acting as a specialist</sub>

**Swap cisplatin for carboplatin when kidney function or hearing declines?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue with extra fluids / Lower or split dose / Switch to carboplatin / Stop platinum
- *It depends on:* creatinine clearance trend, hearing test, curative intent, tumor type, cycles left
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: cisplatin labeling; NCCN: head and neck cancers
- <sub>`oncolo-018`, checked by an AI acting as a specialist</sub>

**Dose chemotherapy by full body weight or cap it in a person with severe obesity?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Full weight-based dose / Fixed or capped dose where the label sets one / Lower dose for organ failure or past toxicity
- *It depends on:* actual weight and height, curative or palliative aim, drug with its own dose cap, kidney and liver function, heart disease, side effects last cycle
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: systemic therapy dosing in obese adults
- *Documents:* [Appropriate Systemic Therapy Dosing for Obese Adult Patients With Cancer: ASCO Guideline Update](https://doi.org/10.1200/JCO.21.00471) (2021)
- <sub>`oncolo-315`, draft</sub>

**Give growth factor in clinic the next day, at home or by on-body injector?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Next-day clinic injection / Self or caregiver injection at home / On-body injector
- *It depends on:* distance and transport, helper at home, insurance cover, needle fear, skin or adhesive allergy, timing rules of the regimen
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* ASCO: growth factor guideline; FDA: pegfilgrastim labeling
- <sub>`oncolo-341`, draft</sub>

**How much fluid to run with cisplatin: a short course, a long one or extra by mouth?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Short infusion with magnesium / Longer infusion / Short infusion plus drinking goals at home
- *It depends on:* cisplatin dose level, heart failure, kidney function, magnesium level, ability to drink, clinic hours
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: cisplatin labeling
- <sub>`oncolo-342`, draft</sub>

**Call a surgeon now when tissue-damaging chemotherapy leaks, or treat and watch the site?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Urgent surgical review plus antidote and compress / Antidote and compress with next-day check / Compress and daily photographs
- *It depends on:* drug and volume leaked, port or arm vein, pain or blistering, hand or joint nearby, time since leak, antidote available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ONS/ASCO: antineoplastic extravasation
- *Documents:* [ONS/ASCO Guideline on the Management of Antineoplastic Extravasation](https://doi.org/10.1188/25.cjon.384-399) (2025)
- <sub>`oncolo-132`, checked by an AI acting as a specialist</sub>

**Delay, lower the dose or add platelet support when platelets are low on treatment day?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Delay one week at the same dose / Delay then lower the dose / Treat on time at a lower dose / Start romiplostim to keep the schedule
- *It depends on:* platelet count and trend, curative aim, bleeding or anticoagulant use, drug most to blame, marrow spread, earlier delays
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: hematopoietic growth factors
- <sub>`oncolo-133`, checked by an AI acting as a specialist</sub>

**Drop oxaliplatin or stretch it out when numb hands and feet last between cycles?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue and recheck next cycle / Lower the dose / Pause oxaliplatin and continue the other drugs / Stop oxaliplatin for good
- *It depends on:* numbness between cycles, trouble with buttons or walking, cycles completed, curative or palliative aim, tumor response, diabetes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: chemotherapy-induced peripheral neuropathy; FDA: oxaliplatin label
- *Documents:* [Prevention and Management of Chemotherapy-Induced Peripheral Neuropathy in Survivors of Adult…](https://doi.org/10.1200/jco.20.01399) (2020)
- <sub>`oncolo-134`, checked by an AI acting as a specialist</sub>

**Give glucarpidase when methotrexate levels stay high after a high-dose infusion?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* More folinic acid and alkaline fluids / Add glucarpidase / Dialysis if glucarpidase cannot be had in time
- *It depends on:* methotrexate level at each time point, creatinine rise, hours since infusion began, urine output and pH, interacting drugs, fluid around the lungs
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* FDA: glucarpidase label
- *Documents:* [Consensus Guideline for Use of Glucarpidase in Patients with High-Dose Methotrexate Induced…](https://doi.org/10.1634/theoncologist.2017-0243) (2018)
- <sub>`oncolo-135`, checked by an AI acting as a specialist</sub>

**Give uridine triacetate for early severe toxicity or overdose after fluorouracil or capecitabine?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give uridine triacetate now / Stop the drug and give intensive support / Close observation when the dose was usual and signs are mild
- *It depends on:* hours since last dose, overdose or usual dose, confusion or heart signs, severity of gut and blood toxicity, DPYD result, drug on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: uridine triacetate label
- <sub>`oncolo-136`, checked by an AI acting as a specialist</sub>

**Stop ifosfamide and give methylene blue when a patient becomes confused during the infusion?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and support / Stop and give methylene blue / Slow the infusion for mild drowsiness with close watch / Stop and give thiamine
- *It depends on:* severity of confusion or seizures, kidney function and albumin, serotonin-acting drugs, G6PD deficiency, other causes such as infection or low sodium, curative aim
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: ifosfamide label; FDA: methylene blue safety communication
- *Documents:* [FDA Drug Safety Communication: Serious CNS reactions possible when methylene blue is given to…](https://www.fda.gov/Drugs/DrugSafety/ucm263190.htm) (2011)
- <sub>`oncolo-137`, checked by an AI acting as a specialist</sub>

**Which next step when vomiting breaks through despite full prevention after chemotherapy?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add olanzapine if not yet used / Add a drug from another class / Admit for fluids and look for another cause / Add a cannabinoid when standard drugs fail
- *It depends on:* preventive drugs already given, able to keep fluids down, bowel blockage signs, brain metastases, sodium and calcium levels, sedation risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: antiemetics; ASCO: cannabis and cannabinoids in cancer
- *Documents:* [Cannabis and Cannabinoids in Adults With Cancer: ASCO Guideline](https://doi.org/10.1200/jco.23.02596) (2024); [Antiemetics: ASCO Guideline Update](https://doi.org/10.1200/jco.20.01296) (2020)
- <sub>`oncolo-138`, checked by an AI acting as a specialist</sub>

**Move a cycle for a wedding, holiday or trip?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Keep the date / Move it by a few days / Plan a longer break
- *It depends on:* days of shift, curable or not, drug schedule, blood count timing, travel infection risk, cycles already delayed
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`oncolo-344`, draft</sub>

</details>

<details>
<summary><b>Childhood solid tumors</b> (13)</summary>

**Send a child with a new abdominal mass straight to a pediatric cancer center?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Same-day transfer / Urgent ultrasound locally first / Same-day phone advice and visit within days
- *It depends on:* age, mass location, blood pressure, blood in urine, child's general condition, ultrasound result
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCI: PDQ Wilms tumor treatment; NCI: PDQ neuroblastoma treatment
- *Documents:* [Neuroblastoma Treatment (PDQ)-Health Professional Version](https://www.cancer.gov/types/neuroblastoma/hp/neuroblastoma-treatment-pdq) (2025)
- <sub>`oncolo-019`, checked by an AI acting as a specialist</sub>

**Which treatment intensity for a child with new neuroblastoma?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch or surgery alone / Moderate chemotherapy, then surgery if needed / Full high-risk treatment
- *It depends on:* age, stage on imaging, MYCN amplification, tumor histology, chromosome changes, spinal cord or breathing threat
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* NCI: PDQ neuroblastoma treatment
- *Documents:* [Neuroblastoma Treatment (PDQ)-Health Professional Version](https://www.cancer.gov/types/neuroblastoma/hp/neuroblastoma-treatment-pdq) (2025)
- <sub>`oncolo-139`, checked by an AI acting as a specialist</sub>

**Is a young child's fully removed stage I kidney tumor low enough risk to leave out chemotherapy?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Close follow-up without chemotherapy / Two-drug chemotherapy / Ask for central pathology and gene review first
- *It depends on:* age under two, tumor weight, favorable histology, lymph nodes sampled, chromosome 1p, 16q and 11p15 results, inherited syndrome
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* NCI: PDQ Wilms tumor treatment
- <sub>`oncolo-303`, draft</sub>

**Remove a hepatoblastoma first, give chemotherapy first or refer for liver transplant?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgery first / Chemotherapy then surgery / Chemotherapy with early transplant referral
- *It depends on:* liver sections involved, vein involvement, alpha-fetoprotein level and trend, lung metastases, tumor rupture, response to chemotherapy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCI: PDQ childhood liver cancer treatment
- <sub>`oncolo-140`, checked by an AI acting as a specialist</sub>

**Remove the kidney first or give chemotherapy first for a child with a kidney tumor?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Kidney removal first / Chemotherapy first then kidney-sparing surgery / Biopsy then chemotherapy
- *It depends on:* tumors in one or both kidneys, single kidney or inherited syndrome, clot reaching the heart, tumor size and rupture risk, lung spread, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCI: PDQ Wilms tumor treatment
- *Also faced in:* [Urology](urology.md)
- <sub>`oncolo-141`, checked by an AI acting as a specialist</sub>

**Start growth hormone in a short child who has survived a brain tumor or brain radiation?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start growth hormone / Wait longer and rescan / Treat early puberty or low thyroid first / No treatment
- *It depends on:* years since treatment ended, tumor stable on scan, growth rate and bone age, hormone test result, spine radiation, inherited cancer gene
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: hypothalamic-pituitary and growth disorders in childhood cancer survivors; NCI: PDQ late effects of childhood cancer treatment
- *Documents:* [Late Effects of Treatment for Childhood Cancer (PDQ)-Health Professional Version](https://www.cancer.gov/types/childhood-cancers/late-effects-hp-pdq?cid=eb_govdel)
- <sub>`oncolo-142`, checked by an AI acting as a specialist</sub>

**Use surgery, radiation or both for the primary site in a child with rhabdomyosarcoma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Radiation / Delayed surgery plus radiation / Surgery with clear margins and no radiation
- *It depends on:* site, age, FOXO1 fusion, tumor left after first surgery, response to chemotherapy, growth and fertility effects
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCI: PDQ rhabdomyosarcoma treatment
- *Documents:* [Childhood Rhabdomyosarcoma Treatment (PDQ)-Health Professional Version](https://www.cancer.gov/types/soft-tissue-sarcoma/hp/rhabdomyosarcoma-treatment-pdq) (2025)
- <sub>`oncolo-143`, checked by an AI acting as a specialist</sub>

**Watch or remove a small adrenal mass found in a young infant?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch with repeat ultrasound and urine tests / Biopsy / Remove now
- *It depends on:* age in months, size and solid or cystic look, spread on scan, urine catecholamines, growth between ultrasounds
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCI: PDQ neuroblastoma treatment
- *Documents:* [Neuroblastoma Treatment (PDQ)-Health Professional Version](https://www.cancer.gov/types/neuroblastoma/hp/neuroblastoma-treatment-pdq) (2025)
- <sub>`oncolo-144`, checked by an AI acting as a specialist</sub>

**Which treatment when high-risk neuroblastoma returns or does not respond?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Chemotherapy with anti-GD2 antibody / Radioactive MIBG / ALK inhibitor-based treatment / Early-phase trial or comfort-focused care
- *It depends on:* ALK mutation, MIBG uptake, earlier antibody treatment, platelet count, sites of relapse, family goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCI: PDQ neuroblastoma treatment
- *Documents:* [Neuroblastoma Treatment (PDQ)-Health Professional Version](https://www.cancer.gov/types/neuroblastoma/hp/neuroblastoma-treatment-pdq) (2025)
- <sub>`oncolo-145`, checked by an AI acting as a specialist</sub>

**Give sodium thiosulfate after cisplatin to protect a child's hearing?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give after each cisplatin dose / Leave out and test hearing each cycle / Ask the trial or tumor team first
- *It depends on:* localized or metastatic tumor, age, cisplatin infusion length, blood sodium, kidney function, trial rules
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: sodium thiosulfate label; NCI: PDQ late effects of childhood cancer treatment
- *Documents:* [Late Effects of Treatment for Childhood Cancer (PDQ)-Health Professional Version](https://www.cancer.gov/types/childhood-cancers/late-effects-hp-pdq?cid=eb_govdel)
- <sub>`oncolo-146`, checked by an AI acting as a specialist</sub>

**Lower, delay or keep standard brain and spine radiation in a child with medulloblastoma?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Reduced dose with chemotherapy / Higher dose with chemotherapy / Chemotherapy first to avoid or delay radiation in the very young
- *It depends on:* age, molecular group, spread on MRI or in spinal fluid, tumor left after surgery, histology, trial access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCI: PDQ childhood medulloblastoma treatment
- *Documents:* [Childhood Medulloblastoma and Other Central Nervous System Embryonal Tumors Treatment…](https://www.cancer.gov/types/brain/hp/child-cns-embryonal-treatment-pdq?cid=eb_govdel)
- <sub>`oncolo-147`, checked by an AI acting as a specialist</sub>

**Start breast or bowel cancer screening early in a survivor of childhood radiation?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start early breast MRI with mammography / Start early colonoscopy or stool test / Follow average-risk screening ages
- *It depends on:* area radiated and dose, current age, years since treatment, sex, inherited cancer gene, other illness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* COG: long-term follow-up guidelines for childhood cancer survivors
- *Documents:* [The Children's Oncology Group Long-Term Follow-Up Guidelines for Survivors of Childhood,…](https://doi.org/10.1001/jamaoncol.2024.6812) (2025)
- <sub>`oncolo-148`, checked by an AI acting as a specialist</sub>

**Which interval for heart scans in a childhood cancer survivor who had an anthracycline?**

- *When:* Hand over and follow up · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Every two years / Every five years / No routine scan / Cardiology referral
- *It depends on:* total anthracycline dose, chest radiation, age at treatment, pregnancy plans, earlier scans
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* COG: long-term follow-up guidelines for childhood cancer survivors
- *Documents:* [The Children's Oncology Group Long-Term Follow-Up Guidelines for Survivors of Childhood,…](https://doi.org/10.1001/jamaoncol.2024.6812) (2025); [Systematic review and updated recommendations for cardiomyopathy surveillance for survivors of…](https://doi.org/10.1016/s1470-2045%2823%2900012-8) (2023)
- <sub>`oncolo-020`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Colorectal cancer</b> (14)</summary>

**Add an EGFR antibody or bevacizumab to first-line chemotherapy for metastatic colon cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add bevacizumab / Add EGFR antibody / Add BRAF inhibitor with EGFR antibody / Immunotherapy instead
- *It depends on:* RAS and BRAF status, left or right side, mismatch repair status, bleeding or clot risk, planned surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: metastatic colorectal cancer; NCCN: colon cancer
- *Documents:* [Treatment of Metastatic Colorectal Cancer: ASCO Guideline](https://doi.org/10.1200/jco.22.01690) (2023); [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026)
- <sub>`oncolo-023`, checked by an AI acting as a specialist</sub>

**Change treatment after colon cancer surgery because of a blood tumor DNA result?**

- *When:* Choose treatment · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat by stage whatever the result / Start or extend chemotherapy / Shorten or skip chemotherapy / Early scan for relapse
- *It depends on:* result and weeks since surgery, stage and risk features, mismatch repair status, chemotherapy already given, fitness, scan findings
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: colon cancer
- <sub>`oncolo-149`, checked by an AI acting as a specialist</sub>

**Give chemotherapy after surgery for stage II colon cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No chemotherapy / Fluoropyrimidine alone / Add oxaliplatin
- *It depends on:* tumor depth, nodes examined, mismatch repair status, perforation or obstruction, circulating tumor DNA
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASCO: adjuvant therapy for stage II colon cancer; NCCN: colon cancer
- *Documents:* [Adjuvant Therapy for Stage II Colon Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco.21.02538) (2022)
- <sub>`oncolo-021`, checked by an AI acting as a specialist</sub>

**Give immunotherapy alone instead of chemoradiation and surgery for mismatch repair-deficient rectal cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Immunotherapy alone with close checks / Chemoradiation and chemotherapy first / Surgery first
- *It depends on:* mismatch repair result, stage on MRI, obstruction or bleeding, autoimmune disease, ability to attend scope checks, fertility wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: dostarlimab label; NCCN: rectal cancer
- *Documents:* [Management of Locally Advanced Rectal Cancer: ASCO Guideline](https://doi.org/10.1200/jco.24.01160) (2024); [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026)
- <sub>`oncolo-057`, checked by an AI acting as a specialist</sub>

**Give immunotherapy before or after surgery for stage III mismatch repair-deficient colon cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgery then chemotherapy plus immunotherapy / Immunotherapy then surgery / Surgery then chemotherapy alone / Surgery then observation
- *It depends on:* tumor size and invasion of nearby organs, obstruction or bleeding, autoimmune disease, fitness for chemotherapy, Lynch syndrome, access to frequent checks
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: atezolizumab label; NCCN: colon cancer
- *Documents:* [Evolving Management of Early-Stage dMMR/MSI-H Colon Cancer: Canadian Consensus Recommendations](https://doi.org/10.1016/j.clcc.2026.11.004) (2026); [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026)
- <sub>`oncolo-150`, checked by an AI acting as a specialist</sub>

**Offer daily aspirin after surgery to prevent relapse of colorectal cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No aspirin / Daily aspirin for several years
- *It depends on:* PIK3CA pathway mutation, stage, ulcer or bleeding history, anticoagulant use, kidney function, heart disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: colon cancer
- *Documents:* [Evolving Management of Early-Stage dMMR/MSI-H Colon Cancer: Canadian Consensus Recommendations](https://doi.org/10.1016/j.clcc.2026.11.004) (2026)
- <sub>`oncolo-151`, checked by an AI acting as a specialist</sub>

**Offer surgery to clear colorectal cancer that has spread to the abdominal lining?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Chemotherapy then cytoreductive surgery / Cytoreductive surgery plus heated chemotherapy at an expert center / Chemotherapy alone
- *It depends on:* peritoneal cancer index, whether all visible tumor can be removed, spread elsewhere, response to chemotherapy, cell type, fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: metastatic colorectal cancer; NCCN: colon cancer
- *Documents:* [Treatment of Metastatic Colorectal Cancer: ASCO Guideline](https://doi.org/10.1200/jco.22.01690) (2023); [ASO Practice Guideline Series: Management of Colorectal Peritoneal Metastases](https://doi.org/10.1245/s10434-025-17650-w) (2025); [Consensus guideline for the management of colorectal cancer with peritoneal metastases](https://doi.org/10.1002/cncr.35869) (2025)
- *Also faced in:* [General surgery and trauma](general-surgery-and-trauma.md)
- <sub>`oncolo-152`, checked by an AI acting as a specialist</sub>

**Resect colorectal liver metastases now, give chemotherapy first, or treat as incurable?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Resect now / Chemotherapy then reassess / Ablation / Palliative systemic treatment
- *It depends on:* number and size of lesions, future liver remnant, spread outside liver, RAS and BRAF status, response to drugs
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* NCCN: colon cancer; ASCO: metastatic colorectal cancer
- *Documents:* [Treatment of Metastatic Colorectal Cancer: ASCO Guideline](https://doi.org/10.1200/jco.22.01690) (2023)
- <sub>`oncolo-022`, checked by an AI acting as a specialist</sub>

**Use one or two immunotherapy drugs for metastatic mismatch repair-deficient colorectal cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Two immunotherapy drugs / One immunotherapy drug / Chemotherapy first
- *It depends on:* disease burden and speed of growth, autoimmune disease, transplant, performance status, certainty of the mismatch repair result, earlier immunotherapy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: metastatic colorectal cancer; FDA: nivolumab and ipilimumab labels
- *Documents:* [Treatment of Metastatic Colorectal Cancer: ASCO Guideline](https://doi.org/10.1200/jco.22.01690) (2023); [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026)
- <sub>`oncolo-153`, checked by an AI acting as a specialist</sub>

**Which chemotherapy, and for how long, after surgery for stage III colon cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Three months with oxaliplatin / Six months with oxaliplatin / Fluoropyrimidine alone / No chemotherapy
- *It depends on:* tumor depth and number of positive nodes, age and frailty, existing nerve damage, mismatch repair status, DPYD gene result, partner drug capecitabine or fluorouracil
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: duration of oxaliplatin chemotherapy for stage III colon cancer; NCCN: colon cancer
- <sub>`oncolo-154`, checked by an AI acting as a specialist</sub>

**Which treatment after two lines of chemotherapy fail in metastatic colorectal cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Trifluridine-tipiracil plus bevacizumab / Fruquintinib or regorafenib / Gene-matched drug / Supportive care alone
- *It depends on:* KRAS G12C, BRAF and HER2 results, mismatch repair status, earlier EGFR antibody, performance status, blood counts, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: colon cancer; FDA: sotorasib and fruquintinib labels
- *Documents:* [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026)
- <sub>`oncolo-155`, checked by an AI acting as a specialist</sub>

**Which treatment before surgery for locally advanced, mismatch repair-proficient rectal cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Long-course chemoradiation plus chemotherapy / Short-course radiation plus chemotherapy / Chemotherapy with radiation only for poor response / Surgery first
- *It depends on:* tumor height, threatened margin on MRI, tumor and node stage, invasion of veins outside the bowel, wish to keep the rectum or fertility, fitness for chemotherapy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: locally advanced rectal cancer; ASTRO: radiation therapy for rectal cancer
- *Documents:* [Management of Locally Advanced Rectal Cancer: ASCO Guideline](https://doi.org/10.1200/jco.24.01160) (2024); [Radiation Therapy for Rectal Cancer: An ASTRO Clinical Practice Guideline Focused Update](https://doi.org/10.1016/j.prro.2024.11.003) (2025); [Executive Summary of the American Radium Society Appropriate Use Criteria for Selective Use of…](https://doi.org/10.1016/j.ijrobp.2026.03.033) (2026)
- *Also faced in:* [General surgery and trauma](general-surgery-and-trauma.md)
- <sub>`oncolo-156`, checked by an AI acting as a specialist</sub>

**Continue, step down or pause chemotherapy once metastatic colorectal cancer is controlled?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Step down to a fluoropyrimidine plus antibody / Take a break with regular scans / Continue full chemotherapy
- *It depends on:* depth of response, tumor symptoms, nerve damage and fatigue, planned liver surgery, RAS and BRAF status, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: colon cancer
- <sub>`oncolo-157`, checked by an AI acting as a specialist</sub>

**Order an early CT when the CEA blood marker rises slightly between routine scans after colon cancer surgery?**

- *When:* Hand over and follow up · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat CEA in weeks / CT now / PET scan
- *It depends on:* size and trend of rise, smoking, liver tests, original stage, last scan date, fitness for salvage surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: colon cancer; ASCO: follow-up care for colorectal cancer survivors
- <sub>`oncolo-024`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Distress in cancer</b> (1)</summary>

**Which patients with a high distress score need help today?**

- *When:* Risk and prognosis · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Same-day safety assessment / Social work or psychology visit this week / Practical help and repeat score at the next visit
- *It depends on:* answer to the self-harm question, score and main problem, past mental illness, support at home, new bad news, substance use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: distress management; Commission on Cancer: psychosocial distress screening
- <sub>`oncolo-354`, draft</sub>

</details>

<details>
<summary><b>Early cervical cancer</b> (1)</summary>

**Is relapse risk after radical hysterectomy for cervical cancer high enough to add radiation?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Follow-up without radiation / Pelvic radiation / Pelvic radiation with cisplatin when nodes, margins or parametrium are positive
- *It depends on:* tumor size, depth of invasion, spread in vessels, cell type, nodes and margins and spread into the parametrium, bowel disease or earlier radiation
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* NCCN: cervical cancer
- *Documents:* [Beyond Sedlis-A novel histology-specific nomogram for predicting cervical cancer recurrence…](https://doi.org/10.1016/j.ygyno.2021.06.017) (2021)
- *Also faced in:* [Obstetrics and gynecology](obstetrics-and-gynecology.md)
- <sub>`oncolo-301`, draft</sub>

</details>

<details>
<summary><b>Endometrial cancer</b> (4)</summary>

**Combine chemotherapy, pelvic radiation and immunotherapy after surgery for stage III endometrial cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Chemotherapy with pelvic radiation / Chemotherapy with immunotherapy / Chemotherapy alone / All three in sequence
- *It depends on:* node levels involved, disease left behind, mismatch repair and p53 class, HER2 status, autoimmune disease, fitness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Radium Society: locally advanced endometrial cancer; ASTRO: radiation for endometrial cancer
- *Documents:* [Executive Summary of the American Radium Society (ARS) Appropriate Use Criteria (AUC) for…](https://doi.org/10.1016/j.prro.2025.12.014) (2026); [Radiation Therapy for Endometrial Cancer: An American Society for Radiation Oncology Clinical…](https://doi.org/10.1016/j.prro.2022.09.002) (2023)
- <sub>`oncolo-158`, checked by an AI acting as a specialist</sub>

**Which drug when endometrial cancer grows after platinum chemotherapy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Immunotherapy alone if mismatch repair-deficient / Lenvatinib plus pembrolizumab / Trastuzumab deruxtecan if HER2 strongly positive / Chemotherapy or hormone drugs
- *It depends on:* mismatch repair status, prior immunotherapy, HER2 stain level, blood pressure and weight loss, hormone receptors, lung disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SGO: endometrial cancer; FDA: lenvatinib label
- *Documents:* [Endometrial cancer: A Society of Gynecologic Oncology evidence-based review and…](https://doi.org/10.1016/j.ygyno.2026.05.006) (2026)
- <sub>`oncolo-159`, checked by an AI acting as a specialist</sub>

**Which first drugs for metastatic or recurrent endometrial cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Chemotherapy plus immunotherapy / Chemotherapy plus trastuzumab if HER2-positive / Hormone drugs if low-grade and slow / Chemotherapy alone
- *It depends on:* mismatch repair status, HER2 status and serous type, prior chemotherapy timing, autoimmune disease, hormone receptors and pace, nerve damage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SGO: endometrial cancer; FDA: dostarlimab, pembrolizumab and durvalumab labels
- *Documents:* [Endometrial cancer: A Society of Gynecologic Oncology evidence-based review and…](https://doi.org/10.1016/j.ygyno.2026.04.004) (2026); [Endometrial cancer: A Society of Gynecologic Oncology evidence-based review and…](https://doi.org/10.1016/j.ygyno.2026.05.006) (2026)
- *Also faced in:* [Obstetrics and gynecology](obstetrics-and-gynecology.md)
- <sub>`oncolo-160`, checked by an AI acting as a specialist</sub>

**Which treatment after surgery for early endometrial cancer once the molecular class is known?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No further treatment / Vaginal brachytherapy / Pelvic radiation / Chemotherapy with or without radiation
- *It depends on:* molecular class with POLE and p53, grade, muscle invasion depth, spread in vessels, node result, age
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASTRO: radiation for endometrial cancer; SGO: endometrial cancer
- *Documents:* [Radiation Therapy for Endometrial Cancer: An American Society for Radiation Oncology Clinical…](https://doi.org/10.1016/j.prro.2022.09.002) (2023); [Endometrial cancer: A Society of Gynecologic Oncology evidence-based review and…](https://doi.org/10.1016/j.ygyno.2026.04.004) (2026)
- *Also faced in:* [Obstetrics and gynecology](obstetrics-and-gynecology.md)
- <sub>`oncolo-161`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Esophageal and stomach cancer</b> (7)</summary>

**Give chemotherapy around surgery or chemoradiation first for cancer at the esophagus-stomach junction?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Chemotherapy with immunotherapy around surgery / Chemotherapy around surgery / Chemoradiation then surgery / Chemoradiation alone
- *It depends on:* cell type, stage on endoscopic ultrasound and CT, fitness for three-drug chemotherapy, swallowing and weight, mismatch repair status, autoimmune disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: locally advanced esophageal carcinoma; FDA: durvalumab label
- *Documents:* [Treatment of Locally Advanced Esophageal Carcinoma: ASCO Guideline](https://doi.org/10.1200/jco.20.00866) (2020); [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026); [The 2025 American Association for Thoracic Surgery (AATS) expert consensus document: Surgical…](https://profiles.wustl.edu/en/publications/the-2025-american-association-for-thoracic-surgery-aats-expert-co/) (2025)
- *Also faced in:* [Heart, chest and vascular surgery](heart-chest-and-vascular-surgery.md)
- <sub>`oncolo-058`, checked by an AI acting as a specialist</sub>

**Give nivolumab after chemoradiation and surgery for esophageal or junction cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Nivolumab / Observation with scans
- *It depends on:* cancer left in the surgical specimen, margins clear, PD-L1 score, autoimmune disease, recovery from surgery, earlier immunotherapy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: nivolumab label; NCCN: esophageal and esophagogastric junction cancers
- <sub>`oncolo-162`, checked by an AI acting as a specialist</sub>

**Plan surgery after drug or radiation treatment, or chemoradiation alone, for esophageal squamous cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Chemoradiation then surgery / Three-drug chemotherapy then surgery / Chemoradiation alone with salvage surgery if needed / Palliative radiation or drugs
- *It depends on:* tumor site including neck, tumor and node stage, response on scope and scan, lung and heart fitness, nutrition, ability to attend close checks, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: locally advanced esophageal carcinoma; NCCN: esophageal and esophagogastric junction cancers
- *Documents:* [Treatment of Locally Advanced Esophageal Carcinoma: ASCO Guideline](https://doi.org/10.1200/jco.20.00866) (2020)
- <sub>`oncolo-163`, checked by an AI acting as a specialist</sub>

**Relieve swallowing trouble in incurable esophageal cancer with a stent, radiation or a tube?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Expandable stent / Short-course radiation or brachytherapy / Start drug treatment and reassess / Feeding tube
- *It depends on:* severity of blockage, life expectancy, earlier chest radiation, tumor site near the upper sphincter, fistula to the airway, nutrition goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: esophageal and esophagogastric junction cancers; ASGE: endoscopy in esophageal cancer
- <sub>`oncolo-164`, checked by an AI acting as a specialist</sub>

**Use immunotherapy without chemotherapy for operable mismatch repair-deficient stomach cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Immunotherapy then surgery / Immunotherapy then close watch without surgery / Chemotherapy plus immunotherapy around surgery / Surgery first
- *It depends on:* certainty of the mismatch repair result, tumor and node stage, obstruction or bleeding, autoimmune disease, surgical fitness, wish to avoid gastrectomy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: gastric cancer
- <sub>`oncolo-165`, checked by an AI acting as a specialist</sub>

**Which drug to add to first-line chemotherapy for advanced stomach or junction adenocarcinoma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Immunotherapy / Zolbetuximab / HER2-directed drug with or without immunotherapy / Chemotherapy alone
- *It depends on:* HER2 result, PD-L1 score, claudin 18.2 stain, mismatch repair status, autoimmune disease, vomiting and albumin
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: advanced gastroesophageal cancer; FDA: zanidatamab and zolbetuximab labels
- *Documents:* [Immunotherapy and Targeted Therapy for Advanced Gastroesophageal Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco-25-02958) (2026); [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026)
- <sub>`oncolo-166`, checked by an AI acting as a specialist</sub>

**Which second-line treatment when advanced stomach or esophageal cancer progresses?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ramucirumab plus paclitaxel / Trastuzumab deruxtecan / Immunotherapy / Supportive care alone
- *It depends on:* cell type, repeat HER2 result, earlier immunotherapy, mismatch repair status, nerve damage and bleeding risk, performance status
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: advanced gastroesophageal cancer; NCCN: gastric cancer
- *Documents:* [Immunotherapy and Targeted Therapy for Advanced Gastroesophageal Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco-25-02958) (2026)
- <sub>`oncolo-167`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Febrile neutropenia</b> (6)</summary>

**Give antibiotics within the hour to a feverish patient on chemotherapy before the neutrophil count is back?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotics within the hour / Rapid count first then decide / Assess as fever without low count
- *It depends on:* time since last cycle, temperature, blood pressure, regimen, central line, time to lab result
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO/IDSA: outpatient fever and neutropenia; NCCN: prevention and treatment of cancer-related infections
- *Documents:* [Outpatient Management of Fever and Neutropenia in Adults Treated for Malignancy: American…](https://doi.org/10.1200/jco.2017.77.6211) (2018)
- <sub>`oncolo-025`, checked by an AI acting as a specialist</sub>

**Is belly pain with low neutrophils bowel wall inflammation, and does it need a surgeon?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Bowel rest, broad antibiotics and close exams / Add urgent surgical review / Operate for perforation or uncontrolled bleeding / Treat C. difficile infection
- *It depends on:* site of pain, neutrophil count, CT bowel wall thickness, free air or bleeding, blood pressure, stool test for C. difficile
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: neutropenic fever in cancer; NCCN: prevention and treatment of cancer-related infections
- *Documents:* [Clinical practice guideline for the use of antimicrobial agents in neutropenic patients with…](https://doi.org/10.1093/cid/cir073) (2011)
- *Also faced in:* [Infectious disease](infectious-disease.md)
- <sub>`oncolo-168`, checked by an AI acting as a specialist</sub>

**Can this patient with low neutrophils and fever go home on oral antibiotics?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Discharge on oral antibiotics / Observe then decide / Admit for intravenous antibiotics
- *It depends on:* MASCC or CISNE score, expected length of low count, vital signs, distance from hospital, caregiver at home
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASCO/IDSA: outpatient fever and neutropenia
- *Documents:* [Outpatient Management of Fever and Neutropenia in Adults Treated for Malignancy: American…](https://doi.org/10.1200/jco.2017.77.6211) (2018)
- *Also faced in:* [Hematology and transfusion](hematology-and-transfusion.md), [Infectious disease](infectious-disease.md)
- <sub>`oncolo-026`, checked by an AI acting as a specialist</sub>

**Give growth factor from the first cycle to prevent neutropenic fever?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give from cycle one / No growth factor and watch counts / Choose a lower-risk regimen or dose
- *It depends on:* regimen risk category, age, prior low counts, marrow involvement, curative intent, liver or kidney disease, equally good lower-risk regimen
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASCO: white blood cell growth factors; NCCN: hematopoietic growth factors
- *Documents:* [WBC Growth Factors: ASCO Guideline Update](https://doi.org/10.1200/jco-25-02938) (2026)
- <sub>`oncolo-027`, checked by an AI acting as a specialist</sub>

**Add growth factor once neutropenic fever has already started?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotics without growth factor / Add growth factor for high-risk features / No more because a long-acting dose was given
- *It depends on:* expected days of low count, age, sepsis or pneumonia, fungal infection, already in hospital when fever began, long-acting growth factor already given
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: white blood cell growth factors; NCCN: hematopoietic growth factors
- *Documents:* [WBC Growth Factors: ASCO Guideline Update](https://doi.org/10.1200/jco-25-02938) (2026)
- <sub>`oncolo-169`, checked by an AI acting as a specialist</sub>

**Lower the next dose or add growth factor after an episode of neutropenic fever?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Add growth factor at the same dose / Lower the dose / Delay until recovery then same dose / Change the regimen
- *It depends on:* curative or palliative aim, severity of the episode, growth factor used already, other side effects, age, regimen
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: white blood cell growth factors; NCCN: hematopoietic growth factors
- *Documents:* [WBC Growth Factors: ASCO Guideline Update](https://doi.org/10.1200/jco-25-02938) (2026)
- <sub>`oncolo-170`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Fertility and cancer treatment</b> (3)</summary>

**Delay cancer treatment to store eggs, embryos or sperm?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Urgent fertility referral and short delay / Store without delaying treatment / Start now and discuss storage or donor options later
- *It depends on:* age, planned drugs and pelvic radiation, urgency of treatment, hormone-sensitive tumor, wish for children, puberty reached
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASCO: fertility preservation in people with cancer; ASRM: fertility preservation before gonadotoxic therapy
- *Documents:* [Fertility Preservation in People With Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco-24-02782) (2025)
- <sub>`oncolo-028`, checked by an AI acting as a specialist</sub>

**Store ovarian or testicular tissue from a child before puberty who needs cancer treatment?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ovarian tissue storage / Testicular tissue storage within a trial / Counsel and no procedure / Move or shield the ovaries from radiation
- *It depends on:* sex and puberty stage, infertility risk of the plan, urgency, anesthesia already planned, leukemia cells in tissue, research program open
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: fertility preservation in people with cancer
- *Documents:* [Fertility Preservation in People With Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco-24-02782) (2025)
- <sub>`oncolo-171`, checked by an AI acting as a specialist</sub>

**Add monthly ovarian-suppressing injections during chemotherapy to protect the ovaries?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Injections as well as egg or embryo storage / Injections alone when storage is not possible / No injections
- *It depends on:* age, breast or other cancer, chemotherapy drug and dose, eggs or embryos stored already, bleeding risk with low platelets, bone loss
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: fertility preservation in people with cancer
- *Documents:* [Fertility Preservation in People With Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco-24-02782) (2025)
- <sub>`oncolo-172`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Gastrointestinal stromal tumor</b> (3)</summary>

**Give imatinib after removal of a stromal tumor, and stop at three years or go on?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No drug / Stop at three years / Continue beyond three years
- *It depends on:* size, mitotic count and site, tumor rupture, KIT and PDGFRA mutation, side effects and missed doses, drug interactions, patient preference
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* NCCN: gastrointestinal stromal tumors; FDA: imatinib label
- <sub>`oncolo-173`, checked by an AI acting as a specialist</sub>

**Give imatinib before surgery for a localized gastrointestinal stromal tumor?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgery first / Imatinib then surgery / Avapritinib then surgery
- *It depends on:* KIT and PDGFRA mutation, tumor site and size, organ removal avoidable by shrinkage, bleeding or rupture risk, biopsy result
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: gastrointestinal stromal tumors
- <sub>`oncolo-174`, checked by an AI acting as a specialist</sub>

**Which step when a metastatic stromal tumor grows on imatinib?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Raise the imatinib dose / Sunitinib with or without bezuclastinib / Remove or ablate the growing site and continue / Mutation-matched drug
- *It depends on:* missed doses and drug interactions, KIT and PDGFRA mutation, one growing site or many, blood pressure and heart function, performance status
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: bezuclastinib label; NCCN: gastrointestinal stromal tumors
- *Documents:* [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026)
- <sub>`oncolo-175`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Gestational trophoblastic disease</b> (5)</summary>

**Is a flat or rising hCG after a molar pregnancy persistent disease that needs drugs?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Stage and start treatment / Repeat hCG weekly / Second uterine evacuation / Remove the uterus if family complete
- *It depends on:* hCG values over weeks, new pregnancy ruled out, false positive hCG checked, time since evacuation, heavy bleeding, lung or vaginal deposits
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* SOGC: gestational trophoblastic diseases; SGO: gestational trophoblastic disease
- *Documents:* [Guideline No. 408: Management of Gestational Trophoblastic Diseases](https://doi.org/10.1016/j.jogc.2020.03.001) (2021); [Epidemiology, diagnosis, and treatment of gestational trophoblastic disease: A Society of…](https://www.sgo.org/news/gynecologic-oncology-publishes-acog-endorsed-evidence-based-review-on-gtd/) (2021)
- <sub>`oncolo-176`, checked by an AI acting as a specialist</sub>

**Is a high-risk molar pregnancy likely enough to turn into cancer to give preventive chemotherapy?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Weekly hCG checks alone / One preventive course plus hCG checks / Hysterectomy if family complete, then hCG checks
- *It depends on:* complete or partial mole, hCG before evacuation, uterine size, large ovarian cysts, age over 40, ability to attend hCG checks
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SGO: gestational trophoblastic disease; SOGC: gestational trophoblastic diseases
- <sub>`oncolo-304`, draft</sub>

**Give one drug or several for gestational trophoblastic cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Methotrexate / Dactinomycin / Multi-drug regimen / Hysterectomy plus one drug
- *It depends on:* WHO risk score, hCG level, site and number of metastases, months since pregnancy, choriocarcinoma on tissue, earlier chemotherapy
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* SOGC: gestational trophoblastic diseases; SGO: gestational trophoblastic disease
- *Documents:* [Guideline No. 408: Management of Gestational Trophoblastic Diseases](https://doi.org/10.1016/j.jogc.2020.03.001) (2021); [Epidemiology, diagnosis, and treatment of gestational trophoblastic disease: A Society of…](https://www.sgo.org/news/gynecologic-oncology-publishes-acog-endorsed-evidence-based-review-on-gtd/) (2021)
- <sub>`oncolo-177`, checked by an AI acting as a specialist</sub>

**Start low-dose chemotherapy or the full regimen for trophoblastic cancer with bleeding brain or liver spread?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Low-dose etoposide and cisplatin first / Full multi-drug regimen with brain-active doses / Brain or liver procedure to stop bleeding plus chemotherapy
- *It depends on:* neurologic signs, brain bleeding on scan, liver deposits, oxygen level, hCG level, distance from an expert center
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: gestational trophoblastic neoplasia; SGO: gestational trophoblastic disease
- *Documents:* [Epidemiology, diagnosis, and treatment of gestational trophoblastic disease: A Society of…](https://www.sgo.org/news/gynecologic-oncology-publishes-acog-endorsed-evidence-based-review-on-gtd/) (2021)
- <sub>`oncolo-178`, checked by an AI acting as a specialist</sub>

**Which next step when hCG stops falling on single-drug treatment for trophoblastic cancer?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch to the other single drug / Multi-drug regimen / Hysterectomy / Immunotherapy
- *It depends on:* hCG level and trend, drug used, new spread on scans, side effects, wish for children, disease confined to uterus
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SOGC: gestational trophoblastic diseases; NCCN: gestational trophoblastic neoplasia
- *Documents:* [Guideline No. 408: Management of Gestational Trophoblastic Diseases](https://doi.org/10.1016/j.jogc.2020.03.001) (2021)
- <sub>`oncolo-179`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Head and neck cancer drug treatment</b> (5)</summary>

**Give extra chemotherapy before or after chemoradiation for nasopharyngeal cancer?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Chemotherapy first, then chemoradiation / Chemoradiation then low-dose capecitabine / Chemoradiation alone
- *It depends on:* tumor and node stage, Epstein-Barr virus DNA level, kidney function and hearing, performance status, response on MRI
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CSCO/ASCO: stage IB to III nasopharyngeal carcinoma
- *Documents:* [Treatment of Stage IB to III Nasopharyngeal Carcinoma: CSCO-ASCO Guideline Update](https://doi.org/10.1200/jco-26-02648) (2026)
- <sub>`oncolo-180`, checked by an AI acting as a specialist</sub>

**Radiate again when head and neck cancer returns in an area already treated?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Salvage surgery / Repeat radiation, with or without drugs / Drug treatment alone / Comfort-focused care
- *It depends on:* chance of removal by surgery, months since radiation, dose to carotid artery and spinal cord, feeding tube or tracheostomy, tumor volume, performance status
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: head and neck cancers; ASCO: immunotherapy in recurrent and metastatic head and neck cancer
- *Documents:* [Immunotherapy and Biomarker Testing in Recurrent and Metastatic Head and Neck Cancers: ASCO…](https://doi.org/10.1200/jco.22.02328) (2023)
- <sub>`oncolo-181`, checked by an AI acting as a specialist</sub>

**Treat or watch a salivary gland cancer that has spread, and with which drug?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch slow disease / HER2-targeted treatment / Hormone-blocking treatment / Fusion-matched drug or chemotherapy
- *It depends on:* cell type, growth rate, symptoms, HER2 result, androgen receptor result, NTRK or RET fusion
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: salivary gland malignancy
- *Documents:* [Management of Salivary Gland Malignancy: ASCO Guideline](https://doi.org/10.1200/jco.21.00449) (2021)
- <sub>`oncolo-182`, checked by an AI acting as a specialist</sub>

**Use pembrolizumab alone or with chemotherapy first for recurrent or metastatic head and neck cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pembrolizumab alone / Pembrolizumab plus chemotherapy / Cetuximab-based treatment / Palliative care alone
- *It depends on:* PD-L1 score, pace of growth, airway or bleeding threat, performance status, months since last platinum, autoimmune disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: immunotherapy in recurrent and metastatic head and neck cancer; FDA: pembrolizumab label
- *Documents:* [Immunotherapy and Biomarker Testing in Recurrent and Metastatic Head and Neck Cancers: ASCO…](https://doi.org/10.1200/jco.22.02328) (2023)
- <sub>`oncolo-183`, checked by an AI acting as a specialist</sub>

**Which drug with radiation for head and neck cancer when cisplatin is unsafe?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Docetaxel / Cetuximab / Carboplatin with fluorouracil / Radiation alone
- *It depends on:* hearing, eGFR, nerve damage, performance status and age, tumor site and HPV status, heart disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: head and neck cancers
- <sub>`oncolo-184`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Heart effects of cancer drugs</b> (3)</summary>

**Give fluorouracil or capecitabine again after chest pain during treatment?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Never again and change drug / Restart in hospital with monitoring and vessel-relaxing drugs / Change schedule after heart tests are clear
- *It depends on:* ECG and troponin at the time, coronary scan result, curative aim, other drugs that work, infusion or tablets, heart risk factors
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: fluorouracil label; FDA: capecitabine label
- *Also faced in:* [Cardiology](cardiology.md)
- <sub>`oncolo-185`, checked by an AI acting as a specialist</sub>

**Hold a vessel-blocking cancer drug for high blood pressure or protein in the urine?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Add blood pressure drugs and continue / Lower the dose / Hold until controlled / Stop for good
- *It depends on:* home blood pressure, headache or confusion, urine protein amount, kidney trend, tumor control, blood pressure drugs tried
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: bevacizumab label; FDA: lenvatinib label
- <sub>`oncolo-186`, checked by an AI acting as a specialist</sub>

**Pause trastuzumab when a routine echocardiogram shows a fall in heart function?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue with heart medication / Pause and repeat echo / Stop permanently
- *It depends on:* size of drop, absolute ejection fraction, symptoms, blood pressure, curative or palliative intent
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: cardiac dysfunction in survivors of adult cancers; FDA: trastuzumab labeling
- *Documents:* [Prevention and Monitoring of Cardiac Dysfunction in Survivors of Adult Cancers: American…](https://doi.org/10.1200/jco.2016.70.5400) (2017)
- <sub>`oncolo-029`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hypercalcemia of malignancy</b> (3)</summary>

**Treat high calcium or focus on comfort when the cancer has no further treatment?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Treat once and review comfort / Comfort drugs without treating calcium / Full treatment in hospital
- *It depends on:* patient goals, distress from thirst or confusion, last response to treatment, days or weeks to live, place of care, kidney failure
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASCO: palliative care
- *Documents:* [Palliative Care for Patients With Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco.24.00542) (2024)
- <sub>`oncolo-187`, checked by an AI acting as a specialist</sub>

**Which treatment when calcium rises again soon after an intravenous bisphosphonate?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Denosumab / Repeat the bisphosphonate / Steroid if calcitriol is high / Dialysis for a life-threatening level
- *It depends on:* days since last dose, kidney function, vitamin D and calcitriol level, tumor treatment available, confusion or rhythm change, goals of care
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Endocrine Society: hypercalcemia of malignancy
- *Documents:* [Treatment of Hypercalcemia of Malignancy in Adults: An Endocrine Society Clinical Practice…](https://doi.org/10.1210/clinem/dgac621) (2023)
- <sub>`oncolo-188`, checked by an AI acting as a specialist</sub>

**Use denosumab instead of an intravenous bisphosphonate for high calcium when kidneys are failing?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bisphosphonate at adjusted dose / Denosumab / Fluids and calcitonin first / Comfort-focused care
- *It depends on:* eGFR, calcium level, confusion, vitamin D level, earlier bisphosphonate response, goals of care
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Endocrine Society: hypercalcemia of malignancy; FDA: zoledronic acid labeling
- *Documents:* [Treatment of Hypercalcemia of Malignancy in Adults: An Endocrine Society Clinical Practice…](https://doi.org/10.1210/clinem/dgac621) (2023)
- <sub>`oncolo-030`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Immunotherapy side effects</b> (12)</summary>

**Bring in today a patient on immunotherapy who phones with vomiting, dizziness and deep tiredness?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency department now, without waiting for test results to give hydrocortisone / Same-day clinic with cortisol, glucose and salts / Same-day clinician assessment by phone or video, with emergency transfer if worse
- *It depends on:* blood pressure or fainting, headache or vision change, thirst and glucose, drug and weeks since first dose, known adrenal or pituitary problem or missed hydrocortisone, recent steroid stop, able to keep fluids down
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: immune-related adverse events; SITC: immune checkpoint inhibitor adverse events
- *Documents:* [Management of Immune-Related Adverse Events in Patients Treated With Immune Checkpoint…](https://doi.org/10.1200/jco.21.01440) (2021)
- <sub>`oncolo-308`, draft</sub>

**Biopsy the kidney before steroids when creatinine climbs on a checkpoint inhibitor?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Stop suspect drugs, give fluids and recheck / Steroids without biopsy / Biopsy then steroids
- *It depends on:* size and speed of rise, urine protein and cells, acid reducer or anti-inflammatory use, dehydration or blockage, single kidney or bleeding risk, platinum or pemetrexed given
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: immune-related adverse events; SITC: immune checkpoint inhibitor adverse events
- *Documents:* [Society for Immunotherapy of Cancer (SITC) clinical practice guideline on immune checkpoint…](https://doi.org/10.1136/jitc-2021-002435) (2021); [Management of Immune-Related Adverse Events in Patients Treated With Immune Checkpoint…](https://doi.org/10.1200/jco.21.01440) (2021)
- <sub>`oncolo-189`, checked by an AI acting as a specialist</sub>

**Is new breathlessness on a checkpoint inhibitor drug-related lung inflammation, infection or tumor?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Steroids now / Antibiotics and tests first / Bronchoscopy / Treat for both
- *It depends on:* CT pattern, oxygen level, fever, weeks since first dose, prior chest radiation, infection tests
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: immune-related adverse events; NCCN: management of immunotherapy-related toxicities
- *Documents:* [Management of Immune-Related Adverse Events in Patients Treated With Immune Checkpoint…](https://doi.org/10.1200/jco.21.01440) (2021); [Society for Immunotherapy of Cancer (SITC) clinical practice guideline on immune checkpoint…](https://doi.org/10.1136/jitc-2021-002435) (2021)
- <sub>`oncolo-031`, checked by an AI acting as a specialist</sub>

**Treat new anemia or low platelets on a checkpoint inhibitor as an immune side effect?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Hold the drug and start steroids / Marrow test and hematology review first / Urgent plasma exchange pathway if clotting microangiopathy likely / Treat as chemotherapy effect and recheck
- *It depends on:* speed of fall, blood smear, hemolysis tests, ferritin and fever, recent chemotherapy or heparin, marrow metastases
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: immune-related adverse events; SITC: immune checkpoint inhibitor adverse events
- *Documents:* [Management of Immune-Related Adverse Events in Patients Treated With Immune Checkpoint…](https://doi.org/10.1200/jco.21.01440) (2021); [Society for Immunotherapy of Cancer (SITC) clinical practice guideline on immune checkpoint…](https://doi.org/10.1136/jitc-2021-002435) (2021)
- <sub>`oncolo-190`, checked by an AI acting as a specialist</sub>

**Give high-dose steroids with antivirals for new confusion on a checkpoint inhibitor?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antivirals and antibiotics until infection is excluded / Steroids plus antivirals together / Add immune globulin or plasma exchange / Hydrocortisone for suspected adrenal crisis
- *It depends on:* fever, spinal fluid result, brain MRI, seizures, cortisol and sodium, brain or lining metastases
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: immune-related adverse events; SITC: immune checkpoint inhibitor adverse events
- *Documents:* [Society for Immunotherapy of Cancer (SITC) clinical practice guideline on immune checkpoint…](https://doi.org/10.1136/jitc-2021-002435) (2021); [Management of Immune-Related Adverse Events in Patients Treated With Immune Checkpoint…](https://doi.org/10.1200/jco.21.01440) (2021)
- <sub>`oncolo-191`, checked by an AI acting as a specialist</sub>

**Offer a checkpoint inhibitor to a cancer patient with a kidney or liver transplant?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treatment without immunotherapy / Immunotherapy with adjusted rejection drugs and close checks / No cancer drug and comfort care
- *It depends on:* organ transplanted, return to dialysis acceptable, rejection drugs now, other cancer options, time since transplant, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SITC: immune checkpoint inhibitor adverse events
- *Documents:* [Society for Immunotherapy of Cancer (SITC) clinical practice guideline on immune checkpoint…](https://doi.org/10.1136/jitc-2021-002435) (2021)
- <sub>`oncolo-192`, checked by an AI acting as a specialist</sub>

**Start a checkpoint inhibitor in someone who already has an autoimmune disease?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start with specialist co-management / Settle the disease first / Single drug rather than a combination / Choose a treatment without immunotherapy
- *It depends on:* which disease and organ, active now or quiet, immune-suppressing drugs and steroid dose, past life-threatening flare, curative aim, other options
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: immune-related adverse events; SITC: immune checkpoint inhibitor adverse events
- *Documents:* [Society for Immunotherapy of Cancer (SITC) clinical practice guideline on immune checkpoint…](https://doi.org/10.1136/jitc-2021-002435) (2021)
- <sub>`oncolo-193`, checked by an AI acting as a specialist</sub>

**Add a steroid-sparing drug or stop immunotherapy when it causes swollen, painful joints?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pain relief or joint injection and continue / Low-dose steroid and hold / Add a disease-modifying drug and resume / Stop immunotherapy
- *It depends on:* loss of daily function, number of joints, steroid dose needed, tumor response, infection or hepatitis B risk, rheumatology access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: immune-related adverse events; SITC: immune checkpoint inhibitor adverse events
- *Documents:* [Management of Immune-Related Adverse Events in Patients Treated With Immune Checkpoint…](https://doi.org/10.1200/jco.21.01440) (2021); [Society for Immunotherapy of Cancer (SITC) clinical practice guideline on immune checkpoint…](https://doi.org/10.1136/jitc-2021-002435) (2021)
- <sub>`oncolo-194`, checked by an AI acting as a specialist</sub>

**Admit and start high-dose steroids for a troponin rise on a checkpoint inhibitor?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Admit with monitoring and steroids now / Urgent cardiology tests same day / Repeat troponin and hold the drug
- *It depends on:* troponin level and trend, ECG changes, muscle weakness or drooping eyelids, weeks since first dose, combination immunotherapy, echocardiogram
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: immune-related adverse events; NCCN: management of immunotherapy-related toxicities
- *Documents:* [Management of Immune-Related Adverse Events in Patients Treated With Immune Checkpoint…](https://doi.org/10.1200/jco.21.01440) (2021); [Society for Immunotherapy of Cancer (SITC) clinical practice guideline on immune checkpoint…](https://doi.org/10.1136/jitc-2021-002435) (2021)
- <sub>`oncolo-059`, checked by an AI acting as a specialist</sub>

**Admit tonight for drooping eyelids, weak neck or breathlessness on a checkpoint inhibitor?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Admit to a monitored bed with steroids and immune globulin or plasma exchange / Admit for tests and neurology before treatment / Same-day neurology clinic if eyes only
- *It depends on:* breathing force measurements, swallowing, creatine kinase, troponin and ECG, weeks since first dose, combination immunotherapy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: immune-related adverse events; SITC: immune checkpoint inhibitor adverse events
- *Documents:* [Society for Immunotherapy of Cancer (SITC) clinical practice guideline on immune checkpoint…](https://doi.org/10.1136/jitc-2021-002435) (2021); [Management of Immune-Related Adverse Events in Patients Treated With Immune Checkpoint…](https://doi.org/10.1200/jco.21.01440) (2021)
- <sub>`oncolo-195`, checked by an AI acting as a specialist</sub>

**Restart a checkpoint inhibitor after a serious immune side effect has settled?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Restart same drug / Restart single-agent only / Stop permanently
- *It depends on:* organ affected, severity grade, tumor response so far, steroid dose now, other treatment options
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: immune-related adverse events; NCCN: management of immunotherapy-related toxicities
- *Documents:* [Management of Immune-Related Adverse Events in Patients Treated With Immune Checkpoint…](https://doi.org/10.1200/jco.21.01440) (2021); [Society for Immunotherapy of Cancer (SITC) clinical practice guideline on immune checkpoint…](https://doi.org/10.1136/jitc-2021-002435) (2021)
- <sub>`oncolo-033`, checked by an AI acting as a specialist</sub>

**Which drug next when immunotherapy liver inflammation does not settle on steroids?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add mycophenolate / Add tacrolimus or another specialist agent / Liver biopsy first then decide / Transfer for liver failure care
- *It depends on:* bilirubin and clotting, enzyme trend, days on steroids, bile duct pattern, viral hepatitis tests, liver metastases on scan
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: immune-related adverse events; SITC: immune checkpoint inhibitor adverse events
- *Documents:* [Management of Immune-Related Adverse Events in Patients Treated With Immune Checkpoint…](https://doi.org/10.1200/jco.21.01440) (2021); [Society for Immunotherapy of Cancer (SITC) clinical practice guideline on immune checkpoint…](https://doi.org/10.1136/jitc-2021-002435) (2021)
- <sub>`oncolo-196`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Infusion center flow</b> (6)</summary>

**Give a multi-day chemotherapy course in hospital, by home pump or as daily clinic visits?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Admit to hospital / Home pump with a clinic connect and disconnect / Daily infusion center visits
- *It depends on:* regimen and fluid needs, kidney and heart function, distance and transport, helper at home, central line in place, past cycle problems
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`oncolo-323`, draft</sub>

**Who gets the early infusion chairs when tomorrow's list is overfull?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Early chair / Afternoon chair / Injection-only or fast-track slot / Offer another day within the allowed window
- *It depends on:* infusion length, blood tests already back, first dose or repeat, trial timing, travel distance, drug mixing time
- *AI:* ■ acts. Today: early research
- *Guidance to check:* Local policy
- <sub>`oncolo-324`, draft</sub>

**Which nurse should take this high-risk or first-dose infusion patient?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Experienced chemotherapy nurse with a lighter load / Usual assignment with a named back-up / Move to a time with more nurses on duty
- *It depends on:* reaction risk of the drug, nurse chemotherapy training, patients already assigned, line problems, interpreter or memory needs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ONS: infusion center staffing; ASCO/ONS: antineoplastic administration safety standards
- <sub>`oncolo-325`, draft</sub>

**Mix this costly cancer drug before the patient arrives, or wait for the all clear?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Mix early / Wait for blood tests and nurse assessment / Mix early only if another patient could use it
- *It depends on:* drug price, hours the mixed drug stays usable, blood tests back, past cancellations, patient confirmed by phone, pharmacy workload
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`oncolo-326`, draft</sub>

**How long should a patient stay for watching after this antibody infusion or injection?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Leave after the label period / Stay longer in the chair / Short stay after repeated trouble-free doses
- *It depends on:* first or later dose, past reactions, drug label period, lung or heart disease, distance from hospital, adult at home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: product labeling for monoclonal antibodies
- <sub>`oncolo-327`, draft</sub>

**Let the patient drive home after sedating premedicines?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Drive after a wait and alertness check / Go with an escort or ride / Use a non-drowsy premedicine next time and arrange a ride today
- *It depends on:* drugs given and time since, sleepiness now, first time on the regimen, distance, age and other sedatives, someone to drive
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`oncolo-337`, draft</sub>

</details>

<details>
<summary><b>Infusion reaction</b> (3)</summary>

**Who should come when a patient reacts during a cancer drug infusion?**

- *When:* Dose and deliver · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Stop the drug and give chair-side care with the clinic doctor / Stop, give epinephrine for anaphylaxis and call the rapid response team / Stop, give epinephrine for anaphylaxis and call an ambulance from an off-site clinic
- *It depends on:* blood pressure, breathing and oxygen, rash or swelling, minutes since start, past reactions, doctor on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO/ONS: antineoplastic administration safety standards; ONS: infusion reactions
- <sub>`oncolo-334`, draft</sub>

**Use the faster rate for the next antibody infusion, or stay at the slow one?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Faster rate from the label or policy / Standard rate / Restart at the first-dose rate
- *It depends on:* reactions to earlier doses, drug and brand, circulating tumor cell count, heart disease, steroid in the regimen
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: rituximab labeling
- <sub>`oncolo-335`, draft</sub>

**Drop the steroid given before paclitaxel once the first doses caused no reaction?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop the steroid / Lower the steroid / Keep the full set of premedicines
- *It depends on:* number of trouble-free doses, past reactions, diabetes, sleep or mood effects, steroid also needed for vomiting, other drugs in the regimen
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`oncolo-336`, draft</sub>

</details>

<details>
<summary><b>Kidney cancer</b> (4)</summary>

**Remove the kidney when clear cell kidney cancer has already spread?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drug treatment first then reconsider surgery / Remove the kidney first / Leave the kidney in place
- *It depends on:* IMDC risk group, share of tumor in the kidney, bleeding or pain, brain or liver metastases, response to drugs, surgical fitness
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASCO: metastatic clear cell renal cell carcinoma; NCCN: kidney cancer
- *Documents:* [Management of Metastatic Clear Cell Renal Cell Carcinoma: ASCO Guideline](https://doi.org/10.1200/jco.22.00868) (2022)
- *Also faced in:* [Urology](urology.md)
- <sub>`oncolo-197`, checked by an AI acting as a specialist</sub>

**Which first treatment for metastatic non-clear cell kidney cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Targeted pill plus immunotherapy / Targeted pill alone / Platinum chemotherapy / Clinical trial
- *It depends on:* cell type on expert review, MET and fumarate hydratase gene results, sickle cell trait, tumor burden, autoimmune disease, performance status
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: kidney cancer
- <sub>`oncolo-198`, checked by an AI acting as a specialist</sub>

**Which first-line treatment for metastatic clear cell kidney cancer, or watch first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Immunotherapy plus targeted pill / Two immunotherapy drugs / Active surveillance / Targeted pill alone
- *It depends on:* IMDC risk group, tumor burden, symptoms, sarcomatoid features, autoimmune disease, liver or bone metastases
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASCO: metastatic clear cell renal cell carcinoma; NCCN: kidney cancer
- *Documents:* [Management of Metastatic Clear Cell Renal Cell Carcinoma: ASCO Guideline](https://doi.org/10.1200/jco.22.00868) (2022)
- <sub>`oncolo-060`, checked by an AI acting as a specialist</sub>

**Which treatment after immunotherapy fails in metastatic clear cell kidney cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cabozantinib / Belzutifan plus lenvatinib / Belzutifan alone / Lenvatinib plus everolimus
- *It depends on:* earlier targeted pill, IMDC risk group, hemoglobin and oxygen level, blood pressure, bone or liver metastases, pregnancy possible
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: belzutifan label; ASCO: metastatic clear cell renal cell carcinoma
- *Documents:* [Management of Metastatic Clear Cell Renal Cell Carcinoma: ASCO Guideline](https://doi.org/10.1200/jco.22.00868) (2022); [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026)
- <sub>`oncolo-199`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Liver cancer drug treatment</b> (4)</summary>

**Give systemic drugs for advanced liver cancer when cirrhosis is Child-Pugh B?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Single immunotherapy drug / Targeted pill at reduced start / Treat the liver first and reassess / Supportive care alone
- *It depends on:* Child-Pugh points, reversible cause of decompensation, varices and bleeding, performance status, hepatitis B treatment, tumor share of liver failure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: advanced hepatocellular carcinoma; AASLD: hepatocellular carcinoma
- *Documents:* [Systemic Therapy for Advanced Hepatocellular Carcinoma: ASCO Guideline Update](https://doi.org/10.1200/jco.23.02745) (2024)
- <sub>`oncolo-200`, checked by an AI acting as a specialist</sub>

**Use immunotherapy or a targeted pill for liver cancer in a transplant recipient or with autoimmune disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Targeted pill / Immunotherapy after specialist team review / Supportive care
- *It depends on:* which organ and years since transplant, rejection history, autoimmune disease activity and organ, steroid dose, blood pressure and bleeding risk, tumor speed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: advanced hepatocellular carcinoma; AASLD: hepatocellular carcinoma
- *Documents:* [Systemic Therapy for Advanced Hepatocellular Carcinoma: ASCO Guideline Update](https://doi.org/10.1200/jco.23.02745) (2024)
- <sub>`oncolo-201`, checked by an AI acting as a specialist</sub>

**Which first drug treatment for advanced liver cancer with well-preserved liver function?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Atezolizumab plus bevacizumab / Two immunotherapy drugs / Targeted pill alone / Supportive care alone
- *It depends on:* varices and bleeding risk, autoimmune disease or transplant, Child-Pugh points, portal vein invasion, hepatitis B treatment, performance status
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: advanced hepatocellular carcinoma; FDA: nivolumab and ipilimumab labels
- *Documents:* [Systemic Therapy for Advanced Hepatocellular Carcinoma: ASCO Guideline Update](https://doi.org/10.1200/jco.23.02745) (2024)
- *Also faced in:* [Gastroenterology and liver](gastroenterology-and-liver.md)
- <sub>`oncolo-202`, checked by an AI acting as a specialist</sub>

**Which treatment when liver cancer progresses on first-line immunotherapy?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Targeted pill / Different immunotherapy combination / Ramucirumab / Supportive care alone
- *It depends on:* first regimen used, alpha-fetoprotein level, Child-Pugh class, bleeding risk, earlier immune side effects, growth in one site or many
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: advanced hepatocellular carcinoma; NCCN: hepatocellular carcinoma
- *Documents:* [Systemic Therapy for Advanced Hepatocellular Carcinoma: ASCO Guideline Update](https://doi.org/10.1200/jco.23.02745) (2024)
- <sub>`oncolo-203`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Lung cancer</b> (19)</summary>

**Send a blood-based tumor DNA test when tissue is too scant for full gene testing?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Blood test now / Repeat tissue biopsy / Do both together
- *It depends on:* tissue left in block, smoking history, disease burden, risk of repeat biopsy, urgency of treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: non-small cell lung cancer; CMS: next-generation sequencing coverage for advanced cancer
- *Documents:* [Therapy for Stage IV Non-Small Cell Lung Cancer With Driver Alterations: ASCO Living…](https://doi.org/10.1200/jco-26-02597) (2026)
- <sub>`oncolo-035`, checked by an AI acting as a specialist</sub>

**Can a person with existing lung scarring safely have immunotherapy or chest radiation for lung cancer?**

- *When:* Risk and prognosis · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Go ahead with close lung checks / Choose treatment without immunotherapy or radiation / Lung specialist review first / Symptom-focused care
- *It depends on:* scarring pattern and extent on CT, oxygen need, lung function, autoimmune disease, chance of cure, other options
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: non-small cell lung cancer; FDA: durvalumab label
- <sub>`oncolo-204`, checked by an AI acting as a specialist</sub>

**Choose surgery or focused radiation for stage I lung cancer when lung function is borderline?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lobectomy / Smaller resection / Stereotactic radiation / Image-guided ablation
- *It depends on:* predicted lung function after surgery, tumor size and location, heart disease, frailty, patient preference
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* CHEST: early-stage non-small cell lung cancer; ASTRO: SBRT for early-stage lung cancer
- *Documents:* [Management of Patients With Early-Stage Non-Small Cell Lung Cancer: An American College of…](https://doi.org/10.1016/j.chest.2025.06.023) (2025)
- <sub>`oncolo-036`, checked by an AI acting as a specialist</sub>

**Give cancer drugs to a person with metastatic lung cancer who is too weak to work or care for self?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Targeted drug if a driver gene is found / Immunotherapy alone / Lower-intensity chemotherapy / Palliative care without cancer drugs
- *It depends on:* cause of weakness (tumor or other illness), driver gene, PD-L1 level, brain metastases, patient goals, organ function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: non-small cell lung cancer; ASCO: palliative care
- *Documents:* [Palliative Care for Patients With Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco.24.00542) (2024)
- <sub>`oncolo-205`, checked by an AI acting as a specialist</sub>

**Give chemotherapy and radiation together or in sequence for stage III lung cancer that cannot be removed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Chemotherapy and radiation together / Chemotherapy then radiation / Shortened-course radiation alone / Symptom-focused treatment
- *It depends on:* performance status, lung function, size of area to radiate, weight loss, kidney function and hearing, lung scarring on CT
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: stage III non-small cell lung cancer; ASTRO: stage III non-small cell lung cancer
- *Documents:* [Management of Stage III Non-Small-Cell Lung Cancer: ASCO Guideline](https://doi.org/10.1200/jco.21.02528) (2022); [ASTRO Radiation Therapy Summary of the ASCO Guideline on Management of Stage III Non-Small…](https://doi.org/10.1016/j.prro.2023.01.005) (2023)
- <sub>`oncolo-206`, checked by an AI acting as a specialist</sub>

**Give immunotherapy with chemotherapy before resection of stage II or III lung cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Chemoimmunotherapy first / Surgery first, then drugs / Osimertinib-based treatment first if EGFR-mutated / Chemoradiation instead
- *It depends on:* EGFR and ALK status, PD-L1 level, node stage, resectability, autoimmune disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: non-small cell lung cancer; ASCO: stage III non-small cell lung cancer
- *Documents:* [Management of Stage III Non-Small-Cell Lung Cancer: ASCO Guideline](https://doi.org/10.1200/jco.21.02528) (2022); [The Society of Thoracic Surgeons Expert Consensus on the Multidisciplinary Management and…](https://doi.org/10.1016/j.athoracsur.2024.09.041) (2025)
- *Also faced in:* [Heart, chest and vascular surgery](heart-chest-and-vascular-surgery.md)
- <sub>`oncolo-037`, checked by an AI acting as a specialist</sub>

**Give the matched drug first or chemoimmunotherapy first for a HER2, MET, KRAS or BRAF change?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Matched drug first / Chemotherapy with or without immunotherapy, then matched drug / Immunotherapy alone if PD-L1 is high
- *It depends on:* exact gene change, approved for first-line use or not, PD-L1 level, smoking history, brain metastases, lung or heart disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: stage IV non-small cell lung cancer with driver alterations
- *Documents:* [Therapy for Stage IV Non-Small Cell Lung Cancer With Driver Alterations: ASCO Living…](https://doi.org/10.1200/jco-26-02597) (2026); [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026)
- <sub>`oncolo-207`, checked by an AI acting as a specialist</sub>

**Hold immunotherapy back until gene results return in newly found metastatic lung cancer?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Chemotherapy alone until results return / Rush blood DNA test and wait / Start chemotherapy with immunotherapy now
- *It depends on:* organ threat, never or light smoker, days until results, PD-L1 level, tissue left, cell type
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: non-small cell lung cancer; ASCO: stage IV non-small cell lung cancer with driver alterations
- *Documents:* [Therapy for Stage IV Non-Small Cell Lung Cancer With Driver Alterations: ASCO Living…](https://doi.org/10.1200/jco-26-02597) (2026)
- <sub>`oncolo-208`, checked by an AI acting as a specialist</sub>

**Use immunotherapy alone or add chemotherapy when PD-L1 is high in metastatic lung cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Immunotherapy alone / Add chemotherapy / Wait for gene results first
- *It depends on:* PD-L1 percentage, tumor burden and symptoms, smoking history, gene results, performance status
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: stage IV non-small cell lung cancer; NCCN: non-small cell lung cancer
- *Documents:* [Therapy for Stage IV Non-Small Cell Lung Cancer Without Driver Alterations: ASCO Living…](https://doi.org/10.1200/jco-25-02825) (2026)
- <sub>`oncolo-038`, checked by an AI acting as a specialist</sub>

**Which drug should follow chemoradiation for stage III lung cancer that cannot be removed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Durvalumab / Osimertinib if EGFR-mutated / Observation / Delay until lung inflammation settles
- *It depends on:* EGFR and ALK result, growth on the scan after radiation, lung inflammation, autoimmune disease, performance status, PD-L1 level
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: stage III non-small cell lung cancer; FDA: osimertinib label
- *Documents:* [ASTRO Radiation Therapy Summary of the ASCO Guideline on Management of Stage III Non-Small…](https://doi.org/10.1016/j.prro.2023.01.005) (2023)
- <sub>`oncolo-209`, checked by an AI acting as a specialist</sub>

**Which drug treatment after lung cancer surgery when none was given beforehand?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Chemotherapy then immunotherapy / Targeted drug for EGFR or ALK change, with or without chemotherapy first / Chemotherapy alone / Observation
- *It depends on:* stage, EGFR and ALK result, PD-L1 level, recovery from surgery, kidney function and hearing, autoimmune disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CHEST: early-stage non-small cell lung cancer; ASCO: adjuvant therapy for resected non-small cell lung cancer
- *Documents:* [Management of Patients With Early-Stage Non-Small Cell Lung Cancer: An American College of…](https://doi.org/10.1016/j.chest.2025.06.023) (2025); [Adjuvant Systemic Therapy and Adjuvant Radiation Therapy for Stage I-IIIA Completely Resected…](https://doi.org/10.1200/jco.22.00051) (2022)
- <sub>`oncolo-210`, checked by an AI acting as a specialist</sub>

**Which first drug for metastatic lung cancer with an ALK fusion?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lorlatinib / Alectinib / Brigatinib / Ensartinib
- *It depends on:* brain metastases, mood or memory disorder, cholesterol, slow pulse or heart block, liver tests, drug interactions
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: stage IV non-small cell lung cancer with driver alterations; FDA: lorlatinib label
- *Documents:* [Therapy for Stage IV Non-Small Cell Lung Cancer With Driver Alterations: ASCO Living…](https://doi.org/10.1200/jco-26-02597) (2026); [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026)
- <sub>`oncolo-211`, checked by an AI acting as a specialist</sub>

**Which first-line drugs for metastatic lung cancer with no driver gene and low or absent PD-L1?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Chemotherapy plus one immunotherapy drug / Short chemotherapy plus two immunotherapy drugs / Two immunotherapy drugs / Chemotherapy alone
- *It depends on:* squamous or not, exact PD-L1 level, STK11 or KEAP1 change, brain metastases, performance status, autoimmune disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: stage IV non-small cell lung cancer without driver alterations
- *Documents:* [Therapy for Stage IV Non-Small Cell Lung Cancer Without Driver Alterations: ASCO Living…](https://doi.org/10.1200/jco-25-02825) (2026)
- <sub>`oncolo-212`, checked by an AI acting as a specialist</sub>

**Which first-line treatment for metastatic lung cancer with a common EGFR mutation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Osimertinib alone / Osimertinib plus chemotherapy / Amivantamab plus lazertinib
- *It depends on:* brain metastases, mutation subtype, other gene changes in tumor, disease burden, fitness, tolerance for infusions and skin effects
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: non-small cell lung cancer; ASCO: stage IV non-small cell lung cancer with driver alterations
- *Documents:* [Therapy for Stage IV Non-Small Cell Lung Cancer With Driver Alterations: ASCO Living…](https://doi.org/10.1200/jco-26-02597) (2026)
- <sub>`oncolo-061`, checked by an AI acting as a specialist</sub>

**Which treatment when ALK or ROS1 lung cancer grows on its first targeted pill?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Next-generation pill / Focused radiation to growing spots and stay on the pill / Platinum and pemetrexed chemotherapy / Repeat gene test first
- *It depends on:* drugs already used, resistance mutation on repeat testing, growth in the brain, number of growing spots, side effects, organ threat
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: stage IV non-small cell lung cancer with driver alterations; FDA: neladalkib and zidesamtinib labels
- *Documents:* [Therapy for Stage IV Non-Small Cell Lung Cancer With Driver Alterations: ASCO Living…](https://doi.org/10.1200/jco-26-02597) (2026); [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026)
- <sub>`oncolo-213`, checked by an AI acting as a specialist</sub>

**Which treatment when EGFR-mutated lung cancer grows on osimertinib?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat biopsy or blood DNA test first / Platinum chemotherapy, with or without amivantamab / Focused radiation to few growing spots and stay on osimertinib / Small cell regimen if transformed
- *It depends on:* small cell change or MET gain on repeat biopsy, first-line partner drug, few or many growing spots, brain metastases, fitness, past lung inflammation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: stage IV non-small cell lung cancer with driver alterations
- *Documents:* [Therapy for Stage IV Non-Small Cell Lung Cancer With Driver Alterations: ASCO Living…](https://doi.org/10.1200/jco-26-02597) (2026)
- <sub>`oncolo-214`, checked by an AI acting as a specialist</sub>

**Which treatment when lung cancer without a driver gene grows after chemotherapy and immunotherapy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Docetaxel, with or without ramucirumab / MET-directed antibody-drug conjugate if nonsquamous with high MET protein / Trastuzumab deruxtecan if HER2 protein is 3+ / Clinical trial or symptom-focused care
- *It depends on:* time on immunotherapy, squamous or not, MET protein level, HER2 protein level, performance status, coughing blood, nerve damage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: stage IV non-small cell lung cancer without driver alterations; FDA: telisotuzumab vedotin label
- *Documents:* [Therapy for Stage IV Non-Small Cell Lung Cancer Without Driver Alterations: ASCO Living…](https://doi.org/10.1200/jco-25-02825) (2026); [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026)
- <sub>`oncolo-215`, checked by an AI acting as a specialist</sub>

**Continue immunotherapy after surgery when it was already given before the lung cancer was removed?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Complete the planned course / Stop and observe / Join a trial of stronger treatment if much tumor was left
- *It depends on:* live tumor left in the specimen, positive nodes at surgery, side effects so far, PD-L1 level, recovery from surgery, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: non-small cell lung cancer; FDA: pembrolizumab, nivolumab and durvalumab labels
- <sub>`oncolo-216`, checked by an AI acting as a specialist</sub>

**Stop or continue immunotherapy after two years when metastatic lung cancer is controlled?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and follow with scans / Continue until growth or side effects / PET or biopsy of remaining spots first
- *It depends on:* response on scan or PET, side effects, PD-L1 level, chemotherapy given alongside, visit and cost burden, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: non-small cell lung cancer
- <sub>`oncolo-317`, draft</sub>

</details>

<details>
<summary><b>Malignant fluid collections</b> (2)</summary>

**Repeat drainage or place a tunneled drain for cancer fluid in the belly?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat drainage when needed / Tunneled drain at home / Water tablets if liver pressure is the cause / Change cancer drug and watch
- *It depends on:* how fast fluid returns, life expectancy, infection or low neutrophils, separate pockets on scan, liver disease or tumor as cause, home nursing
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: device labeling for tunneled peritoneal catheters
- *Also faced in:* [Geriatrics and palliative care](geriatrics-and-palliative-care.md)
- <sub>`oncolo-217`, checked by an AI acting as a specialist</sub>

**Which drainage for cancer fluid around the heart, and how to stop it coming back?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Needle drainage with a drain left in / Surgical window / Drain then start effective cancer drug / Comfort care without drainage
- *It depends on:* blood pressure and heart rate, echo signs of tamponade, platelets and anticoagulant, life expectancy, tumor likely to respond to drugs, earlier drainage
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCI: PDQ cardiopulmonary syndromes
- <sub>`oncolo-218`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Metastatic breast cancer</b> (12)</summary>

**Is a faint or barely visible HER2 stain truly HER2-low or ultralow, opening antibody-drug conjugate treatment?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Accept as HER2-low / Second pathologist review / Test another specimen
- *It depends on:* stain score, gene amplification result, specimen age, earlier biopsies, metastatic site
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO/CAP: HER2 testing in breast cancer; FDA: fam-trastuzumab deruxtecan label
- *Documents:* [Human Epidermal Growth Factor Receptor 2 Testing in Breast Cancer: ASCO-College of American…](https://doi.org/10.1200/jco.22.02864) (2023); [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026)
- <sub>`oncolo-039`, checked by an AI acting as a specialist</sub>

**Remove the breast tumor when breast cancer has already spread at diagnosis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drug treatment alone / Surgery for symptoms only / Surgery after lasting control elsewhere / Breast radiation for local control
- *It depends on:* response to drugs, bleeding or ulceration, number of metastases, receptor subtype, surgical fitness, patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: breast cancer
- <sub>`oncolo-219`, checked by an AI acting as a specialist</sub>

**Start a brain-active HER2 drug first or radiate small brain metastases that cause no symptoms?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Focused radiation then drugs / Tucatinib-based drugs first with close MRI / Trastuzumab deruxtecan first with close MRI / Whole-brain radiation sparing the hippocampus
- *It depends on:* size and number of lesions, swelling on MRI, prior brain radiation, HER2 drugs used, disease outside the brain, access to frequent MRI
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: advanced HER2-positive breast cancer and brain metastases; ASCO/SNO/ASTRO: treatment of brain metastases
- *Documents:* [Management of Advanced Human Epidermal Growth Factor Receptor 2-Positive Breast Cancer and…](https://doi.org/10.1200/jco.22.00520) (2022); [Treatment for Brain Metastases: ASCO-SNO-ASTRO Guideline](https://doi.org/10.1200/jco.21.02314) (2022)
- <sub>`oncolo-220`, checked by an AI acting as a specialist</sub>

**Start chemotherapy or a CDK4/6 combination when hormone-positive spread threatens liver or lung?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* CDK4/6 inhibitor plus hormone drug / Combination chemotherapy / Single-agent chemotherapy at adjusted dose / Comfort-focused care
- *It depends on:* bilirubin and liver enzyme trend, oxygen level, speed of decline, prior treatment, performance status, blood counts
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: endocrine and targeted therapy for metastatic breast cancer; NCCN: breast cancer
- <sub>`oncolo-221`, checked by an AI acting as a specialist</sub>

**Which antibody-drug conjugate or chemotherapy when hormone-positive disease outgrows hormone drugs?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Trastuzumab deruxtecan if HER2-low or ultralow / Sacituzumab govitecan / Datopotamab deruxtecan / Capecitabine or a taxane
- *It depends on:* HER2 stain level, prior metastatic chemotherapy, lung disease, eye surface disease, UGT1A1 result and neutrophils, earlier antibody-drug conjugate
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: fam-trastuzumab deruxtecan label; ASCO: chemotherapy and targeted therapy for metastatic breast cancer
- *Documents:* [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026)
- <sub>`oncolo-222`, checked by an AI acting as a specialist</sub>

**Which first treatment for metastatic HER2-positive breast cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Trastuzumab deruxtecan plus pertuzumab / Taxane plus trastuzumab and pertuzumab / HER2 antibodies plus hormone drug without chemotherapy
- *It depends on:* ejection fraction, lung disease, brain metastases, hormone receptor status, time since adjuvant HER2 drugs, frailty
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: fam-trastuzumab deruxtecan label; ASCO: advanced HER2-positive breast cancer
- *Documents:* [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026); [Systemic Therapy for Advanced Human Epidermal Growth Factor Receptor 2-Positive Breast Cancer:…](https://doi.org/10.1200/jco.22.00519) (2022)
- <sub>`oncolo-223`, checked by an AI acting as a specialist</sub>

**Which first treatment for metastatic triple-negative breast cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Sacituzumab govitecan plus pembrolizumab / Chemotherapy plus pembrolizumab / Sacituzumab govitecan or datopotamab deruxtecan alone / PARP inhibitor or platinum if BRCA altered
- *It depends on:* PD-L1 score, BRCA status, time since early-stage drugs, prior immunotherapy, autoimmune disease, lung or eye disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: sacituzumab govitecan and datopotamab deruxtecan labels; NCCN: breast cancer
- *Documents:* [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026)
- <sub>`oncolo-224`, checked by an AI acting as a specialist</sub>

**Which first treatment for newly metastatic hormone-positive, HER2-negative breast cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Aromatase inhibitor plus CDK4/6 inhibitor / Fulvestrant plus CDK4/6 inhibitor / Inavolisib added if PIK3CA changed and early relapse / Hormone drug alone in frailty
- *It depends on:* time since adjuvant hormone therapy ended, PIK3CA and ESR1 changes, organ threat, heart rhythm and clot risk, blood sugar, menopausal status
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: endocrine and targeted therapy for metastatic breast cancer; FDA: inavolisib label
- <sub>`oncolo-225`, checked by an AI acting as a specialist</sub>

**Which treatment after a CDK4/6 inhibitor stops working in hormone-positive metastatic breast cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Newer oral estrogen receptor blocker, alone or with abemaciclib or everolimus / Pathway inhibitor plus fulvestrant / PARP inhibitor if BRCA altered / Chemotherapy or antibody-drug conjugate
- *It depends on:* ESR1 mutation in blood, PI3K pathway gene changes, BRCA status, HER2-low status, time on prior therapy, organ threat
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: endocrine and targeted therapy for metastatic breast cancer; NCCN: breast cancer
- *Documents:* [Testing for ESR1 Mutations to Guide Therapy for Hormone Receptor-Positive, Human Epidermal…](https://doi.org/10.1200/jco.23.00638) (2023); [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026)
- <sub>`oncolo-040`, checked by an AI acting as a specialist</sub>

**Change the hormone drug when blood shows an ESR1 mutation but scans show no growth?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch to camizestrant and keep the CDK4/6 inhibitor / Stay on treatment until scans show growth / Repeat scan early then decide
- *It depends on:* ESR1 result and test used, time on CDK4/6 inhibitor, symptoms, latest scan, visual or heart rate problems, cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: camizestrant label
- *Documents:* [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026)
- <sub>`oncolo-226`, checked by an AI acting as a specialist</sub>

**Stop trastuzumab deruxtecan for good when a scan shows new lung shadowing?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Hold, consider steroids and restart once cleared if no symptoms / Stop for good and give steroids now / Hold and look for infection before deciding
- *It depends on:* cough or breathlessness, oxygen level, CT pattern, infection tests, time to clearing, prior chest radiation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: fam-trastuzumab deruxtecan label
- <sub>`oncolo-227`, checked by an AI acting as a specialist</sub>

**Which drugs to keep once first chemotherapy has controlled HER2-positive metastatic breast cancer?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Trastuzumab and pertuzumab alone / Add tucatinib / Add palbociclib and hormone drug if hormone-positive / Add hormone drug only
- *It depends on:* hormone receptor status, brain metastases, liver tests, diarrhea, neutrophil count, response on scan
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: tucatinib and palbociclib labels; ASCO: advanced HER2-positive breast cancer
- *Documents:* [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026)
- <sub>`oncolo-228`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Neuroendocrine tumor</b> (4)</summary>

**Start a somatostatin drug or observe a slow-growing metastatic neuroendocrine tumor?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Observe with scans / Somatostatin drug
- *It depends on:* hormone symptoms, tumor burden, growth between scans, grade and Ki-67, receptor PET uptake, gallstones and diabetes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: gastroenteropancreatic neuroendocrine tumors
- *Documents:* [Systemic Therapy for Tumor Control in Metastatic Well-Differentiated Gastroenteropancreatic…](https://doi.org/10.1200/jco.23.01529) (2023)
- <sub>`oncolo-229`, checked by an AI acting as a specialist</sub>

**Treat a high-grade neuroendocrine cancer with platinum chemotherapy or as a slower tumor?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Platinum plus etoposide / Capecitabine plus temozolomide / Radioligand treatment / Supportive care
- *It depends on:* well or poorly differentiated on expert review, Ki-67, receptor PET and FDG PET uptake, speed of growth, RB1 and TP53 results, performance status
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: gastroenteropancreatic neuroendocrine tumors; NCCN: neuroendocrine and adrenal tumors
- *Documents:* [Systemic Therapy for Tumor Control in Metastatic Well-Differentiated Gastroenteropancreatic…](https://doi.org/10.1200/jco.23.01529) (2023)
- <sub>`oncolo-230`, checked by an AI acting as a specialist</sub>

**Give preventive octreotide before surgery or liver embolization in carcinoid syndrome?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Preventive octreotide / Octreotide and vasopressors on standby / Postpone until symptoms are controlled
- *It depends on:* flushing and diarrhea control, liver tumor burden, carcinoid heart disease, type of procedure, last long-acting dose, past crisis
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: symptom management of neuroendocrine tumors; NANETS: midgut neuroendocrine tumors
- *Documents:* [Symptom Management for Well-Differentiated Gastroenteropancreatic Neuroendocrine Tumors: ASCO…](https://doi.org/10.1200/op-25-00133) (2026); [International expert consensus on perioperative management of carcinoid crisis](https://doi.org/10.1093/bjsopen/zrag159) (2026)
- *Also faced in:* [Anesthesia and pain](anesthesia-and-pain.md)
- <sub>`oncolo-231`, checked by an AI acting as a specialist</sub>

**Which treatment next when a neuroendocrine tumor grows on a somatostatin drug?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Radioligand treatment / Everolimus / Cabozantinib or sunitinib / Capecitabine plus temozolomide
- *It depends on:* pancreas or other site, receptor PET uptake, grade and speed of growth, bulky symptoms, diabetes, high blood pressure, earlier radioligand
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: gastroenteropancreatic neuroendocrine tumors; FDA: cabozantinib label
- *Documents:* [Systemic Therapy for Tumor Control in Metastatic Well-Differentiated Gastroenteropancreatic…](https://doi.org/10.1200/jco.23.01529) (2023); [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026)
- <sub>`oncolo-232`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Oligometastatic cancer</b> (3)</summary>

**Do these few spots count as limited spread worth aiming for long control?**

- *When:* Risk and prognosis · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Refer to a tumor board for local treatment to all sites / Systemic drug and rescan in months / Biopsy a doubtful spot first
- *It depends on:* number of sites on PET and brain MRI, biopsy of a spot, months since first cancer, growth rate, primary controlled, every site treatable safely
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASTRO/ESTRO: oligometastatic non-small cell lung cancer
- *Documents:* [Treatment of Oligometastatic Non-Small Cell Lung Cancer: An ASTRO/ESTRO Clinical Practice…](https://doi.org/10.1016/j.prro.2023.04.004) (2023)
- <sub>`oncolo-233`, checked by an AI acting as a specialist</sub>

**Give ablative radiation to every visible site when cancer has spread to only a few places?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Standard drugs alone / Ablative radiation to all sites plus drugs / Ablative radiation now and drugs deferred / Surgery for selected sites
- *It depends on:* number and location of metastases, primary controlled, cancer type, time since diagnosis, systemic options, prior radiation nearby
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASTRO/ESTRO: oligometastatic non-small cell lung cancer; NCCN: non-small cell lung cancer
- *Documents:* [Treatment of Oligometastatic Non-Small Cell Lung Cancer: An ASTRO/ESTRO Clinical Practice…](https://doi.org/10.1016/j.prro.2023.04.004) (2023)
- <sub>`oncolo-062`, checked by an AI acting as a specialist</sub>

**Treat the one or two growing sites and keep the same drug, or change the drug?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Local treatment and keep the drug / Change the drug / Rebiopsy or blood gene test first / Watch slow growth
- *It depends on:* number of growing sites, time on the drug, new resistance gene change, symptoms, next drug available, safe to radiate
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASTRO/ESTRO: oligometastatic non-small cell lung cancer
- *Documents:* [Treatment of Oligometastatic Non-Small Cell Lung Cancer: An ASTRO/ESTRO Clinical Practice…](https://doi.org/10.1016/j.prro.2023.04.004) (2023)
- <sub>`oncolo-234`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Oral cancer drugs</b> (2)</summary>

**What to advise when a patient vomits or forgets a cancer pill?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Skip it and take the next dose on time / Take it late within the label window / Pause and speak to the clinic first
- *It depends on:* drug and schedule, hours since the dose was due, whole pill seen in vomit, doses missed in a row, side effects now
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO/NCODA: dispensing standards; FDA: product labeling
- <sub>`oncolo-345`, draft</sub>

**Who checks that a newly prescribed cancer pill arrived, was started and is taken correctly?**

- *When:* Monitor · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Clinic pharmacist call within days / Nurse call before the first blood test / Specialty pharmacy call with a report back to clinic
- *It depends on:* pharmacy type, delivery date, cover approved, pill burden and schedule, memory or language needs, first blood test date
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO/NCODA: dispensing standards
- *Documents:* [Medically Integrated Dispensing Pharmacy: ASCO-Network for Collaborative Oncology Development…](https://doi.org/10.1200/OP-25-00279) (2025)
- <sub>`oncolo-346`, draft</sub>

</details>

<details>
<summary><b>Ovarian cancer</b> (8)</summary>

**Give chemotherapy or observe after complete surgery for stage I ovarian cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Observation / Three cycles of platinum chemotherapy / Six cycles of platinum chemotherapy / Complete the staging surgery first
- *It depends on:* substage and rupture of the tumor, grade and cell type, completeness of staging, fertility wishes, kidney function, nerve problems
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: ovarian cancer
- *Also faced in:* [Obstetrics and gynecology](obstetrics-and-gynecology.md)
- <sub>`oncolo-235`, checked by an AI acting as a specialist</sub>

**Give chemotherapy or watch after fertility-sparing surgery for an ovarian germ cell tumor?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surveillance with markers and scans / Bleomycin, etoposide and cisplatin / Shortened or bleomycin-free platinum regimen
- *It depends on:* cell type, stage and rupture, tumor grade, AFP and hCG fall after surgery, child or adult, reliability for monitoring
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: ovarian cancer; NCI: PDQ ovarian germ cell tumors treatment
- <sub>`oncolo-236`, checked by an AI acting as a specialist</sub>

**Offer a PARP inhibitor after first-line chemotherapy for advanced ovarian cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* PARP inhibitor alone / PARP inhibitor plus bevacizumab / Bevacizumab alone / Observation
- *It depends on:* BRCA status, homologous recombination result, response to platinum, blood counts, bevacizumab use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: PARP inhibitors in ovarian cancer; FDA: niraparib label
- *Documents:* [PARP Inhibitors in the Management of Ovarian Cancer: ASCO Living Guideline, Version 2026.1.0](https://doi.org/10.1200/jco-26-02412) (2026); [Updates in US Food and Drug Administration approvals for poly-ADP-ribose polymerase inhibitors…](https://doi.org/10.1016/j.ygyno.2025.11.020) (2026)
- *Also faced in:* [Obstetrics and gynecology](obstetrics-and-gynecology.md)
- <sub>`oncolo-041`, checked by an AI acting as a specialist</sub>

**Operate again when a removed ovarian cyst turns out to be a borderline tumor?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ultrasound follow-up / Remove the affected ovary and tube / Staging surgery / Complete surgery after childbearing
- *It depends on:* cyst removal or whole ovary, implants seen, invasive features on expert review, wish for children, other ovary, cell type
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: ovarian cancer
- <sub>`oncolo-237`, checked by an AI acting as a specialist</sub>

**Which drug to add to platinum chemotherapy for platinum-sensitive ovarian cancer relapse?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Two-drug platinum chemotherapy alone / Add bevacizumab and continue it / Follow with a PARP inhibitor if BRCA altered and never used / Non-platinum drug if allergic
- *It depends on:* BRCA status, PARP inhibitor used before, bevacizumab used before, bowel involvement, blood pressure and clots, platinum allergy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: ovarian cancer recurrence; ASCO: PARP inhibitors in ovarian cancer
- *Documents:* [Systemic Treatment of Ovarian Cancer Recurrence: ASCO Living Guideline, Version 2026.1.0](https://doi.org/10.1200/jco-26-01591) (2026); [PARP Inhibitors in the Management of Ovarian Cancer: ASCO Living Guideline, Version 2026.1.0](https://doi.org/10.1200/jco-26-02412) (2026)
- <sub>`oncolo-238`, checked by an AI acting as a specialist</sub>

**Which treatment when low-grade serous ovarian cancer returns?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Second surgery / Aromatase inhibitor or fulvestrant / Avutometinib plus defactinib / Chemotherapy with or without bevacizumab
- *It depends on:* KRAS result, chance of complete removal, hormone drugs used, heart and eye health, pace of growth, symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: avutometinib and defactinib label; NCCN: ovarian cancer
- *Documents:* [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026); [FDA grants accelerated approval to the combination of avutometinib and defactinib for…](https://www.fda.gov/drugs/resources-information-approved-drugs/fda-grants-accelerated-approval-combination-avutometinib-and-defactinib-kras-mutated-recurrent-low) (2025)
- *Also faced in:* [Obstetrics and gynecology](obstetrics-and-gynecology.md)
- <sub>`oncolo-239`, checked by an AI acting as a specialist</sub>

**Do a bone marrow test when blood counts stay low on a PARP inhibitor?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Hold the drug and repeat counts weekly / Bone marrow test now / Restart at a lower dose after recovery
- *It depends on:* weeks since drug held, number of low cell lines, red cell size, abnormal cells on smear, months of PARP and platinum use, B12 and folate
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: PARP inhibitors in ovarian cancer; FDA: niraparib label
- *Documents:* [PARP Inhibitors in the Management of Ovarian Cancer: ASCO Living Guideline, Version 2026.1.0](https://doi.org/10.1200/jco-26-02412) (2026)
- <sub>`oncolo-240`, checked by an AI acting as a specialist</sub>

**Treat a rising CA-125 before symptoms or scan changes after ovarian cancer treatment?**

- *When:* Hand over and follow up · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* CT now and treat only if disease is found / Watch until symptoms / Repeat the marker in weeks / Hormone tablet while watching
- *It depends on:* size and speed of rise, months since platinum, symptoms, scan result, BRCA status, wish to delay chemotherapy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SGO: post-treatment surveillance for gynecologic cancers; ASCO: ovarian cancer recurrence
- *Documents:* [Updates to post-treatment surveillance after curative intent treatment for patients with…](https://doi.org/10.1016/j.ygyno.2025.11.014) (2026); [Systemic Treatment of Ovarian Cancer Recurrence: ASCO Living Guideline, Version 2026.1.0](https://doi.org/10.1200/jco-26-01591) (2026)
- <sub>`oncolo-241`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pancreatic cancer</b> (6)</summary>

**Add radiation after chemotherapy for locally advanced pancreatic cancer without spread?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Dose-escalated focused radiation / Conventional chemoradiation / Continue or pause chemotherapy / Surgical exploration at an expert center
- *It depends on:* months without progression, contact with stomach or bowel, pain, CA 19-9 trend, access to adaptive radiation, possible surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASTRO: radiation therapy for pancreatic cancer; NCCN: pancreatic adenocarcinoma
- *Documents:* [Radiation Therapy for Pancreatic Cancer: An ASTRO Clinical Practice Guideline](https://doi.org/10.1016/j.prro.2026.07.002) (2026)
- <sub>`oncolo-242`, checked by an AI acting as a specialist</sub>

**Operate first or give chemotherapy first for borderline resectable pancreatic cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Chemotherapy then surgery / Chemotherapy and radiation then surgery / Surgery first / Treat as unresectable
- *It depends on:* vessel contact on CT, CA 19-9 level, fitness, jaundice, second radiology review, response to chemotherapy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASTRO: radiation therapy for pancreatic cancer; NCCN: pancreatic adenocarcinoma
- *Documents:* [Radiation Therapy for Pancreatic Cancer: An ASTRO Clinical Practice Guideline](https://doi.org/10.1016/j.prro.2026.07.002) (2026)
- <sub>`oncolo-042`, checked by an AI acting as a specialist</sub>

**Which chemotherapy after removal of a pancreatic cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Three-drug fluorouracil combination / Gemcitabine plus capecitabine / Single drug / No further chemotherapy
- *It depends on:* performance status, recovery from surgery, bilirubin and liver tests, nerve damage, age and other illness, chemotherapy before surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: potentially curable pancreatic cancer; NCCN: pancreatic adenocarcinoma
- *Documents:* [Potentially Curable Pancreatic Adenocarcinoma: ASCO Clinical Practice Guideline Update](https://doi.org/10.1200/jco.19.00946) (2019)
- <sub>`oncolo-243`, checked by an AI acting as a specialist</sub>

**Which first treatment for metastatic pancreatic cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Three or four-drug fluorouracil combination / Gemcitabine plus nab-paclitaxel / Daraxonrasib when combination chemotherapy is unsuitable / Supportive care with or without gemcitabine
- *It depends on:* performance status, bilirubin, BRCA or other repair gene result, RAS status, albumin and weight loss, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: metastatic pancreatic cancer; FDA: daraxonrasib label
- *Documents:* [Metastatic Pancreatic Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco.20.01364) (2020); [FDA approves daraxonrasib for metastatic pancreatic adenocarcinoma](https://www.fda.gov/drugs/cancer-approvals/fda-approves-daraxonrasib-metastatic-pancreatic-adenocarcinoma) (2026)
- <sub>`oncolo-244`, checked by an AI acting as a specialist</sub>

**Which treatment when metastatic pancreatic cancer grows after first chemotherapy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Daraxonrasib / Switch to the other chemotherapy backbone / Other gene-matched drug or trial / Supportive care alone
- *It depends on:* RAS and other gene results, first regimen used, performance status, lung disease or past pneumonitis, mouth, skin and bowel problems, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: daraxonrasib label; ASCO: metastatic pancreatic cancer
- *Documents:* [Metastatic Pancreatic Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco.20.01364) (2020); [FDA approves daraxonrasib for metastatic pancreatic adenocarcinoma](https://www.fda.gov/drugs/cancer-approvals/fda-approves-daraxonrasib-metastatic-pancreatic-adenocarcinoma) (2026)
- <sub>`oncolo-245`, checked by an AI acting as a specialist</sub>

**Switch to olaparib after platinum controls BRCA-mutated metastatic pancreatic cancer?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch to olaparib / Continue a reduced chemotherapy regimen / Pause treatment with scans
- *It depends on:* inherited BRCA1 or BRCA2 variant, months without progression on platinum, blood counts, kidney function, chemotherapy toxicity, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: metastatic pancreatic cancer; FDA: olaparib label
- *Documents:* [Metastatic Pancreatic Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco.20.01364) (2020)
- <sub>`oncolo-246`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pleural mesothelioma</b> (1)</summary>

**Which first drug treatment for pleural mesothelioma that will not be removed by surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Two immunotherapy drugs / Platinum and pemetrexed plus pembrolizumab / Platinum and pemetrexed, with or without bevacizumab / Watch closely if few symptoms
- *It depends on:* cell type, performance status, autoimmune disease, kidney function, pace of symptoms, bleeding risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: pleural mesothelioma; FDA: pembrolizumab label
- *Documents:* [Treatment of Pleural Mesothelioma: ASCO Guideline Update](https://doi.org/10.1200/jco-24-02425) (2025)
- <sub>`oncolo-247`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Ports and lines for chemotherapy</b> (3)</summary>

**Use a port that flushes but gives no blood back for today's treatment?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Reposition and give a clot-dissolving drug, then recheck / Order a dye study before use / Use an arm vein for a drug that is safe there / Postpone treatment
- *It depends on:* drug harm if it leaks, swelling or pain on flushing, needle position, date of port placement, chest X-ray, arm vein quality
- *AI:* ● recommends. Today: early research
- *Guidance to check:* INS: Infusion Therapy Standards; ONS: access device standards
- <sub>`oncolo-338`, draft</sub>

**How often to flush a port that is not being used?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Every month / Every two to three months / Flush at other planned visits and review for removal
- *It depends on:* time since last use, past blockage, maker's instructions, travel distance, other planned visits, plan to remove it
- *AI:* ● recommends. Today: early research
- *Guidance to check:* INS: Infusion Therapy Standards; ONS: access device standards
- <sub>`oncolo-340`, draft</sub>

**Take the port out now that cancer treatment has finished?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove now / Keep it until the first clear scans / Keep it long term with regular flushes
- *It depends on:* risk of relapse, vein quality, clot or infection history, patient wish, upkeep visits, blood thinner use
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* ONS: access device standards
- <sub>`oncolo-339`, draft</sub>

</details>

<details>
<summary><b>Prostate cancer</b> (11)</summary>

**Biopsy a metastasis for small cell change when prostate cancer grows with a low PSA?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Biopsy now / Blood tumor DNA test / Start platinum chemotherapy without biopsy / Continue and rescan early
- *It depends on:* PSA against scan change, liver or other organ spread, rapid growth, earlier androgen pathway drugs, neuroendocrine blood markers, safe biopsy site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: prostate cancer; ASCO: genomic testing in metastatic prostate cancer
- *Documents:* [Germline and Somatic Genomic Testing for Metastatic Prostate Cancer: ASCO Guideline](https://doi.org/10.1200/jco-24-02608) (2025)
- <sub>`oncolo-248`, checked by an AI acting as a specialist</sub>

**Biopsy the prostate when PSA rises after radiation, to look for curable local relapse?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* PSMA PET then prostate biopsy / PSMA PET and monitoring / Monitor PSA only
- *It depends on:* PSA level and doubling time, years since radiation, PSMA PET result, life expectancy, urinary and bowel function, wish for further treatment
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA/ASTRO/SUO: salvage therapy for prostate cancer
- *Documents:* [Salvage Therapy for Prostate Cancer: AUA/ASTRO/SUO Guideline Part III: Salvage Therapy After…](https://doi.org/10.1097/ju.0000000000003890) (2024)
- <sub>`oncolo-249`, checked by an AI acting as a specialist</sub>

**Does localized prostate cancer carry enough spread risk to justify adding hormone therapy to radiation?**

- *When:* Risk and prognosis · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Radiation alone / Add short-course hormones / Add long-course hormones
- *It depends on:* PSA level, grade group, percent positive cores, MRI stage, heart disease, tissue-based risk result
- *AI:* ▲ informs. Today: authorized product, such as ArteraAI Prostate
- *Guidance to check:* NCCN: prostate cancer; AUA/ASTRO: clinically localized prostate cancer
- *Documents:* [Clinically Localized Prostate Cancer: AUA/ASTRO Guideline, Part I: Introduction, Risk…](https://doi.org/10.1097/ju.0000000000002757) (2022); [Clinically Localized Prostate Cancer: AUA/ASTRO Guideline Amendment (2026)](https://doi.org/10.1097/ju.0000000000005060) (2026)
- <sub>`oncolo-044`, checked by an AI acting as a specialist</sub>

**Add an androgen pathway drug when PSA rises on hormone therapy but scans show no spread?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add an androgen receptor blocker / Continue hormone therapy and watch PSA / Fix poor testosterone control first / PSMA PET then treat any sites found
- *It depends on:* testosterone level, PSA doubling time, PSMA PET result, seizure or fall risk, heart disease, drug interactions, life expectancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/SUO: advanced prostate cancer; FDA: darolutamide label
- *Documents:* [Advanced Prostate Cancer: AUA/SUO Guideline Amendment (2026) Part II: Evaluation and…](https://doi.org/10.1097/ju.0000000000005219) (2026)
- *Also faced in:* [Urology](urology.md)
- <sub>`oncolo-250`, checked by an AI acting as a specialist</sub>

**Add radiation to the prostate when newly diagnosed cancer has already spread?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drug treatment alone / Add prostate radiation / Add radiation to the prostate and every metastasis
- *It depends on:* number and site of metastases, CT and bone scan or PSMA PET, urinary symptoms, bowel disease, life expectancy, earlier prostate treatment
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA/SUO: advanced prostate cancer; NCCN: prostate cancer
- *Documents:* [Advanced Prostate Cancer: AUA/SUO Guideline Amendment (2026) Part I: Evaluation and Treatment…](https://doi.org/10.1097/ju.0000000000005220) (2026)
- <sub>`oncolo-251`, checked by an AI acting as a specialist</sub>

**Choose chemotherapy, radioligand or PARP inhibitor for castration-resistant prostate cancer after hormone drugs?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Docetaxel or cabazitaxel / Lutetium PSMA radioligand / PARP inhibitor / Radium for bone-only disease
- *It depends on:* BRCA and other repair gene result, mismatch repair status, PSMA PET uptake, prior docetaxel, marrow reserve, kidney function, symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: metastatic castration-resistant prostate cancer; AUA/SUO: advanced prostate cancer
- *Documents:* [Advanced Prostate Cancer: AUA/SUO Guideline Amendment (2026) Part II: Evaluation and…](https://doi.org/10.1097/ju.0000000000005219) (2026); [Systemic Therapy in Patients With Metastatic Castration-Resistant Prostate Cancer: ASCO Living…](https://doi.org/10.1200/jco-26-01898) (2026); [Systemic Therapy in Patients With Metastatic Castration-Resistant Prostate Cancer: ASCO…](https://doi.org/10.1200/jco-25-00007) (2025)
- <sub>`oncolo-064`, checked by an AI acting as a specialist</sub>

**Give salvage radiation for a rising PSA after prostatectomy, and add hormone therapy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Salvage radiation alone / Radiation plus hormone therapy / Keep monitoring PSA
- *It depends on:* PSA level and doubling time, grade group, surgical margins, PSMA PET result, tissue-based risk result, urinary recovery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/ASTRO/SUO: salvage therapy for prostate cancer; NCCN: prostate cancer
- *Documents:* [Salvage Therapy for Prostate Cancer: AUA/ASTRO/SUO Guideline Part I: Introduction and…](https://doi.org/10.1097/ju.0000000000003892) (2024); [Salvage Therapy for Prostate Cancer: AUA/ASTRO/SUO Guideline Part II: Treatment Delivery for…](https://doi.org/10.1097/ju.0000000000003891) (2024)
- *Also faced in:* [Urology](urology.md)
- <sub>`oncolo-063`, checked by an AI acting as a specialist</sub>

**Treat a few metastases on PSMA PET with focused radiation when prostate cancer returns?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Focused radiation to each lesion / Pelvic node radiation plus hormone therapy / Hormone-based drugs alone / Surveillance
- *It depends on:* number and site of lesions, pelvic nodes only or further spread, PSA doubling time, testosterone, earlier pelvic radiation, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA/ASTRO/SUO: salvage therapy for prostate cancer; NCCN: prostate cancer
- *Documents:* [Salvage Therapy for Prostate Cancer: AUA/ASTRO/SUO Guideline Part III: Salvage Therapy After…](https://doi.org/10.1097/ju.0000000000003890) (2024)
- <sub>`oncolo-252`, checked by an AI acting as a specialist</sub>

**Which form of hormone therapy for a man with prostate cancer and heart disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hormone antagonist pill or injection / Hormone agonist injection / Surgical castration
- *It depends on:* recent heart attack or stroke, QT interval, interacting drugs, ability to take daily pills, need for fast testosterone drop, planned duration
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: cardiovascular effects of hormonal therapy for cancer; FDA: relugolix label
- <sub>`oncolo-253`, checked by an AI acting as a specialist</sub>

**Which treatment to add to hormone therapy plus an androgen pathway drug in new metastatic prostate cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No third drug / Docetaxel / Gene-matched PARP or AKT inhibitor / Lutetium PSMA radioligand
- *It depends on:* number and site of metastases, BRCA and other repair gene result, PTEN loss, PSMA PET uptake, fitness for chemotherapy, metastatic at diagnosis or later
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: metastatic hormone-sensitive prostate cancer; AUA/SUO: advanced prostate cancer
- *Documents:* [Advanced Prostate Cancer: AUA/SUO Guideline Amendment (2026) Part I: Evaluation and Treatment…](https://doi.org/10.1097/ju.0000000000005220) (2026); [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026)
- *Also faced in:* [Radiology](radiology.md), [Urology](urology.md)
- <sub>`oncolo-045`, checked by an AI acting as a specialist</sub>

**Start a bone-strengthening drug in a man on long-term hormone therapy?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Exercise, calcium and vitamin D with bone density checks / Osteoporosis-schedule bone drug / Cancer-schedule bone drug
- *It depends on:* bone density, fracture history, castration-resistant bone metastases, kidney function, calcium and vitamin D, dental health
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AUA/SUO: advanced prostate cancer; NCCN: prostate cancer
- *Documents:* [Systemic Therapy in Patients With Metastatic Castration-Resistant Prostate Cancer: ASCO…](https://doi.org/10.1200/jco-25-00007) (2025); [Canadian Urological Association guideline on androgen deprivation therapy: Adverse events and…](https://doi.org/10.5489/cuaj.7355) (2021)
- *Also faced in:* [Urology](urology.md)
- <sub>`oncolo-254`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Radiation planning</b> (10)</summary>

**Is severe tissue injury too likely to give radiation to a person with active scleroderma or lupus?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Radiate with a tissue-sparing plan / Treat by surgery or drugs instead / Settle the disease first, then radiate
- *It depends on:* which disease and how active, skin or lung scarring, site and dose planned, surgery or drugs as alternatives, immune-suppressing drugs, curative aim
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: breast cancer
- <sub>`oncolo-305`, draft</sub>

**Radiate the chest again when lung cancer returns in an area already treated?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat focused radiation / Repeat conventional or proton radiation, with or without drugs / Drug treatment alone / Symptom-focused care
- *It depends on:* months since first course, earlier dose to airway, esophagus and spinal cord, central or peripheral site, lung function, drug options left, performance status
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* American Radium Society: reirradiation for non-small cell lung cancer
- *Documents:* [American Radium Society Appropriate Use Criteria Systematic Review and Guidelines on…](https://doi.org/10.1016/j.ijrobp.2025.03.056) (2025)
- <sub>`oncolo-255`, checked by an AI acting as a specialist</sub>

**Start radiation during pregnancy or wait until after birth?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Radiate now with shielding and fetal dose check / Wait until after birth / Bridge with surgery or drugs / Plan earlier delivery
- *It depends on:* weeks of pregnancy, tumor site and distance from womb, estimated fetal dose, speed of tumor, drug or surgery bridge, patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* American Association of Physicists in Medicine: fetal dose from radiotherapy
- <sub>`oncolo-256`, checked by an AI acting as a specialist</sub>

**Start steroids for cough and lung shadow weeks to months after chest radiation?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch if no symptoms / Steroids with slow taper / Antibiotics and tests first / Hold immunotherapy and give steroids
- *It depends on:* weeks since radiation, shadow matches the field, oxygen level, fever, immunotherapy since, clot or tumor on CT
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: non-small cell lung cancer
- <sub>`oncolo-257`, checked by an AI acting as a specialist</sub>

**Use proton therapy instead of standard X-ray radiation for this patient?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Standard X-ray radiation / Proton therapy / Compare both plans, then decide / Enter a trial
- *It depends on:* age, especially a child, tumor site near critical organs, earlier radiation nearby, organ dose on both plans, travel and delay to start, insurer approval
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASTRO: proton beam therapy model policy
- <sub>`oncolo-311`, draft</sub>

**Accept computer-drawn organ outlines or redraw them before calculating the radiation plan?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Accept / Edit by hand / Redraw and get peer review
- *It depends on:* distance of organ from target, image quality, unusual anatomy, prior surgery, visible contour error
- *AI:* ● recommends. Today: authorized product, such as Limbus Contour
- *Guidance to check:* American Association of Physicists in Medicine: radiation treatment planning quality assurance; ASTRO: safety is no accident
- <sub>`oncolo-046`, checked by an AI acting as a specialist</sub>

**Make up missed radiation days with extra treatments, or just extend the course?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Extend at the end / Two treatments a day with a gap / Weekend treatment / Fewer larger treatments
- *It depends on:* tumor type and growth speed, days missed, curative aim, normal tissue reaction, chemotherapy given too, machine and transport access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`oncolo-258`, checked by an AI acting as a specialist</sub>

**Move or closely monitor a pacemaker or defibrillator near the radiation field?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat with routine device checks / Change beam energy or angles / Weekly checks with heart monitoring / Relocate the device first
- *It depends on:* planned device dose, beam energy and neutrons, dependence on pacing, defibrillator or pacemaker, curative aim, distance to field edge
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* American Association of Physicists in Medicine: radiotherapy with implanted cardiac devices; HRS: devices and radiation
- *Documents:* [Management of radiotherapy patients with implanted cardiac pacemakers and defibrillators: A…](https://doi.org/10.1002/mp.13838) (2019)
- <sub>`oncolo-259`, checked by an AI acting as a specialist</sub>

**Treat with today's adapted plan or the scheduled plan when the daily scan shows changed anatomy?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Scheduled plan / Adapted plan / Stop and repeat planning scan
- *It depends on:* target coverage on each plan, organ dose on each plan, accuracy of automatic contours, size of anatomy change, time on the table
- *AI:* ● recommends. Today: authorized product, such as Varian Ethos
- *Guidance to check:* American Association of Physicists in Medicine: radiation treatment planning quality assurance; ASTRO: safety is no accident
- <sub>`oncolo-065`, checked by an AI acting as a specialist</sub>

**Pause radiation or push through when painful swallowing stops a patient eating?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue with stronger pain relief and thrush treatment / Add tube feeding and continue / Hold chemotherapy and continue radiation / Short planned break
- *It depends on:* weight loss, fluids by mouth, curative aim, treatments left, chemotherapy given too, infection such as thrush
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* MASCC/ISOO: mucositis; NCCN: esophageal and esophagogastric junction cancers
- *Documents:* [MASCC/ISOO clinical practice guidelines for the management of mucositis secondary to cancer…](https://doi.org/10.1002/cncr.33100) (2020)
- <sub>`oncolo-260`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Radiation treatment delivery</b> (5)</summary>

**Who gets the next radiation planning scan when slots are full?**

- *When:* Choose treatment · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Today / This week / Next routine slot
- *It depends on:* cord, airway or bleeding threat, curable or not, days since surgery or diagnosis, chemotherapy start date, pain level, fast-growing tumor
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASTRO: Safety Is No Accident
- <sub>`oncolo-359`, draft</sub>

**Treat now when today's setup image does not line up with the plan?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Shift the couch and treat / Reposition, empty or fill, and image again / Call the physicist or doctor before treating / Hold today and replan
- *It depends on:* size and direction of the shift, high dose per session, bladder or bowel filling, weight loss, nearby critical organ, patient pain or movement
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAPM: image-guided radiation quality; ASTRO: Safety Is No Accident
- <sub>`oncolo-360`, draft</sub>

**Who moves to another machine first when a radiation machine breaks down?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Same-day transfer to a matched machine / Evening or weekend session / Wait for the repair and make up the session
- *It depends on:* fast-growing tumor, curable or not, sessions already missed, chemotherapy the same day, matching machine available, pain or bleeding
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASTRO: Safety Is No Accident
- <sub>`oncolo-361`, draft</sub>

**Chemotherapy or radiation first when both are booked on the same day?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Chemotherapy first / Radiation first / Overlap a running pump with radiation
- *It depends on:* drug meant to boost radiation, infusion length, nausea after the drug, machine slot, trial or protocol order, blood tests back
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`oncolo-362`, draft</sub>

**Which skin care plan for the treated area during this radiation course?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Gentle washing and plain moisturizer / Add a steroid cream / Add a protective film or dressing
- *It depends on:* body site and skin folds, dose and chemotherapy, skin redness or open areas, steroid safety, product allergy, cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ONS: radiodermatitis guideline
- <sub>`oncolo-363`, draft</sub>

</details>

<details>
<summary><b>Skin melanoma</b> (9)</summary>

**Do a sentinel node biopsy for a thin melanoma?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Sentinel node biopsy / Wide excision only / Wide excision with nodal ultrasound follow-up
- *It depends on:* Breslow depth, ulceration, mitotic rate, age, site, fitness for anesthesia
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASCO/SSO: sentinel lymph node biopsy in melanoma; NCCN: cutaneous melanoma
- *Documents:* [Sentinel Lymph Node Biopsy and Management of Regional Lymph Nodes in Melanoma: American…](https://doi.org/10.1245/s10434-017-6267-7) (2018)
- *Also faced in:* [Dermatology](dermatology.md)
- <sub>`oncolo-047`, checked by an AI acting as a specialist</sub>

**Is a person with treatment-resistant melanoma fit enough for tumor-infiltrating cell therapy?**

- *When:* Risk and prognosis · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Go ahead with cell therapy / Injected virus plus nivolumab instead / Bridge with drugs and reassess / Symptom-focused care
- *It depends on:* heart and lung tests, kidney function, performance status, brain metastases, growth over the weeks of cell preparation, tumor that can be removed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: lifileucel label; FDA: vusolimogene oderparepvec label
- *Documents:* [FDA grants accelerated approval to vusolimogene oderparepvec-wtpg in combination with…](https://www.ons.org/publications-research/voice/news-views/08-2026/fda-grants-accelerated-approval-vusolimogene-oderparepvec-wtpg-combination-nivolumab-melanoma) (2026)
- <sub>`oncolo-261`, checked by an AI acting as a specialist</sub>

**Give BRAF-targeted pills or immunotherapy after surgery for stage III BRAF-mutated melanoma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* One PD-1 drug for a year / BRAF and MEK pills for a year / Observation with scans
- *It depends on:* stage III subgroup, autoimmune disease, drugs given before surgery, wish for children, eye or heart disease, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: systemic therapy for melanoma
- *Documents:* [Systemic Therapy for Melanoma: ASCO Guideline Update](https://doi.org/10.1200/jco.23.01136) (2023)
- <sub>`oncolo-262`, checked by an AI acting as a specialist</sub>

**Give immunotherapy before surgery or only after it for bulky stage III melanoma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Immunotherapy before surgery / Surgery then immunotherapy / Surgery then observation
- *It depends on:* palpable node size, resectability, BRAF status, autoimmune disease, in-transit disease, surgical risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: cutaneous melanoma; ASCO: systemic therapy for melanoma
- *Documents:* [Systemic Therapy for Melanoma: ASCO Guideline Update](https://doi.org/10.1200/jco.23.01136) (2023)
- <sub>`oncolo-049`, checked by an AI acting as a specialist</sub>

**Leave out full node removal after a strong response to immunotherapy given before melanoma surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove the marked node only / Full node removal / Marked node first, then full removal if response is poor
- *It depends on:* live tumor left in the marked node, number of nodes involved at start, node site, scan after treatment, reliability for follow-up
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: cutaneous melanoma
- <sub>`oncolo-263`, checked by an AI acting as a specialist</sub>

**Start with immunotherapy or BRAF-targeted drugs in metastatic BRAF-mutated melanoma?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Combination immunotherapy / Single immunotherapy / BRAF and MEK inhibitors
- *It depends on:* LDH level, speed of growth, brain metastases, autoimmune disease, organ threat
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: systemic therapy for melanoma; NCCN: cutaneous melanoma
- *Documents:* [Systemic Therapy for Melanoma: ASCO Guideline Update](https://doi.org/10.1200/jco.23.01136) (2023)
- <sub>`oncolo-048`, checked by an AI acting as a specialist</sub>

**Use one or two immunotherapy drugs first for metastatic melanoma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Nivolumab plus ipilimumab / Nivolumab plus relatlimab / One PD-1 drug alone
- *It depends on:* brain metastases, LDH level, age and frailty, autoimmune disease, BRAF status, tolerance of severe side effects
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: systemic therapy for melanoma
- *Documents:* [Systemic Therapy for Melanoma: ASCO Guideline Update](https://doi.org/10.1200/jco.23.01136) (2023)
- <sub>`oncolo-264`, checked by an AI acting as a specialist</sub>

**Which first treatment for uveal melanoma that has spread?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Tebentafusp if the HLA type matches / Liver-directed treatment / Two immunotherapy drugs / Surgery or ablation for few lesions
- *It depends on:* HLA-A\*02:01 result, liver-only disease, tumor size and LDH, liver function, access to monitored first doses, fitness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: systemic therapy for melanoma; FDA: tebentafusp label
- *Documents:* [Systemic Therapy for Melanoma: ASCO Guideline Update](https://doi.org/10.1200/jco.23.01136) (2023)
- <sub>`oncolo-265`, checked by an AI acting as a specialist</sub>

**Stop immunotherapy for metastatic melanoma after a lasting response?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and follow with scans / Continue to two years / Biopsy or PET first, then decide
- *It depends on:* complete or partial response, months on treatment, PET scan result, side effects, treatment options after relapse
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: cutaneous melanoma
- <sub>`oncolo-266`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Small cell lung cancer</b> (7)</summary>

**Add durvalumab after chemoradiation for limited small cell lung cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Durvalumab / Observation with scans / Delay until lung inflammation settles
- *It depends on:* growth on the scan after treatment, lung inflammation, autoimmune or paraneoplastic illness, performance status, access to infusions
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: durvalumab label; ASCO/Ontario Health: systemic therapy for small cell lung cancer
- *Documents:* [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026)
- <sub>`oncolo-267`, checked by an AI acting as a specialist</sub>

**Give preventive brain radiation or follow with MRI after response in small cell lung cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* MRI surveillance / Preventive brain radiation / Preventive radiation sparing the hippocampus
- *It depends on:* stage, brain MRI result, age, baseline cognition, response to first treatment, ability to attend MRI checks
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: small cell lung cancer; ASTRO: radiation therapy for small cell lung cancer
- *Documents:* [Radiation Therapy for Small-Cell Lung Cancer: ASCO Guideline Endorsement of an ASTRO Guideline](https://doi.org/10.1200/jco.20.03364) (2021)
- <sub>`oncolo-066`, checked by an AI acting as a specialist</sub>

**Include immunotherapy when small cell lung cancer comes with a paraneoplastic nerve or brain syndrome?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Chemotherapy without immunotherapy / Chemotherapy with immunotherapy under neurology watch / Treat the nerve syndrome alongside chemotherapy
- *It depends on:* syndrome type, severity and pace, breathing or swallowing weakness, antibody result, cancer stage, neurologist opinion
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: small cell lung cancer
- <sub>`oncolo-268`, checked by an AI acting as a specialist</sub>

**Operate, use focused radiation or give chemoradiation for a tiny node-negative small cell lung cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgery then chemotherapy / Focused radiation then chemotherapy / Chemoradiation
- *It depends on:* tumor size, node sampling result, lung function, fitness for chemotherapy, diagnosis known before surgery or after
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASTRO: radiation therapy for small cell lung cancer; NCCN: small cell lung cancer
- *Documents:* [Radiation Therapy for Small-Cell Lung Cancer: ASCO Guideline Endorsement of an ASTRO Guideline](https://doi.org/10.1200/jco.20.03364) (2021)
- <sub>`oncolo-269`, checked by an AI acting as a specialist</sub>

**Which drug when small cell lung cancer returns after chemotherapy and immunotherapy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Tarlatamab with monitored first doses / Platinum and etoposide again after a long gap / Lurbinectedin or topotecan / Symptom-focused care
- *It depends on:* months since last platinum, performance status, untreated brain metastases, steroid need, oxygen need, monitored bed for first doses
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO/Ontario Health: systemic therapy for small cell lung cancer; FDA: tarlatamab label
- *Documents:* [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026); [Verified Clinical Benefit: Cancer Accelerated Approvals](https://www.fda.gov/drugs/cancer-approvals/verified-clinical-benefit-cancer-accelerated-approvals) (2025); [Systemic Therapy for Small-Cell Lung Cancer: ASCO-Ontario Health (Cancer Care Ontario)…](https://doi.org/10.1200/jco.23.01435) (2023)
- <sub>`oncolo-270`, checked by an AI acting as a specialist</sub>

**Give chest radiation twice a day or once a day with chemotherapy for limited small cell lung cancer?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Twice daily over three weeks / Once daily to a higher total dose / Chemotherapy first, then radiation
- *It depends on:* performance status, tumor volume, closeness to esophagus, lung function, travel burden, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASTRO: radiation therapy for small cell lung cancer
- *Documents:* [Radiation Therapy for Small-Cell Lung Cancer: ASCO Guideline Endorsement of an ASTRO Guideline](https://doi.org/10.1200/jco.20.03364) (2021)
- <sub>`oncolo-271`, checked by an AI acting as a specialist</sub>

**Add lurbinectedin to maintenance immunotherapy after first-line treatment of extensive small cell lung cancer?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Immunotherapy alone / Immunotherapy plus lurbinectedin / Stop and observe
- *It depends on:* response to first treatment, blood counts, performance status, liver tests, brain metastases, visit burden
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: lurbinectedin label; ASCO/Ontario Health: systemic therapy for small cell lung cancer
- *Documents:* [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026)
- <sub>`oncolo-272`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Soft tissue and bone sarcoma</b> (10)</summary>

**Give chemotherapy or immunotherapy before surgery for a large high-grade limb sarcoma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Radiation and surgery without drugs / Chemotherapy first / Pembrolizumab with radiation first for suitable cell types
- *It depends on:* size, grade, cell type, sarcoma survival score, age and heart function, planned radiation
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* NCCN: soft tissue sarcoma
- <sub>`oncolo-273`, checked by an AI acting as a specialist</sub>

**Give radiation before or after limb-saving surgery for soft tissue sarcoma, or not at all?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Radiation before surgery / Radiation after surgery / Surgery alone
- *It depends on:* grade, size and depth, expected margin near nerve or bone, wound healing risk, site, cell type
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASTRO: radiation therapy for soft tissue sarcoma
- *Documents:* [Radiation Therapy for Treatment of Soft Tissue Sarcoma in Adults: Executive Summary of an…](https://doi.org/10.1016/j.prro.2021.04.005) (2021)
- <sub>`oncolo-274`, checked by an AI acting as a specialist</sub>

**Give radiation before removing a sarcoma at the back of the abdomen?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgery alone / Radiation then surgery for selected liposarcoma / Chemotherapy then surgery in a trial / No surgery
- *It depends on:* cell type, grade, first tumor or relapse, bowel and kidney in the field, chance of complete removal, sarcoma center review
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASTRO: radiation therapy for soft tissue sarcoma
- *Documents:* [Radiation Therapy for Treatment of Soft Tissue Sarcoma in Adults: Executive Summary of an…](https://doi.org/10.1016/j.prro.2021.04.005) (2021)
- <sub>`oncolo-275`, checked by an AI acting as a specialist</sub>

**Remove lung metastases from a bone or soft tissue sarcoma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove all nodules / Focused radiation / Chemotherapy first, then decide / Rescan in weeks
- *It depends on:* number and site of nodules, time since first treatment, cell type, growth between scans, primary tumor controlled, lung function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: soft tissue sarcoma; STS: surgical treatment of pulmonary metastases
- *Documents:* [The Society of Thoracic Surgeons Consensus Statements for the Surgical Treatment of Pulmonary…](https://doi.org/10.1053/j.jvca.2019.02.035) (2019)
- <sub>`oncolo-276`, checked by an AI acting as a specialist</sub>

**Use surgery, radiation or both to control the primary site of Ewing sarcoma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgery / Radiation / Surgery plus radiation
- *It depends on:* site and size, chance of clear margins, response to chemotherapy, lost function after surgery, age and growth left, metastases
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCI: PDQ Ewing sarcoma treatment
- *Documents:* [Ewing Sarcoma Treatment (PDQ)-Health Professional Version](https://www.cancer.gov/types/bone/hp/ewing-treatment-pdq?redirect=true)
- <sub>`oncolo-277`, checked by an AI acting as a specialist</sub>

**Watch a desmoid tumor or start treatment?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch with MRI / Nirogacestat / Sorafenib or another drug / Freezing or surgery at a favorable site
- *It depends on:* growth between scans, pain or lost function, site near bowel or airway, inherited polyp syndrome, pregnancy plans
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: nirogacestat label; NCCN: soft tissue sarcoma
- *Also faced in:* [General surgery and trauma](general-surgery-and-trauma.md)
- <sub>`oncolo-278`, checked by an AI acting as a specialist</sub>

**Which first drug treatment for soft tissue sarcoma that has spread?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Doxorubicin alone / Doxorubicin with a second drug / Drug matched to cell type or gene change / Watch slow disease
- *It depends on:* cell type, pace of growth, symptoms, heart function, gene fusion or marker result, few or many sites
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: soft tissue sarcoma
- <sub>`oncolo-279`, checked by an AI acting as a specialist</sub>

**Which chemotherapy with surgery for osteosarcoma that has not spread?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Methotrexate, doxorubicin and cisplatin around surgery / Doxorubicin and cisplatin around surgery / Surgery first, then chemotherapy
- *It depends on:* age over 40, kidney function, heart function, hearing, urgent need for surgery, wound healing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCI: PDQ osteosarcoma treatment; NCCN: bone cancer
- *Documents:* [Osteosarcoma and Undifferentiated Pleomorphic Sarcoma of Bone Treatment (PDQ)-Health…](https://www.cancer.gov/types/bone/hp/osteosarcoma-treatment-pdq?cid=eb_govdel)
- <sub>`oncolo-312`, draft</sub>

**Refer for engineered T-cell therapy when synovial sarcoma has spread?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Test HLA and tumor marker, then refer / Pazopanib or more chemotherapy / Remove or radiate few sites / Symptom-focused care
- *It depends on:* HLA type, MAGE-A4 stain, earlier chemotherapy, heart, lung and kidney function, growth during cell preparation, distance to a treatment center
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: afamitresgene autoleucel label; NCCN: soft tissue sarcoma
- <sub>`oncolo-314`, draft</sub>

**Change the drugs when surgery shows chemotherapy killed little of an osteosarcoma?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Finish the same drugs / Add ifosfamide, with or without etoposide / Join a trial
- *It depends on:* share of dead tumor, margins, drugs given and doses missed, lung nodules, kidney, heart and hearing function, trial open
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCI: PDQ osteosarcoma treatment; NCCN: bone cancer
- *Documents:* [Osteosarcoma and Undifferentiated Pleomorphic Sarcoma of Bone Treatment (PDQ)-Health…](https://www.cancer.gov/types/bone/hp/osteosarcoma-treatment-pdq?cid=eb_govdel)
- <sub>`oncolo-313`, draft</sub>

</details>

<details>
<summary><b>Spinal cord compression</b> (3)</summary>

**Get a whole-spine MRI tonight for new back pain in someone with known cancer?**

- *When:* Triage · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Whole-spine MRI tonight / Steroid and whole-spine MRI tonight if weak / MRI within 24 hours / Early outpatient MRI if pain only
- *It depends on:* leg weakness, bladder or bowel change, pain at night or lying flat, known bone metastases, walking ability, implant that bars MRI
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASTRO: palliative radiation for bone metastases; ACR: Appropriateness Criteria on back pain
- *Documents:* [External Beam Radiation Therapy for Palliation of Symptomatic Bone Metastases: An ASTRO…](https://doi.org/10.1016/j.prro.2024.04.018) (2024)
- <sub>`oncolo-050`, checked by an AI acting as a specialist</sub>

**Give dexamethasone before the scan for suspected cord compression, and high or moderate dose?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Moderate dose now / High dose now for severe weakness / Wait for scan when no weakness / Hold until biopsy if lymphoma likely and strength normal
- *It depends on:* leg weakness, walking ability, known cancer or possible lymphoma, active infection or bleeding ulcer, diabetes, time to scan
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASTRO: palliative radiation for bone metastases
- *Documents:* [External Beam Radiation Therapy for Palliation of Symptomatic Bone Metastases: An ASTRO…](https://doi.org/10.1016/j.prro.2024.04.018) (2024)
- <sub>`oncolo-280`, checked by an AI acting as a specialist</sub>

**Give one radiation treatment or a longer course for cord compression not fit for surgery?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Single treatment / One-week course / Two-week course / Comfort care without radiation
- *It depends on:* life expectancy, walking ability, tumor type sensitive to radiation, earlier radiation to the spine, travel burden, unstable spine
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASTRO: palliative radiation for bone metastases
- *Documents:* [External Beam Radiation Therapy for Palliation of Symptomatic Bone Metastases: An ASTRO…](https://doi.org/10.1016/j.prro.2024.04.018) (2024)
- <sub>`oncolo-281`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Superior vena cava obstruction</b> (2)</summary>

**Place a stent tonight or wait for tissue diagnosis when a tumor blocks the superior vena cava?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Urgent stent / Biopsy first / Urgent radiation / Start chemotherapy
- *It depends on:* airway noise, confusion, clot on CT, likely cell type, prior diagnosis, ability to lie flat
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: small cell lung cancer; NCI: PDQ cardiopulmonary syndromes
- <sub>`oncolo-051`, checked by an AI acting as a specialist</sub>

**Remove the central line when clot around it blocks the large chest veins?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Anticoagulate and keep the line / Anticoagulate then remove the line / Catheter clot removal or stent / Remove the line without anticoagulant if bleeding
- *It depends on:* line still needed and working, line infection, breathing or brain signs, platelets and bleeding risk, tumor pressing on the vein, days of symptoms
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACCP: antithrombotic therapy for venous thromboembolism; ASH: venous thromboembolism in patients with cancer
- <sub>`oncolo-282`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Survivorship after breast or pelvic cancer</b> (4)</summary>

**Change treatment when joint pain on an aromatase inhibitor makes a woman want to stop?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Exercise, acupuncture or duloxetine and stay on it / Switch to another aromatase inhibitor / Switch to tamoxifen / Short break then restart
- *It depends on:* pain severity and function, months on drug, recurrence risk, other joint disease, mood and sleep, clot history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SIO/ASCO: integrative medicine for cancer pain; ASCO: hormone receptor-positive early breast cancer
- *Documents:* [Medical Therapy for Hormone Receptor-Positive, Human Epidermal Growth Factor Receptor…](https://doi.org/10.1200/jco-26-02034) (2026)
- *Also faced in:* [Rheumatology](rheumatology.md)
- <sub>`oncolo-283`, checked by an AI acting as a specialist</sub>

**Offer systemic estrogen for early menopause after ovarian, cervical or endometrial cancer?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Systemic hormone therapy / Nonhormonal drug / Vaginal treatment only / Wait until free of relapse for a set time
- *It depends on:* tumor type and grade, stage, hormone receptors, age, uterus still in place, clot and breast cancer risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* The Menopause Society: hormone therapy; NCCN: survivorship
- *Documents:* [Menopausal hormone therapy and comprehensive postmenopausal care in gynecologic cancer…](https://doi.org/10.1002/ijgo.71188) (2026)
- <sub>`oncolo-284`, checked by an AI acting as a specialist</sub>

**Pause hormone therapy to try for pregnancy after breast cancer?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Pause after about two years then resume / Finish planned treatment first / Use stored embryos or a surrogate without a pause
- *It depends on:* months of hormone therapy taken, stage and node status, age and egg reserve, CDK4/6 or PARP drug in use, washout time, BRCA status
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: hormone receptor-positive early breast cancer; ASCO: fertility preservation in people with cancer
- *Documents:* [Medical Therapy for Hormone Receptor-Positive, Human Epidermal Growth Factor Receptor…](https://doi.org/10.1200/jco-26-02034) (2026); [Fertility Preservation in People With Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco-24-02782) (2025)
- <sub>`oncolo-285`, checked by an AI acting as a specialist</sub>

**Start a bone drug when bone density falls on an aromatase inhibitor?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Exercise, calcium and vitamin D with repeat scan / Bisphosphonate / Denosumab with a plan for stopping / Switch to tamoxifen
- *It depends on:* bone density score, past fracture, steroid use, eGFR, dental plans, years of aromatase inhibitor left
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASCO: osteoporosis in survivors of adult cancers; ASCO/OH (CCO): adjuvant bone-modifying agents in breast cancer
- *Documents:* [Use of Adjuvant Bisphosphonates and Other Bone-Modifying Agents in Breast Cancer: ASCO-OH…](https://doi.org/10.1200/jco.21.02647) (2022)
- <sub>`oncolo-286`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Testicular cancer</b> (5)</summary>

**Choose surgery, chemotherapy or radiation for stage II seminoma with small abdominal nodes?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Node removal surgery / Chemotherapy / Radiation
- *It depends on:* node size and number, tumor markers, earlier radiation, kidney disease or horseshoe kidney, fertility and ejaculation wishes, access to an expert surgeon
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: early stage testicular cancer; NCCN: testicular cancer
- *Documents:* [Diagnosis and Treatment of Early-Stage Testicular Cancer: AUA Guideline Amendment 2023](https://doi.org/10.1097/ju.0000000000003694) (2024)
- <sub>`oncolo-287`, checked by an AI acting as a specialist</sub>

**Give standard-dose or high-dose chemotherapy when metastatic germ cell cancer relapses?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Standard-dose three-drug chemotherapy / High-dose chemotherapy with stem cell rescue / Surgery alone
- *It depends on:* international relapse risk score, time since first chemotherapy, seminoma or not, late relapse removable by surgery, kidney and hearing function, stem cell collection
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* NCCN: testicular cancer
- <sub>`oncolo-288`, checked by an AI acting as a specialist</sub>

**Start chemotherapy tonight, before biopsy, in a man with likely germ cell cancer and heavy spread?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start chemotherapy now and remove the testis later / Short reduced course first / Urgent biopsy or orchiectomy first / Transfer to an expert center tonight
- *It depends on:* hormone marker levels, breathlessness or coughing blood, brain symptoms, testicular mass on ultrasound, kidney function and tumor lysis, transfer time to expert center
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: testicular cancer
- <sub>`oncolo-289`, checked by an AI acting as a specialist</sub>

**Watch, give carboplatin, or radiate after orchiectomy for stage I seminoma?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Surveillance / Single-agent carboplatin / Radiation to abdominal nodes
- *It depends on:* tumor size, rete testis invasion, reliability for follow-up scans, prior chemotherapy or radiation, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: early stage testicular cancer; NCCN: testicular cancer
- *Documents:* [Diagnosis and Treatment of Early-Stage Testicular Cancer: AUA Guideline Amendment 2023](https://doi.org/10.1097/ju.0000000000003694) (2024)
- <sub>`oncolo-067`, checked by an AI acting as a specialist</sub>

**Which first chemotherapy for metastatic germ cell cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bleomycin, etoposide and cisplatin / Etoposide and cisplatin / Etoposide, ifosfamide and cisplatin
- *It depends on:* international risk group, markers after orchiectomy, seminoma or not, lung disease and smoking, kidney function, planned chest surgery, age
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* NCCN: testicular cancer; CUA: testicular germ cell cancer
- *Documents:* [Canadian Urological Association consensus guideline: Management of testicular germ cell cancer](https://doi.org/10.5489/cuaj.7945) (2022)
- <sub>`oncolo-290`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Thymic tumors</b> (2)</summary>

**Give radiation after a thymoma or thymic carcinoma has been removed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No radiation, follow with CT / Radiation to the tumor bed / Radiation plus chemotherapy
- *It depends on:* stage, surgical margins, thymoma or carcinoma, age, heart and lung dose, healing after surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: thymomas and thymic carcinomas
- <sub>`oncolo-291`, checked by an AI acting as a specialist</sub>

**Use immunotherapy when a thymic tumor returns after platinum chemotherapy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lenvatinib or another targeted pill / Second-line chemotherapy / Pembrolizumab for carcinoma with close heart and muscle checks / Surgery or radiation to a single site
- *It depends on:* thymoma or carcinoma, myasthenia or other autoimmune disease, muscle and heart blood tests, earlier drugs, performance status, single or many sites
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: thymomas and thymic carcinomas; FDA: pembrolizumab label
- <sub>`oncolo-292`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Treatment day checks</b> (6)</summary>

**Give today's chemotherapy when the neutrophil count is just under the cutoff?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Treat at full dose / Treat at a lower dose / Delay and repeat the count / Treat and add growth factor
- *It depends on:* neutrophil count and trend, curable or not, day of cycle, past neutropenic fever, regimen, growth factor already in use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: product labeling for chemotherapy; ASCO: growth factor guideline
- <sub>`oncolo-328`, draft</sub>

**Give today's infusion to a patient who arrives with a cough, cold or low fever?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Treat today after assessment / Test and examine first, then decide / Postpone and rebook / Move to a separate room and treat
- *It depends on:* temperature, oxygen level, neutrophil count, virus test result, drug type, chance of cure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`oncolo-329`, draft</sub>

**Query or mix a chemotherapy order that differs from the standard protocol?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Call the prescriber before mixing / Correct it under an agreed pharmacy protocol / Mix after a second pharmacist confirms the documented reason
- *It depends on:* size of the difference, documented reason, kidney and liver tests, weight and height used, trial or standard regimen, prescriber reachable
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO/ONS: antineoplastic administration safety standards; ISMP: oncology medication safety
- *Documents:* [Antineoplastic Therapy Administration Safety Standards for Adult and Pediatric Oncology:…](https://doi.org/10.1200/op.24.00216) (2024)
- <sub>`oncolo-330`, draft</sub>

**Recalculate the dose after a weight change, or keep the current one?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Recalculate now / Keep the current dose / Find the cause of the change first
- *It depends on:* percent change since the last calculation, fluid build-up, drug dosed by weight or area, kidney function, treatment aim, pharmacy policy limit
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO/ONS: antineoplastic administration safety standards; HOPA: dose standards
- <sub>`oncolo-331`, draft</sub>

**Round this cancer drug dose to the nearest vial size?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Round down within policy / Round up within policy / Give the exact dose
- *It depends on:* percent difference from the exact dose, drug type, treatment aim, vial sizes stocked, child or adult, trial rules
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HOPA: dose rounding of biologic and cytotoxic drugs
- <sub>`oncolo-332`, draft</sub>

**Repeat the pregnancy test before this treatment cycle?**

- *When:* Dose and deliver · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Test today / Follow the drug program's set schedule / Skip testing with a documented reason
- *It depends on:* age and periods, contraception in use, harm of the drug to a fetus, date of the last test, hysterectomy or menopause, drug safety program rules
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* FDA: product labeling on embryo-fetal toxicity
- <sub>`oncolo-333`, draft</sub>

</details>

<details>
<summary><b>Tumor board planning</b> (1)</summary>

**Which new cancer cases get a full discussion at this week's tumor board?**

- *When:* Choose treatment · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Full discussion this week / Short protocol-based listing this week / Next week's list once results are ready / Urgent call between specialists before the meeting
- *It depends on:* treatment start date, how unusual the case is, disagreement between teams, biopsy and scan results ready, curable or not, meeting slots left
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Commission on Cancer: multidisciplinary case conference standards
- <sub>`oncolo-319`, draft</sub>

</details>

<details>
<summary><b>Unknown primary cancer</b> (2)</summary>

**Stop searching for the primary site and start treatment?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Treat by most likely origin / One more targeted test / Molecular tissue-of-origin test / Supportive care without more tests
- *It depends on:* stain pattern, scan findings, sex and age, fitness, gene sequencing result, treatable subtype
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* NCCN: occult primary
- <sub>`oncolo-052`, checked by an AI acting as a specialist</sub>

**Which treatment for cancer of unknown primary: site-guided, gene-matched, empiric or none?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Site-specific regimen / Gene-matched drug or immunotherapy / Empiric platinum combination / Supportive care alone
- *It depends on:* stain pattern pointing to one organ, axillary nodes only in a woman, midline mass in a young man, gene and mismatch repair results, performance status, LDH
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: occult primary
- <sub>`oncolo-293`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Uterine sarcoma</b> (2)</summary>

**Give a hormone blocker or watch after surgery for low-grade endometrial stromal sarcoma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surveillance / Aromatase inhibitor / Remove the ovaries plus aromatase inhibitor / Progestin
- *It depends on:* stage, hormone receptors, ovaries kept or removed, disease left behind, age, bone density
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: uterine neoplasms
- <sub>`oncolo-294`, checked by an AI acting as a specialist</sub>

**Which first treatment for metastatic uterine leiomyosarcoma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Doxorubicin plus trabectedin / Doxorubicin alone / Gemcitabine plus docetaxel / Surgery for few slow-growing deposits
- *It depends on:* number of deposits and chance of removal, pace of growth, ejection fraction, performance status, hormone receptors, liver function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: uterine neoplasms; FDA: doxorubicin label
- <sub>`oncolo-295`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Vulvar and vaginal cancer</b> (1)</summary>

**Radiate the groin or remove more nodes after a positive sentinel node in vulvar cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Groin radiation with or without cisplatin / Full groin node removal then radiation if needed / Radiation to both groins and pelvis
- *It depends on:* size of node deposit, spread beyond the node, number of positive nodes, one or both sides, leg swelling risk, fitness for cisplatin
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: vulvar cancer
- <sub>`oncolo-296`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Work-up before first treatment</b> (1)</summary>

**Which comes first before treatment starts: port, scans, dental check or fertility visit?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Fertility visit first / Dental check first / Scans and biopsy tests first / Run several visits in parallel and start on time
- *It depends on:* days until treatment must start, cancer growth speed, planned drugs or radiation field, wish for children, mouth disease, vein quality
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`oncolo-320`, draft</sub>

</details>

## Documents behind this page

234 of 359 decisions name a document. When one of these changes, the decisions that use it need another look.

<details>
<summary>See all 143 documents</summary>

| Document | From | Decisions | How far AI read it |
| :--- | :--- | ---: | :--- |
| [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026) | FDA | 31 | AI opened the full text |
| [Society for Immunotherapy of Cancer (SITC) clinical practice guideline on immune checkpoint inhibitor-related adverse events](https://doi.org/10.1136/jitc-2021-002435) (2021) | SITC | 11 | AI opened the full text |
| [Management of Immune-Related Adverse Events in Patients Treated With Immune Checkpoint Inhibitor Therapy: ASCO Guideline Update](https://doi.org/10.1200/jco.21.01440) (2021) | ASCO | 10 | AI read the summary |
| [Therapy for Stage IV Non-Small Cell Lung Cancer With Driver Alterations: ASCO Living Guideline, Version 2026.3.4](https://doi.org/10.1200/jco-26-02597) (2026) | ASCO | 7 | AI read the summary |
| [Medical Therapy for Hormone Receptor-Positive, Human Epidermal Growth Factor Receptor 2-Negative Stage I to III Breast Cancer: ASCO Living Guideline, Version 2026.1.0](https://doi.org/10.1200/jco-26-02034) (2026) | ASCO | 6 | AI read the summary |
| [Venous Thromboembolism Prophylaxis and Treatment in Patients With Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco.23.00294) (2023) | ASCO | 6 | AI read the summary |
| [American Society of Hematology 2021 guidelines for management of venous thromboembolism: prevention and treatment in patients with cancer](https://doi.org/10.1182/bloodadvances.2020003442) (2021) | ASH | 5 | AI read the summary |
| [External Beam Radiation Therapy for Palliation of Symptomatic Bone Metastases: An ASTRO Clinical Practice Guideline](https://doi.org/10.1016/j.prro.2024.04.018) (2024) | ASTRO | 5 | AI read the summary |
| [Palliative Care for Patients With Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco.24.00542) (2024) | ASCO | 5 | AI read the summary |
| [Systemic Therapy for Melanoma: ASCO Guideline Update](https://doi.org/10.1200/jco.23.01136) (2023) | ASCO | 5 | AI read the summary |
| [Fertility Preservation in People With Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco-24-02782) (2025) | ASCO | 4 | AI read the summary |
| [Neuroblastoma Treatment (PDQ)-Health Professional Version](https://www.cancer.gov/types/neuroblastoma/hp/neuroblastoma-treatment-pdq) (2025) | NCI | 4 | AI saw it only in search results |
| [Practical Assessment and Management of Vulnerabilities in Older Patients Receiving Systemic Cancer Therapy: ASCO Guideline Update](https://doi.org/10.1200/jco.23.00933) (2023) | ASCO | 4 | AI read the summary |
| [Radiation Therapy for WHO Grade 4 Adult-Type Diffuse Glioma: An ASTRO Clinical Practice Guideline](https://doi.org/10.1016/j.prro.2025.05.014) (2025) | ASTRO | 4 | AI read the summary |
| [Systemic Therapy for Advanced Hepatocellular Carcinoma: ASCO Guideline Update](https://doi.org/10.1200/jco.23.02745) (2024) | ASCO | 4 | AI read the summary |
| [Therapy for Diffuse Astrocytic and Oligodendroglial Tumors in Adults: ASCO-SNO Guideline](https://doi.org/10.1200/jco.21.02036) (2022) | ASCO/SNO | 4 | AI read the summary |
| [Treatment for Brain Metastases: ASCO-SNO-ASTRO Guideline](https://doi.org/10.1200/jco.21.02314) (2022) | ASCO/SNO/ASTRO | 4 | AI read the summary |
| [Treatment of Metastatic Colorectal Cancer: ASCO Guideline](https://doi.org/10.1200/jco.22.01690) (2023) | ASCO | 4 | AI read the summary |
| [Embracing and implementing the WHO cervical cancer elimination campaign goals: A consensus statement by SGO, ACOG, ASCCP, ASTRO, and ABS on minimum quality care standards for cervical cancer patients in the U.S](https://doi.org/10.1016/j.ygyno.2025.08.007) (2025) | SGO/ACOG/ASCCP/ASTRO/ABS | 3 | AI opened the full text |
| [Epidemiology, diagnosis, and treatment of gestational trophoblastic disease: A Society of Gynecologic Oncology evidenced-based review and recommendation](https://www.sgo.org/news/gynecologic-oncology-publishes-acog-endorsed-evidence-based-review-on-gtd/) (2021) | SGO | 3 | AI saw it only in search results |
| [Guideline No. 408: Management of Gestational Trophoblastic Diseases](https://doi.org/10.1016/j.jogc.2020.03.001) (2021) | SOGC | 3 | AI read the summary |
| [Management of Cancer During Pregnancy: ASCO Guideline](https://doi.org/10.1200/jco-25-02115) (2026) | ASCO | 3 | AI read the summary |
| [Management of Metastatic Clear Cell Renal Cell Carcinoma: ASCO Guideline](https://doi.org/10.1200/jco.22.00868) (2022) | ASCO | 3 | AI read the summary |
| [Metastatic Pancreatic Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco.20.01364) (2020) | ASCO | 3 | AI read the summary |
| [PARP Inhibitors in the Management of Ovarian Cancer: ASCO Living Guideline, Version 2026.1.0](https://doi.org/10.1200/jco-26-02412) (2026) | ASCO | 3 | AI read the summary |
| [Radiation Therapy for Brain Metastases: An ASTRO Clinical Practice Guideline](https://doi.org/10.1016/j.prro.2022.02.003) (2022) | ASTRO | 3 | AI read the summary |
| [Radiation Therapy for Small-Cell Lung Cancer: ASCO Guideline Endorsement of an ASTRO Guideline](https://doi.org/10.1200/jco.20.03364) (2021) | ASCO/ASTRO | 3 | AI read the summary |
| [Systemic Therapy for Tumor Control in Metastatic Well-Differentiated Gastroenteropancreatic Neuroendocrine Tumors: ASCO Guideline](https://doi.org/10.1200/jco.23.01529) (2023) | ASCO | 3 | AI read the summary |
| [Therapy for Stage IV Non-Small Cell Lung Cancer Without Driver Alterations: ASCO Living Guideline, 2026.3.0](https://doi.org/10.1200/jco-25-02825) (2026) | ASCO | 3 | AI read the summary |
| [Treatment of Oligometastatic Non-Small Cell Lung Cancer: An ASTRO/ESTRO Clinical Practice Guideline](https://doi.org/10.1016/j.prro.2023.04.004) (2023) | ASTRO/ESTRO | 3 | AI read the summary |
| [WBC Growth Factors: ASCO Guideline Update](https://doi.org/10.1200/jco-25-02938) (2026) | ASCO | 3 | AI read the summary |
| [ACR Appropriateness Criteria® Brain Tumors](https://doi.org/10.1016/j.jacr.2025.02.036) (2025) | ACR | 2 | AI read the summary |
| [ASTRO Radiation Therapy Summary of the ASCO Guideline on Management of Stage III Non-Small Cell Lung Cancer](https://doi.org/10.1016/j.prro.2023.01.005) (2023) | ASTRO | 2 | AI read the summary |
| [Advanced Prostate Cancer: AUA/SUO Guideline Amendment (2026) Part I: Evaluation and Treatment of Biochemically Recurrent (Following Exhaustion of Local Therapy) and Metastatic Hormone-Sensitive Prostate Cancer](https://doi.org/10.1097/ju.0000000000005220) (2026) | AUA/SUO | 2 | AI read the summary |
| [Advanced Prostate Cancer: AUA/SUO Guideline Amendment (2026) Part II: Evaluation and Management of Metastatic Castration-Resistant Prostate Cancer](https://doi.org/10.1097/ju.0000000000005219) (2026) | AUA/SUO | 2 | AI read the summary |
| [Antiemetics: ASCO Guideline Update](https://doi.org/10.1200/jco.20.01296) (2020) | ASCO | 2 | AI read the summary |
| [Antineoplastic Therapy Administration Safety Standards for Adult and Pediatric Oncology: ASCO-ONS Standards](https://doi.org/10.1200/op.24.00216) (2024) | ASCO/ONS | 2 | AI read the summary |
| [Biomarkers for Adjuvant Endocrine and Chemotherapy in Early-Stage Breast Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco.22.00069) (2022) | ASCO | 2 | AI read the summary |
| [Consensus recommendations on the management of toxicity associated with CD3×CD20 bispecific antibody therapy](https://doi.org/10.1182/blood.2023022432) (2024) | Expert panel | 2 | AI read the summary |
| [Diagnosis and Treatment of Early-Stage Testicular Cancer: AUA Guideline Amendment 2023](https://doi.org/10.1097/ju.0000000000003694) (2024) | AUA | 2 | AI read the summary |
| [Endometrial cancer: A Society of Gynecologic Oncology evidence-based review and recommendations, part II](https://doi.org/10.1016/j.ygyno.2026.05.006) (2026) | SGO | 2 | AI read the summary |
| [Endometrial cancer: A Society of Gynecologic Oncology evidence-based review and recommendations: Part I](https://doi.org/10.1016/j.ygyno.2026.04.004) (2026) | SGO | 2 | AI read the summary |
| [Evolving Management of Early-Stage dMMR/MSI-H Colon Cancer: Canadian Consensus Recommendations](https://doi.org/10.1016/j.clcc.2026.11.004) (2026) | Canadian multidisciplinary panel | 2 | AI read the summary |
| [FDA approves daraxonrasib for metastatic pancreatic adenocarcinoma](https://www.fda.gov/drugs/cancer-approvals/fda-approves-daraxonrasib-metastatic-pancreatic-adenocarcinoma) (2026) | FDA | 2 | AI opened the full text |
| [Immunotherapy and Biomarker Testing in Recurrent and Metastatic Head and Neck Cancers: ASCO Guideline](https://doi.org/10.1200/jco.22.02328) (2023) | ASCO | 2 | AI read the summary |
| [Immunotherapy and Targeted Therapy for Advanced Gastroesophageal Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco-25-02958) (2026) | ASCO | 2 | AI read the summary |
| [Late Effects of Treatment for Childhood Cancer (PDQ)-Health Professional Version](https://www.cancer.gov/types/childhood-cancers/late-effects-hp-pdq?cid=eb_govdel) | NCI | 2 | AI saw it only in search results |
| [MASCC/ISOO clinical practice guidelines for the management of mucositis secondary to cancer therapy](https://doi.org/10.1002/cncr.33100) (2020) | MASCC/ISOO | 2 | AI opened the full text |
| [Management of Advanced Human Epidermal Growth Factor Receptor 2-Positive Breast Cancer and Brain Metastases: ASCO Guideline Update](https://doi.org/10.1200/jco.22.00520) (2022) | ASCO | 2 | AI read the summary |
| [Management of Locally Advanced Rectal Cancer: ASCO Guideline](https://doi.org/10.1200/jco.24.01160) (2024) | ASCO | 2 | AI read the summary |
| [Management of Patients With Early-Stage Non-Small Cell Lung Cancer: An American College of Chest Physicians Clinical Practice Guideline](https://doi.org/10.1016/j.chest.2025.06.023) (2025) | CHEST | 2 | AI read the summary |
| [Management of Stage III Non-Small-Cell Lung Cancer: ASCO Guideline](https://doi.org/10.1200/jco.21.02528) (2022) | ASCO | 2 | AI read the summary |
| [Osteosarcoma and Undifferentiated Pleomorphic Sarcoma of Bone Treatment (PDQ)-Health Professional Version](https://www.cancer.gov/types/bone/hp/osteosarcoma-treatment-pdq?cid=eb_govdel) | NCI | 2 | AI saw it only in search results |
| [Outpatient Management of Fever and Neutropenia in Adults Treated for Malignancy: American Society of Clinical Oncology and Infectious Diseases Society of America Clinical Practice Guideline Update](https://doi.org/10.1200/jco.2017.77.6211) (2018) | ASCO/IDSA | 2 | AI read the summary |
| [Partial Breast Irradiation for Patients With Early-Stage Invasive Breast Cancer or Ductal Carcinoma In Situ: An ASTRO Clinical Practice Guideline](https://doi.org/10.1016/j.prro.2023.11.001) (2024) | ASTRO | 2 | AI read the summary |
| [Radiation Therapy for Endometrial Cancer: An American Society for Radiation Oncology Clinical Practice Guideline](https://doi.org/10.1016/j.prro.2022.09.002) (2023) | ASTRO | 2 | AI read the summary |
| [Radiation Therapy for Pancreatic Cancer: An ASTRO Clinical Practice Guideline](https://doi.org/10.1016/j.prro.2026.07.002) (2026) | ASTRO | 2 | AI read the summary |
| [Radiation Therapy for Treatment of Soft Tissue Sarcoma in Adults: Executive Summary of an ASTRO Clinical Practice Guideline](https://doi.org/10.1016/j.prro.2021.04.005) (2021) | ASTRO | 2 | AI read the summary |
| [Salvage Therapy for Prostate Cancer: AUA/ASTRO/SUO Guideline Part III: Salvage Therapy After Radiotherapy or Focal Therapy, Pelvic Nodal Recurrence and Oligometastasis, and Future Directions](https://doi.org/10.1097/ju.0000000000003890) (2024) | AUA/ASTRO/SUO | 2 | AI read the summary |
| [Systemic Therapy in Patients With Metastatic Castration-Resistant Prostate Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco-25-00007) (2025) | ASCO | 2 | AI read the summary |
| [Systemic Treatment of Ovarian Cancer Recurrence: ASCO Living Guideline, Version 2026.1.0](https://doi.org/10.1200/jco-26-01591) (2026) | ASCO | 2 | AI read the summary |
| [Systemic Treatment of Thyroid Cancer: ASCO Guideline](https://doi.org/10.1200/jco-26-00235) (2026) | ASCO | 2 | AI read the summary |
| [The Children's Oncology Group Long-Term Follow-Up Guidelines for Survivors of Childhood, Adolescent, and Young Adult Cancers: A Review](https://doi.org/10.1001/jamaoncol.2024.6812) (2025) | COG | 2 | AI read the summary |
| [Treatment of Advanced Biliary Tract Cancer: ASCO Living Guideline, Version 2026.1.0](https://doi.org/10.1200/jco-26-02462) (2026) | ASCO | 2 | AI read the summary |
| [Treatment of Hypercalcemia of Malignancy in Adults: An Endocrine Society Clinical Practice Guideline](https://doi.org/10.1210/clinem/dgac621) (2023) | Endocrine Society | 2 | AI read the summary |
| [Treatment of Locally Advanced Esophageal Carcinoma: ASCO Guideline](https://doi.org/10.1200/jco.20.00866) (2020) | ASCO | 2 | AI read the summary |
| [Use of Adjuvant Bisphosphonates and Other Bone-Modifying Agents in Breast Cancer: ASCO-OH (CCO) Guideline Update](https://doi.org/10.1200/jco.21.02647) (2022) | ASCO/OH (CCO) | 2 | AI read the summary |
| [Use of Immune Checkpoint Inhibitor Pembrolizumab in the Treatment of High-Risk, Early-Stage Triple-Negative Breast Cancer: ASCO Guideline Rapid Recommendation Update](https://doi.org/10.1200/jco.22.00503) (2022) | ASCO | 2 | AI read the summary |
| [2021 American Thyroid Association Guidelines for Management of Patients with Anaplastic Thyroid Cancer](https://doi.org/10.1089/thy.2020.0944) (2021) | ATA | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Female Breast Cancer Screening: 2025 Update](https://doi.org/10.1016/j.jacr.2025.08.044) (2025) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Supplemental Breast Cancer Screening Based on Breast Density: 2024 Update](https://doi.org/10.1016/j.jacr.2025.02.023) (2025) | ACR | 1 | AI read the summary |
| [ASO Practice Guideline Series: Management of Colorectal Peritoneal Metastases](https://doi.org/10.1245/s10434-025-17650-w) (2025) | Annals of Surgical Oncology guideline series | 1 | AI read the summary |
| [Adjuvant Systemic Therapy and Adjuvant Radiation Therapy for Stage I-IIIA Completely Resected Non-Small-Cell Lung Cancer: ASCO Guideline Rapid Recommendation Update](https://doi.org/10.1200/jco.22.00051) (2022) | ASCO | 1 | AI read the summary |
| [Adjuvant Therapy for Resected Biliary Tract Cancer: ASCO Clinical Practice Guideline](https://doi.org/10.1200/jco.18.02178) (2019) | ASCO | 1 | AI read the summary |
| [Adjuvant Therapy for Stage II Colon Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco.21.02538) (2022) | ASCO | 1 | AI read the summary |
| [American Radium Society Appropriate Use Criteria Systematic Review and Guidelines on Reirradiation for Non-Small Cell Lung Cancer Executive Summary](https://doi.org/10.1016/j.ijrobp.2025.03.056) (2025) | American Radium Society | 1 | AI read the summary |
| [Appropriate Systemic Therapy Dosing for Obese Adult Patients With Cancer: ASCO Guideline Update](https://doi.org/10.1200/JCO.21.00471) (2021) | ASCO | 1 | AI read the summary |
| [ArteraAI Breast, 510(k) K254115](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfPMN/pmn.cfm?ID=K254115) (2026) | FDA | 1 | AI saw it only in search results |
| [Beyond Sedlis-A novel histology-specific nomogram for predicting cervical cancer recurrence risk: An NRG/GOG ancillary analysis](https://doi.org/10.1016/j.ygyno.2021.06.017) (2021) | NRG/GOG ancillary analysis | 1 | AI read the summary |
| [Breast Cancer Follow-Up and Surveillance After Primary Treatment: ASCO Guideline Update](https://doi.org/10.1200/jco-26-01700) (2026) | ASCO | 1 | AI read the summary |
| [Canadian Urological Association consensus guideline: Management of testicular germ cell cancer](https://doi.org/10.5489/cuaj.7945) (2022) | CUA | 1 | AI saw it only in search results |
| [Canadian Urological Association guideline on androgen deprivation therapy: Adverse events and management strategies](https://doi.org/10.5489/cuaj.7355) (2021) | CUA | 1 | AI saw it only in search results |
| [Cannabis and Cannabinoids in Adults With Cancer: ASCO Guideline](https://doi.org/10.1200/jco.23.02596) (2024) | ASCO | 1 | AI read the summary |
| [Childhood Medulloblastoma and Other Central Nervous System Embryonal Tumors Treatment (PDQ)-Health Professional Version](https://www.cancer.gov/types/brain/hp/child-cns-embryonal-treatment-pdq?cid=eb_govdel) | NCI | 1 | AI saw it only in search results |
| [Childhood Rhabdomyosarcoma Treatment (PDQ)-Health Professional Version](https://www.cancer.gov/types/soft-tissue-sarcoma/hp/rhabdomyosarcoma-treatment-pdq) (2025) | NCI | 1 | AI saw it only in search results |
| [Clinical practice guideline for the use of antimicrobial agents in neutropenic patients with cancer: 2010 update by the infectious diseases society of america](https://doi.org/10.1093/cid/cir073) (2011) | IDSA | 1 | AI saw it only in search results |
| [Clinically Localized Prostate Cancer: AUA/ASTRO Guideline Amendment (2026)](https://doi.org/10.1097/ju.0000000000005060) (2026) | AUA/ASTRO | 1 | AI read the summary |
| [Clinically Localized Prostate Cancer: AUA/ASTRO Guideline, Part I: Introduction, Risk Assessment, Staging, and Risk-Based Management](https://doi.org/10.1097/ju.0000000000002757) (2022) | AUA/ASTRO | 1 | AI read the summary |
| [Consensus Guideline for Use of Glucarpidase in Patients with High-Dose Methotrexate Induced Acute Kidney Injury and Delayed Methotrexate Clearance](https://doi.org/10.1634/theoncologist.2017-0243) (2018) | Expert panel | 1 | AI opened the full text |
| [Consensus guideline for the management of colorectal cancer with peritoneal metastases](https://doi.org/10.1002/cncr.35869) (2025) | US peritoneal surface malignancy consensus group | 1 | AI read the summary |
| [Dynamic Risk Prediction of 30-Day Mortality in Patients With Advanced Lung Cancer: Comparing Five Machine Learning Approaches](https://doi.org/10.1200/CCI.22.00054) (2022) | JCO Clin Cancer Inform, model study | 1 | AI read the summary |
| [Ewing Sarcoma Treatment (PDQ)-Health Professional Version](https://www.cancer.gov/types/bone/hp/ewing-treatment-pdq?redirect=true) | NCI | 1 | AI saw it only in search results |
| [Executive Summary of the American Radium Society (ARS) Appropriate Use Criteria (AUC) for Management of Locally Advanced Endometrial Cancer](https://doi.org/10.1016/j.prro.2025.12.014) (2026) | American Radium Society | 1 | AI read the summary |
| [Executive Summary of the American Radium Society Appropriate Use Criteria for Selective Use of Pelvic Radiation Therapy in Locally Advanced Rectal Cancer: A Consensus Statement](https://doi.org/10.1016/j.ijrobp.2026.03.033) (2026) | American Radium Society | 1 | AI read the summary |
| [FDA Drug Safety Communication: Serious CNS reactions possible when methylene blue is given to patients taking certain psychiatric medications](https://www.fda.gov/Drugs/DrugSafety/ucm263190.htm) (2011) | FDA | 1 | AI saw it only in search results |
| [FDA approves belzutifan for pheochromocytoma or paraganglioma](https://www.fda.gov/drugs/resources-information-approved-drugs/fda-approves-belzutifan-pheochromocytoma-or-paraganglioma) (2025) | FDA | 1 | AI saw it only in search results |
| [FDA approves giredestrant for adjuvant treatment of ER-positive, HER2-negative, Stage I, II, and III breast cancer](https://fda.gov/drugs/cancer-approvals/fda-approves-giredestrant-adjuvant-treatment-er-positive-her2-negative-stage-i-ii-and-iii-breast) (2026) | FDA | 1 | AI saw it only in search results |
| [FDA approves reduced monitoring time for first two doses of Imdelltra (label change, Amgen release)](https://investors.amgen.com/news-releases/news-release-details/fda-approves-reduced-monitoring-time-first-two-doses-imdelltrar) (2026) | FDA | 1 | AI saw it only in search results |
| [FDA grants accelerated approval to the combination of avutometinib and defactinib for KRAS-mutated recurrent low-grade serous ovarian cancer](https://www.fda.gov/drugs/resources-information-approved-drugs/fda-grants-accelerated-approval-combination-avutometinib-and-defactinib-kras-mutated-recurrent-low) (2025) | FDA | 1 | AI saw it only in search results |
| [FDA grants accelerated approval to vusolimogene oderparepvec-wtpg in combination with nivolumab for melanoma, news report](https://www.ons.org/publications-research/voice/news-views/08-2026/fda-grants-accelerated-approval-vusolimogene-oderparepvec-wtpg-combination-nivolumab-melanoma) (2026) | FDA | 1 | AI saw it only in search results |
| [Germline Testing in Patients With Breast Cancer: ASCO-Society of Surgical Oncology Guideline](https://doi.org/10.1200/jco.23.02225) (2024) | ASCO/SSO | 1 | AI read the summary |
| [Germline and Somatic Genomic Testing for Metastatic Prostate Cancer: ASCO Guideline](https://doi.org/10.1200/jco-24-02608) (2025) | ASCO | 1 | AI read the summary |
| [Hepatitis B Virus Screening and Management for Patients With Cancer Prior to Therapy: ASCO Provisional Clinical Opinion Update](https://doi.org/10.1200/jco.20.01757) (2020) | ASCO | 1 | AI read the summary |
| [Human Epidermal Growth Factor Receptor 2 Testing in Breast Cancer: ASCO-College of American Pathologists Guideline Update](https://doi.org/10.1200/jco.22.02864) (2023) | ASCO/CAP | 1 | AI read the summary |
| [International expert consensus on perioperative management of carcinoid crisis](https://doi.org/10.1093/bjsopen/zrag159) (2026) | International expert panel | 1 | AI read the summary |
| [Management of Anxiety and Depression in Adult Survivors of Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco.23.00293) (2023) | ASCO | 1 | AI read the summary |
| [Management of Cancer-Associated Anemia With Erythropoiesis-Stimulating Agents: ASCO/ASH Clinical Practice Guideline Update](https://doi.org/10.1200/jco.18.02142) (2019) | ASCO/ASH | 1 | AI read the summary |
| [Management of Ductal Carcinoma In Situ: An Ontario Health (Cancer Care Ontario) Clinical Practice Guideline](https://doi.org/10.3390/curroncol31120569) (2024) | Ontario Health (Cancer Care Ontario) | 1 | AI read the summary |
| [Management of Fatigue in Adult Survivors of Cancer: ASCO-Society for Integrative Oncology Guideline Update](https://doi.org/10.1200/jco.24.00541) (2024) | ASCO/SIO | 1 | AI read the summary |
| [Management of Salivary Gland Malignancy: ASCO Guideline](https://doi.org/10.1200/jco.21.00449) (2021) | ASCO | 1 | AI read the summary |
| [Management of radiotherapy patients with implanted cardiac pacemakers and defibrillators: A Report of the AAPM TG-203†](https://doi.org/10.1002/mp.13838) (2019) | AAPM | 1 | AI saw it only in search results |
| [Medically Integrated Dispensing Pharmacy: ASCO-Network for Collaborative Oncology Development &amp; Advancement Standards Update](https://doi.org/10.1200/OP-25-00279) (2025) | ASCO/NCODA | 1 | AI read the summary |
| [Menopausal hormone therapy and comprehensive postmenopausal care in gynecologic cancer survivors: A position paper from the FIGO Committee on Women at Menopausal Age](https://doi.org/10.1002/ijgo.71188) (2026) | FIGO | 1 | AI saw it only in search results |
| [ONS/ASCO Guideline on the Management of Antineoplastic Extravasation](https://doi.org/10.1188/25.cjon.384-399) (2025) | ONS/ASCO | 1 | AI read the summary |
| [Postmastectomy Radiation Therapy: An ASTRO-ASCO-SSO Clinical Practice Guideline](https://doi.org/10.1200/jco-25-01747) (2025) | ASTRO; ASCO; SSO | 1 | AI read the summary |
| [Potentially Curable Pancreatic Adenocarcinoma: ASCO Clinical Practice Guideline Update](https://doi.org/10.1200/jco.19.00946) (2019) | ASCO | 1 | AI read the summary |
| [Prevention and Management of Chemotherapy-Induced Peripheral Neuropathy in Survivors of Adult Cancers: ASCO Guideline Update](https://doi.org/10.1200/jco.20.01399) (2020) | ASCO | 1 | AI read the summary |
| [Prevention and Monitoring of Cardiac Dysfunction in Survivors of Adult Cancers: American Society of Clinical Oncology Clinical Practice Guideline](https://doi.org/10.1200/jco.2016.70.5400) (2017) | ASCO | 1 | AI read the summary |
| [Radiation Therapy for Anal Squamous Cell Carcinoma: An ASTRO Clinical Practice Guideline](https://doi.org/10.1016/j.prro.2025.02.001) (2025) | ASTRO | 1 | AI read the summary |
| [Radiation Therapy for Rectal Cancer: An ASTRO Clinical Practice Guideline Focused Update](https://doi.org/10.1016/j.prro.2024.11.003) (2025) | ASTRO | 1 | AI read the summary |
| [Safety labeling update for capecitabine and fluorouracil (5-FU) on risks associated with dihydropyrimidine dehydrogenase (DPD) deficiency](https://www.fda.gov/drugs/resources-information-approved-drugs/safety-labeling-update-capecitabine-and-fluorouracil-5-fu-risks-associated-dihydropyrimidine) (2026) | FDA | 1 | AI saw it only in search results |
| [Salvage Therapy for Prostate Cancer: AUA/ASTRO/SUO Guideline Part I: Introduction and Treatment Decision-Making at the Time of Suspected Biochemical Recurrence after Radical Prostatectomy](https://doi.org/10.1097/ju.0000000000003892) (2024) | AUA/ASTRO/SUO | 1 | AI read the summary |
| [Salvage Therapy for Prostate Cancer: AUA/ASTRO/SUO Guideline Part II: Treatment Delivery for Non-metastatic Biochemical Recurrence After Primary Radical Prostatectomy](https://doi.org/10.1097/ju.0000000000003891) (2024) | AUA/ASTRO/SUO | 1 | AI read the summary |
| [Sentinel Lymph Node Biopsy and Management of Regional Lymph Nodes in Melanoma: American Society of Clinical Oncology and Society of Surgical Oncology Clinical Practice Guideline Update](https://doi.org/10.1245/s10434-017-6267-7) (2018) | ASCO and SSO | 1 | AI read the summary |
| [Symptom Management for Well-Differentiated Gastroenteropancreatic Neuroendocrine Tumors: ASCO Guideline](https://doi.org/10.1200/op-25-00133) (2026) | ASCO | 1 | AI read the summary |
| [System for High-Intensity Evaluation During Radiation Therapy (SHIELD-RT): A Prospective Randomized Study of Machine Learning-Directed Clinical Evaluations During Radiation and Chemoradiation](https://doi.org/10.1200/JCO.20.01688) (2020) | J Clin Oncol, randomized study | 1 | AI read the summary |
| [Systematic review and updated recommendations for cardiomyopathy surveillance for survivors of childhood, adolescent, and young adult cancer from the International Late Effects of Childhood Cancer Guideline Harmonization Group](https://doi.org/10.1016/s1470-2045%2823%2900012-8) (2023) | International Guideline Harmonization Group | 1 | AI read the summary |
| [Systemic Therapy for Advanced Human Epidermal Growth Factor Receptor 2-Positive Breast Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco.22.00519) (2022) | ASCO | 1 | AI read the summary |
| [Systemic Therapy for Small-Cell Lung Cancer: ASCO-Ontario Health (Cancer Care Ontario) Guideline](https://doi.org/10.1200/jco.23.01435) (2023) | ASCO/Ontario Health | 1 | AI read the summary |
| [Systemic Therapy for Stage I-III Anal Squamous Cell Carcinoma: ASCO Guideline](https://doi.org/10.1200/jco-24-02120) (2025) | ASCO | 1 | AI read the summary |
| [Systemic Therapy in Patients With Metastatic Castration-Resistant Prostate Cancer: ASCO Living Guideline, Version 2026.1.4](https://doi.org/10.1200/jco-26-01898) (2026) | ASCO | 1 | AI read the summary |
| [Testing for ESR1 Mutations to Guide Therapy for Hormone Receptor-Positive, Human Epidermal Growth Factor Receptor 2-Negative Metastatic Breast Cancer: ASCO Guideline Rapid Recommendation Update](https://doi.org/10.1200/jco.23.00638) (2023) | ASCO | 1 | AI read the summary |
| [The 2025 American Association for Thoracic Surgery (AATS) expert consensus document: Surgical management of esophageal and gastroesophageal junction cancer](https://profiles.wustl.edu/en/publications/the-2025-american-association-for-thoracic-surgery-aats-expert-co/) (2025) | AATS | 1 | AI saw it only in search results |
| [The North American Neuroendocrine Tumor Society Consensus Guidelines for Surveillance and Management of Metastatic and/or Unresectable Pheochromocytoma and Paraganglioma](https://doi.org/10.1097/mpa.0000000000001792) (2021) | NANETS | 1 | AI read the summary |
| [The Society of Thoracic Surgeons Consensus Statements for the Surgical Treatment of Pulmonary Metastases](https://doi.org/10.1053/j.jvca.2019.02.035) (2019) | STS | 1 | AI saw it only in search results |
| [The Society of Thoracic Surgeons Expert Consensus on the Multidisciplinary Management and Resectability of Locally Advanced Non-small Cell Lung Cancer](https://doi.org/10.1016/j.athoracsur.2024.09.041) (2025) | STS | 1 | AI read the summary |
| [Treatment of Pleural Mesothelioma: ASCO Guideline Update](https://doi.org/10.1200/jco-24-02425) (2025) | ASCO | 1 | AI read the summary |
| [Treatment of Stage IB to III Nasopharyngeal Carcinoma: CSCO-ASCO Guideline Update](https://doi.org/10.1200/jco-26-02648) (2026) | CSCO/ASCO | 1 | AI read the summary |
| [Updates in US Food and Drug Administration approvals for poly-ADP-ribose polymerase inhibitors in Ovarian Cancer: A society of gynecologic oncology clinical practice review](https://doi.org/10.1016/j.ygyno.2025.11.020) (2026) | SGO | 1 | AI read the summary |
| [Updates to post-treatment surveillance after curative intent treatment for patients with gynecologic cancers: A Society of Gynecologic Oncology clinical practice statement](https://doi.org/10.1016/j.ygyno.2025.11.014) (2026) | SGO | 1 | AI read the summary |
| [Vaccination of Adults With Cancer: ASCO Guideline](https://doi.org/10.1200/JCO.24.00032) (2024) | ASCO | 1 | AI read the summary |
| [Validation of the Royal Marsden Hospital prognostic score in patients treated in the Phase I Clinical Trials Program at the MD Anderson Cancer Center](https://doi.org/10.1002/cncr.26413) (2012) | Cancer, validation study | 1 | AI read the summary |
| [Verified Clinical Benefit: Cancer Accelerated Approvals](https://www.fda.gov/drugs/cancer-approvals/verified-clinical-benefit-cancer-accelerated-approvals) (2025) | FDA | 1 | AI saw it only in search results |

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Replace damaged valves in carcinoid heart disease, and before or after tumor treatment? ([Cardiology](cardiology.md))
- Remove the larynx, or try to preserve it, in advanced larynx cancer? ([Ear, nose and throat](ear-nose-and-throat.md))
- Choose infliximab or vedolizumab for immunotherapy colitis that resists steroids? ([Gastroenterology and liver](gastroenterology-and-liver.md))
- Offer a second lumpectomy or a mastectomy when cancer returns in a conserved breast? ([General surgery and trauma](general-surgery-and-trauma.md))
- Offer watch and wait instead of removing the rectum after a complete clinical response? ([General surgery and trauma](general-surgery-and-trauma.md))
- Operate on or actively monitor low-risk ductal carcinoma in situ? ([General surgery and trauma](general-surgery-and-trauma.md))
- Re-operate when cancer is found in a gallbladder removed for stones? ([General surgery and trauma](general-surgery-and-trauma.md))
- Offer surgery to strip the tumor from the lung lining in pleural mesothelioma? ([Heart, chest and vascular surgery](heart-chest-and-vascular-surgery.md))
- Decompress the spinal cord before radiation when a metastasis presses on it? ([Neurosurgery and spine](neurosurgery-and-spine.md))
- How to stop heavy vaginal bleeding from cervical cancer tonight? ([Obstetrics and gynecology](obstetrics-and-gynecology.md))
- Offer hormone treatment instead of hysterectomy to a patient with early endometrial cancer who wants a child? ([Obstetrics and gynecology](obstetrics-and-gynecology.md))
- Offer vaginal hormones for dryness and pain after breast cancer? ([Obstetrics and gynecology](obstetrics-and-gynecology.md))
- Operate again when ovarian cancer returns more than six months after platinum? ([Obstetrics and gynecology](obstetrics-and-gynecology.md))
- Remove the pelvic organs for cervical cancer that returns in the center of the pelvis? ([Obstetrics and gynecology](obstetrics-and-gynecology.md))
- What next when a uterine sarcoma is found by chance after fibroid surgery? ([Obstetrics and gynecology](obstetrics-and-gynecology.md))
- What to do when standard surgery is too risky for a patient with early endometrial cancer? ([Obstetrics and gynecology](obstetrics-and-gynecology.md))
- Which groin node surgery, if any, for vulvar cancer? ([Obstetrics and gynecology](obstetrics-and-gynecology.md))
- Refer, biopsy or watch a skin lesion that looks suspicious for cancer? ([Primary care and prevention](primary-care-and-prevention.md))
- Treat a red, swollen breast as infection, or look for abscess or inflammatory cancer? ([Primary care and prevention](primary-care-and-prevention.md))
- Sample chest lymph nodes by ultrasound bronchoscopy before surgery when PET shows none involved? ([Pulmonology and sleep](pulmonology-and-sleep.md))
- Is a 6 to 15 mm nodule found by chance in an adult suspicious enough to go beyond repeat CT? ([Radiology](radiology.md))
- Choose surveillance or treatment for favorable intermediate-risk prostate cancer? ([Urology](urology.md))
- Operate on, scan or watch a mass left in the abdomen after chemotherapy for testicular cancer? ([Urology](urology.md))
- Order a prostate-specific PET scan or CT and bone scan to stage new higher-risk prostate cancer? ([Urology](urology.md))
- Remove the bladder, or spare it with chemoradiation, for muscle-invasive cancer? ([Urology](urology.md))
- Start hormone treatment for a PSA rise after surgery and radiation when scans show no spread? ([Urology](urology.md))
