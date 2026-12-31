# Cardiology

[← Toxicology and poisoning](toxicology-and-poisoning.md) · [All specialties](../README.md#explore-the-37-specialties) · [Pulmonology and sleep →](pulmonology-and-sleep.md)

[Who is working on this: hospitals, code and data](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/landscape/specialties/cardiology.md)

**142 decisions across 46 clinical problems.** Open a problem to see its decisions, in order of care.

🟦 AI acts, clinician audits: 0 · 🟡 AI suggests, clinician confirms: 59 · 🔺 Clinician decides: 83

> Drafted and checked by AI agents. No clinician has reviewed this page. Don't use it for patient care.

<details>
<summary><b>Acute coronary syndrome</b> (8)</summary>

**🔺 Is sudden lung fluid or shock after a heart attack a torn mitral valve or septum needing emergency surgery?**

- *When:* Triage
- *Options:* Emergency echo and surgical call / Mechanical support as bridge to repair / Treat as pump failure
- *It depends on:* days since heart attack, new murmur, bedside echo, blood pressure, oxygen step-up on catheterization, late or no reperfusion
- *AI today:* Early research
- *Guidance to check:* AHA: mechanical complications of myocardial infarction; ACC/AHA: acute coronary syndromes
- <sub>`cardio-001`, reviewed by an AI specialist</sub>

**🟡 Order cardiac MRI or artery-wall imaging after a heart attack with no blocked artery?**

- *When:* Choose tests
- *Options:* Cardiac MRI / Imaging inside the artery / Both / Treat without further tests
- *It depends on:* troponin peak, wall motion pattern, angiogram quality, recent viral illness, emotional trigger, time since event
- *AI today:* Validated tools
- *Guidance to check:* AHA: myocardial infarction with nonobstructive coronary arteries; ACC/AHA: acute coronary syndromes
- <sub>`cardio-017`, challenged by a second AI</sub>

**🔺 Is a raised troponin a plaque-rupture heart attack, supply-demand mismatch or other heart injury?**

- *When:* Diagnose
- *Options:* Treat as plaque rupture / Correct underlying stressor / Image for myocarditis or other injury
- *It depends on:* troponin trend, symptoms, ECG changes, sepsis or anemia, heart rate and blood pressure, kidney disease
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: acute coronary syndromes; ACC/AHA: universal definition of myocardial infarction
- <sub>`cardio-018`, challenged by a second AI</sub>

**🔺 How soon should angiography happen in a heart attack without ST elevation?**

- *When:* Choose treatment
- *Options:* Immediate / Within 24 hours / Before discharge / Selective invasive
- *It depends on:* ongoing pain, risk score, heart failure or shock, arrhythmia, kidney function, frailty
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: acute coronary syndromes
- <sub>`cardio-019`, challenged by a second AI</sub>

**🔺 Give clot-dissolving drugs or transfer for stenting when the nearest catheter lab is far away?**

- *When:* Choose treatment
- *Options:* Clot-dissolving drug then transfer / Direct transfer for stenting / Transfer without clot-dissolving drug
- *It depends on:* time since symptom onset, expected transfer time, stroke or bleeding history, shock, anticoagulant use, age
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: acute coronary syndromes; AHA: Mission Lifeline systems of care
- <sub>`cardio-020`, challenged by a second AI</sub>

**🔺 Also stent the other narrowed arteries after opening the one causing the heart attack?**

- *When:* Choose treatment
- *Options:* Same procedure / Staged stenting / Pressure or stress test first / Medical therapy
- *It depends on:* cardiogenic shock, narrowing severity, kidney function, lesion complexity, symptoms, frailty
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: acute coronary syndromes; ACC/AHA/SCAI: coronary artery revascularization
- <sub>`cardio-021`, challenged by a second AI</sub>

**🟡 Choose prasugrel, ticagrelor or clopidogrel alongside aspirin after a heart attack?**

- *When:* Choose treatment
- *Options:* Prasugrel / Ticagrelor / Clopidogrel
- *It depends on:* prior stroke, age and weight, bleeding risk, anticoagulant use, stent or drugs-only plan, breathlessness
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: acute coronary syndromes; FDA: prasugrel and ticagrelor labeling
- <sub>`cardio-022`, challenged by a second AI</sub>

**🟡 Shorten or extend dual antiplatelet therapy after a coronary stent?**

- *When:* Dose and deliver
- *Options:* Stop aspirin early / Stop P2Y12 inhibitor early / Complete standard course / Extend
- *It depends on:* bleeding risk, stent complexity, heart attack or stable indication, diabetes, anemia, upcoming surgery
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: acute coronary syndromes; ACC/AHA: dual antiplatelet therapy
- <sub>`cardio-023`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Angina with open arteries</b> (2)</summary>

**🔺 Test small-vessel function and artery spasm when angina persists without a blocked artery?**

- *When:* Choose tests
- *Options:* Invasive function testing / PET or MRI blood flow measurement / Trial of treatment without testing
- *It depends on:* symptom pattern, stress test result, rest or night pain, prior treatment response, sex, procedural risk
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: evaluation of chest pain; ACC/AHA: chronic coronary disease
- <sub>`cardio-024`, challenged by a second AI</sub>

**🟡 Treat as artery spasm or as small-vessel disease when choosing the first angina drug?**

- *When:* Choose treatment
- *Options:* Calcium channel blocker with or without nitrate / Beta blocker / Combination / Reconsider noncardiac cause
- *It depends on:* function test result, pain at rest or on effort, heart rate, blood pressure, triggers such as stimulants, asthma
- *AI today:* Early research
- *Guidance to check:* ACC/AHA: chronic coronary disease; AHA: ischemia with nonobstructive coronary arteries
- <sub>`cardio-025`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Aortic regurgitation</b> (1)</summary>

**🔺 Operate on severe aortic regurgitation when the patient has no symptoms?**

- *When:* Choose treatment
- *Options:* Valve surgery / Surveillance / Cardiac MRI to confirm severity
- *It depends on:* ejection fraction, end-systolic size, size trend, exercise test, aortic root size, surgical risk
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: valvular heart disease; ASE: native valvular regurgitation
- <sub>`cardio-026`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Aortic stenosis</b> (4)</summary>

**🟡 Is aortic stenosis truly severe when valve area is small but the gradient is low?**

- *When:* Diagnose
- *Options:* CT valve calcium score / Dobutamine stress echocardiogram / Repeat echocardiogram / Accept as moderate
- *It depends on:* stroke volume, ejection fraction, CT calcium score, blood pressure at study, measurement error, symptoms
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: valvular heart disease; ASE: aortic stenosis assessment
- <sub>`cardio-027`, challenged by a second AI</sub>

**🔺 Choose transcatheter or surgical valve replacement for severe aortic stenosis?**

- *When:* Choose treatment
- *Options:* Transcatheter valve / Surgical valve / Medical and palliative care
- *It depends on:* age and life expectancy, surgical risk, bicuspid valve, access vessels, coronary disease, frailty
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: valvular heart disease; CMS: transcatheter aortic valve replacement coverage
- *Also faced in:* [Heart, chest and vascular surgery](heart-chest-and-vascular-surgery.md)
- <sub>`cardio-028`, challenged by a second AI</sub>

**🔺 Intervene early in severe aortic stenosis with no symptoms?**

- *When:* Choose treatment
- *Options:* Replace valve now / Exercise test first / Clinical surveillance
- *It depends on:* exercise test result, ejection fraction, peak velocity and progression, natriuretic peptide, age, procedural risk
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: valvular heart disease; FDA: transcatheter aortic valve indications
- *Also faced in:* [Heart, chest and vascular surgery](heart-chest-and-vascular-surgery.md)
- <sub>`cardio-029`, challenged by a second AI</sub>

**🟡 When should the next echocardiogram be done for mild or moderate aortic stenosis?**

- *When:* Monitor
- *Options:* Earlier than usual / Usual interval / Stop surveillance
- *It depends on:* current severity, rate of progression, new symptoms, ejection fraction, bicuspid valve, aortic size
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: valvular heart disease; ACC: echocardiography appropriate use
- <sub>`cardio-030`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Arrhythmogenic cardiomyopathy</b> (2)</summary>

**🔺 Is a large right ventricle in an athlete normal adaptation or arrhythmogenic cardiomyopathy?**

- *When:* Diagnose
- *Options:* Accept as athletic heart / Exercise test, monitor and gene test / Stop training and re-image
- *It depends on:* training load, ECG T-wave inversion, ventricular ectopy, wall motion on MRI, family history, fainting
- *AI today:* Early research
- *Guidance to check:* HRS: arrhythmogenic cardiomyopathy; ACC/AHA: competitive athletes with cardiovascular abnormalities
- <sub>`cardio-031`, challenged by a second AI</sub>

**🔺 Implant a defibrillator in arrhythmogenic cardiomyopathy before any sustained arrhythmia?**

- *When:* Judge risk and stage
- *Options:* Implant / Exercise restriction and drugs with surveillance / Electrophysiology study
- *It depends on:* cardiac fainting, extra beat burden, right and left ventricular function, sex and age, T-wave inversion extent, exercise habits
- *AI today:* Validated tools
- *Guidance to check:* HRS: arrhythmogenic cardiomyopathy; ACC/AHA/HRS: ventricular arrhythmias
- <sub>`cardio-032`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Atrial fibrillation</b> (9)</summary>

**🟡 Confirm and treat after a wearable flags possible atrial fibrillation?**

- *When:* Choose tests
- *Options:* Order a medical-grade ECG or monitor / Start anticoagulation after confirmation / Reassure and watch
- *It depends on:* recording quality, number of alerts, symptoms, stroke risk, age
- *AI today:* Authorized product, such as Apple irregular rhythm notification
- *Guidance to check:* ACC/AHA: Atrial fibrillation
- <sub>`cardio-002`, reviewed by an AI specialist</sub>

**🔺 Cardiovert now or wait when atrial fibrillation onset is uncertain?**

- *When:* Choose treatment
- *Options:* Cardiovert now / Image left atrium then cardiovert / Anticoagulate three weeks first / Rate control only
- *It depends on:* hemodynamic stability, time since onset, anticoagulation history, stroke risk, transesophageal echo result, pre-excitation
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA/ACCP/HRS: atrial fibrillation; CCS: atrial fibrillation
- <sub>`cardio-003`, reviewed by an AI specialist</sub>

**🟡 Start an anticoagulant for atrial fibrillation when bleeding risk is also high?**

- *When:* Choose treatment
- *Options:* Direct oral anticoagulant / Warfarin / Refer for left atrial appendage closure / No anticoagulant
- *It depends on:* stroke risk score, prior major bleed, kidney function, falls, platelet count, patient preference
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA/ACCP/HRS: atrial fibrillation; CMS: left atrial appendage closure coverage
- <sub>`cardio-033`, challenged by a second AI</sub>

**🟡 Anticoagulate brief atrial fibrillation found only by a pacemaker or loop recorder?**

- *When:* Choose treatment
- *Options:* Start anticoagulant / Keep monitoring burden / No treatment
- *It depends on:* longest episode duration, stroke risk score, prior stroke, bleeding risk, age, true rhythm on tracing
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA/ACCP/HRS: atrial fibrillation; CCS: atrial fibrillation
- <sub>`cardio-034`, challenged by a second AI</sub>

**🔺 Offer catheter ablation first instead of antiarrhythmic drugs for symptomatic atrial fibrillation?**

- *When:* Choose treatment
- *Options:* Ablation first / Antiarrhythmic drug first / Rate control only
- *It depends on:* age, episode pattern, left atrial size, ejection fraction, sleep apnea and weight, patient preference
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA/ACCP/HRS: atrial fibrillation; HRS: catheter ablation of atrial fibrillation
- <sub>`cardio-035`, challenged by a second AI</sub>

**🔺 Which antiarrhythmic drug to use for rhythm control, and must it be started in hospital?**

- *When:* Choose treatment
- *Options:* Flecainide or propafenone / Sotalol or dofetilide in hospital / Amiodarone / Dronedarone
- *It depends on:* coronary or structural heart disease, ejection fraction, QT interval, kidney function, interacting drugs, lung or thyroid disease
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA/ACCP/HRS: atrial fibrillation; FDA: dofetilide and sotalol labeling
- <sub>`cardio-134`, draft</sub>

**🟡 Reduce the direct oral anticoagulant dose for age, weight or kidney function?**

- *When:* Dose and deliver
- *Options:* Full labeled dose / Reduced labeled dose / Switch drug
- *It depends on:* specific drug, age, body weight, creatinine clearance, interacting drugs, reason for treatment
- *AI today:* Validated tools
- *Guidance to check:* FDA: direct oral anticoagulant labeling; ACC/AHA/ACCP/HRS: atrial fibrillation
- <sub>`cardio-036`, challenged by a second AI</sub>

**🔺 Which blood thinners to combine, and when to stop aspirin, after a stent in atrial fibrillation?**

- *When:* Dose and deliver
- *Options:* Anticoagulant plus P2Y12 inhibitor / Short triple therapy / Anticoagulant alone
- *It depends on:* time since stent, bleeding risk, stroke risk score, heart attack or stable indication, stent complexity, kidney function
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA/ACCP/HRS: atrial fibrillation; ACC/AHA: acute coronary syndromes
- <sub>`cardio-135`, draft</sub>

**🔺 Restart the anticoagulant after a major bleed, and when?**

- *When:* Monitor
- *Options:* Restart same drug at set date / Restart different drug or dose / Refer for left atrial appendage closure / Do not restart
- *It depends on:* bleed site and cause, whether source was fixed, stroke risk score, mechanical valve, kidney function, patient preference
- *AI today:* Validated tools
- *Guidance to check:* ACC: bleeding on oral anticoagulants pathway; ACC/AHA/ACCP/HRS: atrial fibrillation
- <sub>`cardio-136`, draft</sub>

</details>

<details>
<summary><b>Bradycardia</b> (4)</summary>

**🟡 Does a long pause found on a heart monitor in a person without symptoms need treatment?**

- *When:* Diagnose
- *Options:* Reassure / Test for sleep apnea / Reduce rate-slowing drug / Electrophysiology referral
- *It depends on:* time of day, awake or asleep, pause length and mechanism, sleep apnea signs, rate-slowing drugs, athletic training
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA/HRS: bradycardia and conduction delay
- <sub>`cardio-037`, challenged by a second AI</sub>

**🔺 Implant a permanent pacemaker or look for a reversible cause of heart block?**

- *When:* Choose treatment
- *Options:* Permanent pacemaker / Temporary pacing and treat cause / Observe with telemetry
- *It depends on:* block level on ECG, symptoms, rate-slowing drugs, potassium, Lyme exposure, recent valve procedure
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA/HRS: bradycardia and conduction delay
- <sub>`cardio-004`, reviewed by an AI specialist</sub>

**🔺 Choose a leadless or a conventional pacemaker?**

- *When:* Choose treatment
- *Options:* Leadless pacemaker / Transvenous pacemaker / Conduction system pacing lead
- *It depends on:* vein access, dialysis, prior device infection, pacing need, sinus rhythm, age and future replacements
- *AI today:* Early research
- *Guidance to check:* CMS: leadless pacemaker coverage; HRS: cardiac physiologic pacing
- <sub>`cardio-038`, challenged by a second AI</sub>

**🔺 Implant a pacemaker for new conduction delay after transcatheter aortic valve replacement?**

- *When:* Monitor
- *Options:* Permanent pacemaker / Extended telemetry with temporary wire / Discharge with ambulatory monitor
- *It depends on:* baseline right bundle branch block, PR and QRS change, transient complete block, days since procedure, valve type, telemetry findings
- *AI today:* Validated tools
- *Guidance to check:* ACC: conduction disturbances after transcatheter aortic valve replacement; ACC/AHA/HRS: bradycardia and conduction delay
- <sub>`cardio-039`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Cancer therapy heart effects</b> (2)</summary>

**🔺 Add heart protection or ask for a different regimen before anthracycline chemotherapy?**

- *When:* Prevent and screen
- *Options:* Proceed with imaging surveillance / Start heart-protective drug / Add dexrazoxane / Ask oncology about alternative regimen
- *It depends on:* planned cumulative dose, baseline ejection fraction, prior chest radiation, hypertension, age, cancer curability
- *AI today:* Validated tools
- *Guidance to check:* ASCO: cardiac dysfunction in cancer survivors; AHA: cardio-oncology
- <sub>`cardio-040`, challenged by a second AI</sub>

**🔺 Give high-dose steroids now for suspected immune checkpoint inhibitor myocarditis before tests are complete?**

- *When:* Triage
- *Options:* Steroids now and admit to monitored bed / MRI or biopsy first / Rule out blocked artery first
- *It depends on:* troponin level, new heart block or arrhythmia, muscle weakness, time since infusion, ejection fraction, coronary disease likelihood
- *AI today:* Early research
- *Guidance to check:* ASCO: immune-related adverse events; ACC: myocarditis expert consensus
- <sub>`cardio-041`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Cardiac amyloidosis</b> (3)</summary>

**🟡 Test for amyloidosis in an older adult with thick heart walls and heart failure?**

- *When:* Choose tests
- *Options:* Light chain tests plus bone scan / Cardiac MRI / Watch and treat as hypertensive
- *It depends on:* wall thickness, ECG voltage, carpal tunnel history, neuropathy, strain pattern, age and ancestry
- *AI today:* Authorized product, such as Ultromics EchoGo Amyloidosis
- *Guidance to check:* ACC: cardiac amyloidosis expert consensus; AHA: cardiac amyloidosis
- <sub>`cardio-042`, challenged by a second AI</sub>

**🔺 Biopsy the heart when the bone scan is positive but a monoclonal protein is present?**

- *When:* Diagnose
- *Options:* Heart biopsy / Fat or marrow biopsy first / Diagnose transthyretin type without biopsy
- *It depends on:* light chain ratio, kidney function, bone scan grade, monoclonal protein type, bleeding risk, hematology view
- *AI today:* Validated tools
- *Guidance to check:* ACC: cardiac amyloidosis expert consensus; AHA: cardiac amyloidosis
- <sub>`cardio-043`, challenged by a second AI</sub>

**🔺 Which disease-modifying drug to start for transthyretin cardiac amyloidosis?**

- *When:* Choose treatment
- *Options:* Transthyretin stabilizer / Gene-silencing drug / Supportive care only
- *It depends on:* functional class and stage, hereditary or wild type, neuropathy, kidney function, life expectancy and frailty, cost and coverage
- *AI today:* Early research
- *Guidance to check:* ACC: cardiac amyloidosis expert consensus; FDA: tafamidis, acoramidis and vutrisiran labeling
- <sub>`cardio-137`, draft</sub>

</details>

<details>
<summary><b>Cardiac arrest</b> (1)</summary>

**🔺 Take a resuscitated cardiac arrest patient without ST elevation straight to angiography?**

- *When:* Triage
- *Options:* Immediate angiography / Delayed angiography after neurologic recovery / No angiography
- *It depends on:* first rhythm, ECG after return of pulse, shock or electrical instability, chest pain before arrest, coma and outlook, other cause found
- *AI today:* Validated tools
- *Guidance to check:* AHA: post-cardiac arrest care; ACC/AHA: acute coronary syndromes
- *Also faced in:* [Critical care](critical-care.md), [Emergency medicine](emergency-medicine.md)
- <sub>`cardio-138`, draft</sub>

</details>

<details>
<summary><b>Cardiac disease in pregnancy</b> (1)</summary>

**🔺 Is this heart condition too risky for pregnancy or for delivery at a local hospital?**

- *When:* Judge risk and stage
- *Options:* Advise against pregnancy / Pregnancy heart team at tertiary center / Local care with cardiology input
- *It depends on:* lesion type, ejection fraction, pulmonary pressure, aortic size, mechanical valve, functional class
- *AI today:* Validated tools
- *Guidance to check:* ACOG: pregnancy and heart disease; AHA: cardiovascular considerations in pregnancy
- <sub>`cardio-044`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Cardiac sarcoidosis</b> (2)</summary>

**🟡 Look for cardiac sarcoidosis in a younger adult with unexplained heart block?**

- *When:* Choose tests
- *Options:* Cardiac MRI and PET before pacemaker / Pacemaker first, imaging later / Chest CT for biopsy site / No further search
- *It depends on:* age, lung or skin sarcoidosis, ventricular arrhythmia, ejection fraction, MRI scar pattern, Lyme exposure
- *AI today:* Early research
- *Guidance to check:* HRS: arrhythmias in cardiac sarcoidosis; AHA: cardiac sarcoidosis
- <sub>`cardio-045`, challenged by a second AI</sub>

**🔺 Implant a defibrillator instead of a pacemaker for heart block from cardiac sarcoidosis?**

- *When:* Choose treatment
- *Options:* Defibrillator with pacing / Pacemaker alone / Temporary pacing while treating inflammation
- *It depends on:* ejection fraction, MRI scar, PET inflammation, ventricular tachycardia, fainting, planned immunosuppression
- *AI today:* Early research
- *Guidance to check:* HRS: arrhythmias in cardiac sarcoidosis; ACC/AHA/HRS: ventricular arrhythmias
- <sub>`cardio-046`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Cardiogenic shock</b> (2)</summary>

**🔺 Is this heart failure patient entering cardiogenic shock and needing a shock team call?**

- *When:* Judge risk and stage
- *Options:* Call shock team and transfer / Place pulmonary artery catheter / Continue ward care with close review
- *It depends on:* lactate, blood pressure trend, urine output, cool limbs, mental state, vasopressor need
- *AI today:* Validated tools
- *Guidance to check:* SCAI: cardiogenic shock stages; AHA: cardiogenic shock
- <sub>`cardio-047`, challenged by a second AI</sub>

**🔺 Which temporary pump, if any, should support cardiogenic shock not responding to drugs?**

- *When:* Choose treatment
- *Options:* Microaxial flow pump / Balloon pump / Venoarterial ECMO / No device
- *It depends on:* cause of shock, right ventricle function, oxygenation, leg artery disease, neurologic state after arrest, exit plan
- *AI today:* Early research
- *Guidance to check:* ACC/AHA: acute coronary syndromes; SCAI: cardiogenic shock stages
- <sub>`cardio-048`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Cardiovascular prevention</b> (1)</summary>

**🟡 Start or stop low-dose aspirin in an adult with no known cardiovascular disease?**

- *When:* Prevent and screen
- *Options:* Do not start / Start after shared decision / Stop existing aspirin
- *It depends on:* age, bleeding history, 10-year cardiovascular risk, coronary calcium score, anticoagulant or NSAID use
- *AI today:* Validated tools
- *Guidance to check:* USPSTF: aspirin for primary prevention; ACC/AHA: primary prevention
- <sub>`cardio-049`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Chest pain</b> (2)</summary>

**🟡 Send home a chest pain patient after early high-sensitivity troponin tests?**

- *When:* Triage
- *Options:* Discharge with follow-up / Third troponin and observe / Test before discharge / Admit
- *It depends on:* troponin values and change, time since pain onset, ECG, risk score, known coronary disease, kidney function
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: evaluation of chest pain; ACC: acute chest pain in the emergency department pathway
- <sub>`cardio-139`, draft</sub>

**🟡 Use CT coronary angiography or stress imaging first for stable chest pain without known disease?**

- *When:* Choose tests
- *Options:* CT coronary angiography / Stress imaging / Exercise ECG / No testing
- *It depends on:* age, pretest probability, kidney function, heart rate and rhythm, ability to exercise, prior calcium score
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: evaluation of chest pain
- <sub>`cardio-050`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Chronic coronary disease</b> (7)</summary>

**🟡 Choose PET, SPECT, stress echocardiogram or stress MRI in known coronary disease?**

- *When:* Choose tests
- *Options:* PET / SPECT / Stress echocardiogram / Stress MRI
- *It depends on:* body size, left bundle branch block, ability to exercise, kidney function, implanted device, prior bypass
- *AI today:* Validated tools
- *Guidance to check:* ACC: multimodality imaging appropriate use; ACC/AHA: evaluation of chest pain
- <sub>`cardio-051`, challenged by a second AI</sub>

**🟡 Is a moderate narrowing on CT coronary angiography limiting blood flow enough for catheterization?**

- *When:* Judge risk and stage
- *Options:* Medical therapy / CT-derived flow or stress test / Invasive angiography
- *It depends on:* stenosis location, plaque features, CT-derived flow value, symptoms, calcium burden, image quality
- *AI today:* Authorized product, such as HeartFlow FFRct Analysis
- *Guidance to check:* ACC/AHA: evaluation of chest pain; SCCT: CT coronary angiography reporting
- *Also faced in:* [Radiology](radiology.md)
- <sub>`cardio-052`, challenged by a second AI</sub>

**🔺 Stent, bypass or drugs alone for stable multivessel coronary disease?**

- *When:* Choose treatment
- *Options:* Medical therapy / Stenting / Bypass surgery referral / Heart team review
- *It depends on:* left main disease, diabetes, ejection fraction, anatomical complexity, angina on drugs, surgical risk
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA/SCAI: coronary artery revascularization; ACC/AHA: chronic coronary disease
- <sub>`cardio-053`, challenged by a second AI</sub>

**🔺 Use imaging inside the artery to guide this stent, or rely on the angiogram alone?**

- *When:* Dose and deliver
- *Options:* Intravascular ultrasound / Optical coherence tomography / Angiogram alone
- *It depends on:* left main site, lesion length, calcium, branch point, kidney function, previous stent failure
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA/SCAI: coronary artery revascularization; ACC/AHA: acute coronary syndromes
- <sub>`cardio-054`, challenged by a second AI</sub>

**🟡 Repeat stress testing after a stent or bypass when the patient has no symptoms?**

- *When:* Monitor
- *Options:* No routine test / Stress imaging / Coronary CT angiography
- *It depends on:* time since procedure, incomplete treatment, left main stent, ejection fraction change, occupation, activity level
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: chronic coronary disease; ACC: multimodality imaging appropriate use
- <sub>`cardio-055`, challenged by a second AI</sub>

**🟡 Stop antiplatelet drugs in stable coronary disease when an anticoagulant is needed for life?**

- *When:* Monitor
- *Options:* Anticoagulant alone / Anticoagulant plus one antiplatelet drug / Review at a set date
- *It depends on:* time since stent or heart attack, stent complexity, bleeding history, stroke risk, vascular disease elsewhere
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: chronic coronary disease; ACC/AHA/ACCP/HRS: atrial fibrillation
- <sub>`cardio-056`, challenged by a second AI</sub>

**🟡 Refer to center-based or home-based cardiac rehabilitation after a heart attack or stent?**

- *When:* Hand over and follow up
- *Options:* Center-based program / Home-based program / Hybrid program
- *It depends on:* travel and work limits, exercise risk, insurance coverage, frailty, home support, technology access
- *AI today:* Early research
- *Guidance to check:* AHA/ACC: home-based cardiac rehabilitation; CMS: cardiac rehabilitation coverage
- <sub>`cardio-057`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Congenital heart disease</b> (4)</summary>

**🟡 Send a child with a heart murmur for cardiac testing, or reassure the family?**

- *When:* Diagnose
- *Options:* Reassure / ECG and pediatric cardiology referral / Same-day echocardiogram
- *It depends on:* age, murmur features, symptoms with exertion, growth and feeding, family history, blood pressure in arms and legs
- *AI today:* Validated tools
- *Guidance to check:* ACC: pediatric echocardiography appropriate use
- <sub>`cardio-058`, challenged by a second AI</sub>

**🔺 Close an atrial septal defect found in adulthood?**

- *When:* Choose treatment
- *Options:* Catheter closure / Surgical closure / Catheterization first / Do not close
- *It depends on:* shunt size, right heart enlargement, pulmonary vascular resistance, defect type, oxygen level with exercise, symptoms
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: adults with congenital heart disease
- <sub>`cardio-059`, challenged by a second AI</sub>

**🔺 Close a ventricular septal defect in an infant now or wait for it to shrink?**

- *When:* Choose treatment
- *Options:* Surgical closure / Diuretics and higher-calorie feeds with review / Observe / Catheterization first
- *It depends on:* weight gain, breathing and feeding effort, defect size and site, lung pressure, aortic valve leak, response to diuretics
- *AI today:* Validated tools
- *Guidance to check:* AAP: congenital heart disease follow-up; STS: congenital heart surgery
- <sub>`cardio-060`, challenged by a second AI</sub>

**🔺 When to replace a leaking pulmonary valve after childhood repair of tetralogy of Fallot?**

- *When:* Choose treatment
- *Options:* Transcatheter valve / Surgical valve / Continue MRI surveillance
- *It depends on:* right ventricular volume on MRI, exercise capacity, arrhythmia, QRS width, pregnancy plans, valve anatomy
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: adults with congenital heart disease; SCMR: congenital heart disease imaging
- *Also faced in:* [Heart, chest and vascular surgery](heart-chest-and-vascular-surgery.md)
- <sub>`cardio-061`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Coronary procedure complications</b> (3)</summary>

**🔺 Go back to the catheter lab for new chest pain in the hours after a stent?**

- *When:* Triage
- *Options:* Immediate repeat angiogram / Serial ECG and troponin / Bedside echocardiogram first
- *It depends on:* ECG change from after the procedure, blood pressure, missed antiplatelet doses, stent result, side branch loss, pain character
- *AI today:* Early research
- *Guidance to check:* ACC/AHA/SCAI: coronary artery revascularization; SCAI: catheterization laboratory best practices
- <sub>`cardio-062`, challenged by a second AI</sub>

**🔺 Is low blood pressure after a coronary procedure from hidden bleeding, tamponade or a closed artery?**

- *When:* Diagnose
- *Options:* Bedside echocardiogram / CT for internal bleeding / Return to catheter lab / Treat as vagal reaction
- *It depends on:* access site, back or groin pain, hemoglobin trend, neck veins, bedside echo, ECG change
- *AI today:* Early research
- *Guidance to check:* SCAI: catheterization laboratory best practices; ACC/AHA/SCAI: coronary artery revascularization
- <sub>`cardio-063`, challenged by a second AI</sub>

**🔺 Delay coronary angiography because of poor kidney function, or go ahead with precautions?**

- *When:* Dose and deliver
- *Options:* Proceed with minimal contrast and fluids / Delay and optimize / Choose noninvasive test
- *It depends on:* urgency, eGFR, recent contrast, volume status, diabetes, chance the result changes treatment
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA/SCAI: coronary artery revascularization; ACR: contrast media
- <sub>`cardio-064`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Dilated cardiomyopathy</b> (2)</summary>

**🟡 Send a gene panel in dilated cardiomyopathy when an acquired cause is also present?**

- *When:* Choose tests
- *Options:* Gene panel with counseling / Family echo screening only / No genetic testing
- *It depends on:* family history, age at onset, conduction disease, alcohol or chemotherapy exposure, MRI scar pattern, children or siblings at risk
- *AI today:* Validated tools
- *Guidance to check:* HFSA: genetic evaluation of cardiomyopathy; AHA: genetic testing for inherited cardiovascular disease
- <sub>`cardio-065`, challenged by a second AI</sub>

**🔺 Offer a defibrillator above the usual ejection fraction cutoff when a high-risk gene variant is found?**

- *When:* Judge risk and stage
- *Options:* Offer defibrillator / Rhythm monitoring and MRI at intervals / Electrophysiology study / No device now
- *It depends on:* gene and variant type, ejection fraction, MRI scar, nonsustained ventricular tachycardia, conduction disease, family sudden death
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA/HRS: ventricular arrhythmias; HRS: arrhythmogenic cardiomyopathy
- <sub>`cardio-066`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Durable heart pump</b> (2)</summary>

**🔺 Is a low-flow alarm on an implanted heart pump due to dehydration, right heart failure, clot or bleeding?**

- *When:* Triage
- *Options:* Cautious fluids / Urgent echocardiogram and pump team call / CT for clot or cannula problem / Treat right heart failure
- *It depends on:* mean blood pressure, pump power and pulsatility trend, hemoglobin, INR, hemolysis markers, echocardiogram
- *AI today:* Early research
- *Guidance to check:* ISHLT: mechanical circulatory support; AHA: resuscitation with mechanical circulatory support
- <sub>`cardio-067`, challenged by a second AI</sub>

**🔺 Implant a long-term heart pump or wait for a transplant in end-stage heart failure?**

- *When:* Choose treatment
- *Options:* Implant pump / List and wait for transplant / Temporary support as bridge / Palliative care
- *It depends on:* expected waiting time, blood group and antibodies, right heart function, kidney and liver function, caregiver support, patient goals
- *AI today:* Validated tools
- *Guidance to check:* ISHLT: mechanical circulatory support; CMS: ventricular assist device coverage
- *Also faced in:* [Heart, chest and vascular surgery](heart-chest-and-vascular-surgery.md)
- <sub>`cardio-068`, challenged by a second AI</sub>

</details>

<details>
<summary><b>ECG reading</b> (1)</summary>

**🟡 Confirm or override the computer reading when an ECG suggests an arrhythmia?**

- *When:* Diagnose
- *Options:* Accept reading / Override reading / Repeat ECG / Longer monitoring
- *It depends on:* ECG tracing, computer reading, pulse, symptoms, past ECG
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: Atrial fibrillation
- <sub>`cardio-005`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Echocardiogram reading</b> (1)</summary>

**🟡 What is the ejection fraction on this echocardiogram?**

- *When:* Diagnose
- *Options:* Accept measurement / Repeat with contrast / Send for MRI
- *It depends on:* echo video loops, image quality, rhythm
- *AI today:* Authorized product, such as Ultromics EchoGo Core
- *Guidance to check:* ASE: Chamber quantification
- <sub>`cardio-140`, draft</sub>

</details>

<details>
<summary><b>Endocarditis</b> (3)</summary>

**🟡 Give antibiotics before this dental procedure to prevent endocarditis?**

- *When:* Prevent and screen
- *Options:* Give antibiotic / No antibiotic / Clarify cardiac history first
- *It depends on:* prosthetic valve, previous endocarditis, congenital heart defect type, type of dental work, penicillin allergy
- *AI today:* Validated tools
- *Guidance to check:* AHA: prevention of viridans streptococcal endocarditis
- <sub>`cardio-069`, challenged by a second AI</sub>

**🟡 Go on to transesophageal echocardiogram when the transthoracic study is negative?**

- *When:* Choose tests
- *Options:* Transesophageal now / Repeat transthoracic in days / Cardiac CT or PET / No further imaging
- *It depends on:* organism, number of positive cultures, prosthetic valve or device, new murmur, embolic signs, image quality
- *AI today:* Validated tools
- *Guidance to check:* AHA: infective endocarditis; ACC/AHA: valvular heart disease
- <sub>`cardio-070`, challenged by a second AI</sub>

**🔺 Refer for early valve surgery during antibiotic treatment of endocarditis?**

- *When:* Choose treatment
- *Options:* Urgent surgical referral / Continue antibiotics with repeat imaging / Transfer to endocarditis team
- *It depends on:* heart failure, abscess or heart block, vegetation size, emboli or stroke, organism, persistent positive cultures
- *AI today:* Validated tools
- *Guidance to check:* AHA: infective endocarditis; ACC/AHA: valvular heart disease
- *Also faced in:* [Infectious disease](infectious-disease.md)
- <sub>`cardio-071`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Heart failure</b> (22)</summary>

**🟡 Look for blocked coronary arteries in newly found reduced ejection fraction?**

- *When:* Choose tests
- *Options:* Invasive angiography / CT coronary angiography / Cardiac MRI first / No ischemic testing
- *It depends on:* chest pain, age, wall motion pattern, kidney function, revascularization candidacy, alternative cause
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA/HFSA: heart failure
- <sub>`cardio-072`, challenged by a second AI</sub>

**🟡 Order an echocardiogram after an AI-read ECG suggests low ejection fraction in an at-risk adult?**

- *When:* Choose tests
- *Options:* Order echocardiogram / Check natriuretic peptide first / No action
- *It depends on:* algorithm output, prior echocardiogram, cardiotoxic drug exposure, blood pressure, natriuretic peptide, age
- *AI today:* Authorized product, such as Anumana ECG-AI LEF
- *Guidance to check:* ACC/AHA/HFSA: heart failure
- <sub>`cardio-073`, challenged by a second AI</sub>

**🟡 Is breathlessness with normal ejection fraction due to heart failure when the natriuretic peptide is low?**

- *When:* Diagnose
- *Options:* Diagnose heart failure / Exercise right heart catheterization / Pursue lung or other cause
- *It depends on:* obesity, atrial fibrillation, filling pressure signs, age, lung disease, exercise test findings
- *AI today:* Authorized product, such as Ultromics EchoGo Heart Failure
- *Guidance to check:* ACC: heart failure with preserved ejection fraction pathway
- <sub>`cardio-074`, challenged by a second AI</sub>

**🔺 Refer now for advanced therapy such as heart pump or transplant evaluation?**

- *When:* Judge risk and stage
- *Options:* Refer now / Optimize and recheck in weeks / Palliative care referral
- *It depends on:* repeated admissions, inotrope need, falling blood pressure, worsening kidney function, drug intolerance, frailty
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA/HFSA: heart failure; ISHLT: heart transplant candidacy
- <sub>`cardio-075`, challenged by a second AI</sub>

**🟡 Add an SGLT2 inhibitor in heart failure with preserved ejection fraction?**

- *When:* Choose treatment
- *Options:* Add now / Defer until stable / Do not add
- *It depends on:* eGFR, type 1 diabetes, ketoacidosis history, genital infection history, volume status, frailty
- *AI today:* Validated tools
- *Guidance to check:* ACC: heart failure with preserved ejection fraction pathway; ACC/AHA/HFSA: heart failure
- <sub>`cardio-006`, reviewed by an AI specialist</sub>

**🔺 Add hydralazine with a nitrate in reduced ejection fraction?**

- *When:* Choose treatment
- *Options:* Add combination / Raise existing drug doses first / Do not add
- *It depends on:* self-identified African American patient, symptoms on core drugs, kidney intolerance of other drugs, blood pressure, pill burden, headache or lupus history
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA/HFSA: heart failure; FDA: isosorbide dinitrate-hydralazine labeling
- <sub>`cardio-007`, reviewed by an AI specialist</sub>

**🟡 Switch from an ACE inhibitor to sacubitril-valsartan in reduced ejection fraction?**

- *When:* Choose treatment
- *Options:* Switch after washout / Stay on ACE inhibitor / Optimize other drugs first
- *It depends on:* blood pressure, eGFR, potassium, angioedema history, symptoms, cost and coverage
- *AI today:* Validated tools
- *Guidance to check:* ACC: heart failure with reduced ejection fraction pathway; ACC/AHA/HFSA: heart failure
- <sub>`cardio-076`, challenged by a second AI</sub>

**🔺 Implant a primary prevention defibrillator when ejection fraction stays low after drug therapy?**

- *When:* Choose treatment
- *Options:* Implant / Extend drug therapy and re-image / Do not implant
- *It depends on:* repeat ejection fraction, months of optimal drugs, time since heart attack, cause, life expectancy, patient goals
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA/HRS: ventricular arrhythmias; CMS: implantable defibrillator coverage
- <sub>`cardio-077`, challenged by a second AI</sub>

**🟡 Which core drug class should start first in new reduced ejection fraction with low-normal blood pressure?**

- *When:* Choose treatment
- *Options:* SGLT2 inhibitor and mineralocorticoid blocker first / Beta blocker first / Low doses of all four together / Sacubitril-valsartan first
- *It depends on:* systolic pressure, heart rate, eGFR, potassium, congestion, diabetes
- *AI today:* Early research
- *Guidance to check:* ACC: heart failure with reduced ejection fraction pathway; ACC/AHA/HFSA: heart failure
- <sub>`cardio-078`, challenged by a second AI</sub>

**🟡 Add vericiguat, ivabradine or digoxin when heart failure worsens despite the core drugs?**

- *When:* Choose treatment
- *Options:* Vericiguat / Ivabradine / Digoxin / Refer to advanced heart failure clinic instead
- *It depends on:* heart rate and rhythm, recent admission, blood pressure, eGFR, natriuretic peptide, pregnancy potential
- *AI today:* Validated tools
- *Guidance to check:* ACC: heart failure with reduced ejection fraction pathway; ACC/AHA/HFSA: heart failure
- <sub>`cardio-079`, challenged by a second AI</sub>

**🟡 Give intravenous iron in reduced ejection fraction with iron deficiency but no anemia?**

- *When:* Choose treatment
- *Options:* Intravenous iron / Look for bleeding source first / Recheck iron tests later
- *It depends on:* ferritin, transferrin saturation, ejection fraction, recent admission, symptoms, phosphate or infusion reaction history
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA/HFSA: heart failure; FDA: ferric carboxymaltose labeling
- <sub>`cardio-080`, challenged by a second AI</sub>

**🟡 Add finerenone, spironolactone or neither when ejection fraction is mildly reduced or preserved?**

- *When:* Choose treatment
- *Options:* Finerenone / Spironolactone / Neither for now
- *It depends on:* potassium, eGFR, blood pressure, diabetes with kidney disease, natriuretic peptide, cost and coverage
- *AI today:* Validated tools
- *Guidance to check:* FDA: finerenone labeling; ACC: heart failure with preserved ejection fraction pathway
- <sub>`cardio-081`, challenged by a second AI</sub>

**🟡 Start an incretin weight-loss drug for obesity with preserved ejection fraction heart failure?**

- *When:* Choose treatment
- *Options:* Start drug with diuretic review / Exercise and diet program first / Bariatric surgery referral / Do not start
- *It depends on:* body mass index, diabetes, frailty and muscle loss, diuretic dose, eye disease, coverage
- *AI today:* Validated tools
- *Guidance to check:* ACC: heart failure with preserved ejection fraction pathway; FDA: semaglutide and tirzepatide labeling
- <sub>`cardio-082`, challenged by a second AI</sub>

**🔺 Offer resynchronization pacing when the QRS is only moderately wide or not left bundle branch block?**

- *When:* Choose treatment
- *Options:* Resynchronization device / Defibrillator without resynchronization / Continue drugs and re-image
- *It depends on:* QRS duration, bundle branch pattern, ejection fraction on drugs, symptoms, expected pacing need, atrial fibrillation
- *AI today:* Validated tools
- *Guidance to check:* HRS: cardiac physiologic pacing; ACC/AHA/HFSA: heart failure
- <sub>`cardio-083`, challenged by a second AI</sub>

**🟡 Escalate diuretics or change strategy when congestion persists after the first intravenous dose?**

- *When:* Dose and deliver
- *Options:* Raise loop diuretic dose / Add thiazide-type drug or acetazolamide / Assess for low output / Ultrafiltration
- *It depends on:* urine output, urine sodium, creatinine trend, blood pressure, home diuretic dose, lung and neck vein signs
- *AI today:* Validated tools
- *Guidance to check:* ACC: hospitalized heart failure pathway; ACC/AHA/HFSA: heart failure
- <sub>`cardio-008`, reviewed by an AI specialist</sub>

**🟡 Which drug to cut first when a heart failure patient is dizzy with low blood pressure?**

- *When:* Dose and deliver
- *Options:* Stop non-heart failure blood pressure drugs / Lower diuretic / Lower or space core drugs / Assess for advanced disease
- *It depends on:* standing blood pressure, congestion, diuretic dose, non-heart blood pressure drugs, eGFR, low output signs
- *AI today:* Early research
- *Guidance to check:* ACC: heart failure with reduced ejection fraction pathway; ACC/AHA/HFSA: heart failure
- <sub>`cardio-084`, challenged by a second AI</sub>

**🔺 Continue, halve or stop the beta blocker on admission with worsening heart failure?**

- *When:* Dose and deliver
- *Options:* Continue / Halve dose / Stop until stable
- *It depends on:* cool limbs, systolic pressure, heart rate, recent dose increase, inotrope need, heart block
- *AI today:* Early research
- *Guidance to check:* ACC: hospitalized heart failure pathway; ACC/AHA/HFSA: heart failure
- <sub>`cardio-085`, challenged by a second AI</sub>

**🟡 Change diuretics when an implanted sensor or device alert shows rising congestion?**

- *When:* Monitor
- *Options:* Raise diuretic dose / Call patient and recheck / Clinic visit / No change
- *It depends on:* pressure or impedance trend, weight, symptoms, kidney function, current diuretic dose
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: Heart failure
- <sub>`cardio-009`, reviewed by an AI specialist</sub>

**🟡 Hold the ACE inhibitor or spironolactone when creatinine or potassium rises after starting it?**

- *When:* Monitor
- *Options:* Continue and recheck / Reduce dose / Stop and treat / Add potassium binder
- *It depends on:* size of rise, baseline eGFR, volume status, potassium value, interacting drugs, blood pressure
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA/HFSA: heart failure; ACC: heart failure with reduced ejection fraction pathway
- <sub>`cardio-086`, challenged by a second AI</sub>

**🔺 Pause trastuzumab when ejection fraction falls during breast cancer treatment?**

- *When:* Monitor
- *Options:* Pause and start heart drugs / Continue with heart drugs / Repeat imaging before deciding
- *It depends on:* size of fall, absolute ejection fraction, symptoms, strain change, cancer stage, repeat measurement
- *AI today:* Validated tools
- *Guidance to check:* ASCO: cardiac dysfunction in cancer survivors; FDA: trastuzumab labeling
- <sub>`cardio-087`, challenged by a second AI</sub>

**🔺 Stop any heart failure drugs once ejection fraction has recovered to normal?**

- *When:* Monitor
- *Options:* Continue all / Supervised stepwise withdrawal / Stop only the poorly tolerated drug
- *It depends on:* cause, time since recovery, gene result, natriuretic peptide, drug side effects, pregnancy plans
- *AI today:* Early research
- *Guidance to check:* ACC/AHA/HFSA: heart failure; ACC: heart failure with reduced ejection fraction pathway
- <sub>`cardio-088`, challenged by a second AI</sub>

**🟡 Is this heart failure patient ready to go home, and how soon should they be seen?**

- *When:* Hand over and follow up
- *Options:* Discharge with visit within a week / Stay longer / Home health or remote monitoring
- *It depends on:* residual congestion, weight trend, kidney function, drugs started, home support, prior admissions
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA/HFSA: heart failure; CMS: Hospital Readmissions Reduction Program
- <sub>`cardio-089`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Heart transplant</b> (1)</summary>

**🔺 Biopsy the heart or rely on blood tests to look for rejection after transplant?**

- *When:* Monitor
- *Options:* Heart biopsy / Gene expression and donor DNA blood tests / Echocardiogram and repeat testing
- *It depends on:* time since transplant, prior rejection, new symptoms or ejection fraction fall, donor-specific antibodies, immunosuppressant levels, blood test result
- *AI today:* Validated tools
- *Guidance to check:* ISHLT: care of heart transplant recipients
- <sub>`cardio-141`, draft</sub>

</details>

<details>
<summary><b>High blood pressure</b> (2)</summary>

**🔺 Add spironolactone or refer for renal denervation when blood pressure stays high on three drugs?**

- *When:* Choose treatment
- *Options:* Add spironolactone / Look for secondary cause / Renal denervation referral / Confirm with home readings
- *It depends on:* home or 24-hour readings, adherence, aldosterone testing, potassium, eGFR, kidney artery anatomy
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: high blood pressure; CMS: renal denervation coverage
- <sub>`cardio-090`, challenged by a second AI</sub>

**🟡 Lower systolic pressure further in coronary disease when diastolic pressure is already low?**

- *When:* Dose and deliver
- *Options:* Intensify treatment / Hold at current pressure / Reduce drugs / Change drug class
- *It depends on:* diastolic pressure, angina, age, dizziness on standing, kidney function, prior stroke
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: high blood pressure; ACC/AHA: chronic coronary disease
- <sub>`cardio-091`, challenged by a second AI</sub>

</details>

<details>
<summary><b>High cholesterol</b> (4)</summary>

**🟡 Start a statin after a chest CT done for another reason happens to show coronary calcium?**

- *When:* Prevent and screen
- *Options:* Start statin / Order dedicated calcium scan / Recalculate risk and discuss / No change
- *It depends on:* extent of calcium, age, 10-year risk estimate, LDL cholesterol, statin history, life expectancy
- *AI today:* Authorized product, such as Bunkerhill iCAC
- *Guidance to check:* ACC/AHA: dyslipidemia; SCCT: coronary calcium reporting on chest CT
- <sub>`cardio-092`, challenged by a second AI</sub>

**🟡 Start a statin in a child with suspected familial hypercholesterolemia or try diet first?**

- *When:* Prevent and screen
- *Options:* Start statin / Diet trial and repeat test / Genetic test first / Lipid clinic referral
- *It depends on:* age, repeated LDL cholesterol, family history of early disease, gene result, secondary causes, other risk factors
- *AI today:* Validated tools
- *Guidance to check:* AAP: lipid screening in children; AHA: familial hypercholesterolemia
- <sub>`cardio-093`, challenged by a second AI</sub>

**🟡 Which drug to add when LDL cholesterol stays above goal on the highest tolerated statin?**

- *When:* Choose treatment
- *Options:* Ezetimibe / PCSK9-targeting drug / Bempedoic acid / Fix adherence first
- *It depends on:* gap from LDL goal, recent heart event, familial hypercholesterolemia, adherence, pregnancy plans, coverage
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: dyslipidemia; ACC: nonstatin therapy expert consensus
- <sub>`cardio-010`, reviewed by an AI specialist</sub>

**🟡 Intensify LDL cholesterol lowering because lipoprotein(a) is high?**

- *When:* Choose treatment
- *Options:* Start or intensify statin / Add nonstatin drug / Order coronary calcium scan first / Lifestyle and usual follow-up
- *It depends on:* lipoprotein(a) level, LDL cholesterol, 10-year and 30-year risk estimates, prior heart attack or stroke, family history of early heart disease, coronary calcium
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: dyslipidemia; NLA: lipoprotein(a)
- <sub>`cardio-094`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Hypertrophic cardiomyopathy</b> (3)</summary>

**🟡 Offer genetic testing and heart screening to relatives of someone with hypertrophic cardiomyopathy?**

- *When:* Prevent and screen
- *Options:* Targeted gene test / Repeated ECG and echocardiogram / Release from follow-up
- *It depends on:* gene result in affected relative, relative's age, symptoms, athletic participation, pregnancy plans
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: hypertrophic cardiomyopathy
- <sub>`cardio-095`, challenged by a second AI</sub>

**🔺 Is sudden death risk high enough to offer a defibrillator in hypertrophic cardiomyopathy?**

- *When:* Judge risk and stage
- *Options:* Offer defibrillator / Extended rhythm monitoring and MRI / Reassess at set interval
- *It depends on:* wall thickness, unexplained fainting, family sudden death, nonsustained ventricular tachycardia on monitor, ejection fraction and apical aneurysm, MRI scar extent
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: hypertrophic cardiomyopathy
- <sub>`cardio-011`, reviewed by an AI specialist</sub>

**🔺 Start a cardiac myosin inhibitor or refer for septal reduction when outflow obstruction symptoms persist?**

- *When:* Choose treatment
- *Options:* Myosin inhibitor / Septal reduction referral / Add disopyramide
- *It depends on:* outflow gradient, ejection fraction, drug interactions, pregnancy potential, beta blocker response, septal anatomy
- *AI today:* Early research
- *Guidance to check:* ACC/AHA: hypertrophic cardiomyopathy; FDA: cardiac myosin inhibitor safety programs
- <sub>`cardio-012`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Implanted cardiac devices</b> (5)</summary>

**🔺 Remove the whole device system when a patient with a pacemaker has a bloodstream infection?**

- *When:* Choose treatment
- *Options:* Extract whole system / Antibiotics and repeat cultures with imaging / Leave in place
- *It depends on:* organism, pocket signs, lead vegetation, pacing dependence, lead age, alternative infection source
- *AI today:* Validated tools
- *Guidance to check:* HRS: lead management and extraction; AHA: cardiovascular implantable device infections
- *Also faced in:* [Infectious disease](infectious-disease.md)
- <sub>`cardio-013`, reviewed by an AI specialist</sub>

**🔺 Choose a defibrillator without leads in the veins or a transvenous one?**

- *When:* Choose treatment
- *Options:* Subcutaneous defibrillator / Extravascular defibrillator / Transvenous defibrillator
- *It depends on:* need for pacing, ventricular tachycardia suited to painless pacing, age, infection risk, vein access, ECG screening result
- *AI today:* Early research
- *Guidance to check:* ACC/AHA/HRS: ventricular arrhythmias; CMS: implantable defibrillator coverage
- <sub>`cardio-096`, challenged by a second AI</sub>

**🟡 Act on a loop recorder alert for atrial fibrillation or a pause, or dismiss it as false?**

- *When:* Monitor
- *Options:* Same-day contact / Routine clinic review / Dismiss as false alert
- *It depends on:* alert type, tracing quality, symptoms, known atrial fibrillation, anticoagulant status, reason for implant
- *AI today:* Authorized product, such as Medtronic AccuRhythm AI
- *Guidance to check:* HRS: remote monitoring of cardiovascular implantable devices
- <sub>`cardio-097`, challenged by a second AI</sub>

**🔺 Upgrade the pacemaker when ejection fraction falls with heavy right ventricular pacing?**

- *When:* Monitor
- *Options:* Upgrade to biventricular pacing / Upgrade to conduction system pacing / Reprogram to pace less / Heart failure drugs and re-image
- *It depends on:* pacing percentage, drop in ejection fraction, other causes, symptoms, vein patency, battery life
- *AI today:* Early research
- *Guidance to check:* HRS: cardiac physiologic pacing; ACC/AHA/HRS: bradycardia and conduction delay
- <sub>`cardio-098`, challenged by a second AI</sub>

**🔺 Turn off defibrillator shocks near the end of life?**

- *When:* Hand over and follow up
- *Options:* Deactivate shocks only / Keep active / Revisit after goals conversation
- *It depends on:* patient wishes, capacity, prognosis, recent shocks, pacing dependence, surrogate decision maker
- *AI today:* Human judgment
- *Guidance to check:* HRS: management of implantable devices near end of life
- *Also faced in:* [Geriatrics and palliative care](geriatrics-and-palliative-care.md)
- <sub>`cardio-099`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Inherited arrhythmia</b> (5)</summary>

**🟡 Screen close relatives with heart tests after an unexplained sudden death in a young person?**

- *When:* Prevent and screen
- *Options:* ECG, exercise test and echocardiogram for relatives / Gene test the deceased first / Reassure without testing
- *It depends on:* autopsy findings, stored tissue for gene testing, activity at death, relatives' symptoms, relatives' ECGs, relatives' ages
- *AI today:* Early research
- *Guidance to check:* HRS: inherited primary arrhythmia syndromes; APHRS/HRS: investigation of sudden unexplained death
- <sub>`cardio-014`, reviewed by an AI specialist</sub>

**🔺 Do a sodium channel blocker challenge when Brugada syndrome is suspected but the ECG is not diagnostic?**

- *When:* Choose tests
- *Options:* Drug challenge in monitored setting / Repeat high-lead ECGs / Avoid triggers and observe without challenge
- *It depends on:* resting ECG pattern, high-lead ECG, fainting type, family sudden death, conduction disease, fever or drug trigger
- *AI today:* Early research
- *Guidance to check:* HRS: inherited primary arrhythmia syndromes
- <sub>`cardio-100`, challenged by a second AI</sub>

**🟡 Diagnose long QT syndrome from a borderline QT interval on a young person's ECG?**

- *When:* Diagnose
- *Options:* Label and treat / Exercise ECG and genetic test / Remove triggers and repeat ECG
- *It depends on:* repeat QT measurements, fainting history, family sudden death, drugs taken, potassium level, sex
- *AI today:* Validated tools
- *Guidance to check:* HRS: inherited primary arrhythmia syndromes
- <sub>`cardio-101`, challenged by a second AI</sub>

**🔺 Is risk high enough to offer a defibrillator in Brugada syndrome without cardiac arrest?**

- *When:* Judge risk and stage
- *Options:* Defibrillator / Trigger avoidance and follow-up / Implanted loop recorder / Electrophysiology study
- *It depends on:* spontaneous or induced ECG pattern, type of fainting, family history, inducible arrhythmia, age and sex, fever history
- *AI today:* Validated tools
- *Guidance to check:* HRS: inherited primary arrhythmia syndromes; ACC/AHA/HRS: ventricular arrhythmias
- <sub>`cardio-102`, challenged by a second AI</sub>

**🔺 What to add when exercise arrhythmias persist on a beta blocker in catecholaminergic ventricular tachycardia?**

- *When:* Choose treatment
- *Options:* Add flecainide / Change beta blocker / Sympathetic nerve surgery / Defibrillator
- *It depends on:* exercise test result, drug adherence, prior arrest or fainting, current beta blocker, age, defibrillator shock history
- *AI today:* Early research
- *Guidance to check:* HRS: inherited primary arrhythmia syndromes; PACES/HRS: ventricular arrhythmias in children
- <sub>`cardio-103`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Mitral regurgitation</b> (3)</summary>

**🟡 Is the leak truly severe when echocardiogram measures disagree?**

- *When:* Judge risk and stage
- *Options:* Transesophageal echocardiogram / Cardiac MRI / Exercise echocardiogram / Repeat after blood pressure control
- *It depends on:* jet direction, blood pressure at study, ventricular size, image quality, leak duration in the beat, symptoms
- *AI today:* Validated tools
- *Guidance to check:* ASE: native valvular regurgitation; ACC/AHA: valvular heart disease
- <sub>`cardio-104`, challenged by a second AI</sub>

**🔺 Offer transcatheter edge-to-edge repair for mitral regurgitation caused by a weak ventricle?**

- *When:* Choose treatment
- *Options:* Transcatheter repair / Optimize drugs and resynchronization first / Surgical referral / No intervention
- *It depends on:* response to optimized drugs, ejection fraction, ventricular size, leak severity, valve anatomy, pulmonary pressure
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: valvular heart disease; CMS: transcatheter edge-to-edge repair coverage
- <sub>`cardio-105`, challenged by a second AI</sub>

**🔺 Repair severe degenerative mitral regurgitation before symptoms appear?**

- *When:* Choose treatment
- *Options:* Early surgical repair / Surveillance at set intervals / Transcatheter repair if high surgical risk
- *It depends on:* ejection fraction, ventricular size trend, chance of durable repair, atrial fibrillation, lung pressure, surgical risk
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: valvular heart disease; ACC: mitral regurgitation expert consensus
- <sub>`cardio-106`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Myocarditis</b> (1)</summary>

**🔺 When can an athlete return to sport after myocarditis?**

- *When:* Monitor
- *Options:* Return in stages / Extend restriction and retest / Restrict from competition
- *It depends on:* time since illness, troponin, ejection fraction, MRI scar, exercise test arrhythmia, symptoms
- *AI today:* Early research
- *Guidance to check:* ACC/AHA: competitive athletes with cardiovascular abnormalities; ACC: myocarditis expert consensus
- <sub>`cardio-107`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Pericardial disease</b> (3)</summary>

**🔺 Is it constriction or restrictive heart muscle disease in unexplained right heart failure?**

- *When:* Diagnose
- *Options:* Cardiac MRI or CT / Simultaneous left and right heart catheterization / Heart biopsy
- *It depends on:* prior surgery or radiation, septal bounce, respiratory flow variation, pericardial thickness, natriuretic peptide
- *AI today:* Early research
- *Guidance to check:* ACC: pericardial disease; ASE: multimodality imaging of pericardial disease
- <sub>`cardio-108`, challenged by a second AI</sub>

**🟡 Add an interleukin-1 blocker or steroids when pericarditis keeps returning despite colchicine?**

- *When:* Choose treatment
- *Options:* Interleukin-1 blocker / Low-dose steroid / Optimize NSAID and colchicine first
- *It depends on:* number of recurrences, C-reactive protein, MRI inflammation, steroid dependence, infection risk, underlying cause
- *AI today:* Early research
- *Guidance to check:* ACC: pericardial disease; FDA: rilonacept labeling
- <sub>`cardio-109`, challenged by a second AI</sub>

**🔺 Drain a large pericardial effusion now or observe?**

- *When:* Choose treatment
- *Options:* Emergency drainage / Planned diagnostic drainage / Treat cause and repeat echo
- *It depends on:* blood pressure and pulse, chamber collapse on echo, growth rate, suspected infection or cancer, anticoagulation, aortic dissection signs
- *AI today:* Validated tools
- *Guidance to check:* ACC: pericardial disease; ASE: multimodality imaging of pericardial disease
- <sub>`cardio-110`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Peripartum cardiomyopathy</b> (1)</summary>

**🔺 Advise for or against another pregnancy after peripartum cardiomyopathy?**

- *When:* Hand over and follow up
- *Options:* Advise against with contraception plan / Specialist pregnancy with close echo follow-up / Retest heart function before deciding
- *It depends on:* current ejection fraction, lowest ejection fraction, time since recovery, current heart drugs, patient wishes, access to specialist care
- *AI today:* Early research
- *Guidance to check:* ACOG: pregnancy and heart disease; AHA: cardiovascular considerations in pregnancy
- <sub>`cardio-111`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Peripheral artery disease</b> (2)</summary>

**🔺 Is this cold painful leg viable enough for clot removal, and how fast?**

- *When:* Triage
- *Options:* Emergency revascularization / Heparin and urgent CT angiography / Primary amputation
- *It depends on:* sensory loss, muscle weakness, Doppler signals, symptom duration, atrial fibrillation, previous bypass graft
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: peripheral artery disease
- <sub>`cardio-112`, challenged by a second AI</sub>

**🟡 Add low-dose rivaroxaban to aspirin in peripheral artery disease?**

- *When:* Choose treatment
- *Options:* Aspirin plus low-dose rivaroxaban / Single antiplatelet drug / Short dual antiplatelet course
- *It depends on:* recent leg revascularization, bleeding history, kidney function, prior stroke, other antiplatelet drugs, amputation risk
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: peripheral artery disease; FDA: rivaroxaban labeling
- <sub>`cardio-015`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Preoperative heart assessment</b> (2)</summary>

**🟡 Order a stress test before major noncardiac surgery?**

- *When:* Choose tests
- *Options:* Proceed without testing / Natriuretic peptide first / Stress imaging / Coronary CT angiography
- *It depends on:* functional capacity, surgical risk, known coronary disease, new symptoms, urgency, whether the result would change the plan
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: perioperative management for noncardiac surgery; CCS: perioperative cardiac risk
- *Also faced in:* [Anesthesia and pain](anesthesia-and-pain.md)
- <sub>`cardio-113`, challenged by a second AI</sub>

**🔺 Delay noncardiac surgery because of a recent coronary stent?**

- *When:* Dose and deliver
- *Options:* Delay surgery / Proceed on aspirin / Proceed on dual therapy / Bridge with intravenous antiplatelet drug
- *It depends on:* months since stent, reason for stent, harm from waiting, surgical bleeding risk, stent complexity, antiplatelet drugs
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: perioperative management for noncardiac surgery; ACC/AHA: dual antiplatelet therapy
- *Also faced in:* [Anesthesia and pain](anesthesia-and-pain.md)
- <sub>`cardio-114`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Prosthetic heart valve</b> (5)</summary>

**🔺 Is a rising gradient across a tissue valve from clot, wear, infection or a valve that is too small?**

- *When:* Diagnose
- *Options:* Cardiac CT / Transesophageal echocardiogram / Trial of anticoagulant / Repeat echocardiogram
- *It depends on:* gradient at baseline, time since implant, CT leaflet motion, fever and cultures, anticoagulant use, body size
- *AI today:* Validated tools
- *Guidance to check:* ASE: prosthetic valve evaluation; ACC/AHA: valvular heart disease
- <sub>`cardio-115`, challenged by a second AI</sub>

**🔺 Choose a mechanical or tissue valve in a middle-aged adult needing valve replacement?**

- *When:* Choose treatment
- *Options:* Mechanical valve / Tissue valve / Valve repair or pulmonary autograft at expert center
- *It depends on:* age, valve position, ability to take warfarin, pregnancy plans, bleeding risk, feasibility of later valve-in-valve
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: valvular heart disease; STS: aortic valve surgery
- *Also faced in:* [Heart, chest and vascular surgery](heart-chest-and-vascular-surgery.md)
- <sub>`cardio-116`, challenged by a second AI</sub>

**🔺 Give clot-dissolving drugs or operate for a blocked mechanical valve?**

- *When:* Choose treatment
- *Options:* Slow clot-dissolving infusion / Emergency surgery / Heparin with close imaging
- *It depends on:* shock or heart failure severity, clot size, valve side, stroke or bleeding history, INR history, surgical access
- *AI today:* Early research
- *Guidance to check:* ACC/AHA: valvular heart disease; ASE: prosthetic valve evaluation
- <sub>`cardio-117`, challenged by a second AI</sub>

**🔺 Bridge with heparin when warfarin is stopped for surgery in a mechanical valve patient?**

- *When:* Dose and deliver
- *Options:* Bridge / Stop without bridging / Operate without stopping warfarin
- *It depends on:* valve position and type, atrial fibrillation, prior clot, procedure bleeding risk, kidney function, INR
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: valvular heart disease; CHEST: perioperative antithrombotic management
- <sub>`cardio-118`, challenged by a second AI</sub>

**🔺 Continue warfarin or change to heparin in early pregnancy with a mechanical valve?**

- *When:* Dose and deliver
- *Options:* Continue warfarin / Monitored low-molecular-weight heparin / Intravenous heparin in hospital
- *It depends on:* gestational age, warfarin dose needed, valve position, access to anti-Xa testing, prior valve clot, patient preference
- *AI today:* Human judgment
- *Guidance to check:* ACC/AHA: valvular heart disease; ACOG: pregnancy and heart disease
- <sub>`cardio-119`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Pulmonary hypertension</b> (3)</summary>

**🟡 Go on to right heart catheterization when an echocardiogram suggests raised lung artery pressure?**

- *When:* Choose tests
- *Options:* Right heart catheterization / Treat left heart or lung disease and re-image / Lung perfusion scan first / Observe
- *It depends on:* estimated pressure, right ventricle size and function, left heart disease, lung disease, scleroderma, unexplained breathlessness
- *AI today:* Validated tools
- *Guidance to check:* CHEST: pulmonary arterial hypertension; AHA: right-sided heart failure
- *Also faced in:* [Pulmonology and sleep](pulmonology-and-sleep.md)
- <sub>`cardio-120`, challenged by a second AI</sub>

**🔺 Is pulmonary hypertension due to left heart or lung vessel disease when wedge pressure is borderline?**

- *When:* Diagnose
- *Options:* Fluid or exercise challenge / Measure left ventricular pressure directly / Treat as left heart disease / Refer to specialist center
- *It depends on:* wedge pressure tracing, recent diuretics, left atrial size, obesity and diabetes, atrial fibrillation, pulmonary vascular resistance
- *AI today:* Early research
- *Guidance to check:* CHEST: pulmonary arterial hypertension; ACC: heart failure with preserved ejection fraction pathway
- <sub>`cardio-121`, challenged by a second AI</sub>

**🔺 Use pulmonary arterial hypertension drugs when left heart disease is also present?**

- *When:* Choose treatment
- *Options:* Do not use / Trial of drug at pulmonary hypertension center / Optimize left heart treatment and repeat catheterization
- *It depends on:* wedge pressure, pulmonary vascular resistance, right heart function, response to diuretics, lung clot scan, risk factors for left heart disease
- *AI today:* Early research
- *Guidance to check:* CHEST: pulmonary arterial hypertension; ACC: heart failure with preserved ejection fraction pathway
- <sub>`cardio-122`, challenged by a second AI</sub>

</details>

<details>
<summary><b>QT prolongation</b> (1)</summary>

**🟡 Continue, change or stop a QT-prolonging drug when the corrected QT interval lengthens?**

- *When:* Monitor
- *Options:* Continue with repeat ECG / Correct electrolytes and reduce dose / Stop and switch drug / Move to telemetry
- *It depends on:* QT value and change, potassium and magnesium, heart rate and pauses, other QT drugs, need for the drug, bundle branch block
- *AI today:* Validated tools
- *Guidance to check:* AHA: prevention of torsade de pointes in hospital settings; FDA: drug labeling
- *Also faced in:* [Medication safety and care transitions](medication-safety-and-care-transitions.md)
- <sub>`cardio-142`, draft</sub>

</details>

<details>
<summary><b>Right heart failure</b> (1)</summary>

**🔺 Give fluid, diuretic or vasopressor first in acute right heart failure with low blood pressure?**

- *When:* Dose and deliver
- *Options:* Small fluid trial / Diuretic / Vasopressor / Inhaled lung vessel dilator or mechanical support
- *It depends on:* neck vein pressure, right ventricle size on echo, lactate, cause, oxygen level, urine output
- *AI today:* Early research
- *Guidance to check:* AHA: right-sided heart failure; ACC/AHA/HFSA: heart failure
- <sub>`cardio-123`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Spontaneous coronary dissection</b> (2)</summary>

**🔺 Treat a spontaneous coronary artery tear with drugs alone or try to reopen the artery?**

- *When:* Choose treatment
- *Options:* Medical therapy with inpatient monitoring / Stenting / Bypass surgery
- *It depends on:* ongoing pain, blood flow in the artery, left main involvement, shock, arrhythmia, recent childbirth
- *AI today:* Early research
- *Guidance to check:* AHA: spontaneous coronary artery dissection; ACC/AHA: acute coronary syndromes
- <sub>`cardio-124`, challenged by a second AI</sub>

**🔺 Advise against future pregnancy after a spontaneous coronary artery tear?**

- *When:* Hand over and follow up
- *Options:* Advise avoiding pregnancy / Joint cardiology and obstetric counseling / Review contraception choice
- *It depends on:* ejection fraction, recurrence history, link to earlier pregnancy, time since event, current drugs, patient wishes
- *AI today:* Human judgment
- *Guidance to check:* AHA: spontaneous coronary artery dissection; ACOG: pregnancy and heart disease
- <sub>`cardio-125`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Supraventricular tachycardia</b> (2)</summary>

**🔺 Test pathway risk in a young person with ventricular pre-excitation on ECG but no symptoms?**

- *When:* Judge risk and stage
- *Options:* Exercise test first / Invasive electrophysiology study with possible ablation / Observe with symptom advice
- *It depends on:* intermittent pre-excitation, loss of pre-excitation on exercise, age, sport or job, structural heart disease, pathway location
- *AI today:* Validated tools
- *Guidance to check:* PACES/HRS: asymptomatic pre-excitation in the young; ACC/AHA/HRS: supraventricular tachycardia
- <sub>`cardio-126`, challenged by a second AI</sub>

**🔺 Offer ablation, daily drugs or pill-as-needed for recurrent supraventricular tachycardia?**

- *When:* Choose treatment
- *Options:* Catheter ablation / Daily preventive drug / Pill when needed / Vagal maneuvers only
- *It depends on:* episode frequency, mechanism, pre-excitation, pregnancy plans, occupation, heart block risk
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA/HRS: supraventricular tachycardia
- <sub>`cardio-127`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Thoracic aortic aneurysm</b> (1)</summary>

**🟡 Is apparent aneurysm growth between two scans real or a measurement difference?**

- *When:* Monitor
- *Options:* Remeasure side by side / Repeat gated CT or MRI early / Accept growth and refer
- *It depends on:* scan type, ECG gating, measurement level and plane, interval, size of change, reader
- *AI today:* Authorized product, such as RapidAI Rapid Aortic
- *Guidance to check:* ACC/AHA: aortic disease; SCCT: thoracic aorta CT
- <sub>`cardio-128`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Tricuspid regurgitation</b> (1)</summary>

**🔺 Refer for transcatheter tricuspid treatment when severe leak causes symptoms despite diuretics?**

- *When:* Choose treatment
- *Options:* Edge-to-edge repair / Transcatheter replacement / Surgery / Continue diuretics
- *It depends on:* right ventricular function, lung pressure, pacing lead across valve, valve anatomy, kidney and liver function, frailty
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: valvular heart disease; CMS: transcatheter tricuspid valve coverage
- <sub>`cardio-016`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Ventricular arrhythmia</b> (3)</summary>

**🔺 Treat a regular wide-complex tachycardia as ventricular or as a supraventricular rhythm?**

- *When:* Diagnose
- *Options:* Immediate cardioversion / Antiarrhythmic infusion / Adenosine trial with pads on
- *It depends on:* blood pressure, prior heart attack, baseline bundle branch block, ECG morphology, accessory pathway history
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA/HRS: supraventricular tachycardia; ACC/AHA/HRS: ventricular arrhythmias
- <sub>`cardio-129`, challenged by a second AI</sub>

**🔺 Ablate, change drugs or sedate for repeated defibrillator shocks from ventricular tachycardia?**

- *When:* Choose treatment
- *Options:* Antiarrhythmic and beta blockade / Urgent ablation / Sedation and circulatory support / Device reprogramming
- *It depends on:* hemodynamic stability, ischemia, potassium and magnesium, current antiarrhythmic, scar cause, QT interval
- *AI today:* Early research
- *Guidance to check:* ACC/AHA/HRS: ventricular arrhythmias; HRS: electrical storm
- <sub>`cardio-130`, challenged by a second AI</sub>

**🔺 When may a patient drive again after a defibrillator shock or arrhythmic faint?**

- *When:* Hand over and follow up
- *Options:* Private driving restriction / Permanent commercial restriction / No restriction
- *It depends on:* shock appropriateness, loss of consciousness, time since event, commercial license, state rules, treatment change
- *AI today:* Human judgment
- *Guidance to check:* AHA/HRS: driving with arrhythmia; CCS: fitness to drive
- <sub>`cardio-131`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Ventricular ectopy</b> (2)</summary>

**🟡 Order cardiac MRI for frequent ventricular extra beats when the echocardiogram is normal?**

- *When:* Choose tests
- *Options:* Cardiac MRI / Exercise test and longer monitor / Reassure and repeat echo later
- *It depends on:* daily beat burden, number of beat shapes, effect of exercise, fainting, family sudden death, ECG repolarization changes
- *AI today:* Early research
- *Guidance to check:* ACC/AHA/HRS: ventricular arrhythmias; HRS: arrhythmogenic cardiomyopathy
- <sub>`cardio-132`, challenged by a second AI</sub>

**🔺 Ablate or use drugs for frequent ventricular extra beats with a falling ejection fraction?**

- *When:* Choose treatment
- *Options:* Catheter ablation / Antiarrhythmic drug / Beta blocker and heart failure drugs with re-imaging
- *It depends on:* daily beat burden, likely site of origin, scar on MRI, ejection fraction, symptoms, beta blocker response
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA/HRS: ventricular arrhythmias; HRS: catheter ablation of ventricular arrhythmias
- <sub>`cardio-133`, challenged by a second AI</sub>

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Discharge, observe or admit after a faint with no clear cause? ([Emergency medicine](emergency-medicine.md))
- Order CT angiography of the aorta in chest or back pain with a normal chest X-ray? ([Emergency medicine](emergency-medicine.md))
- Offer a procedure for leg pain on walking, or continue exercise and drug therapy? ([Heart, chest and vascular surgery](heart-chest-and-vascular-surgery.md))
- Operate on this ascending aneurysm now or keep scanning? ([Heart, chest and vascular surgery](heart-chest-and-vascular-surgery.md))
- Close a patent foramen ovale after a stroke with no other cause? ([Neurology and stroke](neurology-and-stroke.md))
- Get same-day heart tests for breathlessness late in pregnancy or after birth? ([Obstetrics and gynecology](obstetrics-and-gynecology.md))
- Start prostaglandin before an echo in a blue or shocked newborn? ([Pediatrics and newborn care](pediatrics-and-newborn-care.md))
- Order a coronary calcium scan when cardiovascular risk leaves the statin decision unclear? ([Primary care and prevention](primary-care-and-prevention.md))
- Start tablets now for stage 1 hypertension, or try lifestyle change first? ([Primary care and prevention](primary-care-and-prevention.md))
- Stop, switch or rechallenge the statin when a patient reports muscle pain? ([Primary care and prevention](primary-care-and-prevention.md))
- Test for primary aldosteronism or another secondary cause of hypertension? ([Primary care and prevention](primary-care-and-prevention.md))
- Escalate beyond anticoagulation for a normotensive pulmonary embolism with right heart strain? ([Pulmonology and sleep](pulmonology-and-sleep.md))
