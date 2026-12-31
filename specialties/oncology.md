# Oncology

[← Infectious disease](infectious-disease.md) · [All specialties](../README.md#explore-the-37-specialties) · [Dermatology →](dermatology.md)

[Who is working on this: hospitals, code and data](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/landscape/specialties/oncology.md)

**67 decisions across 31 clinical problems.** Open a problem to see its decisions, in order of care.

🟦 AI acts, clinician audits: 0 · 🟡 AI suggests, clinician confirms: 25 · 🔺 Clinician decides: 42

> Drafted and checked by AI agents. No clinician has reviewed this page. Don't use it for patient care.

<details>
<summary><b>Advanced cancer</b> (4)</summary>

**🟡 Biopsy the first suspected metastasis or treat on scan appearances alone?**

- *When:* Choose tests
- *Options:* Biopsy / Treat as metastatic / Short-interval repeat scan
- *It depends on:* time since first cancer, second cancer possible, biopsy risk, receptor change possible, scan pattern
- *AI today:* Early research
- *Guidance to check:* NCCN: breast cancer; ASCO: biomarkers in metastatic breast cancer
- <sub>`oncolo-001`, reviewed by an AI specialist</sub>

**🔺 Keep going with immunotherapy when the first scan shows growth but the patient feels better?**

- *When:* Monitor
- *Options:* Continue and rescan early / Biopsy a growing lesion / Switch treatment
- *It depends on:* size of change, new lesions, symptoms, performance status, tumor markers, organ threat
- *AI today:* Early research
- *Guidance to check:* NCCN: cutaneous melanoma; NCCN: non-small cell lung cancer
- <sub>`oncolo-002`, reviewed by an AI specialist</sub>

**🟡 Which open clinical trials should be offered when standard treatment stops working?**

- *When:* Hand over and follow up
- *Options:* Refer for a matched trial / Next standard treatment / Repeat gene testing first
- *It depends on:* cancer type, gene results, prior treatments, performance status, organ function, distance willing to travel
- *AI today:* Early research
- *Guidance to check:* NCI: clinical trials search
- <sub>`oncolo-003`, reviewed by an AI specialist</sub>

**🔺 Stop cancer treatment and move to hospice care?**

- *When:* Hand over and follow up
- *Options:* Another line of treatment / Palliative care alongside treatment / Hospice referral
- *It depends on:* patient goals, performance status trend, chance of benefit from next treatment, symptom burden, family support
- *AI today:* Human judgment
- *Guidance to check:* ASCO: palliative care; CMS: Medicare hospice benefit
- <sub>`oncolo-004`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Bone metastases</b> (1)</summary>

**🟡 Give one radiation treatment or a longer course for a painful bone metastasis?**

- *When:* Dose and deliver
- *Options:* Single treatment / Multiple treatments / Stereotactic radiation / Fix surgically first
- *It depends on:* life expectancy, fracture or cord risk, prior radiation to site, travel burden, soft tissue mass
- *AI today:* Validated tools
- *Guidance to check:* ASTRO: palliative radiation for bone metastases
- <sub>`oncolo-005`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Brain metastases</b> (2)</summary>

**🔺 Is a growing spot in a previously radiated brain area tumor regrowth or radiation damage?**

- *When:* Diagnose
- *Options:* Repeat MRI soon / Advanced MRI or PET / Surgical biopsy / Steroid trial
- *It depends on:* months since radiation, dose and volume, perfusion MRI, symptoms, immunotherapy use
- *AI today:* Early research
- *Guidance to check:* NCCN: central nervous system cancers
- <sub>`oncolo-006`, reviewed by an AI specialist</sub>

**🔺 Use focused radiation, whole-brain radiation, or a brain-active drug for new brain metastases?**

- *When:* Choose treatment
- *Options:* Stereotactic radiosurgery / Whole-brain radiation / Drug first with close MRI / Surgery
- *It depends on:* number and volume of lesions, symptoms, targetable gene change, disease elsewhere, performance status
- *AI today:* Validated tools
- *Guidance to check:* ASTRO: radiation for brain metastases; ASCO/SNO/ASTRO: treatment of brain metastases
- <sub>`oncolo-007`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Brain tumors</b> (1)</summary>

**🔺 Treat glioblastoma in an older or frail adult with short-course radiation, temozolomide, or both?**

- *When:* Choose treatment
- *Options:* Short-course radiation plus temozolomide / Short-course radiation alone / Temozolomide alone / Supportive care
- *It depends on:* age, performance status, MGMT methylation, extent of resection, cognition, patient goals
- *AI today:* Early research
- *Guidance to check:* ASTRO: radiation therapy for glioblastoma; ASCO/SNO: glioblastoma and other diffuse gliomas in adults
- <sub>`oncolo-053`, draft</sub>

</details>

<details>
<summary><b>Breast cancer</b> (7)</summary>

**🟡 Offer tamoxifen or an aromatase inhibitor to a high-risk woman who has never had breast cancer?**

- *When:* Prevent and screen
- *Options:* Offer medication / Watch with imaging only / Refer to high-risk clinic
- *It depends on:* estimated 5-year risk, abnormal cells on biopsy, menopausal status, clot history, bone density
- *AI today:* Validated tools
- *Guidance to check:* USPSTF: medication use to reduce risk of breast cancer; ASCO: breast cancer risk reduction
- <sub>`oncolo-008`, reviewed by an AI specialist</sub>

**🟡 Add yearly breast MRI to screening mammography?**

- *When:* Prevent and screen
- *Options:* Mammography alone / Add yearly MRI / Refer for formal risk assessment
- *It depends on:* modelled risk, BRCA or other gene variant, prior chest radiation, breast density, age
- *AI today:* Validated tools
- *Guidance to check:* ACR: breast cancer screening in women at higher-than-average risk; NCCN: breast cancer screening and diagnosis
- <sub>`oncolo-009`, reviewed by an AI specialist</sub>

**🟡 Offer inherited gene testing to a person newly diagnosed with breast cancer?**

- *When:* Choose tests
- *Options:* Offer multigene panel / Test BRCA1 and BRCA2 only / No testing now
- *It depends on:* age at diagnosis, tumor type, family history, ancestry, whether result changes surgery or drugs
- *AI today:* Validated tools
- *Guidance to check:* ASCO/SSO: germline testing in breast cancer; NCCN: genetic/familial high-risk assessment
- <sub>`oncolo-010`, reviewed by an AI specialist</sub>

**🔺 Is the risk of distant spread low enough to leave out chemotherapy in hormone-positive early breast cancer?**

- *When:* Judge risk and stage
- *Options:* Hormone therapy alone / Add chemotherapy / Add ovarian suppression without chemotherapy
- *It depends on:* gene recurrence score, node count, tumor size and grade, menopausal status, age, digital pathology risk score
- *AI today:* Authorized product, such as ArteraAI Breast
- *Guidance to check:* ASCO: biomarkers for adjuvant therapy in early breast cancer; NCCN: breast cancer
- *Also faced in:* [Pathology and laboratory](pathology-and-laboratory.md)
- <sub>`oncolo-054`, draft</sub>

**🔺 Give drug treatment before surgery for HER2-positive or triple-negative breast cancer?**

- *When:* Choose treatment
- *Options:* Drug treatment first / Surgery first / Biopsy node then decide
- *It depends on:* tumor size, node status, receptor subtype, breast conservation wish, heart function
- *AI today:* Early research
- *Guidance to check:* ASCO: neoadjuvant therapy for breast cancer; NCCN: breast cancer
- <sub>`oncolo-011`, reviewed by an AI specialist</sub>

**🔺 Skip radiation after lumpectomy in an older woman with small hormone-positive breast cancer?**

- *When:* Choose treatment
- *Options:* Omit radiation / Partial breast radiation / Whole breast radiation
- *It depends on:* age, tumor size, margins, node status, willingness to take hormone therapy, life expectancy
- *AI today:* Early research
- *Guidance to check:* NCCN: breast cancer; ASTRO: partial breast irradiation
- <sub>`oncolo-012`, reviewed by an AI specialist</sub>

**🟡 Add a CDK4/6 inhibitor to hormone therapy after surgery for early breast cancer?**

- *When:* Choose treatment
- *Options:* Hormone therapy alone / Add abemaciclib / Add ribociclib
- *It depends on:* node count, grade, tumor size, menopausal status, liver and heart rhythm risk, clot history
- *AI today:* Early research
- *Guidance to check:* ASCO: adjuvant CDK4/6 inhibitors in early breast cancer; FDA: abemaciclib and ribociclib labeling
- <sub>`oncolo-013`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Cancer blood clots</b> (2)</summary>

**🟡 Start a preventive anticoagulant in an outpatient beginning chemotherapy?**

- *When:* Prevent and screen
- *Options:* No anticoagulant / Preventive direct oral anticoagulant / Preventive low molecular weight heparin
- *It depends on:* Khorana score, cancer site, platelet count, bleeding risk, kidney function, drug interactions
- *AI today:* Validated tools
- *Guidance to check:* ASCO: venous thromboembolism in cancer; ASH: venous thromboembolism in patients with cancer
- *Also faced in:* [Hematology and transfusion](hematology-and-transfusion.md)
- <sub>`oncolo-055`, draft</sub>

**🔺 Use a direct oral anticoagulant or injected heparin for a new clot in someone with cancer?**

- *When:* Choose treatment
- *Options:* Direct oral anticoagulant / Low molecular weight heparin / Reduced-dose heparin while platelets are low
- *It depends on:* gut or bladder tumor in place, kidney function, platelet count, drug interactions, vomiting
- *AI today:* Early research
- *Guidance to check:* ASCO: venous thromboembolism in cancer; ASH: venous thromboembolism in patients with cancer
- *Also faced in:* [Hematology and transfusion](hematology-and-transfusion.md)
- <sub>`oncolo-014`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Cancer in older adults</b> (1)</summary>

**🔺 Is an older adult fit enough for standard-dose combination chemotherapy?**

- *When:* Judge risk and stage
- *Options:* Full-dose combination / Reduced dose or single drug / No chemotherapy
- *It depends on:* geriatric assessment, falls, kidney function, daily activities, cognition, chemotherapy toxicity score
- *AI today:* Validated tools
- *Guidance to check:* ASCO: geriatric oncology; NCCN: older adult oncology
- <sub>`oncolo-015`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Cancer in pregnancy</b> (1)</summary>

**🔺 Which staging scans to do now in pregnancy and which to postpone until after birth?**

- *When:* Choose tests
- *Options:* Ultrasound and MRI without contrast / Shielded chest X-ray only / Delay scans until after birth
- *It depends on:* trimester, tumor type and stage, symptoms of spread, whether result changes treatment, fetal dose
- *AI today:* Early research
- *Guidance to check:* ACOG: diagnostic imaging during pregnancy; NCCN: breast cancer
- <sub>`oncolo-016`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Chemotherapy side effects</b> (3)</summary>

**🔺 Bring in a patient who phones with diarrhea on chemotherapy, or manage it at home?**

- *When:* Triage
- *Options:* Emergency department now / Same-day clinic / Home care with next-day call
- *It depends on:* stool count above baseline, oral intake, fever, days since treatment, chemotherapy or checkpoint inhibitor, lives alone
- *AI today:* Early research
- *Guidance to check:* Ontario Health (Cancer Care Ontario): symptom management of diarrhea; NCI: adverse event severity grading
- <sub>`oncolo-017`, reviewed by an AI specialist</sub>

**🔺 Swap cisplatin for carboplatin when kidney function or hearing declines?**

- *When:* Dose and deliver
- *Options:* Continue with extra fluids / Lower or split dose / Switch to carboplatin / Stop platinum
- *It depends on:* creatinine clearance trend, hearing test, curative intent, tumor type, cycles left
- *AI today:* Early research
- *Guidance to check:* FDA: cisplatin labeling; NCCN: head and neck cancers
- <sub>`oncolo-018`, reviewed by an AI specialist</sub>

**🔺 Start fluorouracil or capecitabine before the DPYD gene result is back when treatment is urgent?**

- *When:* Dose and deliver
- *Options:* Wait for the result / Start at reduced dose pending result / Switch to a regimen without fluoropyrimidine
- *It depends on:* urgency of treatment, test turnaround, curative intent, earlier fluoropyrimidine tolerance, family history of severe toxicity
- *AI today:* Early research
- *Guidance to check:* FDA: capecitabine label; FDA: fluorouracil label
- <sub>`oncolo-056`, draft</sub>

</details>

<details>
<summary><b>Childhood solid tumors</b> (2)</summary>

**🔺 Send a child with a new abdominal mass straight to a pediatric cancer center?**

- *When:* Triage
- *Options:* Same-day transfer / Urgent ultrasound locally first / Routine referral
- *It depends on:* age, mass location, blood pressure, blood in urine, child's general condition, ultrasound result
- *AI today:* Early research
- *Guidance to check:* NCI: PDQ Wilms tumor treatment; NCI: PDQ neuroblastoma treatment
- <sub>`oncolo-019`, reviewed by an AI specialist</sub>

**🟡 How often should a childhood cancer survivor who had an anthracycline have a heart scan?**

- *When:* Hand over and follow up
- *Options:* Every two years / Every five years / No routine scan / Cardiology referral
- *It depends on:* total anthracycline dose, chest radiation, age at treatment, pregnancy plans, earlier scans
- *AI today:* Validated tools
- *Guidance to check:* COG: long-term follow-up guidelines for childhood cancer survivors
- <sub>`oncolo-020`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Colorectal cancer</b> (5)</summary>

**🔺 Give chemotherapy after surgery for stage II colon cancer?**

- *When:* Judge risk and stage
- *Options:* No chemotherapy / Fluoropyrimidine alone / Add oxaliplatin
- *It depends on:* tumor depth, nodes examined, mismatch repair status, perforation or obstruction, circulating tumor DNA
- *AI today:* Validated tools
- *Guidance to check:* ASCO: adjuvant therapy for stage II colon cancer; NCCN: colon cancer
- <sub>`oncolo-021`, reviewed by an AI specialist</sub>

**🔺 Resect colorectal liver metastases now, give chemotherapy first, or treat as incurable?**

- *When:* Choose treatment
- *Options:* Resect now / Chemotherapy then reassess / Ablation / Palliative systemic treatment
- *It depends on:* number and size of lesions, future liver remnant, spread outside liver, RAS and BRAF status, response to drugs
- *AI today:* Validated tools
- *Guidance to check:* NCCN: colon cancer; ASCO: metastatic colorectal cancer
- <sub>`oncolo-022`, reviewed by an AI specialist</sub>

**🟡 Add an EGFR antibody or bevacizumab to first-line chemotherapy for metastatic colon cancer?**

- *When:* Choose treatment
- *Options:* Add bevacizumab / Add EGFR antibody / Add BRAF inhibitor with EGFR antibody / Immunotherapy instead
- *It depends on:* RAS and BRAF status, left or right side, mismatch repair status, bleeding or clot risk, planned surgery
- *AI today:* Early research
- *Guidance to check:* ASCO: metastatic colorectal cancer; NCCN: colon cancer
- <sub>`oncolo-023`, reviewed by an AI specialist</sub>

**🔺 Give immunotherapy alone instead of chemoradiation and surgery for mismatch repair-deficient rectal cancer?**

- *When:* Choose treatment
- *Options:* Immunotherapy alone with close checks / Chemoradiation and chemotherapy first / Surgery first
- *It depends on:* mismatch repair result, stage on MRI, obstruction or bleeding, autoimmune disease, ability to attend scope checks, fertility wishes
- *AI today:* Early research
- *Guidance to check:* FDA: dostarlimab label; NCCN: rectal cancer
- <sub>`oncolo-057`, draft</sub>

**🟡 Order an early CT when the CEA blood marker rises slightly between routine scans after colon cancer surgery?**

- *When:* Hand over and follow up
- *Options:* Repeat CEA in weeks / CT now / PET scan
- *It depends on:* size and trend of rise, smoking, liver tests, original stage, last scan date, fitness for salvage surgery
- *AI today:* Early research
- *Guidance to check:* NCCN: colon cancer; ASCO: follow-up care for colorectal cancer survivors
- <sub>`oncolo-024`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Esophageal and stomach cancer</b> (1)</summary>

**🔺 Give chemotherapy around surgery or chemoradiation first for cancer at the esophagus-stomach junction?**

- *When:* Choose treatment
- *Options:* Chemotherapy with immunotherapy around surgery / Chemotherapy around surgery / Chemoradiation then surgery / Chemoradiation alone
- *It depends on:* tumor location, stage on endoscopic ultrasound, fitness for three-drug chemotherapy, swallowing and weight, mismatch repair status
- *AI today:* Early research
- *Guidance to check:* ASCO: locally advanced esophageal carcinoma; NCCN: esophageal and esophagogastric junction cancers
- <sub>`oncolo-058`, draft</sub>

</details>

<details>
<summary><b>Febrile neutropenia</b> (3)</summary>

**🔺 Give antibiotics within the hour to a feverish patient on chemotherapy before the neutrophil count is back?**

- *When:* Triage
- *Options:* Antibiotics within the hour / Rapid count first then decide / Assess as fever without low count
- *It depends on:* time since last cycle, temperature, blood pressure, regimen, central line, time to lab result
- *AI today:* Early research
- *Guidance to check:* ASCO/IDSA: outpatient fever and neutropenia; NCCN: prevention and treatment of cancer-related infections
- <sub>`oncolo-025`, reviewed by an AI specialist</sub>

**🔺 Can this patient with low neutrophils and fever go home on oral antibiotics?**

- *When:* Judge risk and stage
- *Options:* Discharge on oral antibiotics / Observe then decide / Admit for intravenous antibiotics
- *It depends on:* MASCC or CISNE score, expected length of low count, vital signs, distance from hospital, caregiver at home
- *AI today:* Validated tools
- *Guidance to check:* ASCO/IDSA: outpatient fever and neutropenia
- *Also faced in:* [Hematology and transfusion](hematology-and-transfusion.md), [Infectious disease](infectious-disease.md)
- <sub>`oncolo-026`, reviewed by an AI specialist</sub>

**🟡 Give growth factor from the first cycle to prevent neutropenic fever?**

- *When:* Dose and deliver
- *Options:* Give from cycle one / Give only after an episode / Lower the dose instead
- *It depends on:* regimen risk category, age, prior low counts, marrow involvement, curative intent, liver or kidney disease
- *AI today:* Validated tools
- *Guidance to check:* ASCO: white blood cell growth factors; NCCN: hematopoietic growth factors
- <sub>`oncolo-027`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Fertility and cancer treatment</b> (1)</summary>

**🔺 Delay cancer treatment to store eggs, embryos or sperm?**

- *When:* Hand over and follow up
- *Options:* Urgent fertility referral and short delay / Preserve without delay / Start treatment now
- *It depends on:* age, planned drugs and pelvic radiation, urgency of treatment, hormone-sensitive tumor, wish for children
- *AI today:* Human judgment
- *Guidance to check:* ASCO: fertility preservation in people with cancer; ASRM: fertility preservation before gonadotoxic therapy
- <sub>`oncolo-028`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Heart effects of cancer drugs</b> (1)</summary>

**🔺 Pause trastuzumab when a routine echocardiogram shows a fall in heart function?**

- *When:* Monitor
- *Options:* Continue with heart medication / Pause and repeat echo / Stop permanently
- *It depends on:* size of drop, absolute ejection fraction, symptoms, blood pressure, curative or palliative intent
- *AI today:* Early research
- *Guidance to check:* ASCO: cardiac dysfunction in survivors of adult cancers; FDA: trastuzumab labeling
- <sub>`oncolo-029`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Hypercalcemia of malignancy</b> (1)</summary>

**🔺 Use denosumab instead of an intravenous bisphosphonate for high calcium when kidneys are failing?**

- *When:* Dose and deliver
- *Options:* Bisphosphonate at adjusted dose / Denosumab / Fluids and calcitonin first / Comfort-focused care
- *It depends on:* eGFR, calcium level, confusion, vitamin D level, earlier bisphosphonate response, goals of care
- *AI today:* Early research
- *Guidance to check:* Endocrine Society: hypercalcemia of malignancy; FDA: zoledronic acid labeling
- <sub>`oncolo-030`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Immunotherapy side effects</b> (4)</summary>

**🔺 Is new breathlessness on a checkpoint inhibitor drug-related lung inflammation, infection or tumor?**

- *When:* Diagnose
- *Options:* Steroids now / Antibiotics and tests first / Bronchoscopy / Treat for both
- *It depends on:* CT pattern, oxygen level, fever, weeks since first dose, prior chest radiation, infection tests
- *AI today:* Early research
- *Guidance to check:* ASCO: immune-related adverse events; NCCN: management of immunotherapy-related toxicities
- <sub>`oncolo-031`, reviewed by an AI specialist</sub>

**🔺 Escalate beyond steroids when immunotherapy colitis has not improved after a few days?**

- *When:* Monitor
- *Options:* Continue steroids / Add infliximab / Add vedolizumab / Surgical review
- *It depends on:* stool frequency, colonoscopy ulcers, infection tests, tuberculosis and hepatitis B status, perforation signs
- *AI today:* Early research
- *Guidance to check:* ASCO: immune-related adverse events; NCCN: management of immunotherapy-related toxicities
- <sub>`oncolo-032`, reviewed by an AI specialist</sub>

**🔺 Restart a checkpoint inhibitor after a serious immune side effect has settled?**

- *When:* Monitor
- *Options:* Restart same drug / Restart single-agent only / Stop permanently
- *It depends on:* organ affected, severity grade, tumor response so far, steroid dose now, other treatment options
- *AI today:* Early research
- *Guidance to check:* ASCO: immune-related adverse events; NCCN: management of immunotherapy-related toxicities
- <sub>`oncolo-033`, reviewed by an AI specialist</sub>

**🔺 Admit and start high-dose steroids for a troponin rise on a checkpoint inhibitor?**

- *When:* Monitor
- *Options:* Admit with monitoring and steroids now / Urgent cardiology tests same day / Repeat troponin and hold the drug
- *It depends on:* troponin level and trend, ECG changes, muscle weakness or drooping eyelids, weeks since first dose, combination immunotherapy, echocardiogram
- *AI today:* Early research
- *Guidance to check:* ASCO: immune-related adverse events; NCCN: management of immunotherapy-related toxicities
- <sub>`oncolo-059`, draft</sub>

</details>

<details>
<summary><b>Kidney cancer</b> (1)</summary>

**🟡 Which first-line treatment for metastatic clear cell kidney cancer, or watch first?**

- *When:* Choose treatment
- *Options:* Immunotherapy plus targeted pill / Two immunotherapy drugs / Active surveillance / Targeted pill alone
- *It depends on:* IMDC risk group, tumor burden, symptoms, sarcomatoid features, autoimmune disease, liver or bone metastases
- *AI today:* Validated tools
- *Guidance to check:* ASCO: metastatic clear cell renal cell carcinoma; NCCN: kidney cancer
- <sub>`oncolo-060`, draft</sub>

</details>

<details>
<summary><b>Lung cancer</b> (6)</summary>

**🟡 Sample the central chest lymph nodes before lung surgery when the PET scan looks clear?**

- *When:* Choose tests
- *Options:* Endobronchial ultrasound sampling / Surgical node sampling / Go straight to resection
- *It depends on:* tumor size, central location, node size on CT, PET uptake in primary, cell type
- *AI today:* Validated tools
- *Guidance to check:* NCCN: non-small cell lung cancer; ACCP: staging of lung cancer
- <sub>`oncolo-034`, reviewed by an AI specialist</sub>

**🟡 Send a blood-based tumor DNA test when tissue is too scant for full gene testing?**

- *When:* Choose tests
- *Options:* Blood test now / Repeat tissue biopsy / Do both together
- *It depends on:* tissue left in block, smoking history, disease burden, risk of repeat biopsy, urgency of treatment
- *AI today:* Early research
- *Guidance to check:* NCCN: non-small cell lung cancer; CMS: next-generation sequencing coverage for advanced cancer
- <sub>`oncolo-035`, reviewed by an AI specialist</sub>

**🔺 Choose surgery or focused radiation for stage I lung cancer when lung function is borderline?**

- *When:* Choose treatment
- *Options:* Lobectomy / Smaller resection / Stereotactic radiation
- *It depends on:* predicted lung function after surgery, tumor location, heart disease, frailty, patient preference
- *AI today:* Validated tools
- *Guidance to check:* ASTRO: SBRT for early-stage lung cancer; NCCN: non-small cell lung cancer
- <sub>`oncolo-036`, reviewed by an AI specialist</sub>

**🔺 Give immunotherapy with chemotherapy before resection of stage II or III lung cancer?**

- *When:* Choose treatment
- *Options:* Chemoimmunotherapy first / Surgery first / Chemoradiation instead
- *It depends on:* EGFR and ALK status, PD-L1 level, node stage, resectability, autoimmune disease
- *AI today:* Early research
- *Guidance to check:* NCCN: non-small cell lung cancer; ASCO: stage III non-small cell lung cancer
- *Also faced in:* [Heart, chest and vascular surgery](heart-chest-and-vascular-surgery.md)
- <sub>`oncolo-037`, reviewed by an AI specialist</sub>

**🔺 Use immunotherapy alone or add chemotherapy when PD-L1 is high in metastatic lung cancer?**

- *When:* Choose treatment
- *Options:* Immunotherapy alone / Add chemotherapy / Wait for gene results first
- *It depends on:* PD-L1 percentage, tumor burden and symptoms, smoking history, gene results, performance status
- *AI today:* Early research
- *Guidance to check:* ASCO: stage IV non-small cell lung cancer; NCCN: non-small cell lung cancer
- <sub>`oncolo-038`, reviewed by an AI specialist</sub>

**🟡 Which first-line treatment for metastatic lung cancer with a common EGFR mutation?**

- *When:* Choose treatment
- *Options:* Osimertinib alone / Osimertinib plus chemotherapy / Amivantamab plus lazertinib
- *It depends on:* brain metastases, mutation subtype, other gene changes in tumor, disease burden, fitness, tolerance for infusions and skin effects
- *AI today:* Early research
- *Guidance to check:* NCCN: non-small cell lung cancer; ASCO: stage IV non-small cell lung cancer with driver alterations
- <sub>`oncolo-061`, draft</sub>

</details>

<details>
<summary><b>Metastatic breast cancer</b> (2)</summary>

**🟡 Is a faint or barely visible HER2 stain truly HER2-low or ultralow, opening antibody-drug conjugate treatment?**

- *When:* Diagnose
- *Options:* Accept as HER2-low / Second pathologist review / Test another specimen
- *It depends on:* stain score, gene amplification result, specimen age, earlier biopsies, metastatic site
- *AI today:* Early research
- *Guidance to check:* ASCO/CAP: HER2 testing in breast cancer; FDA: fam-trastuzumab deruxtecan label
- <sub>`oncolo-039`, reviewed by an AI specialist</sub>

**🟡 Which treatment after a CDK4/6 inhibitor stops working in hormone-positive metastatic breast cancer?**

- *When:* Choose treatment
- *Options:* Oral estrogen receptor degrader / Pathway inhibitor plus fulvestrant / Antibody-drug conjugate / Chemotherapy
- *It depends on:* ESR1 mutation in blood, PI3K pathway gene changes, BRCA status, HER2-low status, time on prior therapy, organ threat
- *AI today:* Early research
- *Guidance to check:* ASCO: endocrine and targeted therapy for metastatic breast cancer; NCCN: breast cancer
- <sub>`oncolo-040`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Oligometastatic cancer</b> (1)</summary>

**🟡 Give ablative radiation to every visible site when cancer has spread to only a few places?**

- *When:* Choose treatment
- *Options:* Standard drugs alone / Ablative radiation to all sites plus drugs / Surgery for selected sites
- *It depends on:* number and location of metastases, primary controlled, cancer type, time since diagnosis, systemic options, prior radiation nearby
- *AI today:* Early research
- *Guidance to check:* ASTRO: oligometastatic non-small cell lung cancer; NCCN: non-small cell lung cancer
- <sub>`oncolo-062`, draft</sub>

</details>

<details>
<summary><b>Ovarian cancer</b> (1)</summary>

**🟡 Offer a PARP inhibitor after first-line chemotherapy for advanced ovarian cancer?**

- *When:* Choose treatment
- *Options:* PARP inhibitor alone / PARP inhibitor plus bevacizumab / Bevacizumab alone / Observation
- *It depends on:* BRCA status, homologous recombination result, response to platinum, blood counts, bevacizumab use
- *AI today:* Early research
- *Guidance to check:* ASCO: PARP inhibitors in ovarian cancer; FDA: niraparib label
- <sub>`oncolo-041`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Pancreatic cancer</b> (1)</summary>

**🔺 Operate first or give chemotherapy first for borderline resectable pancreatic cancer?**

- *When:* Choose treatment
- *Options:* Surgery first / Chemotherapy first / Treat as unresectable
- *It depends on:* vessel contact on CT, CA 19-9 level, fitness, jaundice, second radiology review
- *AI today:* Early research
- *Guidance to check:* NCCN: pancreatic adenocarcinoma; ASCO: potentially curable pancreatic cancer
- <sub>`oncolo-042`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Prostate cancer</b> (5)</summary>

**🟡 Ask for extra stains or a second pathologist when a prostate biopsy has a tiny suspicious focus?**

- *When:* Diagnose
- *Options:* Report as cancer / Extra stains / Second pathologist / Repeat biopsy
- *It depends on:* focus size, gland architecture, PSA level, MRI target, prior biopsies
- *AI today:* Authorized product, such as Paige Prostate
- *Guidance to check:* CAP: prostate needle biopsy reporting; NCCN: prostate cancer early detection
- <sub>`oncolo-043`, reviewed by an AI specialist</sub>

**🔺 Does localized prostate cancer carry enough spread risk to justify adding hormone therapy to radiation?**

- *When:* Judge risk and stage
- *Options:* Radiation alone / Add short-course hormones / Add long-course hormones
- *It depends on:* PSA level, grade group, percent positive cores, MRI stage, heart disease, tissue-based risk result
- *AI today:* Authorized product, such as ArteraAI Prostate
- *Guidance to check:* NCCN: prostate cancer; AUA/ASTRO: clinically localized prostate cancer
- <sub>`oncolo-044`, reviewed by an AI specialist</sub>

**🔺 Which treatment to add to hormone therapy plus an androgen pathway drug in new metastatic prostate cancer?**

- *When:* Choose treatment
- *Options:* No third drug / Docetaxel / Gene-matched PARP or AKT inhibitor / Lutetium PSMA radioligand
- *It depends on:* number and site of metastases, BRCA and other repair gene result, PTEN loss, PSMA PET uptake, fitness for chemotherapy, metastatic at diagnosis or later
- *AI today:* Early research
- *Guidance to check:* ASCO: metastatic hormone-sensitive prostate cancer; AUA/SUO: advanced prostate cancer
- *Also faced in:* [Radiology](radiology.md), [Urology](urology.md)
- <sub>`oncolo-045`, reviewed by an AI specialist</sub>

**🟡 Give salvage radiation for a rising PSA after prostatectomy, and add hormone therapy?**

- *When:* Choose treatment
- *Options:* Salvage radiation alone / Radiation plus hormone therapy / Keep monitoring PSA
- *It depends on:* PSA level and doubling time, grade group, surgical margins, PSMA PET result, tissue-based risk result, urinary recovery
- *AI today:* Early research
- *Guidance to check:* AUA/ASTRO/SUO: salvage therapy for prostate cancer; NCCN: prostate cancer
- *Also faced in:* [Urology](urology.md)
- <sub>`oncolo-063`, draft</sub>

**🟡 Choose docetaxel, radioligand or PARP inhibitor for castration-resistant prostate cancer after hormone drugs?**

- *When:* Choose treatment
- *Options:* Docetaxel / Lutetium PSMA radioligand / PARP inhibitor if repair gene altered / Radium for bone-only disease
- *It depends on:* BRCA and other repair gene result, PSMA PET uptake, prior docetaxel, marrow reserve, kidney function, symptoms
- *AI today:* Early research
- *Guidance to check:* NCCN: prostate cancer; AUA/SUO: advanced prostate cancer
- <sub>`oncolo-064`, draft</sub>

</details>

<details>
<summary><b>Radiation planning</b> (2)</summary>

**🟡 Accept computer-drawn organ outlines or redraw them before calculating the radiation plan?**

- *When:* Dose and deliver
- *Options:* Accept / Edit by hand / Redraw and get peer review
- *It depends on:* distance of organ from target, image quality, unusual anatomy, prior surgery, visible contour error
- *AI today:* Authorized product, such as Limbus Contour
- *Guidance to check:* AAPM: radiation treatment planning quality assurance; ASTRO: safety is no accident
- <sub>`oncolo-046`, reviewed by an AI specialist</sub>

**🟡 Treat with today's adapted plan or the scheduled plan when the daily scan shows changed anatomy?**

- *When:* Dose and deliver
- *Options:* Scheduled plan / Adapted plan / Stop and repeat planning scan
- *It depends on:* target coverage on each plan, organ dose on each plan, accuracy of automatic contours, size of anatomy change, time on the table
- *AI today:* Authorized product, such as Varian Ethos
- *Guidance to check:* AAPM: radiation treatment planning quality assurance; ASTRO: safety is no accident
- <sub>`oncolo-065`, draft</sub>

</details>

<details>
<summary><b>Skin melanoma</b> (3)</summary>

**🔺 Do a sentinel node biopsy for a thin melanoma?**

- *When:* Judge risk and stage
- *Options:* Sentinel node biopsy / Wide excision only / Wide excision with nodal ultrasound follow-up
- *It depends on:* Breslow depth, ulceration, mitotic rate, age, site, fitness for anesthesia
- *AI today:* Validated tools
- *Guidance to check:* ASCO/SSO: sentinel lymph node biopsy in melanoma; NCCN: cutaneous melanoma
- *Also faced in:* [Dermatology](dermatology.md)
- <sub>`oncolo-047`, reviewed by an AI specialist</sub>

**🔺 Start with immunotherapy or BRAF-targeted drugs in metastatic BRAF-mutated melanoma?**

- *When:* Choose treatment
- *Options:* Combination immunotherapy / Single immunotherapy / BRAF and MEK inhibitors
- *It depends on:* LDH level, speed of growth, brain metastases, autoimmune disease, organ threat
- *AI today:* Early research
- *Guidance to check:* ASCO: systemic therapy for melanoma; NCCN: cutaneous melanoma
- <sub>`oncolo-048`, reviewed by an AI specialist</sub>

**🔺 Give immunotherapy before surgery or only after it for bulky stage III melanoma?**

- *When:* Choose treatment
- *Options:* Immunotherapy before surgery / Surgery then immunotherapy / Surgery then observation
- *It depends on:* palpable node size, resectability, BRAF status, autoimmune disease, in-transit disease, surgical risk
- *AI today:* Early research
- *Guidance to check:* NCCN: cutaneous melanoma; ASCO: systemic therapy for melanoma
- <sub>`oncolo-049`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Small cell lung cancer</b> (1)</summary>

**🔺 Give preventive brain radiation or follow with MRI after response in small cell lung cancer?**

- *When:* Choose treatment
- *Options:* MRI surveillance / Preventive brain radiation / Preventive radiation sparing the hippocampus
- *It depends on:* stage, brain MRI result, age, baseline cognition, response to first treatment, ability to attend MRI checks
- *AI today:* Early research
- *Guidance to check:* NCCN: small cell lung cancer; ASTRO: radiation therapy for small cell lung cancer
- <sub>`oncolo-066`, draft</sub>

</details>

<details>
<summary><b>Spinal cord compression</b> (1)</summary>

**🔺 Get a whole-spine MRI tonight for new back pain in someone with known cancer?**

- *When:* Triage
- *Options:* Whole-spine MRI tonight / MRI within 24 hours / Outpatient MRI this week
- *It depends on:* leg weakness, bladder or bowel change, pain at night or lying flat, known bone metastases, walking ability
- *AI today:* Early research
- *Guidance to check:* ACR: Appropriateness Criteria on back pain; NCCN: central nervous system cancers
- <sub>`oncolo-050`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Superior vena cava obstruction</b> (1)</summary>

**🔺 Place a stent tonight or wait for tissue diagnosis when a tumor blocks the superior vena cava?**

- *When:* Choose treatment
- *Options:* Urgent stent / Biopsy first / Urgent radiation / Start chemotherapy
- *It depends on:* airway noise, confusion, clot on CT, likely cell type, prior diagnosis, ability to lie flat
- *AI today:* Early research
- *Guidance to check:* NCCN: small cell lung cancer; NCI: PDQ cardiopulmonary syndromes
- <sub>`oncolo-051`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Testicular cancer</b> (1)</summary>

**🔺 Watch, give carboplatin, or radiate after orchiectomy for stage I seminoma?**

- *When:* Choose treatment
- *Options:* Surveillance / Single-agent carboplatin / Radiation to abdominal nodes
- *It depends on:* tumor size, rete testis invasion, reliability for follow-up scans, prior chemotherapy or radiation, patient preference
- *AI today:* Early research
- *Guidance to check:* AUA: early stage testicular cancer; NCCN: testicular cancer
- <sub>`oncolo-067`, draft</sub>

</details>

<details>
<summary><b>Unknown primary cancer</b> (1)</summary>

**🔺 Stop searching for the primary site and start treatment?**

- *When:* Diagnose
- *Options:* Treat by most likely origin / One more targeted test / Molecular tissue-of-origin test
- *It depends on:* stain pattern, scan findings, sex and age, fitness, gene sequencing result, treatable subtype
- *AI today:* Validated tools
- *Guidance to check:* NCCN: occult primary
- <sub>`oncolo-052`, reviewed by an AI specialist</sub>

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Remove the larynx, or try to preserve it, in advanced larynx cancer? ([Ear, nose and throat](ear-nose-and-throat.md))
- Offer watch and wait instead of removing the rectum after a complete clinical response? ([General surgery and trauma](general-surgery-and-trauma.md))
- Decompress the spinal cord before radiation when a metastasis presses on it? ([Neurosurgery and spine](neurosurgery-and-spine.md))
- Refer, biopsy or watch a skin lesion that looks suspicious for cancer? ([Primary care and prevention](primary-care-and-prevention.md))
- Is a 6 to 15 mm nodule found by chance in an adult suspicious enough to go beyond repeat CT? ([Radiology](radiology.md))
- Choose surveillance or treatment for favorable intermediate-risk prostate cancer? ([Urology](urology.md))
- Order a prostate-specific PET scan or CT and bone scan to stage new higher-risk prostate cancer? ([Urology](urology.md))
- Remove the bladder, or spare it with chemoradiation, for muscle-invasive cancer? ([Urology](urology.md))
