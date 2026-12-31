# Nephrology

[← Gastroenterology and liver](gastroenterology-and-liver.md) · [All specialties](../README.md#explore-the-37-specialties) · [Endocrinology and diabetes →](endocrinology-and-diabetes.md)

[Who is working on this: hospitals, code and data](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/landscape/specialties/nephrology.md)

**67 decisions across 28 clinical problems.** Open a problem to see its decisions, in order of care.

🟦 AI acts, clinician audits: 1 · 🟡 AI suggests, clinician confirms: 40 · 🔺 Clinician decides: 26

> Drafted and checked by AI agents. No clinician has reviewed this page. Don't use it for patient care.

<details>
<summary><b>Acid-base disorders</b> (3)</summary>

**🔺 Treat a high anion gap acidosis as toxic alcohol poisoning before levels are back?**

- *When:* Choose treatment
- *Options:* Give fomepizole and arrange dialysis / Send levels and observe / Treat as ketoacidosis or lactic acidosis
- *It depends on:* osmolar gap, lactate and ketones, ingestion history, vision or mental status, kidney function, crystals in urine
- *AI today:* Early research
- *Guidance to check:* Local policy
- <sub>`nephro-032`, draft</sub>

**🟡 Give intravenous bicarbonate for severe metabolic acidosis with acute kidney injury in ICU?**

- *When:* Choose treatment
- *Options:* Give bicarbonate / Treat the cause only / Start dialysis
- *It depends on:* pH, bicarbonate, kidney injury stage, lactate, volume overload, calcium and potassium
- *AI today:* Early research
- *Guidance to check:* Local policy
- <sub>`nephro-033`, draft</sub>

**🟡 Start oral alkali for chronic metabolic acidosis in kidney disease?**

- *When:* Choose treatment
- *Options:* Fruit and vegetable diet / Sodium bicarbonate / No treatment and recheck
- *It depends on:* serum bicarbonate, eGFR, blood pressure and edema, heart failure, diet, potassium
- *AI today:* Early research
- *Guidance to check:* NKF: chronic kidney disease evaluation
- <sub>`nephro-034`, draft</sub>

</details>

<details>
<summary><b>Acute kidney injury</b> (7)</summary>

**🔺 Send a patient with a sudden creatinine rise on outpatient labs to the emergency department today?**

- *When:* Triage
- *Options:* Same-day emergency care / Repeat within 48 hours / Stop drugs and recheck in a week
- *It depends on:* creatinine change, potassium, urine output, volume status, recent drugs, symptoms
- *AI today:* Early research
- *Guidance to check:* Local policy
- <sub>`nephro-001`, reviewed by an AI specialist</sub>

**🟡 Give intravenous contrast for CT when eGFR is under 30?**

- *When:* Choose tests
- *Options:* Proceed with contrast / Give fluids first / Use noncontrast or other imaging
- *It depends on:* urgency of CT, eGFR, acute kidney injury, volume status, alternative imaging, dialysis status
- *AI today:* Early research
- *Guidance to check:* ACR: contrast media manual; ACR/NKF: intravenous contrast in kidney disease
- <sub>`nephro-002`, reviewed by an AI specialist</sub>

**🟡 Is acute kidney injury prerenal, intrinsic or obstructive?**

- *When:* Diagnose
- *Options:* Trial of fluids / Relieve obstruction / Work up intrinsic disease
- *It depends on:* volume status, urine microscopy, urine sodium, bladder scan, recent hypotension, nephrotoxic drugs
- *AI today:* Early research
- *Guidance to check:* NKF: acute kidney injury
- <sub>`nephro-003`, reviewed by an AI specialist</sub>

**🔺 Start urgent dialysis tonight or continue medical treatment?**

- *When:* Choose treatment
- *Options:* Medical treatment and recheck in hours / Start intermittent dialysis now / Start continuous therapy in ICU
- *It depends on:* potassium and ECG, acidosis, fluid overload, uremic symptoms, urine output trend, toxin ingestion
- *AI today:* Early research
- *Guidance to check:* NKF: acute kidney injury; Canadian Society of Nephrology: acute kidney injury
- <sub>`nephro-004`, reviewed by an AI specialist</sub>

**🟡 Stop dialysis in a patient recovering from acute kidney injury?**

- *When:* Monitor
- *Options:* Continue schedule / Hold next session and watch / Stop and remove catheter
- *It depends on:* urine output, pre-dialysis creatinine trend, measured creatinine clearance, fluid balance, potassium, diuretic response
- *AI today:* Early research
- *Guidance to check:* NKF: acute kidney injury
- <sub>`nephro-035`, draft</sub>

**🟡 Continue diuresis when creatinine rises during treatment of acute heart failure?**

- *When:* Monitor
- *Options:* Continue or intensify diuresis / Hold diuretic and reassess volume / Add ultrafiltration
- *It depends on:* congestion on exam, urine output, size of creatinine rise, blood pressure, urine sodium, potassium
- *AI today:* Early research
- *Guidance to check:* ACC/AHA: heart failure
- <sub>`nephro-036`, draft</sub>

**🟡 Restart the ACE inhibitor and diuretic at follow-up after acute kidney injury?**

- *When:* Hand over and follow up
- *Options:* Restart one at a time / Delay and recheck labs / Stop permanently
- *It depends on:* creatinine recovery, potassium, blood pressure, heart failure, urine albumin, cause of the injury
- *AI today:* Early research
- *Guidance to check:* NKF: acute kidney injury; ACC/AHA: heart failure
- <sub>`nephro-005`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Anemia of kidney disease</b> (2)</summary>

**🟡 Give iron alone or add an erythropoiesis-stimulating agent for anemia in kidney disease?**

- *When:* Choose treatment
- *Options:* Oral iron / Intravenous iron / Add stimulating agent / Investigate another cause
- *It depends on:* hemoglobin, ferritin, transferrin saturation, dialysis status, stroke or cancer history, symptoms
- *AI today:* Early research
- *Guidance to check:* NKF: anemia in chronic kidney disease; FDA: epoetin alfa label
- <sub>`nephro-006`, reviewed by an AI specialist</sub>

**🟡 Switch a dialysis patient who responds poorly to a stimulating agent to vadadustat?**

- *When:* Choose treatment
- *Options:* Treat iron deficiency or inflammation and keep agent / Switch to vadadustat / Transfuse
- *It depends on:* hemoglobin trend, stimulating agent dose, iron stores, inflammation, clot or access thrombosis history, liver tests
- *AI today:* Early research
- *Guidance to check:* NKF: anemia in chronic kidney disease; FDA: vadadustat label
- <sub>`nephro-037`, draft</sub>

</details>

<details>
<summary><b>Childhood nephrotic syndrome</b> (3)</summary>

**🟡 Order genetic testing before more immunosuppression in a child with steroid-resistant nephrotic syndrome?**

- *When:* Choose tests
- *Options:* Genetic testing and biopsy first / Start calcineurin inhibitor while testing / Supportive care only
- *It depends on:* age at onset, family history, weeks of steroids given, biopsy result, extra-renal features, eGFR
- *AI today:* Early research
- *Guidance to check:* NKF: glomerular disease
- <sub>`nephro-038`, draft</sub>

**🟡 Treat a child with first nephrotic syndrome with steroids without a kidney biopsy?**

- *When:* Choose treatment
- *Options:* Steroids without biopsy / Biopsy first / Genetic testing first
- *It depends on:* age, blood pressure, hematuria, complement levels, creatinine, family history
- *AI today:* Early research
- *Guidance to check:* NKF: glomerular disease
- <sub>`nephro-007`, reviewed by an AI specialist</sub>

**🟡 Which steroid-sparing drug for a child with frequently relapsing nephrotic syndrome?**

- *When:* Choose treatment
- *Options:* Mycophenolate / Rituximab / Calcineurin inhibitor / Cyclophosphamide
- *It depends on:* relapses per year, steroid toxicity, age, growth, adherence, prior drugs tried
- *AI today:* Early research
- *Guidance to check:* NKF: glomerular disease
- <sub>`nephro-039`, draft</sub>

</details>

<details>
<summary><b>Chronic kidney disease</b> (6)</summary>

**🟦 Screen an adult without symptoms for kidney disease with eGFR and urine albumin?**

- *When:* Prevent and screen
- *Options:* Test both now / Test eGFR only / Do not screen
- *It depends on:* diabetes, hypertension, age, family history of kidney failure, cardiovascular disease, nephrotoxic drug exposure
- *AI today:* Validated tools
- *Guidance to check:* VA/DoD: chronic kidney disease; ADA: chronic kidney disease in diabetes
- <sub>`nephro-008`, reviewed by an AI specialist</sub>

**🟡 Does an eGFR of 50 in an older adult with normal urine albumin represent true kidney disease?**

- *When:* Diagnose
- *Options:* Label as chronic kidney disease / Confirm with cystatin C / Repeat before labeling
- *It depends on:* age, muscle mass, cystatin C result, duration over 3 months, urine albumin, kidney imaging
- *AI today:* Validated tools
- *Guidance to check:* NKF: chronic kidney disease evaluation; VA/DoD: chronic kidney disease
- <sub>`nephro-009`, reviewed by an AI specialist</sub>

**🟡 Is this adult with type 2 diabetes and early kidney disease at high risk of progressive kidney decline?**

- *When:* Judge risk and stage
- *Options:* Usual follow-up / Intensify drug therapy / Refer to nephrology
- *It depends on:* eGFR, urine albumin, A1c, plasma biomarker panel result, eGFR slope, blood pressure
- *AI today:* Authorized product, such as KidneyIntelX.dkd
- *Guidance to check:* VA/DoD: chronic kidney disease; ADA: chronic kidney disease in diabetes
- <sub>`nephro-010`, reviewed by an AI specialist</sub>

**🟡 Start an SGLT2 inhibitor in kidney disease without diabetes?**

- *When:* Choose treatment
- *Options:* Start now / Start after ACE inhibitor or ARB is optimized / Do not start
- *It depends on:* eGFR, urine albumin, heart failure, genital infection history, type 1 diabetes, volume status
- *AI today:* Early research
- *Guidance to check:* VA/DoD: chronic kidney disease; FDA: dapagliflozin label
- <sub>`nephro-011`, reviewed by an AI specialist</sub>

**🟡 Which drug to add for type 2 diabetes with albuminuria despite an SGLT2 inhibitor and ACE inhibitor?**

- *When:* Choose treatment
- *Options:* Add finerenone / Add semaglutide / Add both in sequence / No addition
- *It depends on:* urine albumin, eGFR, potassium, A1c, body weight, heart failure or vascular disease
- *AI today:* Early research
- *Guidance to check:* ADA: chronic kidney disease in diabetes; FDA: finerenone label
- <sub>`nephro-040`, draft</sub>

**🟡 Intensify blood pressure drugs to a systolic target under 120 in an adult with kidney disease?**

- *When:* Choose treatment
- *Options:* Intensify to under 120 / Hold at under 130 / Relax target
- *It depends on:* standardized office or home readings, age and frailty, falls or orthostatic drop, urine albumin, diabetes, eGFR
- *AI today:* Early research
- *Guidance to check:* ACC/AHA: high blood pressure; NKF: blood pressure in chronic kidney disease
- <sub>`nephro-041`, draft</sub>

</details>

<details>
<summary><b>Dialysis</b> (2)</summary>

**🟡 Start apixaban, warfarin or no anticoagulant for atrial fibrillation in a patient on dialysis?**

- *When:* Choose treatment
- *Options:* Apixaban / No anticoagulant / Warfarin / Refer for appendage closure
- *It depends on:* stroke history, bleeding history, falls, calciphylaxis risk, access bleeding, patient preference
- *AI today:* Early research
- *Guidance to check:* ACC/AHA: atrial fibrillation
- <sub>`nephro-042`, draft</sub>

**🟡 Raise the target dry weight after repeated low blood pressure during dialysis?**

- *When:* Dose and deliver
- *Options:* Keep target and cool dialysate / Raise target / Longer or more frequent sessions
- *It depends on:* pre- and post-dialysis blood pressure, weight gain between sessions, edema, cramps, heart function, lung ultrasound
- *AI today:* Early research
- *Guidance to check:* NKF: hemodialysis adequacy
- <sub>`nephro-012`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Dialysis access</b> (2)</summary>

**🔺 Remove the tunneled dialysis catheter for bloodstream infection or treat through it?**

- *When:* Choose treatment
- *Options:* Exchange over a wire with antibiotics / Remove and replace later / Keep with antibiotic lock
- *It depends on:* organism, sepsis severity, exit or tunnel infection, other access options, fever after 72 hours, metastatic infection
- *AI today:* Early research
- *Guidance to check:* IDSA: intravascular catheter infection; NKF: vascular access
- <sub>`nephro-043`, draft</sub>

**🔺 Create a fistula, graft or tunneled catheter for planned hemodialysis?**

- *When:* Dose and deliver
- *Options:* Fistula / Graft / Tunneled catheter / Peritoneal dialysis catheter
- *It depends on:* life expectancy, vein quality, heart failure, time to dialysis, prior access, patient preference
- *AI today:* Early research
- *Guidance to check:* NKF: vascular access; SVS: hemodialysis access
- <sub>`nephro-013`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Glomerular disease</b> (3)</summary>

**🔺 Biopsy the kidney in an adult with new nephrotic syndrome?**

- *When:* Diagnose
- *Options:* Biopsy now / Treat on antibody result / Supportive care and observe
- *It depends on:* urine protein, anti-PLA2R antibody, diabetes duration, bleeding risk, kidney size, cancer or drug clues
- *AI today:* Early research
- *Guidance to check:* NKF: glomerular disease
- <sub>`nephro-014`, reviewed by an AI specialist</sub>

**🟡 Start preventive anticoagulation in nephrotic syndrome with very low serum albumin?**

- *When:* Choose treatment
- *Options:* Anticoagulate / Aspirin only / No preventive treatment
- *It depends on:* serum albumin, membranous nephropathy, bleeding risk, prior clot, immobility, urine protein
- *AI today:* Early research
- *Guidance to check:* NKF: glomerular disease
- <sub>`nephro-044`, draft</sub>

**🟡 Start sparsentan for focal segmental glomerulosclerosis without nephrotic syndrome?**

- *When:* Choose treatment
- *Options:* Continue maximal ACE inhibitor or ARB / Switch to sparsentan / Trial of immunosuppression
- *It depends on:* urine protein, eGFR, genetic or secondary cause, liver tests, pregnancy potential, current ARB dose
- *AI today:* Early research
- *Guidance to check:* FDA: sparsentan label
- <sub>`nephro-045`, draft</sub>

</details>

<details>
<summary><b>Hyperkalemia</b> (2)</summary>

**🔺 Give intravenous calcium for high potassium before the repeat sample is back?**

- *When:* Triage
- *Options:* Give calcium now / Repeat sample first / Monitor and shift potassium
- *It depends on:* potassium level, ECG changes, hemolyzed sample, kidney function, digoxin use, rate of rise
- *AI today:* Early research
- *Guidance to check:* AHA: hyperkalemia in emergency care
- <sub>`nephro-015`, reviewed by an AI specialist</sub>

**🟡 Start a potassium binder or cut the ACE inhibitor for recurrent high potassium in kidney disease?**

- *When:* Monitor
- *Options:* Diet and diuretic changes / Add potassium binder and keep drug / Reduce or stop ACE inhibitor
- *It depends on:* potassium level, heart failure or albuminuria benefit, diet, acidosis, diuretic use, eGFR
- *AI today:* Early research
- *Guidance to check:* NKF: chronic kidney disease evaluation; ACC/AHA: heart failure
- <sub>`nephro-046`, draft</sub>

</details>

<details>
<summary><b>Hypernatremia</b> (1)</summary>

**🟡 Correct severe high sodium in an older adult quickly or over two days or more?**

- *When:* Dose and deliver
- *Options:* Correct over 48 hours or more / Correct faster in the first day / Add desmopressin for water loss
- *It depends on:* sodium level, onset over or under 48 hours, mental status, volume status, urine output and concentration, glucose
- *AI today:* Early research
- *Guidance to check:* Local policy
- <sub>`nephro-047`, draft</sub>

</details>

<details>
<summary><b>Hyponatremia</b> (3)</summary>

**🟡 Which cause explains low sodium: low volume, inappropriate antidiuresis or low solute intake?**

- *When:* Diagnose
- *Options:* Trial of isotonic saline / Fluid restriction / Stop the drug and recheck
- *It depends on:* urine osmolality, urine sodium, volume exam, thiazide or other drugs, cortisol and thyroid tests, intake history
- *AI today:* Early research
- *Guidance to check:* Local policy
- <sub>`nephro-048`, draft</sub>

**🟡 Which second-line treatment for chronic low sodium from inappropriate antidiuresis?**

- *When:* Choose treatment
- *Options:* Oral urea / Salt tablets with loop diuretic / Tolvaptan / Continue fluid restriction
- *It depends on:* sodium level, urine osmolality, symptoms and falls, liver disease, fluid restriction response, cause reversibility
- *AI today:* Early research
- *Guidance to check:* FDA: tolvaptan label
- <sub>`nephro-049`, draft</sub>

**🔺 Re-lower sodium when correction is going too fast?**

- *When:* Monitor
- *Options:* Slow the infusion / Give water or desmopressin / Continue current plan
- *It depends on:* sodium rise in 24 hours, starting sodium, alcohol use, malnutrition, urine output, low potassium
- *AI today:* Early research
- *Guidance to check:* FDA: tolvaptan label
- *Also faced in:* [Endocrinology and diabetes](endocrinology-and-diabetes.md)
- <sub>`nephro-016`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>IgA nephropathy</b> (1)</summary>

**🟡 Which drug to add for IgA nephropathy with persistent proteinuria despite supportive care?**

- *When:* Choose treatment
- *Options:* Targeted-release budesonide / Sparsentan or atrasentan / Sibeprenlimab or atacicept / Iptacopan
- *It depends on:* urine protein, eGFR slope, biopsy activity score, blood pressure, infection risk, pregnancy potential
- *AI today:* Early research
- *Guidance to check:* NKF: glomerular disease; FDA: sibeprenlimab label
- <sub>`nephro-050`, draft</sub>

</details>

<details>
<summary><b>Inherited kidney disease</b> (1)</summary>

**🟡 Order genetic testing in an adult with kidney disease of unknown cause?**

- *When:* Choose tests
- *Options:* Gene panel / APOL1 testing only / No testing
- *It depends on:* age at onset, family history, ancestry and APOL1 risk, biopsy findings, extra-renal features, transplant or donor planning
- *AI today:* Early research
- *Guidance to check:* NKF: genetic testing in kidney disease
- <sub>`nephro-051`, draft</sub>

</details>

<details>
<summary><b>Kidney disease in children</b> (1)</summary>

**🟡 Start growth hormone in a child with kidney disease and poor growth?**

- *When:* Choose treatment
- *Options:* Correct nutrition and acidosis first / Start growth hormone / Wait for transplant
- *It depends on:* height velocity, nutrition, acidosis, parathyroid hormone, bone age, hip or bone problems
- *AI today:* Early research
- *Guidance to check:* FDA: somatropin label
- <sub>`nephro-052`, draft</sub>

</details>

<details>
<summary><b>Kidney disease in pregnancy</b> (3)</summary>

**🔺 Advise a woman with advanced kidney disease to conceive now or wait until after transplant?**

- *When:* Prevent and screen
- *Options:* Support pregnancy now with close care / Advise waiting until after transplant / Refer for joint obstetric counseling
- *It depends on:* eGFR, urine protein, blood pressure, age and fertility, transplant timeline, patient goals
- *AI today:* Human judgment
- *Guidance to check:* ACOG: prepregnancy counseling
- <sub>`nephro-017`, reviewed by an AI specialist</sub>

**🟡 Switch the ACE inhibitor before conception in a woman with proteinuric kidney disease?**

- *When:* Prevent and screen
- *Options:* Switch before conception / Continue until a positive test then switch
- *It depends on:* urine protein, cycle regularity and planning, blood pressure, eGFR, other fetal-risk drugs, prior pregnancy outcomes
- *AI today:* Early research
- *Guidance to check:* ACOG: chronic hypertension in pregnancy
- <sub>`nephro-053`, draft</sub>

**🔺 Is new hypertension with proteinuria in a pregnant patient with kidney disease preeclampsia?**

- *When:* Diagnose
- *Options:* Treat as preeclampsia / Monitor as kidney flare / Test growth factor ratio
- *It depends on:* gestational age, baseline urine protein, platelets, liver enzymes, placental growth factor ratio, symptoms
- *AI today:* Early research
- *Guidance to check:* ACOG: gestational hypertension and preeclampsia
- <sub>`nephro-018`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Kidney failure</b> (4)</summary>

**🔺 Choose dialysis or conservative care without dialysis in a frail older adult?**

- *When:* Choose treatment
- *Options:* Dialysis / Time-limited trial / Conservative kidney care
- *It depends on:* patient goals, frailty, cognition, comorbidity, expected survival, symptoms
- *AI today:* Human judgment
- *Guidance to check:* Renal Physicians Association: shared decision-making in dialysis
- <sub>`nephro-019`, reviewed by an AI specialist</sub>

**🔺 Start maintenance dialysis now at low eGFR without uremic symptoms?**

- *When:* Choose treatment
- *Options:* Start now / Wait with close monitoring / Prepare access first
- *It depends on:* eGFR, symptoms, fluid control, potassium, nutrition, access readiness
- *AI today:* Early research
- *Guidance to check:* Canadian Society of Nephrology: timing of dialysis initiation; NKF: hemodialysis adequacy
- <sub>`nephro-020`, reviewed by an AI specialist</sub>

**🔺 Stop maintenance dialysis in a declining patient who asks to stop?**

- *When:* Choose treatment
- *Options:* Continue dialysis / Time-limited trial with palliative care / Stop with hospice
- *It depends on:* stated wishes, decision capacity, depression, symptom burden, prognosis, family understanding
- *AI today:* Human judgment
- *Guidance to check:* Renal Physicians Association: shared decision-making in dialysis
- <sub>`nephro-021`, reviewed by an AI specialist</sub>

**🔺 Choose home dialysis or in-center hemodialysis for a patient starting dialysis?**

- *When:* Choose treatment
- *Options:* In-center hemodialysis / Peritoneal dialysis / Home hemodialysis
- *It depends on:* patient goals, home setting and support, prior abdominal surgery, residual kidney function, work and travel, vision and dexterity
- *AI today:* Human judgment
- *Guidance to check:* Renal Physicians Association: shared decision-making in dialysis
- <sub>`nephro-054`, draft</sub>

</details>

<details>
<summary><b>Kidney transplant candidacy</b> (2)</summary>

**🟡 Refer a patient with advanced kidney disease for transplant evaluation before dialysis?**

- *When:* Judge risk and stage
- *Options:* Refer now / Treat a barrier first / Do not refer
- *It depends on:* eGFR, age and frailty, cancer history, heart disease, living donor, patient preference
- *AI today:* Early research
- *Guidance to check:* OPTN: kidney allocation; NKF: transplant candidate evaluation
- <sub>`nephro-022`, reviewed by an AI specialist</sub>

**🔺 Accept a high-risk deceased donor kidney offer or wait for a better one?**

- *When:* Choose treatment
- *Options:* Accept / Decline and wait / Accept with biopsy or pump data
- *It depends on:* donor profile index, candidate age, time on dialysis, sensitization, cold ischemia time, local wait time
- *AI today:* Validated tools
- *Guidance to check:* OPTN: kidney allocation
- <sub>`nephro-023`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Kidney transplant dysfunction</b> (3)</summary>

**🔺 Biopsy a transplanted kidney after a creatinine rise or adjust drugs first?**

- *When:* Diagnose
- *Options:* Biopsy now / Adjust tacrolimus and recheck / Ultrasound and treat obstruction
- *It depends on:* creatinine trend, tacrolimus level, donor-specific antibody, donor-derived cell-free DNA, BK virus load, ultrasound
- *AI today:* Early research
- *Guidance to check:* NKF: transplant recipient care
- <sub>`nephro-024`, reviewed by an AI specialist</sub>

**🔺 Which treatment for acute rejection found on a kidney transplant biopsy?**

- *When:* Choose treatment
- *Options:* Steroid pulse / Antithymocyte globulin / Plasma exchange with immunoglobulin
- *It depends on:* rejection type and grade, donor-specific antibody, creatinine, adherence, time since transplant, active infection
- *AI today:* Early research
- *Guidance to check:* NKF: transplant recipient care
- <sub>`nephro-055`, draft</sub>

**🔺 Reduce immunosuppression when BK virus appears in blood after kidney transplant?**

- *When:* Monitor
- *Options:* Reduce drugs / Repeat viral load / Biopsy first
- *It depends on:* viral load trend, creatinine, rejection history, time since transplant, tacrolimus level, donor-specific antibody
- *AI today:* Early research
- *Guidance to check:* AST: BK virus
- <sub>`nephro-025`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Kidney transplant infection</b> (1)</summary>

**🔺 Admit a kidney transplant recipient with fever tonight or manage as an outpatient?**

- *When:* Triage
- *Options:* Admit and start antibiotics / Emergency evaluation then discharge / Clinic visit tomorrow
- *It depends on:* time since transplant, vital signs, white cell count, creatinine, recent rejection treatment, urinary or lung symptoms
- *AI today:* Early research
- *Guidance to check:* AST: infection after transplant
- <sub>`nephro-056`, draft</sub>

</details>

<details>
<summary><b>Living kidney donation</b> (1)</summary>

**🔺 Approve a living kidney donor candidate with a borderline risk factor?**

- *When:* Judge risk and stage
- *Options:* Approve / Decline / Defer and retest or treat
- *It depends on:* age, measured kidney function, blood pressure, APOL1 genotype, glucose and weight, family history of kidney disease
- *AI today:* Validated tools
- *Guidance to check:* OPTN: living donor evaluation
- <sub>`nephro-057`, draft</sub>

</details>

<details>
<summary><b>Lupus nephritis</b> (1)</summary>

**🟡 Which drug to add to mycophenolate and steroids for active lupus nephritis?**

- *When:* Choose treatment
- *Options:* Belimumab / Voclosporin / Obinutuzumab / No third drug
- *It depends on:* biopsy class, urine protein, eGFR, blood pressure, infection history, pregnancy plans
- *AI today:* Early research
- *Guidance to check:* ACR (rheumatology): lupus nephritis; FDA: obinutuzumab label
- <sub>`nephro-058`, draft</sub>

</details>

<details>
<summary><b>Membranous nephropathy</b> (1)</summary>

**🟡 Start rituximab for membranous nephropathy now or watch for spontaneous remission?**

- *When:* Choose treatment
- *Options:* Supportive care and recheck antibody / Rituximab / Cyclophosphamide with steroids
- *It depends on:* anti-PLA2R level trend, urine protein, eGFR, serum albumin, months of supportive care, clot history
- *AI today:* Early research
- *Guidance to check:* NKF: glomerular disease
- <sub>`nephro-059`, draft</sub>

</details>

<details>
<summary><b>Mineral and bone disorder</b> (2)</summary>

**🟡 Which phosphate-lowering drug for a dialysis patient with persistently high phosphate?**

- *When:* Choose treatment
- *Options:* Calcium-based binder / Non-calcium binder / Add tenapanor / Diet and dialysis changes only
- *It depends on:* phosphate trend, calcium, vascular calcification, pill burden, iron stores, bowel habit
- *AI today:* Early research
- *Guidance to check:* NKF: mineral and bone disorder; FDA: tenapanor label
- <sub>`nephro-060`, draft</sub>

**🟡 Refer a dialysis patient with severe hyperparathyroidism for parathyroidectomy or continue drugs?**

- *When:* Choose treatment
- *Options:* Continue calcimimetic and vitamin D analog / Refer for parathyroidectomy / Switch to intravenous calcimimetic
- *It depends on:* parathyroid hormone trend, calcium, phosphate, calcimimetic response, bone pain or fracture, transplant candidacy
- *AI today:* Early research
- *Guidance to check:* NKF: mineral and bone disorder
- <sub>`nephro-061`, draft</sub>

</details>

<details>
<summary><b>Peritoneal dialysis peritonitis</b> (2)</summary>

**🟡 Start antibiotics for cloudy dialysis fluid and pain before the cell count is back?**

- *When:* Diagnose
- *Options:* Start intraperitoneal antibiotics now / Wait for count / Admit and image abdomen
- *It depends on:* fluid clarity, abdominal pain, fever, recent technique break, prior organisms, fungal risk
- *AI today:* Early research
- *Guidance to check:* Local policy
- <sub>`nephro-026`, reviewed by an AI specialist</sub>

**🟡 Remove the peritoneal dialysis catheter when peritonitis has not cleared by day 5?**

- *When:* Monitor
- *Options:* Remove catheter and switch to hemodialysis / Change antibiotics and recheck
- *It depends on:* effluent cell count trend, organism, fungal growth, tunnel infection, abdominal imaging, relapse history
- *AI today:* Early research
- *Guidance to check:* Local policy
- <sub>`nephro-062`, draft</sub>

</details>

<details>
<summary><b>Poisoning needing dialysis</b> (1)</summary>

**🔺 Start dialysis for lithium, salicylate or metformin poisoning?**

- *When:* Choose treatment
- *Options:* Start dialysis now / Repeat level in hours and treat medically / Transfer to a dialysis center
- *It depends on:* drug level and trend, kidney function, mental status, pH and lactate, time since ingestion, sustained-release product
- *AI today:* Early research
- *Guidance to check:* Local policy
- <sub>`nephro-063`, draft</sub>

</details>

<details>
<summary><b>Polycystic kidney disease</b> (3)</summary>

**🟡 Screen an adult with polycystic kidney disease for brain aneurysm with MRI angiography?**

- *When:* Prevent and screen
- *Options:* Screen now / Do not screen / Screen only after discussing implications
- *It depends on:* family history of aneurysm or bleed, prior aneurysm, high-risk job, planned major surgery, patient preference, age
- *AI today:* Early research
- *Guidance to check:* AHA: unruptured brain aneurysm
- <sub>`nephro-027`, reviewed by an AI specialist</sub>

**🔺 Test a child or young adult at risk of polycystic kidney disease with imaging or genetics?**

- *When:* Prevent and screen
- *Options:* Blood pressure checks only / Ultrasound / Genetic testing
- *It depends on:* age, family variant known, blood pressure, symptoms, living donor plans, insurance and privacy concerns
- *AI today:* Human judgment
- *Guidance to check:* Local policy
- <sub>`nephro-064`, draft</sub>

**🟡 Start tolvaptan in an adult with autosomal dominant polycystic kidney disease?**

- *When:* Choose treatment
- *Options:* Start tolvaptan / Blood pressure control and monitoring / Measure kidney volume first
- *It depends on:* total kidney volume, eGFR decline, age, liver tests, ability to tolerate high urine output, pregnancy plans
- *AI today:* Validated tools
- *Guidance to check:* FDA: tolvaptan label
- <sub>`nephro-028`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Rapidly progressive nephritis</b> (5)</summary>

**🔺 Do falling eGFR with blood and protein in urine need same-day rapidly progressive nephritis workup?**

- *When:* Diagnose
- *Options:* Same-day admission and serology / Urgent clinic in days / Routine workup
- *It depends on:* creatinine trend, red cell casts, ANCA and anti-GBM, lung hemorrhage, rash, complement levels
- *AI today:* Early research
- *Guidance to check:* NKF: glomerular disease; ACR (rheumatology): vasculitis
- <sub>`nephro-029`, reviewed by an AI specialist</sub>

**🔺 Start steroids for suspected vasculitis nephritis before biopsy results are back?**

- *When:* Choose treatment
- *Options:* Start now / Wait for biopsy / Start and add plasma exchange
- *It depends on:* creatinine trend, ANCA or anti-GBM result, lung bleeding, active infection, time to biopsy, frailty
- *AI today:* Early research
- *Guidance to check:* ACR (rheumatology): vasculitis; NKF: glomerular disease
- <sub>`nephro-030`, reviewed by an AI specialist</sub>

**🔺 Start plasma exchange for anti-glomerular basement membrane disease already needing dialysis?**

- *When:* Choose treatment
- *Options:* Plasma exchange with immunosuppression / Supportive dialysis only
- *It depends on:* lung hemorrhage, crescents on biopsy, days on dialysis, antibody level, ANCA co-positivity, urine output
- *AI today:* Early research
- *Guidance to check:* KDIGO: glomerular diseases; ASFA: therapeutic apheresis
- <sub>`nephro-031`, reviewed by an AI specialist</sub>

**🟡 Which induction drug for ANCA vasculitis with kidney involvement?**

- *When:* Choose treatment
- *Options:* Rituximab with steroids / Cyclophosphamide with steroids / Rituximab plus cyclophosphamide
- *It depends on:* creatinine, new or relapsing disease, ANCA type, lung hemorrhage, fertility plans, infection risk
- *AI today:* Early research
- *Guidance to check:* ACR (rheumatology): vasculitis
- <sub>`nephro-065`, draft</sub>

**🟡 Continue avacopan for ANCA vasculitis given liver injury reports and disputed benefit?**

- *When:* Monitor
- *Options:* Continue with closer liver monitoring / Stop and use a steroid taper
- *It depends on:* liver tests, months on treatment, steroid toxicity, disease activity, kidney function, patient preference
- *AI today:* Early research
- *Guidance to check:* FDA: avacopan safety communication; ACR (rheumatology): vasculitis
- <sub>`nephro-066`, draft</sub>

</details>

<details>
<summary><b>Thrombotic microangiopathy</b> (1)</summary>

**🔺 Which cause of thrombotic microangiopathy with kidney injury should be treated first?**

- *When:* Diagnose
- *Options:* Start plasma exchange / Supportive care and stool testing / Start complement inhibitor
- *It depends on:* platelet count, ADAMTS13 activity, bloody diarrhea or Shiga toxin, pregnancy or drugs, blood pressure, complement tests
- *AI today:* Validated tools
- *Guidance to check:* Local policy
- <sub>`nephro-067`, draft</sub>

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Give concentrated saline for low sodium with confusion or a seizure? ([Emergency medicine](emergency-medicine.md))
- Cut an antibiotic dose now in new kidney injury, or keep full dose for the first days? ([Medication safety and care transitions](medication-safety-and-care-transitions.md))
- Hold the ACE inhibitor when creatinine or potassium rises after starting it? ([Primary care and prevention](primary-care-and-prevention.md))
- Refer to nephrology now, or keep managing in primary care? ([Primary care and prevention](primary-care-and-prevention.md))
