# Hematology and transfusion

[← Endocrinology and diabetes](endocrinology-and-diabetes.md) · [All specialties](../README.md#explore-the-37-specialties) · [Rheumatology →](rheumatology.md)

[Who is working on this: hospitals, code and data](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/landscape/specialties/hematology-and-transfusion.md)

**67 decisions across 29 clinical problems.** Open a problem to see its decisions, in order of care.

🟦 AI acts, clinician audits: 0 · 🟡 AI suggests, clinician confirms: 26 · 🔺 Clinician decides: 41

> Drafted and checked by AI agents. No clinician has reviewed this page. Don't use it for patient care.

<details>
<summary><b>Acute leukemia</b> (5)</summary>

**🔺 Start all-trans retinoic acid before gene tests confirm suspected promyelocytic leukemia?**

- *When:* Triage
- *Options:* start immediately / wait for gene result / transfer first
- *It depends on:* smear appearance, fibrinogen, platelet count, bleeding, white cell count, pregnancy
- *AI today:* Early research
- *Guidance to check:* NCCN: acute myeloid leukemia
- <sub>`hemato-001`, reviewed by an AI specialist</sub>

**🔺 Start urgent white cell lowering for a very high count in newly found acute leukemia?**

- *When:* Triage
- *Options:* hydroxyurea and fluids / leukapheresis / start induction chemotherapy now
- *It depends on:* white cell count, breathlessness or confusion, leukemia type, fibrinogen and bleeding, kidney function, time to chemotherapy
- *AI today:* Early research
- *Guidance to check:* ASFA: therapeutic apheresis guidelines
- <sub>`hemato-052`, draft</sub>

**🔺 Which risk group and treatment intensity for a child with new lymphoblastic leukemia?**

- *When:* Judge risk and stage
- *Options:* standard-risk treatment / high-risk treatment / add immunotherapy or targeted drug / trial
- *It depends on:* age, white cell count, leukemia genetics, spinal fluid result, early residual disease, steroid pretreatment
- *AI today:* Validated tools
- *Guidance to check:* NCCN: pediatric acute lymphoblastic leukemia
- <sub>`hemato-053`, draft</sub>

**🔺 Offer intensive chemotherapy or lower-intensity treatment to an older adult with acute myeloid leukemia?**

- *When:* Choose treatment
- *Options:* intensive chemotherapy / venetoclax-based treatment / supportive care / trial
- *It depends on:* physical function, heart and kidney function, gene and chromosome risk, other illnesses, patient goals
- *AI today:* Validated tools
- *Guidance to check:* ASH: acute myeloid leukemia in older adults guideline; NCCN: acute myeloid leukemia
- <sub>`hemato-002`, reviewed by an AI specialist</sub>

**🔺 Change treatment when measurable residual disease is found while in remission?**

- *When:* Monitor
- *Options:* continue plan / intensify or add immunotherapy / proceed to transplant / repeat test
- *It depends on:* test method and level, time point, leukemia genetics, donor availability, age, prior treatment
- *AI today:* Early research
- *Guidance to check:* NCCN: acute lymphoblastic leukemia; NCCN: acute myeloid leukemia
- <sub>`hemato-003`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Anticoagulant bleeding</b> (2)</summary>

**🔺 Reverse warfarin with vitamin K alone, or add prothrombin complex concentrate or plasma?**

- *When:* Triage
- *Options:* vitamin K alone / vitamin K plus prothrombin complex concentrate / vitamin K plus plasma
- *It depends on:* INR, bleeding site and severity, urgency of surgery, reason for anticoagulation, heart failure or fluid overload
- *AI today:* Early research
- *Guidance to check:* ASH: optimal management of anticoagulation therapy guideline; ACC: bleeding on oral anticoagulants
- <sub>`hemato-054`, draft</sub>

**🔺 When to restart the anticoagulant after a major bleed?**

- *When:* Hand over and follow up
- *Options:* restart early / delay restart / switch drug or dose / stop permanently
- *It depends on:* bleeding site and control, original reason and clot risk, kidney function, repeat imaging, patient wishes
- *AI today:* Early research
- *Guidance to check:* ACC: bleeding on oral anticoagulants; ASH: optimal management of anticoagulation therapy guideline
- *Also faced in:* [Medication safety and care transitions](medication-safety-and-care-transitions.md)
- <sub>`hemato-004`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Anticoagulant management</b> (2)</summary>

**🟡 Stop the anticoagulant before a procedure, and is heparin bridging needed?**

- *When:* Dose and deliver
- *Options:* continue / stop without bridging / stop with bridging / delay procedure
- *It depends on:* procedure bleeding risk, drug type, kidney function, reason for anticoagulant, time since last clot, valve type
- *AI today:* Validated tools
- *Guidance to check:* CHEST: perioperative antithrombotic therapy; Thrombosis Canada: perioperative anticoagulant management
- <sub>`hemato-005`, reviewed by an AI specialist</sub>

**🟡 Change the warfarin dose for a single INR slightly out of range?**

- *When:* Monitor
- *Options:* same dose and recheck / adjust weekly dose / hold a dose
- *It depends on:* INR and trend, missed doses, new medicines, diet or illness, bleeding, target range
- *AI today:* Validated tools
- *Guidance to check:* ASH: optimal management of anticoagulation therapy guideline
- <sub>`hemato-006`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Aplastic anemia</b> (1)</summary>

**🔺 Go straight to donor transplant or give immune suppression first in severe aplastic anemia?**

- *When:* Choose treatment
- *Options:* matched sibling transplant / immune suppression plus eltrombopag / alternative donor transplant
- *It depends on:* age, matched sibling donor, neutrophil count, active infection, other illnesses, inherited marrow failure testing
- *AI today:* Early research
- *Guidance to check:* Local policy
- <sub>`hemato-055`, draft</sub>

</details>

<details>
<summary><b>CAR-T cell therapy</b> (1)</summary>

**🔺 Give tocilizumab or steroids for fever and confusion after engineered T-cell (CAR-T) infusion?**

- *When:* Dose and deliver
- *Options:* supportive care / tocilizumab / steroids / both and ICU
- *It depends on:* temperature, blood pressure, oxygen need, neurologic score, days since infusion, infection tests
- *AI today:* Early research
- *Guidance to check:* ASTCT: cytokine release and neurotoxicity grading; ASCO: immune-related adverse events in CAR T-cell therapy
- <sub>`hemato-007`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Chronic lymphocytic leukemia</b> (1)</summary>

**🟡 Start treatment for chronic lymphocytic leukemia or keep watching?**

- *When:* Choose treatment
- *Options:* watch and wait / continuous targeted tablet / fixed-duration combination
- *It depends on:* stage, symptoms, hemoglobin and platelets, lymphocyte doubling time, TP53 status, node size
- *AI today:* Validated tools
- *Guidance to check:* NCCN: chronic lymphocytic leukemia
- <sub>`hemato-008`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Chronic myeloid leukemia</b> (1)</summary>

**🟡 Switch or stop the kinase inhibitor based on the latest BCR-ABL1 level?**

- *When:* Monitor
- *Options:* continue / switch drug / attempt treatment-free remission
- *It depends on:* BCR-ABL1 trend, time on treatment, adherence, side effects, resistance mutation, pregnancy plans
- *AI today:* Validated tools
- *Guidance to check:* NCCN: chronic myeloid leukemia
- <sub>`hemato-009`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Hemolytic anemia</b> (2)</summary>

**🔺 Is new hemolysis immune, mechanical or inherited, and is it dangerous today?**

- *When:* Diagnose
- *Options:* treat as immune / investigate microangiopathy / test for inherited cause
- *It depends on:* direct antiglobulin test, smear, haptoglobin and lactate dehydrogenase, medicines, recent transfusion, family history
- *AI today:* Early research
- *Guidance to check:* Local policy
- <sub>`hemato-010`, reviewed by an AI specialist</sub>

**🔺 Transfuse in severe autoimmune hemolysis when no fully compatible blood can be found?**

- *When:* Choose treatment
- *Options:* transfuse least incompatible unit / wait for further testing / treat without transfusion
- *It depends on:* hemoglobin and rate of fall, chest pain or confusion, transfusion history, alloantibody testing, reticulocyte count
- *AI today:* Early research
- *Guidance to check:* Local policy
- <sub>`hemato-011`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Hemophagocytic syndrome</b> (1)</summary>

**🔺 Start treatment for suspected hemophagocytic syndrome before the workup is finished?**

- *When:* Choose treatment
- *Options:* treat the trigger only / steroids / etoposide-based treatment / cytokine blocker
- *It depends on:* fever, ferritin, blood counts, triglycerides and fibrinogen, marrow findings, trigger such as infection or lymphoma
- *AI today:* Validated tools
- *Guidance to check:* Local policy
- <sub>`hemato-012`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Hemophilia</b> (3)</summary>

**🔺 Give factor before imaging after a head injury in hemophilia?**

- *When:* Triage
- *Options:* give factor now then CT / CT first / observe without factor
- *It depends on:* severity, inhibitor status, current preventive drug, injury mechanism, neurologic signs, time since last dose
- *AI today:* Human judgment
- *Guidance to check:* National Bleeding Disorders Foundation: emergency department care in hemophilia
- <sub>`hemato-013`, reviewed by an AI specialist</sub>

**🔺 Move from factor infusions to a non-factor preventive drug or gene therapy?**

- *When:* Choose treatment
- *Options:* continue factor / emicizumab / rebalancing agent / gene therapy
- *It depends on:* hemophilia type, inhibitor history, bleeds per year, vein access, liver health, age
- *AI today:* Early research
- *Guidance to check:* National Bleeding Disorders Foundation: hemophilia treatment products; FDA: hemophilia gene therapy labeling
- *Also faced in:* [Genetics and rare disease](genetics-and-rare-disease.md)
- <sub>`hemato-014`, reviewed by an AI specialist</sub>

**🔺 Which agent to stop bleeding in a patient with a factor VIII inhibitor?**

- *When:* Choose treatment
- *Options:* recombinant factor VIIa / activated prothrombin complex concentrate / porcine factor VIII / high-dose factor VIII
- *It depends on:* inhibitor level, bleeding site, emicizumab use, inherited or acquired inhibitor, clot risk, prior response
- *AI today:* Early research
- *Guidance to check:* National Bleeding Disorders Foundation: hemophilia treatment products
- <sub>`hemato-015`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Heparin-induced thrombocytopenia</b> (2)</summary>

**🔺 Stop heparin and send antibody tests when platelets fall in hospital?**

- *When:* Diagnose
- *Options:* continue heparin / stop heparin and test / stop and start alternative anticoagulant
- *It depends on:* 4Ts score, timing of heparin, size of platelet fall, new clot, other causes
- *AI today:* Validated tools
- *Guidance to check:* ASH: heparin-induced thrombocytopenia guideline
- *Also faced in:* [Medication safety and care transitions](medication-safety-and-care-transitions.md)
- <sub>`hemato-016`, reviewed by an AI specialist</sub>

**🔺 Which non-heparin anticoagulant to use while heparin-induced thrombocytopenia is confirmed?**

- *When:* Choose treatment
- *Options:* argatroban / bivalirudin / fondaparinux / direct oral anticoagulant
- *It depends on:* kidney function, liver function, bleeding risk, planned procedures, clot severity, pregnancy
- *AI today:* Early research
- *Guidance to check:* ASH: heparin-induced thrombocytopenia guideline
- <sub>`hemato-017`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Immune thrombocytopenia</b> (4)</summary>

**🔺 Observe or treat a child with very low platelets but only skin bruising?**

- *When:* Choose treatment
- *Options:* observe / short steroid course / intravenous immunoglobulin
- *It depends on:* bleeding severity, platelet count, activity level, distance from hospital, family concern
- *AI today:* Early research
- *Guidance to check:* ASH: immune thrombocytopenia guideline
- <sub>`hemato-018`, reviewed by an AI specialist</sub>

**🔺 Which second-line treatment when platelets fall as steroids are tapered?**

- *When:* Choose treatment
- *Options:* thrombopoietin receptor agonist / rituximab / fostamatinib or rilzabrutinib / splenectomy
- *It depends on:* disease duration, clot risk, infection risk, pregnancy plans, fitness for surgery, preference for tablets
- *AI today:* Early research
- *Guidance to check:* ASH: immune thrombocytopenia guideline
- <sub>`hemato-019`, reviewed by an AI specialist</sub>

**🟡 Add rituximab or a thrombopoietic drug to steroids as first treatment for adult immune thrombocytopenia?**

- *When:* Choose treatment
- *Options:* steroids alone / steroids plus thrombopoietic drug / steroids plus rituximab / observe
- *It depends on:* platelet count, bleeding, clot risk, infection and vaccine status, pregnancy plans, diabetes or other steroid risk
- *AI today:* Early research
- *Guidance to check:* ASH: immune thrombocytopenia guideline
- <sub>`hemato-056`, draft</sub>

**🔺 Is the platelet count safe for an epidural in late pregnancy?**

- *When:* Dose and deliver
- *Options:* proceed with epidural / raise count with steroids or immunoglobulin first / use other pain relief
- *It depends on:* platelet count and trend, bleeding history, cause of low platelets, preeclampsia, anticoagulant use
- *AI today:* Early research
- *Guidance to check:* ACOG: thrombocytopenia in pregnancy; Society for Obstetric Anesthesia and Perinatology: neuraxial procedures with thrombocytopenia
- <sub>`hemato-020`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Iron deficiency anemia</b> (2)</summary>

**🟡 Is a normal ferritin hiding iron deficiency in a patient with chronic inflammation or kidney disease?**

- *When:* Diagnose
- *Options:* treat as iron deficiency / treat the inflammation and recheck / add soluble transferrin receptor or reticulocyte hemoglobin
- *It depends on:* ferritin, transferrin saturation, C-reactive protein, eGFR, red cell size, heart failure
- *AI today:* Early research
- *Guidance to check:* AGA: gastrointestinal evaluation of iron deficiency anemia
- <sub>`hemato-021`, reviewed by an AI specialist</sub>

**🟡 Switch from oral to intravenous iron?**

- *When:* Choose treatment
- *Options:* continue oral iron / change oral schedule / give intravenous iron
- *It depends on:* response to oral iron, side effects, ongoing blood loss, trimester, bowel disease or bariatric surgery, time to surgery
- *AI today:* Early research
- *Guidance to check:* AGA: management of iron deficiency anemia; ACOG: anemia in pregnancy
- <sub>`hemato-022`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Lymphoma</b> (4)</summary>

**🟡 Is a needle biopsy enough for a suspicious lymph node, or remove the whole node?**

- *When:* Choose tests
- *Options:* core needle biopsy / whole node removal / observe and rescan
- *It depends on:* node site and size, PET activity, urgency, prior biopsy result, bleeding risk
- *AI today:* Early research
- *Guidance to check:* NCCN: B-cell lymphomas
- *Also faced in:* [Pathology and laboratory](pathology-and-laboratory.md)
- <sub>`hemato-023`, reviewed by an AI specialist</sub>

**🔺 Which treatment at first relapse of large B-cell lymphoma?**

- *When:* Choose treatment
- *Options:* engineered T-cell (CAR-T) therapy / salvage chemotherapy then own-cell transplant / bispecific antibody combination / palliative treatment
- *It depends on:* time from first treatment to relapse, fitness, prior response, heart and kidney function, access to a cell therapy center
- *AI today:* Early research
- *Guidance to check:* NCCN: B-cell lymphomas
- <sub>`hemato-057`, draft</sub>

**🟡 Start treatment or observe a patient with symptom-free advanced follicular lymphoma?**

- *When:* Choose treatment
- *Options:* observe / rituximab alone / chemoimmunotherapy
- *It depends on:* tumor bulk, symptoms, blood counts, organ compression, rate of growth, patient preference
- *AI today:* Early research
- *Guidance to check:* NCCN: B-cell lymphomas
- <sub>`hemato-058`, draft</sub>

**🔺 Cut back or step up Hodgkin lymphoma treatment after the interim PET scan?**

- *When:* Monitor
- *Options:* reduce treatment / continue unchanged / escalate / biopsy residual uptake
- *It depends on:* Deauville score, stage, regimen, age, lung function, infection or inflammation
- *AI today:* Validated tools
- *Guidance to check:* NCCN: Hodgkin lymphoma
- <sub>`hemato-024`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Massive bleeding</b> (1)</summary>

**🔺 Give RhD-positive red cells to a bleeding woman of childbearing age whose blood type is unknown?**

- *When:* Triage
- *Options:* give RhD-negative units / give RhD-positive units / wait for type-specific blood
- *It depends on:* age and sex, RhD-negative stock, bleeding rate, time to blood type result, known antibodies
- *AI today:* Early research
- *Guidance to check:* Local policy
- <sub>`hemato-059`, draft</sub>

</details>

<details>
<summary><b>Myelodysplastic syndromes</b> (1)</summary>

**🔺 Which first treatment for myelodysplastic syndrome with anemia?**

- *When:* Choose treatment
- *Options:* erythropoietin-type drug or luspatercept / hypomethylating drug / donor transplant / transfusion support only
- *It depends on:* risk score, blast percentage, erythropoietin level, gene and chromosome findings, transfusion need, fitness for transplant
- *AI today:* Validated tools
- *Guidance to check:* NCCN: myelodysplastic syndromes
- <sub>`hemato-060`, draft</sub>

</details>

<details>
<summary><b>Myeloma</b> (4)</summary>

**🔺 Start steroids and urgent radiotherapy for back pain with possible spinal cord compression?**

- *When:* Triage
- *Options:* steroids and radiotherapy / surgical decompression / systemic therapy first / MRI before treating
- *It depends on:* leg weakness, bladder or bowel change, whole-spine MRI, spinal stability, known myeloma
- *AI today:* Early research
- *Guidance to check:* NCCN: multiple myeloma
- <sub>`hemato-025`, reviewed by an AI specialist</sub>

**🟡 Does an abnormal blood protein need marrow and imaging, or only follow-up?**

- *When:* Judge risk and stage
- *Options:* annual or less frequent blood tests / marrow and whole-body imaging / urgent referral
- *It depends on:* protein level and type, free light chain ratio, hemoglobin, calcium, creatinine, bone pain
- *AI today:* Validated tools
- *Guidance to check:* NCCN: multiple myeloma
- <sub>`hemato-026`, reviewed by an AI specialist</sub>

**🟡 Treat high-risk smoldering myeloma or keep monitoring?**

- *When:* Judge risk and stage
- *Options:* active monitoring / daratumumab / trial
- *It depends on:* marrow plasma cell percentage, blood protein level, free light chain ratio, genetic risk, imaging, patient preference
- *AI today:* Validated tools
- *Guidance to check:* NCCN: multiple myeloma; FDA: daratumumab and hyaluronidase label
- <sub>`hemato-061`, draft</sub>

**🔺 Do an early stem cell transplant or defer it to first relapse?**

- *When:* Choose treatment
- *Options:* early transplant / collect cells and defer / no transplant
- *It depends on:* age and fitness, genetic risk, residual disease, kidney function, response to first treatment, patient preference
- *AI today:* Early research
- *Guidance to check:* NCCN: multiple myeloma; ASTCT: transplantation and cellular therapy in multiple myeloma
- <sub>`hemato-027`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Myeloproliferative neoplasms</b> (2)</summary>

**🔺 Refer a patient with myelofibrosis for donor transplant now, or start a kinase inhibitor for symptoms?**

- *When:* Judge risk and stage
- *Options:* refer for transplant / kinase inhibitor / observe / trial
- *It depends on:* risk score, age and fitness, blast percentage, gene mutations, transfusion need, donor availability
- *AI today:* Validated tools
- *Guidance to check:* NCCN: myeloproliferative neoplasms
- <sub>`hemato-062`, draft</sub>

**🟡 Add a cell-lowering drug to phlebotomy and aspirin in polycythemia vera?**

- *When:* Choose treatment
- *Options:* phlebotomy and aspirin only / hydroxyurea / interferon / ruxolitinib
- *It depends on:* age, prior clot, hematocrit control, platelet and white cell counts, spleen symptoms, pregnancy plans
- *AI today:* Validated tools
- *Guidance to check:* NCCN: myeloproliferative neoplasms
- <sub>`hemato-063`, draft</sub>

</details>

<details>
<summary><b>Plasma transfusion</b> (1)</summary>

**🟡 Give plasma to correct a mildly raised INR before a procedure in a patient who is not bleeding?**

- *When:* Dose and deliver
- *Options:* proceed without plasma / give vitamin K and recheck / give plasma first
- *It depends on:* INR, procedure bleeding risk, liver disease, warfarin use, platelet count and fibrinogen, fluid overload risk
- *AI today:* Early research
- *Guidance to check:* AABB: plasma transfusion
- <sub>`hemato-064`, draft</sub>

</details>

<details>
<summary><b>Platelet transfusion</b> (1)</summary>

**🟡 Give platelets before a central line or lumbar puncture when the count is low?**

- *When:* Dose and deliver
- *Options:* proceed without platelets / transfuse first / delay procedure
- *It depends on:* platelet count, procedure type, cause of low count, anticoagulant or antiplatelet use, active bleeding
- *AI today:* Early research
- *Guidance to check:* AABB: platelet transfusion
- <sub>`hemato-028`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Red cell transfusion</b> (3)</summary>

**🔺 How to proceed when a bleeding patient, or a child's parent, refuses blood?**

- *When:* Choose treatment
- *Options:* honor refusal and use alternatives / seek urgent court order for a child / transfuse under emergency rules
- *It depends on:* decision-making capacity, age, advance directive, urgency, which blood products are acceptable, alternatives available
- *AI today:* Human judgment
- *Guidance to check:* Local policy
- <sub>`hemato-029`, reviewed by an AI specialist</sub>

**🟡 Transfuse red cells in a stable hospital patient with a low hemoglobin?**

- *When:* Choose treatment
- *Options:* do not transfuse / give one unit and reassess / give more than one unit
- *It depends on:* hemoglobin, symptoms, heart disease or acute heart attack, active bleeding, age, patient wishes
- *AI today:* Early research
- *Guidance to check:* AABB: red cell transfusion
- *Also faced in:* [Critical care](critical-care.md)
- <sub>`hemato-030`, reviewed by an AI specialist</sub>

**🔺 Continue transfusions when a patient with advanced blood cancer moves to hospice care?**

- *When:* Hand over and follow up
- *Options:* continue transfusions for symptoms / stop transfusions / time-limited trial
- *It depends on:* symptoms relieved by transfusion, transfusion frequency, patient goals, hospice policy, travel burden, prognosis
- *AI today:* Human judgment
- *Guidance to check:* Local policy
- <sub>`hemato-065`, draft</sub>

</details>

<details>
<summary><b>Sickle cell disease</b> (8)</summary>

**🟡 Is this child with sickle cell disease due for brain artery ultrasound to screen for stroke risk?**

- *When:* Prevent and screen
- *Options:* scan now / repeat early / routine yearly scan / MRI instead
- *It depends on:* age, genotype, last velocity result, prior stroke, current transfusion or hydroxyurea
- *AI today:* Validated tools
- *Guidance to check:* ASH: sickle cell disease cerebrovascular guideline; NIH: sickle cell disease expert panel
- <sub>`hemato-031`, reviewed by an AI specialist</sub>

**🔺 Can a child with sickle cell disease and fever go home after antibiotics, or must they be admitted?**

- *When:* Triage
- *Options:* admit / treat and discharge with next-day review / observe in the emergency department
- *It depends on:* temperature, appearance, white cell count, oxygen level, vaccine and penicillin adherence, access to return care
- *AI today:* Early research
- *Guidance to check:* NIH: sickle cell disease expert panel
- <sub>`hemato-032`, reviewed by an AI specialist</sub>

**🔺 Start exchange transfusion for new stroke signs in sickle cell disease before brain imaging is done?**

- *When:* Triage
- *Options:* exchange transfusion now / simple transfusion while arranging exchange / imaging first
- *It depends on:* neurologic deficit, age, hemoglobin and hemoglobin S percentage, time since onset, apheresis and line access
- *AI today:* Early research
- *Guidance to check:* ASH: sickle cell disease cerebrovascular guideline
- <sub>`hemato-066`, draft</sub>

**🔺 Is new chest pain with a lung shadow acute chest syndrome, pneumonia or a clot?**

- *When:* Diagnose
- *Options:* treat as acute chest syndrome / CT angiogram for clot / treat pneumonia and watch
- *It depends on:* oxygen level, chest imaging, fever, hemoglobin fall, recent pain crisis, leg symptoms
- *AI today:* Early research
- *Guidance to check:* NIH: sickle cell disease expert panel; ASH: sickle cell disease transfusion guideline
- <sub>`hemato-033`, reviewed by an AI specialist</sub>

**🔺 Use exchange rather than simple transfusion for acute chest syndrome?**

- *When:* Choose treatment
- *Options:* simple transfusion / automated exchange / manual exchange / hold transfusion
- *It depends on:* oxygen need, speed of decline, starting hemoglobin, hemoglobin S percentage, vascular access, antibody history
- *AI today:* Early research
- *Guidance to check:* ASH: sickle cell disease transfusion guideline
- *Also faced in:* [Pathology and laboratory](pathology-and-laboratory.md)
- <sub>`hemato-034`, reviewed by an AI specialist</sub>

**🟡 Start hydroxyurea in a young child who has no symptoms?**

- *When:* Choose treatment
- *Options:* start now / wait for symptoms / discuss at next visit
- *It depends on:* age, genotype, fetal hemoglobin level, blood counts, family preference, ability to monitor
- *AI today:* Early research
- *Guidance to check:* NIH: sickle cell disease expert panel
- <sub>`hemato-035`, reviewed by an AI specialist</sub>

**🔺 Pursue gene therapy or donor transplant instead of continuing disease-modifying drugs?**

- *When:* Choose treatment
- *Options:* gene therapy / matched donor transplant / continue drug therapy
- *It depends on:* age, crisis frequency, organ damage, matched sibling donor, fertility wishes, stroke history
- *AI today:* Human judgment
- *Guidance to check:* ASH: sickle cell disease stem cell transplantation guideline; FDA: sickle cell gene therapy labeling
- *Also faced in:* [Genetics and rare disease](genetics-and-rare-disease.md)
- <sub>`hemato-036`, reviewed by an AI specialist</sub>

**🟡 Which opioid and route should be used now for a pain crisis that is not settling?**

- *When:* Dose and deliver
- *Options:* repeat same opioid / start patient-controlled infusion / add low-dose ketamine / regional block
- *It depends on:* individual pain plan, home opioid use, prior doses and response, sedation, kidney function, oxygen level
- *AI today:* Early research
- *Guidance to check:* ASH: sickle cell disease pain guideline
- <sub>`hemato-037`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Stem cell transplant</b> (1)</summary>

**🔺 Is new diarrhea or rash after donor transplant graft-versus-host disease?**

- *When:* Diagnose
- *Options:* start steroids now / biopsy first / treat infection or drug cause
- *It depends on:* days since transplant, stool volume, infection tests, medicines, biopsy, immune suppressant level
- *AI today:* Early research
- *Guidance to check:* NCCN: hematopoietic cell transplantation
- <sub>`hemato-038`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Thalassemia</b> (2)</summary>

**🟡 Is small red cell size due to thalassemia trait rather than iron deficiency?**

- *When:* Diagnose
- *Options:* give trial of iron / order hemoglobin analysis / order alpha globin gene test
- *It depends on:* red cell count and size, ferritin, hemoglobin analysis, ancestry, family history
- *AI today:* Validated tools
- *Guidance to check:* ACOG: hemoglobinopathies in pregnancy; CDC: thalassemia
- <sub>`hemato-039`, reviewed by an AI specialist</sub>

**🟡 Start or intensify iron chelation in a regularly transfused patient?**

- *When:* Monitor
- *Options:* start one chelator / combine chelators / continue and rescan / reduce dose
- *It depends on:* liver iron on MRI, heart T2\* on MRI, ferritin trend, units transfused, kidney and liver function, adherence
- *AI today:* Early research
- *Guidance to check:* FDA: deferasirox labeling
- <sub>`hemato-040`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Thrombotic microangiopathy</b> (2)</summary>

**🔺 Start plasma exchange before the ADAMTS13 enzyme result is back?**

- *When:* Triage
- *Options:* start plasma exchange and steroids / add caplacizumab to plasma exchange / wait for result / treat another cause
- *It depends on:* platelet count, red cell fragments, creatinine, PLASMIC score, neurologic signs, cancer or transplant history
- *AI today:* Validated tools
- *Guidance to check:* ASFA: therapeutic apheresis guidelines
- *Also faced in:* [Pathology and laboratory](pathology-and-laboratory.md)
- <sub>`hemato-041`, reviewed by an AI specialist</sub>

**🔺 Start a complement blocker for suspected atypical hemolytic uremic syndrome?**

- *When:* Choose treatment
- *Options:* start complement blocker / continue plasma exchange / supportive care
- *It depends on:* ADAMTS13 activity, stool Shiga toxin test, kidney function, pregnancy or postpartum, trigger drugs, vaccination status
- *AI today:* Early research
- *Guidance to check:* FDA: eculizumab labeling
- <sub>`hemato-042`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Transfusion reaction</b> (1)</summary>

**🔺 Is new breathlessness during transfusion fluid overload, lung injury or allergy?**

- *When:* Monitor
- *Options:* stop and give diuretic / stop and support breathing / treat anaphylaxis
- *It depends on:* blood pressure, temperature, chest X-ray, fluid balance, heart function, rash or wheeze
- *AI today:* Early research
- *Guidance to check:* CDC: hemovigilance module
- <sub>`hemato-043`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Tumor lysis syndrome</b> (1)</summary>

**🔺 Give rasburicase rather than allopurinol before starting leukemia or lymphoma treatment?**

- *When:* Prevent and screen
- *Options:* allopurinol and fluids / rasburicase and fluids / delay treatment
- *It depends on:* uric acid, tumor type and bulk, white cell count, kidney function, G6PD status, treatment planned
- *AI today:* Early research
- *Guidance to check:* NCCN: B-cell lymphomas; FDA: rasburicase labeling
- <sub>`hemato-044`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Unexplained low blood counts</b> (3)</summary>

**🔺 Admit today or arrange an urgent clinic visit for newly found low counts in more than one cell line?**

- *When:* Triage
- *Options:* admit now / hematology visit within days / repeat count and review
- *It depends on:* neutrophil count, platelet count, fever, bleeding, blasts on smear, rate of change
- *AI today:* Early research
- *Guidance to check:* Local policy
- <sub>`hemato-045`, reviewed by an AI specialist</sub>

**🟡 Do a bone marrow biopsy now, or look for reversible causes first?**

- *When:* Choose tests
- *Options:* biopsy now / correct causes and recheck / blood-based gene panel first
- *It depends on:* B12 and folate, copper, medicines, alcohol use, smear findings, duration of low counts
- *AI today:* Early research
- *Guidance to check:* NCCN: myelodysplastic syndromes
- <sub>`hemato-046`, reviewed by an AI specialist</sub>

**🟡 Accept the software's suggested white cell types on a digital blood smear, or reclassify them?**

- *When:* Diagnose
- *Options:* accept suggested classes / reclassify cells / send for same-day pathologist review
- *It depends on:* cell images, suggested cell class, analyzer flags, white cell count, prior counts, clinical details
- *AI today:* Authorized product, such as CellaVision DM96
- *Guidance to check:* Local policy
- <sub>`hemato-067`, draft</sub>

</details>

<details>
<summary><b>Venous thromboembolism</b> (5)</summary>

**🔺 Give clot prevention during pregnancy or after birth to someone with a past clot?**

- *When:* Prevent and screen
- *Options:* watch closely / postpartum heparin only / heparin through pregnancy and postpartum
- *It depends on:* cause of past clot, known thrombophilia, mode of birth, body mass index, bleeding risk
- *AI today:* Early research
- *Guidance to check:* ASH: venous thromboembolism in pregnancy guideline; ACOG: thromboembolism in pregnancy
- <sub>`hemato-047`, reviewed by an AI specialist</sub>

**🟡 Can a clot be ruled out with D-dimer, or is imaging needed?**

- *When:* Choose tests
- *Options:* D-dimer only / leg ultrasound / CT pulmonary angiogram / lung scan
- *It depends on:* clinical probability score, age, pregnancy, active cancer, recent surgery, symptom duration
- *AI today:* Validated tools
- *Guidance to check:* ASH: venous thromboembolism diagnosis guideline
- <sub>`hemato-048`, reviewed by an AI specialist</sub>

**🟡 Can a patient with a new lung clot be treated at home?**

- *When:* Judge risk and stage
- *Options:* discharge on oral anticoagulant / observe briefly / admit
- *It depends on:* blood pressure and heart rate, oxygen level, right heart strain, bleeding risk, cancer, home support
- *AI today:* Validated tools
- *Guidance to check:* ASH: venous thromboembolism treatment guideline; CHEST: antithrombotic therapy for venous thromboembolism
- <sub>`hemato-049`, reviewed by an AI specialist</sub>

**🟡 Stop anticoagulation at three to six months, or continue long term?**

- *When:* Hand over and follow up
- *Options:* stop / continue full dose / continue reduced dose
- *It depends on:* provoking factor, sex, bleeding risk, prior clots, D-dimer after stopping, patient preference
- *AI today:* Validated tools
- *Guidance to check:* ASH: venous thromboembolism treatment guideline; CHEST: antithrombotic therapy for venous thromboembolism
- <sub>`hemato-050`, reviewed by an AI specialist</sub>

**🟡 Test for inherited or antiphospholipid clotting disorders after a first clot?**

- *When:* Hand over and follow up
- *Options:* no testing / antiphospholipid tests only / full panel
- *It depends on:* provoking factor, age, clot site, pregnancy losses, family history, whether result changes treatment
- *AI today:* Early research
- *Guidance to check:* ASH: thrombophilia testing guideline
- <sub>`hemato-051`, reviewed by an AI specialist</sub>

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Activate massive transfusion now, or give red cells guided by tests? ([Critical care](critical-care.md))
- Reverse a direct oral anticoagulant or stop it and support when bleeding is serious? ([Emergency medicine](emergency-medicine.md))
- Give a medical inpatient heparin injections to prevent clots? ([Medication safety and care transitions](medication-safety-and-care-transitions.md))
- Test a teenager with heavy periods for a bleeding disorder before starting hormones? ([Obstetrics and gynecology](obstetrics-and-gynecology.md))
- Can this patient with low neutrophils and fever go home on oral antibiotics? ([Oncology](oncology.md))
- Start a preventive anticoagulant in an outpatient beginning chemotherapy? ([Oncology](oncology.md))
- Use a direct oral anticoagulant or injected heparin for a new clot in someone with cancer? ([Oncology](oncology.md))
- Escalate beyond anticoagulation for a normotensive pulmonary embolism with right heart strain? ([Pulmonology and sleep](pulmonology-and-sleep.md))
