# Cardiology

[← Toxicology and poisoning](toxicology-and-poisoning.md) · [All specialties](README.md) · [Pulmonology and sleep →](pulmonology-and-sleep.md)

[Studies, code and data for this specialty](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/landscape/specialties/cardiology.md)

**440 decisions across 63 clinical problems.** Open a problem to see its decisions, in order of care.

■ AI acts, a clinician checks samples: 1 · ● AI recommends, the clinician decides: 185 · ▲ AI informs, the clinician decides: 254

AI might help with 427 of these. The other 13 rest on human judgment.

> **Research only. No clinician has reviewed it. Never use it for patient care.** AI wrote it. Each decision says how far it has been checked.

<details>
<summary><b>Acute coronary syndrome</b> (28)</summary>

**Is sudden lung fluid or shock after a heart attack a torn mitral valve or septum needing emergency surgery?**

- *When:* Triage · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Emergency echo and surgical call / Mechanical support as bridge to repair / Treat as pump failure
- *It depends on:* days since heart attack, new murmur, bedside echo, blood pressure, oxygen step-up on catheterization, late or no reperfusion
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: mechanical complications of myocardial infarction; ACC/AHA: acute coronary syndromes
- *Documents:* [2025 ACC/AHA/ACEP/NAEMSP/SCAI Guideline for the Management of Patients With Acute Coronary…](https://doi.org/10.1161/cir.0000000000001309) (2025)
- <sub>`cardio-001`, checked by an AI acting as a specialist</sub>

**Which patient goes first when two ST elevation heart attacks arrive and one lab is open?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Treat the sicker patient first while a second team comes in / Send one patient to a nearby open lab / Give a clot-dissolving drug to the suitable patient who would wait too long
- *It depends on:* shock or arrest, time since pain began, size of heart at risk, bleeding risk with clot-dissolving drugs, minutes to a second team or nearby center
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: acute coronary syndromes; AHA: Mission Lifeline systems of care
- <sub>`cardio-400`, draft</sub>

**Stand the catheter lab team down when a second ECG looks less alarming?**

- *When:* Triage · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Keep the team coming and go ahead / Cardiologist sees the patient and tracings before any stand-down / Stand down and repeat ECGs on a close schedule
- *It depends on:* ST segments on both tracings, pain now, blood pressure, old ECG for comparison, bedside echo wall motion, other cause such as pericarditis
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: acute coronary syndromes; AHA: Mission Lifeline systems of care
- <sub>`cardio-401`, draft</sub>

**Look again for a clot in the left ventricle after a large front-wall heart attack?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Contrast echocardiogram before discharge / Cardiac MRI / Repeat echocardiogram within weeks / No further imaging
- *It depends on:* apex movement, ejection fraction, echo image quality, days since heart attack, anticoagulant already taken, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: left ventricular thrombus; ACC/AHA: acute coronary syndromes
- *Documents:* [Management of Patients at Risk for and With Left Ventricular Thrombus: A Scientific Statement…](https://doi.org/10.1161/cir.0000000000001092) (2022)
- <sub>`cardio-143`, checked by an AI acting as a specialist</sub>

**Order cardiac MRI or artery-wall imaging after a heart attack with no blocked artery?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Cardiac MRI / Imaging inside the artery / Both / Treat without further tests
- *It depends on:* troponin peak, wall motion pattern, angiogram quality, recent viral illness, emotional trigger, time since event
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: myocardial infarction with nonobstructive coronary arteries; ACC/AHA: acute coronary syndromes
- *Documents:* [2025 ACC/AHA/ACEP/NAEMSP/SCAI Guideline for the Management of Patients With Acute Coronary…](https://doi.org/10.1161/cir.0000000000001309) (2025)
- <sub>`cardio-017`, checked by an AI acting as a specialist</sub>

**Is a raised troponin a plaque-rupture heart attack, supply-demand mismatch or other heart injury?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat as plaque rupture / Correct underlying stressor / Image for myocarditis or other injury
- *It depends on:* troponin trend, symptoms, ECG changes, sepsis or anemia, heart rate and blood pressure, kidney disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: acute coronary syndromes; ACC/AHA: universal definition of myocardial infarction
- *Documents:* [2025 ACC/AHA/ACEP/NAEMSP/SCAI Guideline for the Management of Patients With Acute Coronary…](https://doi.org/10.1161/cir.0000000000001309) (2025)
- <sub>`cardio-018`, checked by an AI acting as a specialist</sub>

**Is new chest pain days after a heart attack pericarditis, a closing stent or a wall tear?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Repeat angiography now / Urgent echocardiogram first / Treat as pericarditis with high-dose aspirin and watch
- *It depends on:* pain with breathing or posture, rub, new ECG change from discharge tracing, troponin rise, fluid on echo, missed antiplatelet doses
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: acute coronary syndromes; AHA: mechanical complications of myocardial infarction
- *Documents:* [2025 ACC/AHA/ACEP/NAEMSP/SCAI Guideline for the Management of Patients With Acute Coronary…](https://doi.org/10.1161/cir.0000000000001309) (2025)
- <sub>`cardio-144`, checked by an AI acting as a specialist</sub>

**Place a stable patient in ICU, step-down or a monitored ward after a heart attack?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Monitored ward / Step-down unit / ICU for the first day
- *It depends on:* heart failure signs, heart rate and blood pressure, troponin and creatinine, ST change, artery opened or still at risk, arrhythmia since arrival, age and lung disease
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACC/AHA: acute coronary syndromes
- *Documents:* [Risk Score to Predict Need for Intensive Care in Initially Hemodynamically Stable Adults With…](https://doi.org/10.1161/JAHA.118.008894) (2018); [2025 ACC/AHA/ACEP/NAEMSP/SCAI Guideline for the Management of Patients With Acute Coronary…](https://doi.org/10.1161/cir.0000000000001309) (2025)
- <sub>`cardio-377`, draft</sub>

**Also stent the other narrowed arteries after opening the one causing the heart attack?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Same procedure if stable / Staged stenting, with pressure testing if unclear / Bypass surgery referral / Medical therapy
- *It depends on:* cardiogenic shock, narrowing severity, left main or three-vessel disease, kidney function, lesion complexity, frailty
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: acute coronary syndromes; ACC/AHA/SCAI: coronary artery revascularization
- *Documents:* [2025 ACC/AHA/ACEP/NAEMSP/SCAI Guideline for the Management of Patients With Acute Coronary…](https://doi.org/10.1161/cir.0000000000001309) (2025); [2021 ACC/AHA/SCAI Guideline for Coronary Artery Revascularization: A Report of the American…](https://doi.org/10.1016/j.jacc.2021.09.006) (2022)
- <sub>`cardio-021`, checked by an AI acting as a specialist</sub>

**Choose angiography or drugs alone for a heart attack without ST elevation in a frail adult over 80?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Early angiography / Drugs first, angiography if pain returns / Drugs alone
- *It depends on:* ongoing pain or shock, frailty score, memory and daily function, bleeding risk, kidney function, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: coronary revascularization in older adults; ACC/AHA: acute coronary syndromes
- *Documents:* [Coronary Artery Revascularization in the Older Adult Population: A Scientific Statement From…](https://doi.org/10.1161/cir.0000000000001387) (2025)
- <sub>`cardio-145`, checked by an AI acting as a specialist</sub>

**Choose heparin, bivalirudin or enoxaparin for stenting during a heart attack?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Unfractionated heparin / Bivalirudin with an infusion after stenting / Enoxaparin
- *It depends on:* ST elevation or not, bleeding risk, wrist or groin access, kidney function, past heparin-induced low platelets, anticoagulant already given
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: acute coronary syndromes; ACC/AHA/SCAI: coronary artery revascularization
- *Documents:* [2025 ACC/AHA/ACEP/NAEMSP/SCAI Guideline for the Management of Patients With Acute Coronary…](https://doi.org/10.1161/cir.0000000000001309) (2025)
- <sub>`cardio-146`, checked by an AI acting as a specialist</sub>

**Choose prasugrel, ticagrelor or clopidogrel alongside aspirin after a heart attack?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Prasugrel / Ticagrelor / Clopidogrel
- *It depends on:* prior stroke, age and weight, bleeding risk, anticoagulant use, stent or drugs-only plan, breathlessness
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACC/AHA: acute coronary syndromes; FDA: prasugrel and ticagrelor labeling
- *Documents:* [Multidisciplinary Approach to Antiplatelet Management in Coronary Syndromes: A Scientific…](https://doi.org/10.1161/cir.0000000000001478) (2026)
- <sub>`cardio-022`, checked by an AI acting as a specialist</sub>

**Give a second antiplatelet drug before angiography in a heart attack without ST elevation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Wait until the angiogram shows the anatomy / Load clopidogrel or ticagrelor early / Intravenous cangrelor in the lab
- *It depends on:* hours until angiography, bleeding risk, chance of early bypass surgery, certainty of diagnosis, anticoagulant use, ability to swallow
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: acute coronary syndromes
- *Documents:* [2025 ACC/AHA/ACEP/NAEMSP/SCAI Guideline for the Management of Patients With Acute Coronary…](https://doi.org/10.1161/cir.0000000000001309) (2025)
- <sub>`cardio-147`, checked by an AI acting as a specialist</sub>

**Give clot-dissolving drugs or transfer for stenting when the nearest catheter lab is far away?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Clot-dissolving drug now, then transfer / Direct transfer for primary stenting / Clot-dissolving drug and stay, transfer only if it fails
- *It depends on:* time since symptom onset, expected transfer time, stroke or bleeding history, shock, anticoagulant use, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: acute coronary syndromes; AHA: Mission Lifeline systems of care
- *Documents:* [2025 ACC/AHA/ACEP/NAEMSP/SCAI Guideline for the Management of Patients With Acute Coronary…](https://doi.org/10.1161/cir.0000000000001309) (2025)
- <sub>`cardio-020`, checked by an AI acting as a specialist</sub>

**Go for rescue stenting when a clot-dissolving drug may not have opened the artery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Immediate angiography and rescue stenting / Transfer now and angiography within a day / Transfer now and repeat the ECG on the way
- *It depends on:* fall in ST elevation, ongoing pain, shock or dangerous rhythm, time since the drug, bleeding, transfer distance
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: acute coronary syndromes
- *Documents:* [2025 ACC/AHA/ACEP/NAEMSP/SCAI Guideline for the Management of Patients With Acute Coronary…](https://doi.org/10.1161/cir.0000000000001309) (2025)
- <sub>`cardio-148`, checked by an AI acting as a specialist</sub>

**How soon should angiography happen in a heart attack without ST elevation?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Immediate / Within 24 hours / Before discharge / Selective invasive
- *It depends on:* ongoing pain, risk score, heart failure or shock, arrhythmia, kidney function, frailty
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACC/AHA: acute coronary syndromes
- *Documents:* [2025 ACC/AHA/ACEP/NAEMSP/SCAI Guideline for the Management of Patients With Acute Coronary…](https://doi.org/10.1161/cir.0000000000001309) (2025)
- <sub>`cardio-019`, checked by an AI acting as a specialist</sub>

**Open the blocked artery when a stable patient arrives more than 12 hours after a heart attack began?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Urgent angiography and stenting / Angiography this admission, stent if ischemia or a partly open artery / Drugs without opening the artery
- *It depends on:* hours since onset, ongoing pain, heart failure or shock, dangerous rhythm, artery fully or partly blocked, live muscle on imaging
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: acute coronary syndromes
- *Documents:* [2025 ACC/AHA/ACEP/NAEMSP/SCAI Guideline for the Management of Patients With Acute Coronary…](https://doi.org/10.1161/cir.0000000000001309) (2025)
- <sub>`cardio-149`, checked by an AI acting as a specialist</sub>

**Prescribe a wearable defibrillator in the weeks after a heart attack with low ejection fraction?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Wearable defibrillator until the recheck / Heart failure drugs and recheck after 40 days / Rhythm study or early implant for sustained late arrhythmia
- *It depends on:* ejection fraction, late ventricular tachycardia, artery opened or not, likely hours of wear, days since heart attack, patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/HRS: ventricular arrhythmias and sudden death prevention; ACC/AHA: acute coronary syndromes
- *Documents:* [2017 AHA/ACC/HRS Guideline for Management of Patients With Ventricular Arrhythmias and the…](https://doi.org/10.1016/j.jacc.2017.10.054) (2018); [2025 ACC/AHA/ACEP/NAEMSP/SCAI Guideline for the Management of Patients With Acute Coronary…](https://doi.org/10.1161/cir.0000000000001309) (2025)
- <sub>`cardio-150`, checked by an AI acting as a specialist</sub>

**Stent now, balloon only or drugs alone for a heart attack in someone bleeding or with cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stent with a short antiplatelet course / Balloon now and stent later / Drugs alone / Control bleeding first, then angiography
- *It depends on:* ST elevation or shock, bleeding site and control, platelet count, cancer outlook, surgery planned soon, artery at risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: coronary disease in cancer; ACC/AHA: acute coronary syndromes
- *Documents:* [Coronary Atherosclerosis in Patients With Cancer and Survivors: A Scientific Statement From…](https://doi.org/10.1161/cir.0000000000001391) (2026)
- <sub>`cardio-151`, checked by an AI acting as a specialist</sub>

**Which anticoagulant and how many antiplatelet drugs for a ventricular clot after a heart attack?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Warfarin plus one antiplatelet drug / Direct oral anticoagulant plus one antiplatelet drug / Brief triple therapy then step down
- *It depends on:* stent date, bleeding risk, kidney function, clot size and movement, drug interactions, access to INR checks
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: left ventricular thrombus; ACC/AHA: acute coronary syndromes
- *Documents:* [Management of Patients at Risk for and With Left Ventricular Thrombus: A Scientific Statement…](https://doi.org/10.1161/cir.0000000000001092) (2022)
- <sub>`cardio-152`, checked by an AI acting as a specialist</sub>

**Which support first for low blood pressure in a heart attack that involves the right ventricle?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Small fluid trial during urgent artery opening / Vasoactive drug during urgent artery opening / Pace or restore rhythm during urgent artery opening / Right-sided mechanical support
- *It depends on:* right-sided ECG leads, neck veins, clear or wet lungs, heart rate and block, right ventricle on echo, recent nitrate or diuretic
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: acute coronary syndromes; AHA: right-sided heart failure
- *Documents:* [2025 ACC/AHA/ACEP/NAEMSP/SCAI Guideline for the Management of Patients With Acute Coronary…](https://doi.org/10.1161/cir.0000000000001309) (2025)
- <sub>`cardio-153`, checked by an AI acting as a specialist</sub>

**Shorten or extend dual antiplatelet therapy after a coronary stent?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop aspirin early / Stop P2Y12 inhibitor early / Complete standard course / Extend
- *It depends on:* bleeding risk, stent complexity, heart attack or stable indication, diabetes, anemia, upcoming surgery
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACC/AHA: acute coronary syndromes; ACC: antiplatelet therapy in atherosclerotic disease
- *Documents:* [2025 ACC/AHA/ACEP/NAEMSP/SCAI Guideline for the Management of Patients With Acute Coronary…](https://doi.org/10.1161/cir.0000000000001309) (2025); [Multidisciplinary Approach to Antiplatelet Management in Coronary Syndromes: A Scientific…](https://doi.org/10.1161/cir.0000000000001478) (2026); [Antiplatelet Therapy in the Management of Atherosclerotic Cardiovascular Disease: 2026 ACC…](https://doi.org/10.1016/j.jacc.2026.05.037) (2026)
- <sub>`cardio-023`, checked by an AI acting as a specialist</sub>

**Stop the heparin infusion after the angiogram, or keep it running in a heart attack?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop at the end of the procedure / Continue until surgery or for a set time / Change to a long-term anticoagulant
- *It depends on:* stented or not, clot seen in an artery or ventricle, atrial fibrillation or valve, bypass planned, balloon pump in place, bleeding
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: acute coronary syndromes
- *Documents:* [2025 ACC/AHA/ACEP/NAEMSP/SCAI Guideline for the Management of Patients With Acute Coronary…](https://doi.org/10.1161/cir.0000000000001309) (2025)
- <sub>`cardio-421`, draft</sub>

**Stop the anticoagulant when a repeat scan shows the ventricular clot has gone or turned flat?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop / Continue and scan again / Change the anticoagulant and scan again
- *It depends on:* clot on repeat imaging, apex movement, ejection fraction, bleeding, months treated, other reason for an anticoagulant
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: left ventricular thrombus
- *Documents:* [Management of Patients at Risk for and With Left Ventricular Thrombus: A Scientific Statement…](https://doi.org/10.1161/cir.0000000000001092) (2022)
- <sub>`cardio-154`, checked by an AI acting as a specialist</sub>

**Stop the beta blocker long after a heart attack when ejection fraction is normal?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop with a planned check / Continue / Lower the dose / Switch to another angina or blood pressure drug
- *It depends on:* ejection fraction, time since heart attack, angina, past arrhythmia, blood pressure, tiredness or slow pulse
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: chronic coronary disease
- *Documents:* [2023 AHA/ACC/ACCP/ASPC/NLA/PCNA Guideline for the Management of Patients With Chronic Coronary…](https://doi.org/10.1161/cir.0000000000001168) (2023); [2025 ACC/AHA/ACEP/NAEMSP/SCAI Guideline for the Management of Patients With Acute Coronary…](https://doi.org/10.1161/cir.0000000000001309) (2025)
- <sub>`cardio-155`, checked by an AI acting as a specialist</sub>

**Agree to end the second antiplatelet early when bruising or cost troubles the patient?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Keep both and fix the cost or side effect / Change to another antiplatelet drug / Stop aspirin and keep the second drug alone / Shorten the course after cardiologist review
- *It depends on:* months since the stent, stent for heart attack or stable disease, true bleeding or only bruises, price and help programs, missed doses already
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: acute coronary syndromes 2025
- *Documents:* [Antiplatelet Therapy in the Management of Atherosclerotic Cardiovascular Disease: 2026 ACC…](https://doi.org/10.1016/j.jacc.2026.05.037) (2026)
- <sub>`cardio-441`, draft</sub>

**Send a stable patient home within about two days of stenting for an ST elevation heart attack?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home by day two or three with early visit / Stay for monitoring / Stay for staged stenting
- *It depends on:* artery flow after stenting, ejection fraction, arrhythmia, blocked arteries still untreated, access site, antiplatelet drugs in hand
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACC/AHA: acute coronary syndromes
- *Documents:* [2025 ACC/AHA/ACEP/NAEMSP/SCAI Guideline for the Management of Patients With Acute Coronary…](https://doi.org/10.1161/cir.0000000000001309) (2025)
- <sub>`cardio-156`, checked by an AI acting as a specialist</sub>

**Clear a person for heavy or safety-critical work after a heart attack?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Return in stages / Exercise test or rehabilitation first / Change duties for now
- *It depends on:* ejection fraction, arteries left untreated, exercise test capacity, arrhythmia, job demands and licensing rules, symptoms, weeks since event
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: acute coronary syndromes; CCS: fitness to drive
- <sub>`cardio-396`, draft</sub>

</details>

<details>
<summary><b>Angina with open arteries</b> (5)</summary>

**Test small-vessel function and artery spasm when angina persists without a blocked artery?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Invasive function testing / PET or MRI blood flow measurement / Trial of treatment without testing
- *It depends on:* symptom pattern, stress test result, rest or night pain, prior treatment response, sex, procedural risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: evaluation of chest pain; ACC/AHA: chronic coronary disease
- *Documents:* [2023 AHA/ACC/ACCP/ASPC/NLA/PCNA Guideline for the Management of Patients With Chronic Coronary…](https://doi.org/10.1161/cir.0000000000001168) (2023); [State of the Art: Evaluation and Medical Management of Nonobstructive Coronary Artery Disease…](https://doi.org/10.1161/cir.0000000000001394) (2025)
- <sub>`cardio-024`, checked by an AI acting as a specialist</sub>

**Implant a defibrillator after a cardiac arrest caused by coronary artery spasm?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Defibrillator plus spasm drugs / Spasm drugs and trigger removal alone / Monitoring with repeat spasm test
- *It depends on:* rhythm at arrest, spasm on full drug doses, smoking or stimulant use, other cause excluded, number of arteries involved, drug adherence
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/HRS: ventricular arrhythmias and sudden death prevention
- *Documents:* [2017 AHA/ACC/HRS Guideline for Management of Patients With Ventricular Arrhythmias and the…](https://doi.org/10.1016/j.jacc.2017.10.054) (2018)
- <sub>`cardio-157`, checked by an AI acting as a specialist</sub>

**Treat as artery spasm or as small-vessel disease when choosing the first angina drug?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Calcium channel blocker with or without nitrate / Beta blocker / Calcium channel blocker plus beta blocker / Reconsider noncardiac cause
- *It depends on:* function test result, pain at rest or on effort, heart rate, blood pressure, triggers such as stimulants, asthma
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: chronic coronary disease; AHA: nonobstructive coronary artery disease
- *Documents:* [2023 AHA/ACC/ACCP/ASPC/NLA/PCNA Guideline for the Management of Patients With Chronic Coronary…](https://doi.org/10.1161/cir.0000000000001168) (2023); [State of the Art: Evaluation and Medical Management of Nonobstructive Coronary Artery Disease…](https://doi.org/10.1161/cir.0000000000001394) (2025)
- <sub>`cardio-025`, checked by an AI acting as a specialist</sub>

**Which second drug when small-vessel angina persists on the first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Combine beta blocker and calcium channel blocker / Ranolazine / ACE inhibitor / Low-dose drug for pain sensitivity
- *It depends on:* first drug tried, resting pulse, blood pressure, function test result, constipation or migraine, sensitivity to catheter touch
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: chronic coronary disease
- *Documents:* [2023 AHA/ACC/ACCP/ASPC/NLA/PCNA Guideline for the Management of Patients With Chronic Coronary…](https://doi.org/10.1161/cir.0000000000001168) (2023)
- <sub>`cardio-158`, checked by an AI acting as a specialist</sub>

**Keep the statin when chest pain tests show plaque but no blocked artery?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue or strengthen the statin / Stop and reassess risk / Continue with a repeat plaque scan later
- *It depends on:* plaque amount and features on CT, calcium score, LDL cholesterol, 10-year risk, side effects, patient view
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: nonobstructive coronary artery disease; ACC/AHA: dyslipidemia
- *Documents:* [State of the Art: Evaluation and Medical Management of Nonobstructive Coronary Artery Disease…](https://doi.org/10.1161/cir.0000000000001394) (2025)
- <sub>`cardio-159`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Aortic regurgitation</b> (4)</summary>

**Offer a transcatheter valve for severe symptomatic aortic regurgitation when surgery is high risk?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transcatheter valve made for regurgitation / High-risk surgery at an expert center / Drugs and palliative care
- *It depends on:* surgical risk, leaflet number and calcium, ring and root size on CT, ejection fraction, cause such as infection or dissection, frailty and goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: valvular heart disease; FDA: Trilogy transcatheter valve approval
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021); [Trilogy Transcatheter Heart Valve System, P250024, summary of safety and effectiveness](https://www.accessdata.fda.gov/cdrh_docs/pdf25/P250024B.pdf) (2026); [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease: Executive…](https://doi.org/10.1161/cir.0000000000000932) (2021); [Trilogy Transcatheter Heart Valve System premarket approval P250024](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfPMA/pma.cfm?id=P250024) (2026)
- *Also faced in:* [Heart, chest and vascular surgery](heart-chest-and-vascular-surgery.md)
- <sub>`cardio-160`, checked by an AI acting as a specialist</sub>

**Operate on severe aortic regurgitation when the patient has no symptoms?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Valve surgery / Surveillance / Cardiac MRI to confirm severity
- *It depends on:* ejection fraction, end-systolic size, size trend, exercise test, aortic root size, surgical risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: valvular heart disease; ASE: native valvular regurgitation
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021)
- <sub>`cardio-026`, checked by an AI acting as a specialist</sub>

**Send sudden severe aortic regurgitation straight to surgery, or stabilize first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* emergency surgery / vasodilator and inotrope while moving to surgery / urgent transfer to a valve center
- *It depends on:* dissection or infection as cause, shock or lung fluid, heart rate, early mitral valve closure on echo, recent stroke, distance to surgeon
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: valvular heart disease
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021)
- <sub>`cardio-161`, checked by an AI acting as a specialist</sub>

**When to repeat the echocardiogram in aortic regurgitation without symptoms?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* repeat within months / repeat yearly / repeat every few years / add cardiac MRI now
- *It depends on:* leak severity, ventricular size and change since last scan, ejection fraction, aortic width, bicuspid valve, new symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: valvular heart disease
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021)
- <sub>`cardio-162`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Aortic stenosis</b> (9)</summary>

**Does the planning CT show anatomy too risky for a standard transcatheter aortic valve?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* go ahead through the leg artery / go ahead with coronary protection or another access route / choose surgical valve / treat clot and rescan
- *It depends on:* coronary height, aortic root width, ring size and calcium, bicuspid valve type, leg artery size, clot in the left atrium
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: valvular heart disease; SCCT: CT for transcatheter aortic valve planning
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021)
- <sub>`cardio-163`, checked by an AI acting as a specialist</sub>

**Is aortic stenosis truly severe when valve area is small but the gradient is low?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* CT valve calcium score / Dobutamine stress echocardiogram / Repeat echocardiogram / Accept as moderate
- *It depends on:* stroke volume, ejection fraction, CT calcium score, blood pressure at study, measurement error, symptoms
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACC/AHA: valvular heart disease; ASE: aortic stenosis assessment
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021)
- <sub>`cardio-027`, checked by an AI acting as a specialist</sub>

**Choose transcatheter or surgical valve replacement for severe aortic stenosis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transcatheter valve / Surgical tissue valve / Surgical mechanical valve / Medical and palliative care
- *It depends on:* age and life expectancy, surgical risk, bicuspid valve, access vessels and coronary height, chance of needing a second valve, other heart surgery needed, frailty
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACC/AHA: valvular heart disease; CMS: transcatheter aortic valve replacement coverage
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021); [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease: Executive…](https://doi.org/10.1161/cir.0000000000000932) (2021)
- *Also faced in:* [Heart, chest and vascular surgery](heart-chest-and-vascular-surgery.md)
- <sub>`cardio-028`, checked by an AI acting as a specialist</sub>

**Intervene early in severe aortic stenosis with no symptoms?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Replace valve now / Exercise test first / Clinical surveillance
- *It depends on:* exercise test result, ejection fraction, peak velocity and progression, natriuretic peptide, age, procedural risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: valvular heart disease; FDA: transcatheter aortic valve indications
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021)
- *Also faced in:* [Heart, chest and vascular surgery](heart-chest-and-vascular-surgery.md)
- <sub>`cardio-029`, checked by an AI acting as a specialist</sub>

**Offer valve replacement or palliative care to a very frail person with severe aortic stenosis?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* replace the valve / balloon opening as a test of benefit / treat reversible illness and frailty, then decide / palliative care with symptom drugs
- *It depends on:* frailty and dependence, dementia, other life-limiting illness, how much the valve causes symptoms, predicted gain in function, patient goals
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACC/AHA: valvular heart disease
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021)
- <sub>`cardio-164`, checked by an AI acting as a specialist</sub>

**Open a tight aortic valve with a balloon first, or replace it now, in a patient in shock?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* urgent transcatheter valve / balloon valvuloplasty then reassess / urgent surgical valve / comfort-focused care
- *It depends on:* shock severity and lactate, ejection fraction, aortic leak grade, access vessels on CT, reversible illness, goals of care
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: valvular heart disease
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021)
- <sub>`cardio-165`, checked by an AI acting as a specialist</sub>

**Stent a narrowed coronary artery before a transcatheter aortic valve, afterward, or not at all?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* stent before the valve / stent after the valve / drugs only / surgical valve plus bypass
- *It depends on:* site and severity of narrowing, angina or recent heart attack, bleeding risk, life expectancy, kidney function, ease of coronary access later
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: valvular heart disease
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021)
- <sub>`cardio-166`, checked by an AI acting as a specialist</sub>

**Which drug first for lung fluid in severe aortic stenosis with low or falling blood pressure?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* low-dose vasopressor plus careful diuretic / inotrope while arranging valve treatment / closely monitored vasodilator if pressure recovers / shock heart rhythm first
- *It depends on:* blood pressure, heart rhythm and rate, ejection fraction, bedside echo, urine output, coronary disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: valvular heart disease
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021)
- <sub>`cardio-167`, checked by an AI acting as a specialist</sub>

**When should the next echocardiogram be done for mild or moderate aortic stenosis?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Earlier than usual / Usual interval / Stop surveillance
- *It depends on:* current severity, rate of progression, new symptoms, ejection fraction, bicuspid valve, aortic size
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: valvular heart disease; ACC: echocardiography appropriate use
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021)
- <sub>`cardio-030`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Arrhythmogenic cardiomyopathy</b> (5)</summary>

**Is a large right ventricle in an athlete normal adaptation or arrhythmogenic cardiomyopathy?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Accept as athletic heart / Exercise test, monitor and gene test / Stop training and re-image
- *It depends on:* training load, ECG T-wave inversion, ventricular ectopy, wall motion on MRI, family history, fainting
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HRS: arrhythmogenic cardiomyopathy; ACC/AHA: competitive athletes with cardiovascular abnormalities
- *Documents:* [Clinical Considerations for Competitive Sports Participation for Athletes With Cardiovascular…](https://doi.org/10.1016/j.jacc.2024.12.025) (2025); [2019 HRS expert consensus statement on evaluation, risk stratification, and management of…](https://doi.org/10.1016/j.hrthm.2019.05.007) (2019)
- <sub>`cardio-031`, checked by an AI acting as a specialist</sub>

**Is repeated chest pain with raised troponin myocarditis or a desmoplakin gene cardiomyopathy?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Gene panel and family review now / Treat as myocarditis and repeat MRI / PET or heart biopsy for another cause
- *It depends on:* earlier similar attacks, family heart disease or sudden death, ring-like left ventricular scar, extra beats, curly hair or thick palms, recent infection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HRS: arrhythmogenic cardiomyopathy; ACC: myocarditis expert consensus
- *Documents:* [2019 HRS expert consensus statement on evaluation, risk stratification, and management of…](https://doi.org/10.1016/j.hrthm.2019.05.007) (2019); [2024 ACC Expert Consensus Decision Pathway on Strategies and Criteria for the Diagnosis and…](https://doi.org/10.1016/j.jacc.2024.10.080) (2025)
- <sub>`cardio-168`, checked by an AI acting as a specialist</sub>

**Implant a defibrillator in arrhythmogenic cardiomyopathy before any sustained arrhythmia?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Implant / Exercise restriction and drugs with surveillance / Electrophysiology study
- *It depends on:* cardiac fainting, extra beat burden, right and left ventricular function, sex and age, T-wave inversion extent, exercise habits
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* HRS: arrhythmogenic cardiomyopathy; ACC/AHA/HRS: ventricular arrhythmias
- *Documents:* [2019 HRS expert consensus statement on evaluation, risk stratification, and management of…](https://doi.org/10.1016/j.hrthm.2019.05.007) (2019)
- <sub>`cardio-032`, checked by an AI acting as a specialist</sub>

**Ablate or change drugs for repeated ventricular tachycardia in arrhythmogenic cardiomyopathy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Beta blocker with sotalol or flecainide / Amiodarone / Ablation from inside and outside the heart / Transplant or nerve surgery referral
- *It depends on:* shocks and tolerance of the rhythm, drugs tried, right and left ventricular function, exercise level, access to outer-surface ablation, gene
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HRS: arrhythmogenic cardiomyopathy
- *Documents:* [2019 HRS expert consensus statement on evaluation, risk stratification, and management of…](https://doi.org/10.1016/j.hrthm.2019.05.007) (2019)
- <sub>`cardio-169`, checked by an AI acting as a specialist</sub>

**How far to limit exercise in a gene carrier with a normal heart?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* No competitive endurance sport / Moderate exercise only / Continue with imaging every six to twelve months
- *It depends on:* gene involved, age, endurance training load, latest MRI and monitor, family course, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HRS: arrhythmogenic cardiomyopathy; AHA/ACC: competitive athletes with cardiovascular abnormalities
- *Documents:* [Clinical Considerations for Competitive Sports Participation for Athletes With Cardiovascular…](https://doi.org/10.1016/j.jacc.2024.12.025) (2025); [2019 HRS expert consensus statement on evaluation, risk stratification, and management of…](https://doi.org/10.1016/j.hrthm.2019.05.007) (2019)
- <sub>`cardio-170`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Atrial fibrillation</b> (27)</summary>

**Screen an older adult with no symptoms for atrial fibrillation?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Pulse check at usual visits / Single ECG / Patch monitor for two weeks / No screening
- *It depends on:* age, past stroke, high blood pressure or heart failure, pulse on exam, bleeding risk if treated, willingness to take an anticoagulant
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* USPSTF: screening for atrial fibrillation; ACC/AHA/ACCP/HRS: atrial fibrillation
- *Documents:* [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024)
- <sub>`cardio-387`, draft</sub>

**Order an urgent chest CT for fever, chest pain or stroke signs in the weeks after ablation?**

- *When:* Triage · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Contrast chest CT now and call the surgeon / Chest CT plus brain imaging / Admit, nothing by mouth, repeat CT if the first is normal
- *It depends on:* days since ablation, energy type used, pain on swallowing, fever and blood cultures, new neurologic signs, vomiting blood
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/ACCP/HRS: atrial fibrillation; HRS: catheter ablation of atrial fibrillation
- *Documents:* [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024); [2024 European Heart Rhythm Association/Heart Rhythm Society/Asia Pacific Heart Rhythm…](https://doi.org/10.1016/j.hrthm.2024.03.017) (2024)
- <sub>`cardio-171`, checked by an AI acting as a specialist</sub>

**Which confirming test when a wearable flags possible atrial fibrillation?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Clinician reads the wearable's ECG tracing / 12-lead ECG now / Patch monitor for weeks / Reassure and watch
- *It depends on:* tracing or pulse signal only, tracing quality, number of alerts, symptoms, stroke risk score, age
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACC/AHA/ACCP/HRS: atrial fibrillation
- *Documents:* [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024)
- <sub>`cardio-002`, checked by an AI acting as a specialist</sub>

**Which hidden causes to test for when atrial fibrillation is newly found?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Echocardiogram plus basic and thyroid blood tests / Add a sleep study / Add coronary testing / Add cardiac MRI and gene test in a young person
- *It depends on:* snoring or daytime sleepiness, thyroid symptoms, alcohol intake and weight, murmur or heart failure signs, exertional chest pain, age and family history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA/ACCP/HRS: atrial fibrillation; CCS: atrial fibrillation
- *Documents:* [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024)
- <sub>`cardio-172`, checked by an AI acting as a specialist</sub>

**Is stroke risk high enough to anticoagulate atrial fibrillation with only one risk factor?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Start a direct oral anticoagulant / Measure rhythm burden or a blood marker, then decide / No anticoagulant and recheck risk yearly
- *It depends on:* which risk factor, age and sex, time spent in atrial fibrillation, left atrial size, kidney function, bleeding risk, patient preference
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACC/AHA/ACCP/HRS: atrial fibrillation; CCS: atrial fibrillation
- *Documents:* [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024); [The 2020 Canadian Cardiovascular Society/Canadian Heart Rhythm Society Comprehensive…](https://doi.org/10.1016/j.cjca.2020.09.001) (2020)
- <sub>`cardio-378`, draft</sub>

**Ablate early or use drugs first for atrial fibrillation with a low ejection fraction?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Catheter ablation early / Amiodarone and cardioversion / Rate control and heart failure drugs / Pacing plus atrioventricular node ablation
- *It depends on:* ejection fraction and suspected cause, heart failure class, core heart failure drugs, scar on MRI, left atrial size, age and frailty
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/ACCP/HRS: atrial fibrillation; HRS: catheter ablation of atrial fibrillation
- *Documents:* [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024)
- <sub>`cardio-173`, checked by an AI acting as a specialist</sub>

**Anticoagulate brief atrial fibrillation found only by a pacemaker or loop recorder?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Start anticoagulant / Keep monitoring burden / No treatment
- *It depends on:* longest episode duration, stroke risk score, prior stroke, bleeding risk, age, true rhythm on tracing
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACC/AHA/ACCP/HRS: atrial fibrillation; CCS: atrial fibrillation
- *Documents:* [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024)
- <sub>`cardio-034`, checked by an AI acting as a specialist</sub>

**Cardiovert now or wait when atrial fibrillation onset is uncertain?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Cardiovert now / Image left atrium then cardiovert / Anticoagulate three weeks first / Rate control only
- *It depends on:* hemodynamic stability, time since onset, anticoagulation history, stroke risk, transesophageal echo result, pre-excitation
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACC/AHA/ACCP/HRS: atrial fibrillation; CCS: atrial fibrillation
- *Documents:* [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024); [The 2020 Canadian Cardiovascular Society/Canadian Heart Rhythm Society Comprehensive…](https://doi.org/10.1016/j.cjca.2020.09.001) (2020)
- <sub>`cardio-003`, checked by an AI acting as a specialist</sub>

**Offer appendage closure to a patient who can safely take an anticoagulant for life?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Stay on direct anticoagulant / Appendage closure / Closure at the same time as ablation
- *It depends on:* stroke risk score, bleeding history, adherence, procedural risk, planned ablation, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/ACCP/HRS: atrial fibrillation; CMS: left atrial appendage closure coverage
- *Documents:* [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024); [Left Atrial Appendage Closure Noninferior to Blood Thinners for Lowering Stroke Risk, Death in…](https://www.acc.org/about-acc/press-releases/2026/03/28/14/32/left-atrial-appendage-closure-noninferior-to-blood-thinners-for-lowering-stroke-risk-death-in-some-patients-with-afib) (2026)
- <sub>`cardio-174`, checked by an AI acting as a specialist</sub>

**Offer catheter ablation first instead of antiarrhythmic drugs for symptomatic atrial fibrillation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ablation first / Antiarrhythmic drug first / Rate control only
- *It depends on:* age, episode pattern, left atrial size, ejection fraction, sleep apnea and weight, patient preference
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACC/AHA/ACCP/HRS: atrial fibrillation; HRS: catheter ablation of atrial fibrillation
- *Documents:* [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024); [2024 European Heart Rhythm Association/Heart Rhythm Society/Asia Pacific Heart Rhythm…](https://doi.org/10.1016/j.hrthm.2024.03.017) (2024)
- <sub>`cardio-035`, checked by an AI acting as a specialist</sub>

**Pace and ablate the atrioventricular node when the rate stays fast despite drugs?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Node ablation with conduction system or biventricular pacing / Another rhythm ablation / More rate control drugs
- *It depends on:* failed drugs and ablations, ejection fraction, age and frailty, existing device, pacing site possible, symptoms
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/ACCP/HRS: atrial fibrillation; HRS: cardiac physiologic pacing
- *Documents:* [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024); [European Society of Cardiology (ESC) clinical consensus statement on indications for…](https://doi.org/10.1093/europace/euaf050) (2025)
- <sub>`cardio-175`, checked by an AI acting as a specialist</sub>

**Restore rhythm early or only slow the rate when recent atrial fibrillation causes few symptoms?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Early rhythm control with drug or ablation / Rate control and risk factor treatment / Trial cardioversion to see if the patient feels better
- *It depends on:* time since diagnosis, stroke risk factors, heart failure, age and frailty, left atrial size, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA/ACCP/HRS: atrial fibrillation; CCS: atrial fibrillation
- *Documents:* [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024)
- <sub>`cardio-176`, checked by an AI acting as a specialist</sub>

**Shock or give a drug for fast atrial fibrillation with pre-excitation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Synchronized shock now / Procainamide or ibutilide with pads on / Cardiovert then ablate the pathway this admission
- *It depends on:* blood pressure and consciousness, shortest interval between beats, drugs already given, known accessory pathway, QT interval, sedation risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/ACCP/HRS: atrial fibrillation; ACC/AHA/HRS: supraventricular tachycardia
- *Documents:* [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024)
- <sub>`cardio-177`, checked by an AI acting as a specialist</sub>

**Start an anticoagulant for atrial fibrillation when bleeding risk is also high?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Direct oral anticoagulant / Warfarin / Refer for left atrial appendage closure / No anticoagulant
- *It depends on:* stroke risk score, prior major bleed, kidney function, falls, platelet count, patient preference
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACC/AHA/ACCP/HRS: atrial fibrillation; CMS: left atrial appendage closure coverage
- *Documents:* [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024)
- <sub>`cardio-033`, checked by an AI acting as a specialist</sub>

**Which antiarrhythmic drug to use for rhythm control, and must it be started in hospital?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Flecainide or propafenone / Sotalol or dofetilide in hospital / Amiodarone / Dronedarone
- *It depends on:* coronary or structural heart disease, ejection fraction, QT interval, kidney function, interacting drugs, lung or thyroid disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/ACCP/HRS: atrial fibrillation; FDA: dofetilide and sotalol labeling
- *Documents:* [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024)
- <sub>`cardio-134`, checked by an AI acting as a specialist</sub>

**Which long-term drug to slow atrial fibrillation: beta blocker, calcium channel blocker or digoxin?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Beta blocker / Diltiazem or verapamil / Digoxin with level checks / Two-drug combination
- *It depends on:* ejection fraction, blood pressure, eGFR and potassium, asthma, pre-excitation, resting and exercise heart rate
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA/ACCP/HRS: atrial fibrillation; FDA: digoxin label
- *Documents:* [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024)
- <sub>`cardio-178`, checked by an AI acting as a specialist</sub>

**Reduce the direct oral anticoagulant dose for age, weight or kidney function?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Full labeled dose / Reduced labeled dose / Switch drug
- *It depends on:* specific drug, age, body weight, creatinine clearance, interacting drugs, reason for treatment
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* FDA: direct oral anticoagulant labeling; ACC/AHA/ACCP/HRS: atrial fibrillation
- *Documents:* [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024)
- <sub>`cardio-036`, checked by an AI acting as a specialist</sub>

**Which blood thinners after left atrial appendage closure, and when to step down?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Short anticoagulant course with or without aspirin / Dual antiplatelet therapy / Single antiplatelet drug / Reduced-dose direct anticoagulant
- *It depends on:* past bleeding site, stroke risk score, kidney function, recent stent, device type and seal, imaging result at follow-up
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCAI/HRS: left atrial appendage closure; ACC/AHA/ACCP/HRS: atrial fibrillation
- *Documents:* [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024)
- <sub>`cardio-179`, checked by an AI acting as a specialist</sub>

**Which blood thinners to combine, and when to stop aspirin, after a stent in atrial fibrillation?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Anticoagulant plus P2Y12 inhibitor / Short triple therapy / Anticoagulant alone
- *It depends on:* time since stent, bleeding risk, stroke risk score, heart attack or stable indication, stent complexity, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/ACCP/HRS: atrial fibrillation; ACC/AHA: acute coronary syndromes
- *Documents:* [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024)
- <sub>`cardio-135`, checked by an AI acting as a specialist</sub>

**Go ahead with planned cardioversion when anticoagulant doses were missed?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Look for a clot by echo through the esophagus first / Postpone and complete a fresh run of treatment / Go ahead once a pharmacist confirms cover was adequate
- *It depends on:* number and timing of missed doses, which anticoagulant, stroke risk, symptoms and stability, access to echo through the esophagus
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA/ACCP/HRS: atrial fibrillation
- *Documents:* [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024)
- <sub>`cardio-413`, draft</sub>

**Which change comes first when the first planned shock fails to restore rhythm?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Move the pads or press on them and repeat / Raise the energy and repeat / Load a rhythm drug and try again / Stop and control the rate
- *It depends on:* energy used, pad position and contact, body size, brief return of normal rhythm, days in atrial fibrillation, rhythm drug on board
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA/ACCP/HRS: atrial fibrillation
- *Documents:* [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024)
- <sub>`cardio-414`, draft</sub>

**Keep an anticoagulant long term after atrial fibrillation first seen during surgery or acute illness?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop after a short course and monitor rhythm / Continue long term / No anticoagulant, monitor rhythm
- *It depends on:* trigger such as sepsis or surgery, episode length, stroke risk score, bleeding risk, left atrial size, rhythm on later monitoring
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: atrial fibrillation during acute hospitalization; ACC/AHA/ACCP/HRS: atrial fibrillation
- *Documents:* [Atrial Fibrillation Occurring During Acute Hospitalization: A Scientific Statement From the…](https://doi.org/10.1161/cir.0000000000001133) (2023); [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024)
- <sub>`cardio-180`, checked by an AI acting as a specialist</sub>

**Repeat the ablation when atrial fibrillation returns after a first procedure?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat ablation with pulsed field / Repeat ablation with heat or freezing / Antiarrhythmic drug / Wait out the healing period and treat risk factors
- *It depends on:* months since ablation, symptoms and rhythm burden, energy used the first time, weight and sleep apnea, left atrial size, ejection fraction
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HRS: catheter ablation of atrial fibrillation; ACC/AHA/ACCP/HRS: atrial fibrillation
- *Documents:* [2024 European Heart Rhythm Association/Heart Rhythm Society/Asia Pacific Heart Rhythm…](https://doi.org/10.1016/j.hrthm.2024.03.017) (2024); [Pulsed field ablation for the interventional treatment of atrial fibrillation: a scientific…](https://doi.org/10.1093/europace/euag080) (2026); [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024)
- <sub>`cardio-181`, checked by an AI acting as a specialist</sub>

**Restart an anticoagulant when imaging shows a clot on, or leak around, an appendage device?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Restart anticoagulant and repeat imaging / Seal the leak by catheter / Antiplatelet drug and repeat imaging / Watch a small leak
- *It depends on:* clot size and mobility, leak size, reason for closure, bleeding risk now, stroke since implant, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/ACCP/HRS: atrial fibrillation; SCAI/HRS: left atrial appendage closure
- *Documents:* [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024)
- <sub>`cardio-182`, checked by an AI acting as a specialist</sub>

**Restart the anticoagulant after a major bleed, and when?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Restart same drug at set date / Restart different drug or dose / Refer for left atrial appendage closure / Do not restart
- *It depends on:* bleed site and cause, whether source was fixed, stroke risk score, mechanical valve, kidney function, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC: bleeding on oral anticoagulants pathway; ACC/AHA/ACCP/HRS: atrial fibrillation
- *Documents:* [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024)
- <sub>`cardio-136`, checked by an AI acting as a specialist</sub>

**Stop the anticoagulant once a successful ablation has healed?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue long term / Stop and keep monitoring the rhythm / Close the appendage and stop
- *It depends on:* stroke risk score, prior stroke, rhythm monitoring result, bleeding history, months since ablation, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/ACCP/HRS: atrial fibrillation; HRS: catheter ablation of atrial fibrillation
- *Documents:* [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024)
- <sub>`cardio-183`, checked by an AI acting as a specialist</sub>

**Stop the rhythm drug once the healing period after ablation is over?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and keep monitoring / Continue the same drug / Change to as-needed tablets
- *It depends on:* recurrence on monitoring, type of atrial fibrillation, ejection fraction, QT interval and side effects, left atrial size, symptoms before ablation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HRS: catheter ablation of atrial fibrillation; ACC/AHA/ACCP/HRS: atrial fibrillation
- *Documents:* [2024 European Heart Rhythm Association/Heart Rhythm Society/Asia Pacific Heart Rhythm…](https://doi.org/10.1016/j.hrthm.2024.03.017) (2024); [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024)
- <sub>`cardio-394`, draft</sub>

</details>

<details>
<summary><b>Atrial flutter</b> (3)</summary>

**Ablate first or try other treatment for typical atrial flutter?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Catheter ablation / Cardioversion and watch / Rate control and treat the trigger / Long-term antiarrhythmic drug
- *It depends on:* blood pressure and rate, first or repeat episode, ejection fraction, reversible trigger such as surgery or lung illness, known atrial fibrillation, anticoagulant status
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA/ACCP/HRS: atrial fibrillation; ACC/AHA/HRS: supraventricular tachycardia
- *Documents:* [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024)
- <sub>`cardio-184`, checked by an AI acting as a specialist</sub>

**Shock, slow or give bicarbonate when flutter on flecainide or propafenone conducts every beat?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Shock now / Stop the drug and slow the node with pads on / Sodium bicarbonate for drug toxicity
- *It depends on:* blood pressure, beat width on ECG, dose and kidney function, time since last tablet, atrioventricular node blocker taken, known heart disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/ACCP/HRS: atrial fibrillation; FDA: flecainide and propafenone labels
- *Documents:* [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024)
- <sub>`cardio-185`, checked by an AI acting as a specialist</sub>

**Keep the anticoagulant after flutter ablation when atrial fibrillation has never been seen?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue long term / Stop after the first weeks and monitor rhythm / Implant a loop recorder and decide on its result
- *It depends on:* stroke risk score, left atrial size, lung disease or heart failure, atrial fibrillation induced at the procedure, rhythm monitor result, bleeding risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA/ACCP/HRS: atrial fibrillation
- *Documents:* [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024); [Management of patients with atrial tachycardia: a clinical consensus statement of the European…](https://doi.org/10.1093/europace/euaf324) (2025)
- <sub>`cardio-186`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Bradycardia</b> (11)</summary>

**Does a long pause found on a heart monitor in a person without symptoms need treatment?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Reassure / Test for sleep apnea / Reduce rate-slowing drug / Electrophysiology referral
- *It depends on:* time of day, awake or asleep, pause length and mechanism, sleep apnea signs, rate-slowing drugs, athletic training
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA/HRS: bradycardia and conduction delay
- *Documents:* [2018 ACC/AHA/HRS Guideline on the Evaluation and Management of Patients With Bradycardia and…](https://doi.org/10.1016/j.jacc.2018.10.044) (2019)
- <sub>`cardio-037`, checked by an AI acting as a specialist</sub>

**Choose a leadless or a conventional pacemaker?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Leadless single-chamber pacemaker / Leadless dual-chamber pacemaker / Transvenous pacemaker / Pacemaker on the outer heart surface
- *It depends on:* vein access, dialysis, prior device infection, need for atrial pacing, ejection fraction and expected pacing share, age and future replacements
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CMS: leadless pacemaker coverage; HRS: lead management and extraction
- *Documents:* [2026 HRS/AHA/APHRS/EHRA/IDSA/LAHRS/PACES/STS expert consensus statement update on…](https://doi.org/10.1016/j.hrthm.2026.04.015) (2026)
- <sub>`cardio-038`, checked by an AI acting as a specialist</sub>

**Implant a pacemaker in a person with advanced dementia and a slow heart rate?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop slowing drugs and reassess / Simple single-lead or leadless pacemaker / Comfort care without a device
- *It depends on:* fainting or falls caused by it, dementia drug or eye drop that slows the heart, earlier wishes and surrogate, life expectancy, agitation and wound risk, block level
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACC/AHA/HRS: bradycardia and conduction delay
- *Documents:* [2018 ACC/AHA/HRS Guideline on the Evaluation and Management of Patients With Bradycardia and…](https://doi.org/10.1016/j.jacc.2018.10.044) (2019)
- <sub>`cardio-187`, checked by an AI acting as a specialist</sub>

**Implant a permanent pacemaker or look for a reversible cause of heart block?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Permanent pacemaker / Temporary pacing and treat cause / Observe with telemetry
- *It depends on:* block level on ECG, symptoms, rate-slowing drugs, potassium, Lyme exposure, recent valve procedure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/HRS: bradycardia and conduction delay
- *Documents:* [2018 ACC/AHA/HRS Guideline on the Evaluation and Management of Patients With Bradycardia and…](https://doi.org/10.1016/j.jacc.2018.10.044) (2019)
- <sub>`cardio-004`, checked by an AI acting as a specialist</sub>

**Pace a child with complete heart block present from birth now, or keep monitoring?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Permanent pacemaker now / Monitor with regular Holter and echocardiogram / Urgent temporary pacing or drug support for a sick newborn
- *It depends on:* age, average heart rate and pauses, heart size and function, escape beat width, symptoms or poor growth, structural heart disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* PACES/HRS: implanted devices in children
- *Documents:* [2021 PACES Expert Consensus Statement on the Indications and Management of Cardiovascular…](https://doi.org/10.1016/j.hrthm.2021.07.038) (2021)
- <sub>`cardio-188`, checked by an AI acting as a specialist</sub>

**Pace or stop the drug when sinus node disease is worsened by a needed rate-slowing drug?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lower or swap the drug / Permanent pacemaker and continue the drug / Ablate the atrial arrhythmia and stop the drug / Monitor without change
- *It depends on:* symptoms matched to slow rate, why the drug is needed, atrial fibrillation or flutter, other drugs that can replace it, kidney function, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/HRS: bradycardia and conduction delay
- *Documents:* [2018 ACC/AHA/HRS Guideline on the Evaluation and Management of Patients With Bradycardia and…](https://doi.org/10.1016/j.jacc.2018.10.044) (2019)
- <sub>`cardio-189`, checked by an AI acting as a specialist</sub>

**Place a permanent pacemaker when Lyme heart block has not cleared on antibiotics?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Longer antibiotic with temporary pacing or telemetry / Temporary lead with an external pacemaker / Permanent pacemaker
- *It depends on:* days of antibiotic so far, PR interval trend, need for pacing now, Lyme blood test result, escape rhythm, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA/AAN/ACR: Lyme disease; ACC/AHA/HRS: bradycardia and conduction delay
- *Documents:* [2018 ACC/AHA/HRS Guideline on the Evaluation and Management of Patients With Bradycardia and…](https://doi.org/10.1016/j.jacc.2018.10.044) (2019)
- <sub>`cardio-190`, checked by an AI acting as a specialist</sub>

**Place a temporary wire, wait or implant for heart block after a heart attack?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with pads and drugs ready / Temporary pacing wire / Permanent pacemaker after a waiting period
- *It depends on:* infarct location, block level and beat width on ECG, blood pressure, artery reopened or not, days since onset, new bundle branch block
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/HRS: bradycardia and conduction delay; ACC/AHA: acute coronary syndromes
- *Documents:* [2018 ACC/AHA/HRS Guideline on the Evaluation and Management of Patients With Bradycardia and…](https://doi.org/10.1016/j.jacc.2018.10.044) (2019)
- <sub>`cardio-191`, checked by an AI acting as a specialist</sub>

**Which pacing site for heart block when most beats will be paced?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Conduction system pacing / Biventricular pacing / Right ventricular pacing with minimal-pacing settings
- *It depends on:* expected pacing share, ejection fraction, tricuspid or aortic valve disease, beat width on ECG, frailty and life expectancy, operator experience
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HRS: cardiac physiologic pacing; ACC/AHA/HRS: bradycardia and conduction delay
- *Documents:* [2023 HRS/APHRS/LAHRS guideline on cardiac physiologic pacing for the avoidance and mitigation…](https://doi.org/10.1016/j.hrthm.2023.03.1538) (2023); [European Society of Cardiology (ESC) clinical consensus statement on indications for…](https://doi.org/10.1093/europace/euaf050) (2025)
- <sub>`cardio-192`, checked by an AI acting as a specialist</sub>

**Implant a pacemaker for new conduction delay after transcatheter aortic valve replacement?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Permanent pacemaker / Extended telemetry with temporary wire / Discharge with ambulatory monitor
- *It depends on:* baseline right bundle branch block, PR and QRS change, transient complete block, days since procedure, valve type, telemetry findings
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACC: conduction disturbances after transcatheter aortic valve replacement; ACC/AHA/HRS: bradycardia and conduction delay
- *Documents:* [2018 ACC/AHA/HRS Guideline on the Evaluation and Management of Patients With Bradycardia and…](https://doi.org/10.1016/j.jacc.2018.10.044) (2019)
- <sub>`cardio-039`, checked by an AI acting as a specialist</sub>

**Take out the temporary pacing wire soon after a catheter aortic valve?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove before leaving the lab / Keep overnight with daily ECG / Change to a more secure temporary or permanent lead
- *It depends on:* earlier right bundle branch block, new conduction change, pacing used since the valve, valve type and depth, neck or groin wire, monitored bed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC: conduction disturbances after transcatheter aortic valves
- <sub>`cardio-436`, draft</sub>

</details>

<details>
<summary><b>Cancer therapy heart effects</b> (5)</summary>

**Add heart protection or ask for a different regimen before anthracycline chemotherapy?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Proceed with imaging surveillance / Start heart-protective drug / Add dexrazoxane / Ask oncology about alternative regimen
- *It depends on:* planned cumulative dose, baseline ejection fraction, prior chest radiation, hypertension, age, cancer curability
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASCO: cardiac dysfunction in cancer survivors; AHA: cardio-oncology
- *Documents:* [Prevention and Monitoring of Cardiac Dysfunction in Survivors of Adult Cancers: American…](https://doi.org/10.1200/jco.2016.70.5400) (2017)
- <sub>`cardio-040`, checked by an AI acting as a specialist</sub>

**Give high-dose steroids now for suspected immune checkpoint inhibitor myocarditis before tests are complete?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroids now and admit to monitored bed / MRI or biopsy first / Rule out blocked artery first
- *It depends on:* troponin level, new heart block or arrhythmia, muscle weakness, time since infusion, ejection fraction, coronary disease likelihood
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: immune-related adverse events; ACC: myocarditis expert consensus
- *Documents:* [2024 ACC Expert Consensus Decision Pathway on Strategies and Criteria for the Diagnosis and…](https://doi.org/10.1016/j.jacc.2024.10.080) (2025)
- <sub>`cardio-041`, checked by an AI acting as a specialist</sub>

**Continue, pause or change anthracycline when troponin rises or ejection fraction falls?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start heart drugs and continue / Pause and recheck / Switch to another cancer regimen / Continue with dexrazoxane
- *It depends on:* size of fall and repeat scan, absolute ejection fraction, symptoms, dose given and still due, chance of cure, other cancer options
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: cardiac dysfunction in cancer survivors; AHA: cardio-oncology
- *Documents:* [Prevention and Monitoring of Cardiac Dysfunction in Survivors of Adult Cancers: American…](https://doi.org/10.1200/jco.2016.70.5400) (2017)
- <sub>`cardio-193`, checked by an AI acting as a specialist</sub>

**Pause trastuzumab when ejection fraction falls during breast cancer treatment?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Pause and start heart drugs / Continue with heart drugs / Repeat imaging before deciding
- *It depends on:* size of fall, absolute ejection fraction, symptoms, strain change, cancer stage, repeat measurement
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: cardiac dysfunction in cancer survivors; FDA: trastuzumab labeling
- *Documents:* [Prevention and Monitoring of Cardiac Dysfunction in Survivors of Adult Cancers: American…](https://doi.org/10.1200/jco.2016.70.5400) (2017)
- <sub>`cardio-087`, checked by an AI acting as a specialist</sub>

**Which heart test, if any, for an adult years after chest radiation with no symptoms?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Echocardiogram / Coronary CT or stress imaging / Echocardiogram plus coronary test / Risk factor control only
- *It depends on:* years since treatment, heart dose and left-sided field, age at treatment, anthracycline exposure, murmur, vascular risk factors
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: cardiac dysfunction in cancer survivors; AHA: cardio-oncology
- *Documents:* [Prevention and Monitoring of Cardiac Dysfunction in Survivors of Adult Cancers: American…](https://doi.org/10.1200/jco.2016.70.5400) (2017)
- <sub>`cardio-194`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cardiac amyloidosis</b> (7)</summary>

**Send suspected light-chain heart amyloid to hematology this week, before heart biopsy?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Same-week hematology referral and tissue biopsy / Admit to a joint heart and blood center / Bone scan and routine referral
- *It depends on:* light chain ratio, urine and blood protein study, natriuretic peptide and troponin, blood pressure, kidney protein loss, myeloma signs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC: cardiac amyloidosis expert consensus; AHA: cardiac amyloidosis
- *Documents:* [2023 ACC Expert Consensus Decision Pathway on Comprehensive Multidisciplinary Care for the…](https://doi.org/10.1016/j.jacc.2022.11.022) (2023)
- <sub>`cardio-195`, checked by an AI acting as a specialist</sub>

**Test for amyloidosis in an older adult with thick heart walls and heart failure?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Light chain tests plus bone scan / Cardiac MRI / Watch and treat as hypertensive
- *It depends on:* wall thickness, ECG voltage, carpal tunnel history, neuropathy, strain pattern, age and ancestry
- *AI:* ● recommends. Today: authorized product, such as Ultromics EchoGo Amyloidosis
- *Guidance to check:* ACC: cardiac amyloidosis expert consensus; AHA: cardiac amyloidosis
- *Documents:* [2023 ACC Expert Consensus Decision Pathway on Comprehensive Multidisciplinary Care for the…](https://doi.org/10.1016/j.jacc.2022.11.022) (2023)
- <sub>`cardio-042`, checked by an AI acting as a specialist</sub>

**Biopsy the heart when the bone scan is positive but a monoclonal protein is present?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Heart biopsy / Fat or marrow biopsy first / Diagnose transthyretin type without biopsy
- *It depends on:* light chain ratio, kidney function, bone scan grade, monoclonal protein type, bleeding risk, hematology view
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC: cardiac amyloidosis expert consensus; AHA: cardiac amyloidosis
- *Documents:* [2023 ACC Expert Consensus Decision Pathway on Comprehensive Multidisciplinary Care for the…](https://doi.org/10.1016/j.jacc.2022.11.022) (2023)
- <sub>`cardio-043`, checked by an AI acting as a specialist</sub>

**Is benefit likely enough to start a costly amyloid drug in very advanced transthyretin heart disease?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Start with an agreed review date / Treat congestion first and reassess / Do not start, add palliative care
- *It depends on:* natriuretic peptide and eGFR stage, symptom class, walking distance, frailty and other illness, expected survival, coverage, patient goals
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACC: cardiac amyloidosis expert consensus; FDA: tafamidis, acoramidis and vutrisiran labeling
- *Documents:* [2023 ACC Expert Consensus Decision Pathway on Comprehensive Multidisciplinary Care for the…](https://doi.org/10.1016/j.jacc.2022.11.022) (2023)
- <sub>`cardio-386`, draft</sub>

**Anticoagulate cardiac amyloidosis in normal rhythm?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Start anticoagulant / Longer rhythm monitoring / Transesophageal echo, then decide / No anticoagulant
- *It depends on:* left atrial contraction and appendage flow, amyloid type, monitor findings, prior stroke, bleeding tendency, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC: cardiac amyloidosis expert consensus; AHA: cardiac amyloidosis
- *Documents:* [2023 ACC Expert Consensus Decision Pathway on Comprehensive Multidisciplinary Care for the…](https://doi.org/10.1016/j.jacc.2022.11.022) (2023)
- <sub>`cardio-196`, checked by an AI acting as a specialist</sub>

**Which disease-modifying drug to start for transthyretin cardiac amyloidosis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transthyretin stabilizer / Gene-silencing drug / Supportive care only
- *It depends on:* functional class and stage, hereditary or wild type, neuropathy, kidney function, life expectancy and frailty, cost and coverage
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC: cardiac amyloidosis expert consensus; FDA: tafamidis, acoramidis and vutrisiran labeling
- *Documents:* [2023 ACC Expert Consensus Decision Pathway on Comprehensive Multidisciplinary Care for the…](https://doi.org/10.1016/j.jacc.2022.11.022) (2023)
- <sub>`cardio-137`, checked by an AI acting as a specialist</sub>

**Switch or add a second drug when transthyretin heart amyloid worsens on treatment?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue and treat other causes / Switch to a gene-silencing drug / Combine stabilizer and silencer / Move to comfort-focused care
- *It depends on:* admissions, natriuretic peptide and diuretic dose trend, walk distance, transthyretin level, nerve disease, other cause such as valve or rhythm
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC: cardiac amyloidosis expert consensus; FDA: tafamidis, acoramidis and vutrisiran labeling
- *Documents:* [2023 ACC Expert Consensus Decision Pathway on Comprehensive Multidisciplinary Care for the…](https://doi.org/10.1016/j.jacc.2022.11.022) (2023)
- <sub>`cardio-197`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cardiac arrest</b> (2)</summary>

**Take a resuscitated cardiac arrest patient without ST elevation straight to angiography?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Immediate angiography / Delayed angiography after neurologic recovery / No angiography
- *It depends on:* first rhythm, ECG after return of pulse, shock or electrical instability, chest pain before arrest, coma and outlook, other cause found
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: post-cardiac arrest care; ACC/AHA: acute coronary syndromes
- *Documents:* [2025 ACC/AHA/ACEP/NAEMSP/SCAI Guideline for the Management of Patients With Acute Coronary…](https://doi.org/10.1161/cir.0000000000001309) (2025)
- *Also faced in:* [Critical care](critical-care.md), [Emergency medicine](emergency-medicine.md)
- <sub>`cardio-138`, checked by an AI acting as a specialist</sub>

**Which tests next after a cardiac arrest with open arteries and a normal echocardiogram?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Cardiac MRI and exercise test / Add sodium channel drug challenge and spasm testing / Add gene panel with counseling / Implant defibrillator without more tests
- *It depends on:* activity at arrest, first rhythm, repeat ECGs including high leads, drugs and potassium, family sudden death, early scan findings, brain recovery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APHRS/HRS: investigation of sudden unexplained death and cardiac arrest; ACC/AHA/HRS: ventricular arrhythmias
- *Documents:* [2020 APHRS/HRS expert consensus statement on the investigation of decedents with sudden…](https://doi.org/10.1016/j.hrthm.2020.10.010) (2021); [2017 AHA/ACC/HRS Guideline for Management of Patients With Ventricular Arrhythmias and the…](https://doi.org/10.1016/j.jacc.2017.10.054) (2018)
- <sub>`cardio-388`, draft</sub>

</details>

<details>
<summary><b>Cardiac disease in pregnancy</b> (5)</summary>

**Go straight to coronary angiography for a suspected heart attack in pregnancy or after birth?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* immediate angiography / monitor and treat with drugs first / CT angiography when stable
- *It depends on:* ST elevation, continuing pain or shock, chance of artery tear, weeks of pregnancy, troponin trend, ventricle movement on echo
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: cardiovascular considerations in pregnancy; ACOG: pregnancy and heart disease
- *Documents:* [Acute Coronary Syndromes in Premenopausal Women: A Scientific Statement From the American…](https://doi.org/10.1161/cir.0000000000001416) (2026)
- <sub>`cardio-198`, checked by an AI acting as a specialist</sub>

**Is this heart condition too risky for pregnancy or for delivery at a local hospital?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Advise against pregnancy / Pregnancy heart team at tertiary center / Local care with cardiology input
- *It depends on:* lesion type, ejection fraction, pulmonary pressure, aortic size, mechanical valve, functional class
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACOG: pregnancy and heart disease; AHA: cardiovascular considerations in pregnancy
- *Documents:* [ACOG Practice Bulletin No. 212: Pregnancy and Heart Disease](https://doi.org/10.1097/aog.0000000000003243) (2019); [2025 ACC/AHA/HRS/ISACHD/SCAI Guideline for the Management of Adults With Congenital Heart…](https://doi.org/10.1161/cir.0000000000001402) (2026)
- <sub>`cardio-044`, checked by an AI acting as a specialist</sub>

**Change heart failure drugs before conception, or once pregnancy is confirmed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* change to pregnancy-safe drugs before conception and recheck echo / stop harmful drugs at first positive test / advise delay while the heart recovers
- *It depends on:* ejection fraction and recent change, current drug list, weeks of pregnancy, blood pressure, kidney function, planned or unplanned pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: pregnancy and heart disease
- *Documents:* [ACOG Practice Bulletin No. 212: Pregnancy and Heart Disease](https://doi.org/10.1097/aog.0000000000003243) (2019)
- <sub>`cardio-199`, checked by an AI acting as a specialist</sub>

**Shock or use drugs for new atrial fibrillation or flutter in pregnancy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* immediate shock with fetal monitoring / slow the rate and anticoagulate / drug to restore rhythm
- *It depends on:* blood pressure and lung fluid, hours since onset, pre-excitation on ECG, valve disease, clot risk, thyroid tests
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HRS: arrhythmias during pregnancy
- *Documents:* [2023 HRS expert consensus statement on the management of arrhythmias during pregnancy](https://doi.org/10.1016/j.hrthm.2023.05.017) (2023)
- <sub>`cardio-200`, checked by an AI acting as a specialist</sub>

**Which contraception is safest for a woman with serious heart disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* implant or hormonal coil / copper coil / progestin-only method / permanent method for patient or partner
- *It depends on:* clot risk or mechanical valve, lung pressure, Fontan circulation, anticoagulant or lung vessel drug, heavy periods, wish for later pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: medical eligibility for contraceptive use; ACC/AHA: adults with congenital heart disease
- *Documents:* [2025 ACC/AHA/HRS/ISACHD/SCAI Guideline for the Management of Adults With Congenital Heart…](https://doi.org/10.1161/cir.0000000000001402) (2026)
- <sub>`cardio-201`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cardiac sarcoidosis</b> (5)</summary>

**Look for cardiac sarcoidosis in a younger adult with unexplained heart block?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Cardiac MRI and PET before pacemaker / Pacemaker first, imaging later / Chest CT for biopsy site / No further search
- *It depends on:* age, lung or skin sarcoidosis, ventricular arrhythmia, ejection fraction, MRI scar pattern, Lyme exposure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HRS: arrhythmias in cardiac sarcoidosis; AHA: cardiac sarcoidosis
- *Documents:* [Diagnosis and Management of Cardiac Sarcoidosis: A Scientific Statement From the American…](https://doi.org/10.1161/cir.0000000000001240) (2024)
- <sub>`cardio-045`, checked by an AI acting as a specialist</sub>

**Implant a defibrillator instead of a pacemaker for heart block from cardiac sarcoidosis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Defibrillator with pacing / Defibrillator with resynchronization pacing / Pacemaker alone / Temporary pacing while treating inflammation
- *It depends on:* ejection fraction, MRI scar, PET inflammation, ventricular tachycardia, fainting, planned immunosuppression
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HRS: arrhythmias in cardiac sarcoidosis; ACC/AHA/HRS: ventricular arrhythmias
- *Documents:* [Diagnosis and Management of Cardiac Sarcoidosis: A Scientific Statement From the American…](https://doi.org/10.1161/cir.0000000000001240) (2024); [2017 AHA/ACC/HRS Guideline for Management of Patients With Ventricular Arrhythmias and the…](https://doi.org/10.1016/j.jacc.2017.10.054) (2018)
- <sub>`cardio-046`, checked by an AI acting as a specialist</sub>

**Offer a defibrillator in cardiac sarcoidosis when ejection fraction is only mildly low?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Implant defibrillator / Electrophysiology study / Treat inflammation and recheck
- *It depends on:* MRI scar extent, fainting, nonsustained ventricular tachycardia, pacing need, right ventricle involvement, ejection fraction after treatment
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/HRS: ventricular arrhythmias; HRS: arrhythmias in cardiac sarcoidosis
- *Documents:* [2017 AHA/ACC/HRS Guideline for Management of Patients With Ventricular Arrhythmias and the…](https://doi.org/10.1016/j.jacc.2017.10.054) (2018); [Diagnosis and Management of Cardiac Sarcoidosis: A Scientific Statement From the American…](https://doi.org/10.1161/cir.0000000000001240) (2024)
- <sub>`cardio-202`, checked by an AI acting as a specialist</sub>

**Start steroids for suspected cardiac sarcoidosis without tissue proof?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Steroids now / Biopsy first / Steroids plus steroid-sparing drug / Watch with repeat PET
- *It depends on:* likelihood of diagnosis, PET inflammation, heart block or ventricular arrhythmia, ejection fraction, tuberculosis and infection tests, biopsy site elsewhere
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: cardiac sarcoidosis; HRS: arrhythmias in cardiac sarcoidosis
- *Documents:* [Diagnosis and Management of Cardiac Sarcoidosis: A Scientific Statement From the American…](https://doi.org/10.1161/cir.0000000000001240) (2024)
- <sub>`cardio-203`, checked by an AI acting as a specialist</sub>

**Taper, hold or step up immune treatment after a repeat PET in cardiac sarcoidosis?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Taper steroid / Add methotrexate or similar / Add TNF blocker / Repeat PET after better preparation
- *It depends on:* PET change and diet preparation, arrhythmia burden, ejection fraction trend, steroid harms, infection, current second drug
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: cardiac sarcoidosis
- *Documents:* [Diagnosis and Management of Cardiac Sarcoidosis: A Scientific Statement From the American…](https://doi.org/10.1161/cir.0000000000001240) (2024)
- <sub>`cardio-204`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cardiogenic shock</b> (10)</summary>

**Is this child's vomiting and fast breathing cardiogenic shock rather than dehydration or sepsis?**

- *When:* Triage · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Bedside echo before more fluid / Small fluid doses with recheck / Treat as sepsis and call cardiology
- *It depends on:* liver size, heart rate out of proportion to fever, gallop or murmur, worse after fluid, chest X-ray heart size, lactate
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: pediatric cardiogenic shock
- *Documents:* [Surviving Pediatric Cardiogenic Shock: Clinical Approach, Improving Outcomes, and Future…](https://doi.org/10.1161/cir.0000000000001461) (2026)
- <sub>`cardio-205`, checked by an AI acting as a specialist</sub>

**Transfer a patient in cardiogenic shock to a shock center now, or place a pump first?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Transfer now on drugs / Place pump locally, then transfer / Shock center team travels to the patient / Stay with local care
- *It depends on:* shock stage and speed of decline, travel time, local pump skill, arrest and brain state, coronary artery to open, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC: cardiogenic shock clinical guidance; SCAI: cardiogenic shock stages
- *Documents:* [2025 Concise Clinical Guidance: An ACC Expert Consensus Statement on the Evaluation and…](https://doi.org/10.1016/j.jacc.2025.02.018) (2025)
- <sub>`cardio-206`, checked by an AI acting as a specialist</sub>

**Place a lung artery catheter in cardiogenic shock, or steer by echo and lactate?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Catheter now / Bedside echo, lactate and central line first / Catheter if no response in hours
- *It depends on:* shock stage and trend, right heart function, doubt about the shock type, pump planned, lactate response, bleeding risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC: cardiogenic shock clinical guidance; SCAI: cardiogenic shock stages
- *Documents:* [2025 Concise Clinical Guidance: An ACC Expert Consensus Statement on the Evaluation and…](https://doi.org/10.1016/j.jacc.2025.02.018) (2025)
- <sub>`cardio-207`, checked by an AI acting as a specialist</sub>

**Is this heart failure patient entering cardiogenic shock and needing a shock team call?**

- *When:* Risk and prognosis · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Call shock team and transfer / Place pulmonary artery catheter / Continue ward care with close review
- *It depends on:* lactate, blood pressure trend, urine output, cool limbs, mental state, vasopressor need
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* SCAI: cardiogenic shock stages; AHA: cardiogenic shock
- *Documents:* [2025 Concise Clinical Guidance: An ACC Expert Consensus Statement on the Evaluation and…](https://doi.org/10.1016/j.jacc.2025.02.018) (2025)
- <sub>`cardio-047`, checked by an AI acting as a specialist</sub>

**Is survival likely enough to start a temporary heart pump in shock after cardiac arrest?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Start the pump as a time-limited trial / Drugs and reassess within hours / Joint decision with a shock center now / No pump and comfort-focused care
- *It depends on:* time without a pulse, brain signs, lactate and pH, age, cause that can be fixed, kidney function, known wishes
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACC: cardiogenic shock clinical guidance; SCAI: cardiogenic shock stages
- *Documents:* [2025 Concise Clinical Guidance: An ACC Expert Consensus Statement on the Evaluation and…](https://doi.org/10.1016/j.jacc.2025.02.018) (2025); [Early risk stratification in patients with cardiogenic shock irrespective of the underlying…](https://doi.org/10.1002/ejhf.2449) (2022)
- <sub>`cardio-380`, draft</sub>

**Which drug first for cardiogenic shock: vasopressor, inotrope or both?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Norepinephrine / Dobutamine or milrinone / Both together / Vasodilator if pressure allows
- *It depends on:* mean blood pressure, cool or warm limbs, heart rate and arrhythmia, kidney function, right heart function, outflow obstruction on echo
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC: cardiogenic shock clinical guidance; AHA: cardiogenic shock
- *Documents:* [2025 Concise Clinical Guidance: An ACC Expert Consensus Statement on the Evaluation and…](https://doi.org/10.1016/j.jacc.2025.02.018) (2025)
- *Also faced in:* [Critical care](critical-care.md)
- <sub>`cardio-208`, checked by an AI acting as a specialist</sub>

**Which temporary pump, if any, should support cardiogenic shock not responding to drugs?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Microaxial flow pump / Balloon pump / Venoarterial ECMO / No device
- *It depends on:* cause of shock, right ventricle function, oxygenation, leg artery disease, neurologic state after arrest, exit plan
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: acute coronary syndromes; SCAI: cardiogenic shock stages
- *Documents:* [2025 Concise Clinical Guidance: An ACC Expert Consensus Statement on the Evaluation and…](https://doi.org/10.1016/j.jacc.2025.02.018) (2025)
- *Also faced in:* [Critical care](critical-care.md)
- <sub>`cardio-048`, checked by an AI acting as a specialist</sub>

**Is dark urine on a catheter heart pump from a bad position, a clot or too high a speed?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reposition under echo / Lower speed and restore filling / Adjust blood thinner for suspected clot / Exchange or remove pump
- *It depends on:* pump position on echo, suction alarms and motor current, plasma free hemoglobin, filling pressures, right heart function, blood thinner level
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCAI: percutaneous mechanical circulatory support; FDA: catheter heart pump safety notices
- <sub>`cardio-209`, checked by an AI acting as a specialist</sub>

**Move, bypass or remove a temporary heart pump when the leg turns cold?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add a line feeding the lower leg / Move pump to another site / Remove pump and repair artery
- *It depends on:* Doppler signals, feeling and movement in the foot, dependence on the pump, catheter size, vasopressor dose, other access sites
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC: cardiogenic shock clinical guidance; SCAI: percutaneous mechanical circulatory support
- *Documents:* [2025 Concise Clinical Guidance: An ACC Expert Consensus Statement on the Evaluation and…](https://doi.org/10.1016/j.jacc.2025.02.018) (2025)
- <sub>`cardio-210`, checked by an AI acting as a specialist</sub>

**Stop temporary heart support when recovery, transplant and long-term pump all look impossible?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Withdraw with comfort care / Time-limited trial with agreed end point / Second opinion from transplant center first
- *It depends on:* brain recovery, organ failure trend, transplant center opinion, days on support, patient's known wishes, family view
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACC: cardiogenic shock clinical guidance; AHA: palliative care in cardiovascular disease
- *Documents:* [2025 Concise Clinical Guidance: An ACC Expert Consensus Statement on the Evaluation and…](https://doi.org/10.1016/j.jacc.2025.02.018) (2025)
- <sub>`cardio-211`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cardiology referral</b> (1)</summary>

**Which slot suits a new cardiology referral: this week, routine, or advice only?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* See within days / Order a test first then see / Routine visit / Written advice to the referrer
- *It depends on:* main symptom, red flags such as fainting on exertion, ECG and blood results attached, test already done, months waiting, known heart disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC: access to cardiovascular care; Local policy
- <sub>`cardio-442`, draft</sub>

</details>

<details>
<summary><b>Cardiovascular prevention</b> (6)</summary>

**Start a statin early in HIV or chronic inflammatory disease despite a low risk score?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start a statin that fits current drugs / Scan for coronary calcium first / Follow the standard risk threshold
- *It depends on:* age, 10-year risk estimate, HIV drug interactions, disease activity, LDL cholesterol, muscle or liver disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: statin therapy in people with HIV; ACC/AHA: dyslipidemia
- *Documents:* [2026 ACC/AHA/AACVPR/ABC/ACPM/ADA/AGS/APhA/ASPC/NLA/PCNA Guideline on the Management of…](https://doi.org/10.1161/cir.0000000000001423) (2026)
- <sub>`cardio-212`, checked by an AI acting as a specialist</sub>

**Start a statin under age 40 when 10-year risk is low but 30-year risk is high?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Lifestyle and recheck / Start a statin / Test lipoprotein(a) or scan the arteries first
- *It depends on:* 30-year risk estimate, LDL cholesterol, early heart disease in family, lipoprotein(a), smoking and blood pressure, pregnancy plans
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACC/AHA: dyslipidemia; ACC/AHA: primary prevention
- *Documents:* [2026 ACC/AHA/AACVPR/ABC/ACPM/ADA/AGS/APhA/ASPC/NLA/PCNA Guideline on the Management of…](https://doi.org/10.1161/cir.0000000000001423) (2026)
- <sub>`cardio-213`, checked by an AI acting as a specialist</sub>

**Start heart risk checks early after preeclampsia or menopause before 45?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Yearly blood pressure, cholesterol and glucose checks / One check, then the usual schedule / Early risk clinic referral
- *It depends on:* type and severity of pregnancy complication, blood pressure now, cholesterol and A1c, smoking, family history, breastfeeding or pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: pregnancy complications and heart risk; AHA: menopause and heart risk
- <sub>`cardio-214`, checked by an AI acting as a specialist</sub>

**Start or stop low-dose aspirin in an adult with no known cardiovascular disease?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Do not start / Start after shared decision / Stop existing aspirin
- *It depends on:* age, bleeding history, 10-year cardiovascular risk, coronary calcium score, anticoagulant or NSAID use
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* USPSTF: aspirin for primary prevention; ACC/AHA: primary prevention
- *Documents:* [Antiplatelet Therapy in the Management of Atherosclerotic Cardiovascular Disease: 2026 ACC…](https://doi.org/10.1016/j.jacc.2026.05.037) (2026)
- <sub>`cardio-049`, checked by an AI acting as a specialist</sub>

**Test the heart before a middle-aged adult without symptoms starts hard endurance training?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Symptom and risk review only / Exercise ECG / Coronary calcium scan / Gradual training without tests
- *It depends on:* symptoms on effort, known heart disease or diabetes, family sudden death, current activity level, risk factors, planned intensity
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ACC: sports participation with heart abnormalities; ACC: masters athletes
- *Documents:* [Clinical Considerations for Competitive Sports Participation for Athletes With Cardiovascular…](https://doi.org/10.1161/cir.0000000000001297) (2025); [Masters Athletes With Abnormal Cardiovascular Findings: A Clinical Consensus Statement of the…](https://doi.org/10.1016/j.jacc.2026.03.025) (2026)
- <sub>`cardio-215`, checked by an AI acting as a specialist</sub>

**Add an obesity drug to prevent heart events in vascular disease without diabetes?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Semaglutide / Another obesity drug / Lifestyle program first / Bariatric surgery referral
- *It depends on:* body mass index, past pancreatitis or gallstones, family medullary thyroid cancer, eye disease, muscle loss or frailty, coverage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: semaglutide label for heart risk; ACC: medical weight management
- *Documents:* [Obesity and Cardiovascular Disease: An Obesity Medicine Association (OMA) Clinical Practice…](https://doi.org/10.1016/j.obpill.2026.100283) (2026)
- <sub>`cardio-216`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Catheter lab flow</b> (1)</summary>

**Which inpatient goes first on today's catheter lab list when cases outnumber slots?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Do the unstable patient first and now / Order today's list by risk / Move a stable case to a firm slot tomorrow
- *It depends on:* ongoing pain or unstable rhythm, troponin trend, hours since admission, kidney function, fasting and blood thinner timing, who can go home after the test
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCAI: catheterization laboratory best practices; ACC/AHA: acute coronary syndromes
- <sub>`cardio-399`, draft</sub>

</details>

<details>
<summary><b>Chest pain</b> (6)</summary>

**Refer a child or teenager with chest pain for heart tests?**

- *When:* Triage · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* reassure without tests / ECG then decide / same-day troponin and echocardiogram / exercise test with cardiology
- *It depends on:* pain on exertion, fainting or palpitations, recent viral illness, past Kawasaki disease, family sudden death, exam and ECG
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC: pediatric echocardiography appropriate use
- <sub>`cardio-217`, checked by an AI acting as a specialist</sub>

**Send home a chest pain patient after early high-sensitivity troponin tests?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Discharge with follow-up / Third troponin and observe / Test before discharge / Admit
- *It depends on:* troponin values and change, time since pain onset, ECG, risk score, known coronary disease, kidney function
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACC/AHA: evaluation of chest pain; ACC: acute chest pain in the emergency department pathway
- *Documents:* [2021 AHA/ACC/ASE/CHEST/SAEM/SCCT/SCMR Guideline for the Evaluation and Diagnosis of Chest…](https://doi.org/10.1161/cir.0000000000001029) (2021)
- <sub>`cardio-139`, checked by an AI acting as a specialist</sub>

**Repeat the ECG within minutes, on a set schedule or only if pain returns after an unclear first tracing?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat within minutes until pain or tracing settles / Repeat alongside each troponin / Add back and right-sided leads now / Repeat only if symptoms return
- *It depends on:* pain still present, subtle ST or T wave change, hours since onset, risk factors, first troponin, old ECG
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ACC: chest pain evaluation
- *Documents:* [2021 AHA/ACC/ASE/CHEST/SAEM/SCCT/SCMR Guideline for the Evaluation and Diagnosis of Chest…](https://doi.org/10.1161/cir.0000000000001029) (2021)
- <sub>`cardio-404`, draft</sub>

**Use CT coronary angiography or stress imaging first for stable chest pain without known disease?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT coronary angiography / Stress imaging / Exercise ECG / No testing
- *It depends on:* age, pretest probability, kidney function, heart rate and rhythm, ability to exercise, prior calcium score
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACC/AHA: evaluation of chest pain
- *Documents:* [2021 AHA/ACC/ASE/CHEST/SAEM/SCCT/SCMR Guideline for the Evaluation and Diagnosis of Chest…](https://doi.org/10.1161/cir.0000000000001029) (2021)
- <sub>`cardio-050`, checked by an AI acting as a specialist</sub>

**Is sharp chest pain with widespread ST elevation pericarditis or a blocked artery?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Emergency angiography / Bedside echocardiogram and repeat ECG / Treat as pericarditis
- *It depends on:* pain with breathing or posture, rub, ST changes in opposite leads, troponin, wall motion on echo, risk factors and age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: evaluation of chest pain; ACC: pericarditis
- *Documents:* [2025 Concise Clinical Guidance: An ACC Expert Consensus Statement on the Diagnosis and…](https://doi.org/10.1016/j.jacc.2025.05.023) (2025)
- <sub>`cardio-218`, checked by an AI acting as a specialist</sub>

**Refer for surgery when CT finds a coronary artery arising from the wrong side?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgical referral / Stress imaging, then decide / Limit hard exercise and follow / No limits
- *It depends on:* left or right artery, course between the great vessels, slit opening or path inside the wall, fainting or pain on effort, stress test, age and sport
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: adult congenital heart disease; AHA/ACC: sports participation with heart abnormalities
- *Documents:* [Clinical Considerations for Competitive Sports Participation for Athletes With Cardiovascular…](https://doi.org/10.1161/cir.0000000000001297) (2025); [2025 ACC/AHA/HRS/ISACHD/SCAI Guideline for the Management of Adults With Congenital Heart…](https://doi.org/10.1161/cir.0000000000001402) (2026)
- <sub>`cardio-219`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Chronic coronary disease</b> (17)</summary>

**Choose PET, SPECT, stress echocardiogram or stress MRI in known coronary disease?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* PET / SPECT / Stress echocardiogram / Stress MRI
- *It depends on:* body size, left bundle branch block, ability to exercise, kidney function, implanted device, prior bypass
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC: multimodality imaging appropriate use; ACC/AHA: evaluation of chest pain
- *Documents:* [2021 AHA/ACC/ASE/CHEST/SAEM/SCCT/SCMR Guideline for the Evaluation and Diagnosis of Chest…](https://doi.org/10.1161/cir.0000000000001029) (2021)
- <sub>`cardio-051`, checked by an AI acting as a specialist</sub>

**Is a moderate narrowing on CT coronary angiography limiting blood flow enough for catheterization?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Medical therapy / CT-derived flow or stress test / Invasive angiography
- *It depends on:* stenosis location, plaque features, CT-derived flow value, symptoms, calcium burden, image quality
- *AI:* ● recommends. Today: authorized product, such as HeartFlow FFRct Analysis
- *Guidance to check:* ACC/AHA: evaluation of chest pain; SCCT: CT coronary angiography reporting
- *Documents:* [SCCT, SCAI release consensus document on FFR-CT for coronary disease](https://www.auntminnie.com/clinical-news/ct/news/15826874/scct-scai-release-consensus-document-on-ffrct-for-coronary-disease); [CAD-RADS™ 2.0 - 2022 Coronary Artery Disease-Reporting and Data System: An Expert Consensus…](https://doi.org/10.1016/j.jcct.2022.07.002) (2022)
- *Also faced in:* [Radiology](radiology.md)
- <sub>`cardio-052`, checked by an AI acting as a specialist</sub>

**Go to angiography or try drugs first when a stress test shows ischemia in stable disease?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drugs first with planned review / CT coronary angiography to exclude left main disease / Invasive angiography
- *It depends on:* amount of ischemia, angina on current drugs, ejection fraction, left main disease excluded on CT, exercise capacity, kidney function, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: chronic coronary disease; ACC/AHA: evaluation of chest pain
- *Documents:* [2023 AHA/ACC/ACCP/ASPC/NLA/PCNA Guideline for the Management of Patients With Chronic Coronary…](https://doi.org/10.1161/cir.0000000000001168) (2023); [2021 AHA/ACC/ASE/CHEST/SAEM/SCCT/SCMR Guideline for the Evaluation and Diagnosis of Chest…](https://doi.org/10.1161/cir.0000000000001029) (2021)
- <sub>`cardio-384`, draft</sub>

**Add low-dose colchicine to lower the chance of another heart event?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Do not add / Add colchicine / Reach LDL and blood pressure goals first
- *It depends on:* kidney function, liver disease, interacting drugs such as clarithromycin, blood count, LDL cholesterol at goal, bowel symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: chronic coronary disease; FDA: colchicine label for heart disease
- *Documents:* [2023 AHA/ACC/ACCP/ASPC/NLA/PCNA Guideline for the Management of Patients With Chronic Coronary…](https://doi.org/10.1161/cir.0000000000001168) (2023)
- <sub>`cardio-220`, checked by an AI acting as a specialist</sub>

**Bypass, stent or drugs alone when severe coronary disease comes with a weak left ventricle?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bypass surgery / Stenting / Heart failure drugs first, then reassess
- *It depends on:* ejection fraction, angina, left main or three-vessel disease, live muscle on imaging, surgical risk, response to heart failure drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/SCAI: coronary artery revascularization; ACC/AHA/HFSA: heart failure
- *Documents:* [2021 ACC/AHA/SCAI Guideline for Coronary Artery Revascularization: A Report of the American…](https://doi.org/10.1161/cir.0000000000001038) (2022)
- <sub>`cardio-221`, checked by an AI acting as a specialist</sub>

**Stent, bypass or drugs alone for stable multivessel coronary disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Medical therapy / Stenting / Bypass surgery referral / Heart team review
- *It depends on:* left main disease, diabetes, ejection fraction, anatomical complexity, angina on drugs, surgical risk
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACC/AHA/SCAI: coronary artery revascularization; ACC/AHA: chronic coronary disease
- *Documents:* [2023 AHA/ACC/ACCP/ASPC/NLA/PCNA Guideline for the Management of Patients With Chronic Coronary…](https://doi.org/10.1161/cir.0000000000001168) (2023); [2021 ACC/AHA/SCAI Guideline for Coronary Artery Revascularization: A Report of the American…](https://doi.org/10.1161/cir.0000000000001038) (2022)
- <sub>`cardio-053`, checked by an AI acting as a specialist</sub>

**Treat a stent that has narrowed again with a drug-coated balloon, another stent or bypass?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drug-coated balloon / New drug-eluting stent / Bypass surgery / Drugs and watch
- *It depends on:* cause on artery-wall imaging, number of stent layers, left main site, diabetes, vessel size, angina or heart attack
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/SCAI: coronary artery revascularization; FDA: drug-coated coronary balloon approval
- *Documents:* [2021 ACC/AHA/SCAI Guideline for Coronary Artery Revascularization: A Report of the American…](https://doi.org/10.1161/cir.0000000000001038) (2022)
- <sub>`cardio-222`, checked by an AI acting as a specialist</sub>

**Which drug comes next when angina continues on the first angina drug?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add or swap in a calcium channel blocker or beta blocker / Add a long-acting nitrate / Add ranolazine / Refer for angiography
- *It depends on:* resting pulse, blood pressure, ejection fraction, ankle swelling or constipation, QT interval and interacting drugs, erectile drug use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: chronic coronary disease; FDA: ranolazine label
- *Documents:* [2023 AHA/ACC/ACCP/ASPC/NLA/PCNA Guideline for the Management of Patients With Chronic Coronary…](https://doi.org/10.1161/cir.0000000000001168) (2023)
- <sub>`cardio-223`, checked by an AI acting as a specialist</sub>

**Which option next for disabling angina when drugs fail and no artery can be opened?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* External counterpulsation / Spinal cord stimulation / Coronary sinus device in a trial / Rehabilitation with pain and drug review
- *It depends on:* second opinion on anatomy, spasm or small vessel testing done, ejection fraction, spine or leg artery disease, mood and pain coping, travel to a center
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CCS: refractory angina; ACC/AHA: chronic coronary disease
- *Documents:* [2023 AHA/ACC/ACCP/ASPC/NLA/PCNA Guideline for the Management of Patients With Chronic Coronary…](https://doi.org/10.1161/cir.0000000000001168) (2023)
- <sub>`cardio-224`, checked by an AI acting as a specialist</sub>

**Which single antiplatelet drug for the long term once the two-drug course after a stent ends?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Aspirin / Clopidogrel / Ticagrelor
- *It depends on:* ulcer or bleeding history, prior stroke, stent complexity, diabetes, interacting drugs, cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC: antiplatelet therapy in atherosclerotic disease; ACC/AHA: chronic coronary disease
- *Documents:* [Antiplatelet Therapy in the Management of Atherosclerotic Cardiovascular Disease: 2026 ACC…](https://doi.org/10.1016/j.jacc.2026.05.037) (2026); [2023 AHA/ACC/ACCP/ASPC/NLA/PCNA Guideline for the Management of Patients With Chronic Coronary…](https://doi.org/10.1161/cir.0000000000001168) (2023)
- <sub>`cardio-225`, checked by an AI acting as a specialist</sub>

**Open a coronary artery that has been fully blocked for months, or stay on drugs?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue or strengthen drugs / Catheter opening at an expert center / Bypass surgery referral
- *It depends on:* angina or breathlessness on full drugs, live muscle and ischemia, disease in other arteries, difficulty of the blockage, kidney function, operator experience
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACC/AHA/SCAI: coronary artery revascularization; ACC/AHA: chronic coronary disease
- *Documents:* [2021 ACC/AHA/SCAI Guideline for Coronary Artery Revascularization: A Report of the American…](https://doi.org/10.1161/cir.0000000000001038) (2022)
- <sub>`cardio-389`, draft</sub>

**Use a heart pump during planned high-risk stenting when the patient is not in shock?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stent without a pump, access ready / Microaxial flow pump / Balloon pump / Bypass surgery instead
- *It depends on:* ejection fraction, left main or last open artery, muscle at risk, filling pressures, leg artery disease, bleeding risk, fitness for bypass
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/SCAI: coronary artery revascularization; SCAI: percutaneous mechanical circulatory support
- *Documents:* [2021 ACC/AHA/SCAI Guideline for Coronary Artery Revascularization: A Report of the American…](https://doi.org/10.1161/cir.0000000000001038) (2022)
- <sub>`cardio-390`, draft</sub>

**Use imaging inside the artery to guide this stent, or rely on the angiogram alone?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Intravascular ultrasound / Optical coherence tomography / Angiogram alone
- *It depends on:* left main site, lesion length, calcium, branch point, kidney function, previous stent failure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/SCAI: coronary artery revascularization; ACC/AHA: acute coronary syndromes
- *Documents:* [2021 ACC/AHA/SCAI Guideline for Coronary Artery Revascularization: A Report of the American…](https://doi.org/10.1161/cir.0000000000001038) (2022); [2025 ACC/AHA/ACEP/NAEMSP/SCAI Guideline for the Management of Patients With Acute Coronary…](https://doi.org/10.1161/cir.0000000000001309) (2025)
- <sub>`cardio-054`, checked by an AI acting as a specialist</sub>

**Which way to prepare a heavily calcified coronary artery before stenting?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* High-pressure or cutting balloon / Shock wave balloon / Drilling with atherectomy / Stop and discuss bypass
- *It depends on:* calcium arc and thickness on artery-wall imaging, whether a balloon crosses and opens, vessel size and bends, ejection fraction, side branch risk, operator experience
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/SCAI: coronary artery revascularization
- *Documents:* [2021 ACC/AHA/SCAI Guideline for Coronary Artery Revascularization: A Report of the American…](https://doi.org/10.1161/cir.0000000000001038) (2022)
- <sub>`cardio-391`, draft</sub>

**Repeat stress testing after a stent or bypass when the patient has no symptoms?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* No routine test / Stress imaging / Coronary CT angiography
- *It depends on:* time since procedure, incomplete treatment, left main stent, ejection fraction change, occupation, activity level
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: chronic coronary disease; ACC: multimodality imaging appropriate use
- *Documents:* [2023 AHA/ACC/ACCP/ASPC/NLA/PCNA Guideline for the Management of Patients With Chronic Coronary…](https://doi.org/10.1161/cir.0000000000001168) (2023)
- <sub>`cardio-055`, checked by an AI acting as a specialist</sub>

**Stop antiplatelet drugs in stable coronary disease when an anticoagulant is needed for life?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Anticoagulant alone / Anticoagulant plus one antiplatelet drug / Review at a set date
- *It depends on:* time since stent or heart attack, stent complexity, bleeding history, stroke risk, vascular disease elsewhere
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: chronic coronary disease; ACC/AHA/ACCP/HRS: atrial fibrillation
- *Documents:* [Antiplatelet Therapy in the Management of Atherosclerotic Cardiovascular Disease: 2026 ACC…](https://doi.org/10.1016/j.jacc.2026.05.037) (2026); [2023 AHA/ACC/ACCP/ASPC/NLA/PCNA Guideline for the Management of Patients With Chronic Coronary…](https://doi.org/10.1161/cir.0000000000001168) (2023)
- <sub>`cardio-056`, checked by an AI acting as a specialist</sub>

**Refer to center-based or home-based cardiac rehabilitation after a heart attack or stent?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Center-based program / Home-based program / Hybrid program
- *It depends on:* travel and work limits, exercise risk, insurance coverage, frailty, home support, technology access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ACC: home-based cardiac rehabilitation; CMS: cardiac rehabilitation coverage
- *Also faced in:* [Rehabilitation medicine](rehabilitation-medicine.md)
- <sub>`cardio-057`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Congenital heart disease</b> (13)</summary>

**Send a child with a heart murmur for cardiac testing, or reassure the family?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Reassure / ECG and pediatric cardiology referral / Same-day echocardiogram
- *It depends on:* age, murmur features, symptoms with exertion, growth and feeding, family history, blood pressure in arms and legs
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACC: pediatric echocardiography appropriate use
- <sub>`cardio-058`, checked by an AI acting as a specialist</sub>

**Move noncardiac surgery in congenital heart disease to a specialist center?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* transfer to congenital heart center / operate locally with congenital team advice / operate locally as usual
- *It depends on:* lesion complexity, single ventricle or lung pressure, ventricle function, low oxygen, urgency, type of surgery, child or adult
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: adults with congenital heart disease; AHA: noncardiac surgery in children with congenital heart disease
- *Documents:* [2025 ACC/AHA/HRS/ISACHD/SCAI Guideline for the Management of Adults With Congenital Heart…](https://doi.org/10.1161/cir.0000000000001402) (2026); [Perioperative Considerations for Pediatric Patients With Congenital Heart Disease Presenting…](https://doi.org/10.1161/hcq.0000000000000113) (2023)
- <sub>`cardio-226`, checked by an AI acting as a specialist</sub>

**Is sudden death risk high enough to offer a defibrillator after tetralogy of Fallot repair?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Implant defibrillator / Rhythm study first / Ablate the circuit, with valve replacement if due / Monitor and repeat MRI
- *It depends on:* QRS width, left and right ventricular function, scar on MRI, nonsustained ventricular tachycardia, unexplained fainting, type of past surgery, rhythm study result
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACC/AHA: adults with congenital heart disease; ACC/AHA/HRS: ventricular arrhythmias
- *Documents:* [2025 ACC/AHA/HRS/ISACHD/SCAI Guideline for the Management of Adults With Congenital Heart…](https://doi.org/10.1161/cir.0000000000001402) (2026); [Identification of patients at risk of sudden cardiac death in congenital heart disease: The…](https://doi.org/10.1016/j.hrthm.2021.01.009) (2021)
- <sub>`cardio-381`, draft</sub>

**Close a ventricular septal defect in an infant now or wait for it to shrink?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Surgical closure / Diuretics and higher-calorie feeds with review / Observe / Catheterization first
- *It depends on:* weight gain, breathing and feeding effort, defect size and site, lung pressure, aortic valve leak, response to diuretics
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`cardio-060`, checked by an AI acting as a specialist</sub>

**Close an atrial septal defect found in adulthood?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Catheter closure / Surgical closure / Catheterization and lung vessel drugs first then retest / Do not close
- *It depends on:* shunt size, right heart enlargement, pulmonary vascular resistance, defect type, oxygen level with exercise, left heart stiffness, symptoms
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: adults with congenital heart disease
- *Documents:* [2025 ACC/AHA/HRS/ISACHD/SCAI Guideline for the Management of Adults With Congenital Heart…](https://doi.org/10.1161/cir.0000000000001402) (2026)
- <sub>`cardio-059`, checked by an AI acting as a specialist</sub>

**Refer for transplant or keep treating when a right ventricle pumping to the body, or a Fontan heart, fails?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* heart transplant assessment, with liver if scarred / long-term heart pump assessment / fix leak, rhythm or narrowing first / drugs and palliative care
- *It depends on:* symptoms and exercise capacity, valve leak, arrhythmia, protein loss from the gut, liver scarring, antibodies and past operations
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: adults with congenital heart disease; AHA: heart failure in children with congenital heart disease
- *Documents:* [2025 ACC/AHA/HRS/ISACHD/SCAI Guideline for the Management of Adults With Congenital Heart…](https://doi.org/10.1161/cir.0000000000001402) (2026); [Evaluation and Management of Chronic Heart Failure in Children and Adolescents With Congenital…](https://doi.org/10.1161/cir.0000000000001245) (2024)
- <sub>`cardio-227`, checked by an AI acting as a specialist</sub>

**Reopen an aortic coarctation that has narrowed again in an adult?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* stent or balloon / surgery / blood pressure drugs and repeat imaging
- *It depends on:* arm to leg pressure difference, blood pressure at rest and exercise, narrowing and side vessels on CT or MRI, aneurysm at repair site, ventricle thickness, pregnancy plans
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: adults with congenital heart disease
- *Documents:* [2025 ACC/AHA/HRS/ISACHD/SCAI Guideline for the Management of Adults With Congenital Heart…](https://doi.org/10.1161/cir.0000000000001402) (2026)
- <sub>`cardio-228`, checked by an AI acting as a specialist</sub>

**Shock, slow or ablate a new fast atrial rhythm in an adult with Fontan circulation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* urgent shock if unstable / exclude clot then restore rhythm / slow the rate while calling the congenital center / plan ablation
- *It depends on:* blood pressure and symptoms, hours since onset, clot on transesophageal echo, anticoagulant use, ventricle function, past ablation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: adults with congenital heart disease
- *Documents:* [2025 ACC/AHA/HRS/ISACHD/SCAI Guideline for the Management of Adults With Congenital Heart…](https://doi.org/10.1161/cir.0000000000001402) (2026)
- <sub>`cardio-229`, checked by an AI acting as a specialist</sub>

**Start lung vessel drugs in an adult with Eisenmenger syndrome?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* start one lung vessel drug / start two drugs / supportive care and iron only / refer for transplant assessment
- *It depends on:* walking distance and symptoms, oxygen level at rest and exercise, right heart function, iron level, liver function, pregnancy potential
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: adults with congenital heart disease; AHA: pulmonary hypertension in congenital heart disease
- *Documents:* [2025 ACC/AHA/HRS/ISACHD/SCAI Guideline for the Management of Adults With Congenital Heart…](https://doi.org/10.1161/cir.0000000000001402) (2026); [Pulmonary Hypertension in Congenital Heart Disease: A Scientific Statement From the American…](https://doi.org/10.1161/hhf.0000000000000080) (2023)
- <sub>`cardio-230`, checked by an AI acting as a specialist</sub>

**When to replace a leaking pulmonary valve after childhood repair of tetralogy of Fallot?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Transcatheter valve / Surgical valve / Continue MRI surveillance / Ablate arrhythmia with valve replacement
- *It depends on:* symptoms, right ventricular end-systolic volume on MRI, exercise capacity, arrhythmia, QRS width, pregnancy plans, valve anatomy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: adults with congenital heart disease; SCMR: congenital heart disease imaging
- *Documents:* [2025 ACC/AHA/HRS/ISACHD/SCAI Guideline for the Management of Adults With Congenital Heart…](https://doi.org/10.1161/cir.0000000000001402) (2026)
- *Also faced in:* [Heart, chest and vascular surgery](heart-chest-and-vascular-surgery.md)
- <sub>`cardio-061`, checked by an AI acting as a specialist</sub>

**Remove blood for a very high red cell count in Eisenmenger syndrome?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* fluids and treat iron lack / one careful blood removal with fluid replacement / no treatment
- *It depends on:* headache or blurred vision, dehydration, iron level, hematocrit, bleeding or clot history, planned surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: adults with congenital heart disease
- *Documents:* [2025 ACC/AHA/HRS/ISACHD/SCAI Guideline for the Management of Adults With Congenital Heart…](https://doi.org/10.1161/cir.0000000000001402) (2026)
- <sub>`cardio-231`, checked by an AI acting as a specialist</sub>

**Which liver checks, and how often, after Fontan surgery?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* ultrasound with tumor marker on a schedule / add liver MRI / liver biopsy or specialist review
- *It depends on:* years since surgery, platelet count, venous pressure, past liver nodule, alcohol or hepatitis, liver stiffness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: adults with congenital heart disease; AHA: Fontan circulation
- *Documents:* [2025 ACC/AHA/HRS/ISACHD/SCAI Guideline for the Management of Adults With Congenital Heart…](https://doi.org/10.1161/cir.0000000000001402) (2026)
- <sub>`cardio-232`, checked by an AI acting as a specialist</sub>

**Move a teenager with congenital heart disease to adult heart care now, or wait?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Transfer now with a joint visit / Prepare further and set a date / Shared pediatric and adult care for complex disease
- *It depends on:* age, lesion complexity, understanding of the condition, next procedure due, pregnancy plans, insurance, distance to an adult congenital center
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: adults with congenital heart disease; AHA: transition to adult care in congenital heart disease
- <sub>`cardio-395`, draft</sub>

</details>

<details>
<summary><b>Coronary procedure complications</b> (8)</summary>

**Call a surgeon tonight for a tight, swollen forearm after a wrist-access heart procedure?**

- *When:* Triage · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Surgical review now / Pressure cuff and marked hourly checks / Stop or reverse blood thinners and scan
- *It depends on:* pain on finger stretch, numbness or weakness, swelling spreading above the elbow, hand color, blood thinners still running, ultrasound result
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: peripheral artery disease in acute care
- *Documents:* [Peripheral Artery Disease in Acute Care Settings: Diagnosis and Management of Common…](https://doi.org/10.1161/cir.0000000000001479) (2026)
- <sub>`cardio-233`, checked by an AI acting as a specialist</sub>

**Go back to the catheter lab for new chest pain in the hours after a stent?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Immediate repeat angiogram / Serial ECG and troponin / Bedside echocardiogram first
- *It depends on:* ECG change from after the procedure, blood pressure, missed antiplatelet doses, stent result, side branch loss, pain character
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/SCAI: coronary artery revascularization; SCAI: catheterization laboratory best practices
- *Documents:* [2021 ACC/AHA/SCAI Guideline for Coronary Artery Revascularization: A Report of the American…](https://doi.org/10.1161/cir.0000000000001038) (2022)
- <sub>`cardio-062`, checked by an AI acting as a specialist</sub>

**Is low blood pressure after a coronary procedure from hidden bleeding, tamponade or a closed artery?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Bedside echocardiogram / CT for internal bleeding / Return to catheter lab / Treat as vagal reaction
- *It depends on:* access site, back or groin pain, hemoglobin trend, neck veins, bedside echo, ECG change
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCAI: catheterization laboratory best practices; ACC/AHA/SCAI: coronary artery revascularization
- *Documents:* [Peripheral Artery Disease in Acute Care Settings: Diagnosis and Management of Common…](https://doi.org/10.1161/cir.0000000000001479) (2026)
- <sub>`cardio-063`, checked by an AI acting as a specialist</sub>

**Is bleeding after this stent procedure likely enough to change the access site or drugs?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Plan wrist access and a lower-bleeding drug plan / Delay a planned case to correct anemia or wash out a drug / Use the usual plan
- *It depends on:* age and sex, body weight, hemoglobin, kidney function, shock or heart attack, blood thinner already taken
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACC: NCDR CathPCI bleeding risk model; SCAI: bleeding avoidance
- <sub>`cardio-419`, draft</sub>

**Inject, press, repair or watch a false aneurysm in the groin after a catheter procedure?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ultrasound-guided thrombin injection / Ultrasound-guided compression / Surgical repair / Watch with repeat scan
- *It depends on:* size, neck width and length, growth or skin threat, infection, leg nerve or blood flow problem, anticoagulant need
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: peripheral artery disease in acute care
- *Documents:* [Peripheral Artery Disease in Acute Care Settings: Diagnosis and Management of Common…](https://doi.org/10.1161/cir.0000000000001479) (2026)
- <sub>`cardio-234`, checked by an AI acting as a specialist</sub>

**Seal a torn coronary artery in the lab with a balloon, covered stent, coil or surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Long balloon inflation / Covered stent / Coil or fat plug for a small branch / Emergency surgery
- *It depends on:* size of leak, tamponade, site and branch loss, wire or stent cause, heparin on board, surgeon on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCAI: catheterization laboratory best practices
- <sub>`cardio-235`, checked by an AI acting as a specialist</sub>

**Delay coronary angiography because of poor kidney function, or go ahead with precautions?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Proceed with minimal contrast and fluids / Delay and optimize / Choose noninvasive test
- *It depends on:* urgency, eGFR, recent contrast, volume status, diabetes, chance the result changes treatment
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACC/AHA/SCAI: coronary artery revascularization; ACR: contrast media
- *Documents:* [2021 ACC/AHA/SCAI Guideline for Coronary Artery Revascularization: A Report of the American…](https://doi.org/10.1161/cir.0000000000001038) (2022)
- <sub>`cardio-064`, checked by an AI acting as a specialist</sub>

**Stop a long stent procedure now and finish another day?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Finish the key artery then stop and stage the rest / Stop now and plan another session / Continue to completion
- *It depends on:* radiation dose so far, contrast volume, kidney function, blood pressure and pain, territory still at risk, patient's tolerance of lying still
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCAI: radiation safety; ACC/AHA/SCAI: coronary revascularization
- <sub>`cardio-420`, draft</sub>

</details>

<details>
<summary><b>Coronary procedure recovery</b> (4)</summary>

**Send home the same day after a planned stent, or keep overnight?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home today with a next-day call / Extend watching by a few hours and decide / Keep overnight
- *It depends on:* artery access site, procedure complications, kidney function, other illness, home support and distance, antiplatelet drugs in hand
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCAI: length of stay after stenting
- <sub>`cardio-415`, draft</sub>

**Pull the groin sheath now, or wait for the clotting time to fall?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Pull now with hand pressure / Wait and recheck the clotting time / Close with a device in the lab
- *It depends on:* last blood thinner dose and time, clotting time result, blood pressure, sheath size, back pain or need to move, closure device used
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCAI: vascular access and closure; AACN: sheath removal
- <sub>`cardio-416`, draft</sub>

**Start loosening the wrist band now, or keep it tight longer?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start releasing air in steps / Refill to the lowest pressure that stops oozing and retry later / Call the procedure doctor for swelling or a pale hand
- *It depends on:* time since the sheath came out, blood thinners given, oozing when loosened, hand color and finger oxygen trace, swelling or pain
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCAI: radial access best practices
- <sub>`cardio-417`, draft</sub>

**Let the patient sit up and walk yet after a groin-access heart procedure?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Walk now with a nurse / Raise the head only and recheck / Keep flat and examine the groin
- *It depends on:* time since pressure or device, sheath size, artery or vein puncture, ooze or lump, blood thinner still running, back pain or urge to pass urine
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCAI: vascular access and closure; Local policy
- <sub>`cardio-418`, draft</sub>

</details>

<details>
<summary><b>Dilated cardiomyopathy</b> (8)</summary>

**Start heart drugs in a boy with Duchenne before ejection fraction falls?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* ACE inhibitor now / ACE inhibitor plus mineralocorticoid blocker / Wait for scar or falling function
- *It depends on:* age, MRI scar or strain change, blood pressure, resting heart rate, kidney test that ignores muscle mass, potassium
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: cardiac care in neuromuscular disease; CDC: Duchenne muscular dystrophy care
- *Documents:* [Cardiac treatment for Duchenne muscular dystrophy: consensus recommendations from the ACTION…](https://doi.org/10.1017/s1047951125000587) (2025); [Diagnosis and management of Duchenne muscular dystrophy, part 2: respiratory, cardiac, bone…](https://doi.org/10.1016/s1474-4422%2818%2930025-5) (2018)
- *Also faced in:* [Neurology and stroke](neurology-and-stroke.md)
- <sub>`cardio-236`, checked by an AI acting as a specialist</sub>

**Send a gene panel in dilated cardiomyopathy when an acquired cause is also present?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Gene panel with counseling / Family echo screening only / No genetic testing
- *It depends on:* family history, age at onset, conduction disease, alcohol or chemotherapy exposure, MRI scar pattern, children or siblings at risk
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* HFSA: genetic evaluation of cardiomyopathy; AHA: genetic testing for inherited cardiovascular disease
- <sub>`cardio-065`, checked by an AI acting as a specialist</sub>

**Test for Chagas disease in unexplained heart muscle disease or heart block?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Two different antibody tests / Test and refer for antiparasitic treatment review / No test
- *It depends on:* birth or long stay in Latin America, mother's origin, bundle branch block, apical aneurysm, stroke, planned immune suppression
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: Chagas cardiomyopathy; CDC: Chagas disease
- *Documents:* [Chagas Cardiomyopathy: An Update of Current Clinical Knowledge and Management: A Scientific…](https://doi.org/10.1161/cir.0000000000000599) (2018)
- <sub>`cardio-237`, checked by an AI acting as a specialist</sub>

**Treat heavy trabeculation of the left ventricle as disease or as a normal variant?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Reassure with one repeat echo / MRI and family work-up / Treat as cardiomyopathy and consider anticoagulant
- *It depends on:* ejection fraction, MRI scar, athlete or pregnancy, family cardiomyopathy, arrhythmia or stroke, muscle disease signs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: genetic testing for inherited cardiovascular disease; HFSA: genetic evaluation of cardiomyopathy
- <sub>`cardio-238`, checked by an AI acting as a specialist</sub>

**Offer a defibrillator above the usual ejection fraction cutoff when a high-risk gene variant is found?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Offer defibrillator / Rhythm monitoring and MRI at intervals / Electrophysiology study / No device now
- *It depends on:* gene and variant type, ejection fraction, MRI scar, nonsustained ventricular tachycardia, conduction disease, family sudden death
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACC/AHA/HRS: ventricular arrhythmias; HRS: arrhythmogenic cardiomyopathy
- *Documents:* [2019 HRS expert consensus statement on evaluation, risk stratification, and management of…](https://doi.org/10.1016/j.hrthm.2019.05.007) (2019); [2017 AHA/ACC/HRS Guideline for Management of Patients With Ventricular Arrhythmias and the…](https://doi.org/10.1016/j.jacc.2017.10.054) (2018)
- <sub>`cardio-066`, checked by an AI acting as a specialist</sub>

**Restore normal rhythm first when fast atrial fibrillation comes with a new low ejection fraction?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cardiovert and plan ablation / Slow the rate and re-image / Restore rhythm plus full cardiomyopathy work-up
- *It depends on:* average heart rate and duration, congestion or shock, prior ejection fraction, left atrial clot risk, MRI scar, family history
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/ACCP/HRS: atrial fibrillation; ACC/AHA/HFSA: heart failure
- *Documents:* [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024)
- <sub>`cardio-239`, checked by an AI acting as a specialist</sub>

**Refer a person with inherited heart muscle disease for a gene therapy trial?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer for trial screening / Usual care and recheck trials yearly / Transplant or pump assessment first
- *It depends on:* gene result, heart function and arrhythmia, antibodies to the viral carrier, liver function and infection, pregnancy plans, travel and long follow-up, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`cardio-397`, draft</sub>

**Keep screening a relative of someone with dilated cardiomyopathy after a normal first echo?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat ECG and echo at intervals / Targeted gene test, then decide / Stop screening
- *It depends on:* gene result in affected relative, relative's own gene result, age, number of affected relatives, conduction disease or arrhythmia, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HFSA: genetic evaluation of cardiomyopathy; AHA: genetic testing for inherited cardiovascular disease
- <sub>`cardio-240`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Durable heart pump</b> (5)</summary>

**Is a low-flow pump alarm dehydration, bleeding, high blood pressure, right heart failure or clot?**

- *When:* Triage · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Cautious fluids, and blood if bleeding / Lower the blood pressure / Treat right heart failure or arrhythmia / Urgent echo, CT and pump team call for clot, tamponade or cannula problem
- *It depends on:* mean blood pressure, pump power and pulsatility trend, hemoglobin, INR, hemolysis markers, heart rhythm, echocardiogram
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISHLT: mechanical circulatory support; AHA: resuscitation with mechanical circulatory support
- *Documents:* [The 2023 International Society for Heart and Lung Transplantation Guidelines for Mechanical…](https://doi.org/10.1016/j.healun.2022.12.004) (2023)
- <sub>`cardio-067`, checked by an AI acting as a specialist</sub>

**Which emergency treatment for a sudden stroke in a patient on a heart pump?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Clot removal by catheter / Reverse anticoagulant for a bleed / Continue anticoagulant and observe / Hold anticoagulant, then restart
- *It depends on:* bleed or blocked large artery on CT, time last well, INR, pump clot signs, infection, function before stroke
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: acute ischemic stroke; ISHLT: mechanical circulatory support
- *Documents:* [The 2023 International Society for Heart and Lung Transplantation Guidelines for Mechanical…](https://doi.org/10.1016/j.healun.2022.12.004) (2023); [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline…](https://doi.org/10.1161/str.0000000000000513) (2026)
- <sub>`cardio-241`, checked by an AI acting as a specialist</sub>

**Implant a long-term heart pump or wait for a transplant in end-stage heart failure?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Implant pump / List and wait for transplant / Temporary support as bridge / Palliative care
- *It depends on:* expected waiting time, blood group and antibodies, right heart function, kidney and liver function, caregiver support, patient goals
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ISHLT: mechanical circulatory support; CMS: ventricular assist device coverage
- *Documents:* [The 2023 International Society for Heart and Lung Transplantation Guidelines for Mechanical…](https://doi.org/10.1016/j.healun.2022.12.004) (2023); [International Society for Heart and Lung Transplantation Guidelines for the Evaluation and…](https://doi.org/10.1016/j.healun.2024.05.010) (2024)
- *Also faced in:* [Heart, chest and vascular surgery](heart-chest-and-vascular-surgery.md)
- <sub>`cardio-068`, checked by an AI acting as a specialist</sub>

**Adjust speed, close or replace a leaking aortic valve on a heart pump?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lower blood pressure and adjust speed / Catheter valve treatment / Surgical valve closure or replacement / Prioritize transplant
- *It depends on:* leak severity on echo, valve opening, right heart function, blood pressure, transplant timing, surgical risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISHLT: mechanical circulatory support
- *Documents:* [The 2023 International Society for Heart and Lung Transplantation Guidelines for Mechanical…](https://doi.org/10.1016/j.healun.2022.12.004) (2023)
- <sub>`cardio-242`, checked by an AI acting as a specialist</sub>

**Give antibiotics alone or operate for an infected heart pump driveline?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Oral or intravenous antibiotics / Surgical cleaning and driveline move / Pump exchange or upgrade transplant priority / Long-term suppression
- *It depends on:* depth on CT or PET, blood cultures, organism, pus or abscess, transplant eligibility, earlier relapse
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISHLT: mechanical circulatory support; ISHLT: device infection definitions
- *Documents:* [The 2023 International Society for Heart and Lung Transplantation Guidelines for Mechanical…](https://doi.org/10.1016/j.healun.2022.12.004) (2023); [ISHLT 2024 Infection Definitions for Durable and Acute Mechanical Circulatory Support Devices](https://ishlt.org/list-pages/standards-guidelines) (2024)
- <sub>`cardio-243`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>ECG reading</b> (3)</summary>

**Which unread ECG in the queue should the cardiologist open first?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Open now and phone the care team / Open within the hour / Leave in time order
- *It depends on:* computer alert, patient's symptoms, care area it came from, change from the last tracing, hours waiting, whether a bedside doctor has signed it
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ACC/HRS: ECG standardization and interpretation
- <sub>`cardio-402`, draft</sub>

**Confirm or override the computer reading when an ECG suggests an arrhythmia?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Accept reading / Override reading / Repeat ECG / Longer monitoring
- *It depends on:* ECG tracing, computer reading, pulse, symptoms, past ECG
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACC/AHA: Atrial fibrillation
- *Documents:* [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024)
- <sub>`cardio-005`, checked by an AI acting as a specialist</sub>

**Is this odd ECG caused by swapped leads and worth repeating before anyone acts?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Repeat at once with lead positions checked / Accept the tracing and read it / Treat the patient as high risk while the repeat is done
- *It depends on:* lead I and aVR pattern, match with earlier ECGs, R wave progression, symptoms, chest shape or dextrocardia
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ACC/HRS: ECG standardization and interpretation
- <sub>`cardio-403`, draft</sub>

</details>

<details>
<summary><b>Echocardiogram access</b> (1)</summary>

**Which waiting inpatient should the sonographer scan first today?**

- *When:* Choose tests · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Scan now at the bedside / Scan today in risk order / Move to an outpatient slot after discharge / Ask the team whether it is still needed
- *It depends on:* low blood pressure or shock, suspected tamponade or valve failure, result needed for surgery or discharge, recent echo on file, isolation or travel limits
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASE: echocardiography laboratory standards; ACC/ASE: appropriate use of echocardiography
- <sub>`cardio-430`, draft</sub>

</details>

<details>
<summary><b>Echocardiogram reading</b> (3)</summary>

**Inject ultrasound contrast, repeat the views or accept a poor-quality echo?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Give contrast now / Change position or sonographer and repeat / Report with limits stated / Move to another heart scan
- *It depends on:* wall segments not seen, question being asked, suspected clot, past reaction to the agent, body shape or ventilator, other imaging on file
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASE: ultrasound enhancing agents
- <sub>`cardio-431`, draft</sub>

**Sedate a toddler for an echo, or try play and timing first?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Try feeding, video and a quiet slot first / Sedate with trained monitoring / Combine with a planned anesthetic / Do a short focused study
- *It depends on:* age and temperament, question to answer, airway or lung pressure risk, other anesthetic already planned, failed attempts
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASE: pediatric echocardiography; AAP: sedation of children
- <sub>`cardio-432`, draft</sub>

**Accept the automated ejection fraction on this echocardiogram, or measure it again?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Accept measurement / Repeat with contrast / Send for MRI
- *It depends on:* echo video loops, image quality, rhythm, earlier ejection fraction, whether a device or drug choice depends on the number
- *AI:* ● recommends. Today: authorized product, such as Ultromics EchoGo Core
- *Guidance to check:* ASE: Chamber quantification
- <sub>`cardio-140`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Endocarditis</b> (6)</summary>

**Give antibiotics before this dental procedure to prevent endocarditis?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give antibiotic / No antibiotic / Clarify cardiac history first
- *It depends on:* prosthetic valve, previous endocarditis, congenital heart defect type, type of dental work, penicillin allergy
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AHA: prevention of viridans streptococcal endocarditis
- *Documents:* [Prevention of Viridans Group Streptococcal Infective Endocarditis: A Scientific Statement From…](https://doi.org/10.1161/cir.0000000000000969) (2021); [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021)
- <sub>`cardio-069`, checked by an AI acting as a specialist</sub>

**Go on to transesophageal echocardiogram when the transthoracic study is negative?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Transesophageal now / Repeat transthoracic in days / Cardiac CT or PET / No further imaging
- *It depends on:* organism, number of positive cultures, prosthetic valve or device, new murmur, embolic signs, image quality
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AHA: infective endocarditis; ACC/AHA: valvular heart disease
- *Documents:* [Infective Endocarditis: Diagnosis, Antibiotic Therapy, and Management: A Scientific Statement…](https://doi.org/10.1161/cir.0000000000001466) (2026)
- <sub>`cardio-070`, checked by an AI acting as a specialist</sub>

**Scan the brain before valve surgery in endocarditis when there are no stroke signs?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* brain MRI with vessel images / CT with CT angiography / go to surgery without a scan
- *It depends on:* vegetation size, organism, headache, urgency of surgery, planned anticoagulation, platelet count, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: infective endocarditis; STS: surgical treatment of infective endocarditis
- *Documents:* [Infective Endocarditis: Diagnosis, Antibiotic Therapy, and Management: A Scientific Statement…](https://doi.org/10.1161/cir.0000000000001466) (2026)
- <sub>`cardio-244`, checked by an AI acting as a specialist</sub>

**Refer for early valve surgery during antibiotic treatment of endocarditis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Urgent surgical referral / Continue antibiotics with repeat imaging / Transfer to endocarditis team / Catheter suction of right-sided vegetation
- *It depends on:* heart failure, abscess or heart block, left or right side, vegetation size, emboli or stroke, organism, persistent positive cultures
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AHA: infective endocarditis; ACC/AHA: valvular heart disease
- *Documents:* [Infective Endocarditis: Diagnosis, Antibiotic Therapy, and Management: A Scientific Statement…](https://doi.org/10.1161/cir.0000000000001466) (2026)
- *Also faced in:* [Infectious disease](infectious-disease.md)
- <sub>`cardio-071`, checked by an AI acting as a specialist</sub>

**Repeat transesophageal echo now when endocarditis patients keep fever or develop heart block?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* urgent transesophageal echo and surgical call / add cardiac CT for abscess / daily ECG and look for another source
- *It depends on:* new long PR interval, days of fever on treatment, repeat cultures, valve or root site, new murmur or heart failure, drug fever clues
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: infective endocarditis
- *Documents:* [Infective Endocarditis: Diagnosis, Antibiotic Therapy, and Management: A Scientific Statement…](https://doi.org/10.1161/cir.0000000000001466) (2026)
- <sub>`cardio-245`, checked by an AI acting as a specialist</sub>

**Stop or keep anticoagulation when endocarditis causes a stroke in a mechanical valve patient?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop all anticoagulation for a set period and rescan / change to intravenous heparin / continue with daily checks
- *It depends on:* bleeding on brain scan, stroke size, vegetation size, valve position, organism, planned surgery date
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: infective endocarditis
- *Documents:* [Infective Endocarditis: Diagnosis, Antibiotic Therapy, and Management: A Scientific Statement…](https://doi.org/10.1161/cir.0000000000001466) (2026)
- *Also faced in:* [Infectious disease](infectious-disease.md)
- <sub>`cardio-246`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Fainting</b> (8)</summary>

**Stop sport and test the heart after a child or athlete faints during exertion?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop sport and do ECG, echocardiogram and exercise test / Admit for urgent cardiology review / Allow sport after a clear reflex faint once effort ended
- *It depends on:* faint during or just after effort, warning symptoms, injury, family sudden death, resting ECG, murmur
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ACC: competitive athletes with cardiovascular abnormalities; ACC/AHA/HRS: syncope
- *Documents:* [Clinical Considerations for Competitive Sports Participation for Athletes With Cardiovascular…](https://doi.org/10.1016/j.jacc.2024.12.025) (2025); [2017 ACC/AHA/HRS Guideline for the Evaluation and Management of Patients With Syncope:…](https://doi.org/10.1161/cir.0000000000000498) (2017)
- <sub>`cardio-248`, checked by an AI acting as a specialist</sub>

**Order a tilt test when repeated faints or possible seizures remain unexplained?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Tilt test / Tilt test with video brain wave recording / Implanted loop recorder / Treat as reflex fainting without the test
- *It depends on:* eyewitness or video account, duration and movements, standing blood pressures, injury, anxiety or trauma history, past brain wave test
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA/HRS: syncope; HRS: vasovagal syncope
- *Documents:* [2015 heart rhythm society expert consensus statement on the diagnosis and treatment of…](https://doi.org/10.1016/j.hrthm.2015.03.029) (2015); [2017 ACC/AHA/HRS Guideline for the Evaluation and Management of Patients With Syncope:…](https://doi.org/10.1161/cir.0000000000000498) (2017)
- <sub>`cardio-249`, checked by an AI acting as a specialist</sub>

**Test, record or pace after a faint in a person with bundle branch block?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Electrophysiology study / Implanted loop recorder / Pacemaker without more tests / Defibrillator assessment if ejection fraction is low
- *It depends on:* type of block and PR interval, ejection fraction, warning before the faint, injury, neuromuscular or infiltrative disease, frailty
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/HRS: syncope; ACC/AHA/HRS: bradycardia and conduction delay
- *Documents:* [2018 ACC/AHA/HRS Guideline on the Evaluation and Management of Patients With Bradycardia and…](https://doi.org/10.1016/j.jacc.2018.10.044) (2019); [2017 ACC/AHA/HRS Guideline for the Evaluation and Management of Patients With Syncope:…](https://doi.org/10.1161/cir.0000000000000498) (2017)
- <sub>`cardio-250`, checked by an AI acting as a specialist</sub>

**Which heart monitor, and for how long, after an unexplained faint?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Holter for a day or two / Patch or external recorder for weeks / Implanted loop recorder / Hospital telemetry
- *It depends on:* time between faints, injury, heart disease, resting ECG, warning symptoms, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA/HRS: syncope; HRS: vasovagal syncope
- *Documents:* [2015 heart rhythm society expert consensus statement on the diagnosis and treatment of…](https://doi.org/10.1016/j.hrthm.2015.03.029) (2015); [2017 ACC/AHA/HRS Guideline for the Evaluation and Management of Patients With Syncope:…](https://doi.org/10.1161/cir.0000000000000498) (2017)
- <sub>`cardio-251`, checked by an AI acting as a specialist</sub>

**Is a racing pulse on standing postural tachycardia syndrome or another cause?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Start postural tachycardia treatment / Treat the other cause and retest / Order a tilt test / Refer to an autonomic clinic
- *It depends on:* pulse and pressure over ten minutes standing, symptom duration, bed rest or recent infection, anemia and thyroid tests, stimulants or blood pressure drugs, adolescent or adult
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HRS: postural tachycardia syndrome
- *Documents:* [2015 heart rhythm society expert consensus statement on the diagnosis and treatment of…](https://doi.org/10.1016/j.hrthm.2015.03.029) (2015); [Postural orthostatic tachycardia syndrome (POTS) and dysautonomia: International…](https://doi.org/10.1016/j.amjmed.2026.08.012) (2027)
- <sub>`cardio-252`, checked by an AI acting as a specialist</sub>

**Add a drug when reflex faints continue despite fluids, salt and muscle tensing?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Midodrine / Fludrocortisone / Lower or stop blood pressure drugs / No drug, repeat the training
- *It depends on:* blood pressure lying and standing, faints per year, pregnancy potential, heart failure, urinary retention, blood pressure drugs taken
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA/HRS: syncope; HRS: vasovagal syncope
- *Documents:* [2015 heart rhythm society expert consensus statement on the diagnosis and treatment of…](https://doi.org/10.1016/j.hrthm.2015.03.029) (2015)
- <sub>`cardio-253`, checked by an AI acting as a specialist</sub>

**Implant a pacemaker for repeated reflex faints with long recorded pauses?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Dual-chamber pacemaker / More training, fluids and drugs / Nerve ablation in an expert center
- *It depends on:* age, pause recorded during a spontaneous faint, blood pressure fall on tilt test, warning time and injury, failed simple measures, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/HRS: syncope; HRS: vasovagal syncope
- *Documents:* [2015 heart rhythm society expert consensus statement on the diagnosis and treatment of…](https://doi.org/10.1016/j.hrthm.2015.03.029) (2015); [2017 ACC/AHA/HRS Guideline for the Evaluation and Management of Patients With Syncope:…](https://doi.org/10.1161/cir.0000000000000498) (2017); [Correction to: Cardioneuroablation for the treatment of reflex syncope and functional…](https://doi.org/10.1093/europace/euaf023) (2025)
- <sub>`cardio-254`, checked by an AI acting as a specialist</sub>

**Which drug to add when postural tachycardia persists despite fluids, salt and reclined exercise?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Low-dose beta blocker or ivabradine / Midodrine / Fludrocortisone or pyridostigmine / No drug, supervised exercise longer
- *It depends on:* main symptom, blood pressure, asthma, pregnancy potential, sleep and mood, drugs that raise the pulse
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HRS: postural tachycardia syndrome
- *Documents:* [2015 heart rhythm society expert consensus statement on the diagnosis and treatment of…](https://doi.org/10.1016/j.hrthm.2015.03.029) (2015); [Canadian Cardiovascular Society Position Statement on Postural Orthostatic Tachycardia…](https://doi.org/10.1016/j.cjca.2019.12.024) (2020)
- *Also faced in:* [Neurology and stroke](neurology-and-stroke.md)
- <sub>`cardio-255`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Heart failure</b> (36)</summary>

**Look for blocked coronary arteries in newly found reduced ejection fraction?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Invasive angiography / CT coronary angiography / Cardiac MRI first / No ischemic testing
- *It depends on:* chest pain, age, wall motion pattern, kidney function, revascularization candidacy, alternative cause
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA/HFSA: heart failure
- <sub>`cardio-072`, checked by an AI acting as a specialist</sub>

**Order an echocardiogram after an AI-read ECG suggests low ejection fraction in an at-risk adult?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Order echocardiogram / Check natriuretic peptide first / No action
- *It depends on:* algorithm output, prior echocardiogram, cardiotoxic drug exposure, blood pressure, natriuretic peptide, age
- *AI:* ● recommends. Today: authorized product, such as Anumana ECG-AI LEF
- *Guidance to check:* ACC/AHA/HFSA: heart failure
- <sub>`cardio-073`, checked by an AI acting as a specialist</sub>

**Which cause to look for first when heart failure comes with warm limbs and high heart output?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Blood count, thyroid and thiamine tests / Fistula flow study / Liver imaging for abnormal vessels / Right heart catheterization to confirm high output
- *It depends on:* dialysis fistula and its flow, hemoglobin, thyroid signs, alcohol use or poor nutrition, liver disease or nosebleeds, obesity
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA/HFSA: heart failure
- <sub>`cardio-256`, checked by an AI acting as a specialist</sub>

**Is breathlessness with normal ejection fraction due to heart failure when the natriuretic peptide is low?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Diagnose heart failure / Exercise right heart catheterization / Pursue lung or other cause
- *It depends on:* obesity, atrial fibrillation, filling pressure signs, age, lung disease, exercise test findings
- *AI:* ● recommends. Today: authorized product, such as Ultromics EchoGo Heart Failure
- *Guidance to check:* ACC: heart failure with preserved ejection fraction pathway
- *Documents:* [Management of Heart Failure With Preserved Ejection Fraction: 2026 ACC Expert Consensus…](https://doi.org/10.1016/j.jacc.2026.06.018) (2026); [The 2026 American College of Cardiology Expert Consensus Decision Pathway for Heart Failure…](https://doi.org/10.1053/j.jvca.2026.08.160) (2027)
- <sub>`cardio-074`, checked by an AI acting as a specialist</sub>

**Refer now for advanced therapy such as heart pump or transplant evaluation?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer now / Optimize and recheck in weeks / Palliative care referral
- *It depends on:* repeated admissions, inotrope need, falling blood pressure, worsening kidney function, drug intolerance, frailty
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACC/AHA/HFSA: heart failure; ISHLT: heart transplant candidacy
- *Documents:* [International Society for Heart and Lung Transplantation Guidelines for the Evaluation and…](https://doi.org/10.1016/j.healun.2024.05.010) (2024)
- <sub>`cardio-075`, checked by an AI acting as a specialist</sub>

**Add palliative care now because death within a year looks likely in heart failure?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add palliative care alongside heart treatment / Check for a fixable cause or advanced therapy first / Usual care with review at a set date / Refer to hospice
- *It depends on:* admissions in the past year, symptom class, kidney function and sodium, drugs no longer tolerated, frailty, pump or transplant eligibility, patient goals
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* HFSA: palliative care in heart failure; AHA: palliative care and advanced cardiovascular disease
- *Documents:* [Integration of Palliative Care into Heart Failure Care: Consensus-Based Recommendations from…](https://doi.org/10.1016/j.cardfail.2024.10.435) (2025); [Palliative Care and Advanced Cardiovascular Disease in Adults: Not Just End-of-Life Care: A…](https://doi.org/10.1161/cir.0000000000001323) (2025); [Palliative Care in Heart Failure: Challenging Prognostication](https://doi.org/10.7759/cureus.18301) (2021)
- <sub>`cardio-379`, draft</sub>

**Add an SGLT2 inhibitor in heart failure with preserved ejection fraction?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add now / Defer until stable / Do not add
- *It depends on:* eGFR, type 1 diabetes, ketoacidosis history, genital infection history, volume status, frailty
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC: heart failure with preserved ejection fraction pathway; ACC/AHA/HFSA: heart failure
- *Documents:* [Management of Heart Failure With Preserved Ejection Fraction: 2026 ACC Expert Consensus…](https://doi.org/10.1016/j.jacc.2026.06.018) (2026); [The 2026 American College of Cardiology Expert Consensus Decision Pathway for Heart Failure…](https://doi.org/10.1053/j.jvca.2026.08.160) (2027)
- <sub>`cardio-006`, checked by an AI acting as a specialist</sub>

**Add finerenone, spironolactone or neither when ejection fraction is mildly reduced or preserved?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Finerenone / Spironolactone / Neither for now
- *It depends on:* potassium, eGFR, blood pressure, diabetes with kidney disease, interacting antifungal or antibiotic, breast symptoms, cost and coverage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: finerenone labeling; ACC: heart failure with preserved ejection fraction pathway
- *Documents:* [Management of Heart Failure With Preserved Ejection Fraction: 2026 ACC Expert Consensus…](https://doi.org/10.1016/j.jacc.2026.06.018) (2026); [The 2026 American College of Cardiology Expert Consensus Decision Pathway for Heart Failure…](https://doi.org/10.1053/j.jvca.2026.08.160) (2027)
- <sub>`cardio-081`, checked by an AI acting as a specialist</sub>

**Add hydralazine with a nitrate in reduced ejection fraction?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add combination / Raise existing drug doses first / Do not add
- *It depends on:* self-identified African American patient, symptoms on core drugs, kidney intolerance of other drugs, blood pressure, erectile or lung pressure drug use, headache or lupus history, pill burden
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/HFSA: heart failure; FDA: isosorbide dinitrate-hydralazine labeling
- <sub>`cardio-007`, checked by an AI acting as a specialist</sub>

**Add sacubitril-valsartan or a beta blocker when ejection fraction is only slightly low?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Sacubitril-valsartan / Beta blocker / Both, added in steps / SGLT2 inhibitor and mineralocorticoid blocker only
- *It depends on:* exact ejection fraction, earlier lower value, sex, blood pressure, prior heart attack or atrial fibrillation, drugs already taken
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC: heart failure with preserved ejection fraction pathway; CCS: heart failure
- *Documents:* [Management of Heart Failure With Preserved Ejection Fraction: 2026 ACC Expert Consensus…](https://doi.org/10.1016/j.jacc.2026.06.018) (2026); [The 2026 American College of Cardiology Expert Consensus Decision Pathway for Heart Failure…](https://doi.org/10.1053/j.jvca.2026.08.160) (2027)
- <sub>`cardio-257`, checked by an AI acting as a specialist</sub>

**Add vericiguat, ivabradine or digoxin when heart failure worsens despite the core drugs?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vericiguat / Ivabradine / Digoxin / Refer to advanced heart failure clinic instead
- *It depends on:* heart rate and rhythm, recent admission, blood pressure, eGFR, natriuretic peptide, pregnancy potential
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC: heart failure with reduced ejection fraction pathway; ACC/AHA/HFSA: heart failure
- <sub>`cardio-079`, checked by an AI acting as a specialist</sub>

**Give intravenous iron in reduced ejection fraction with iron deficiency but no anemia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Intravenous iron / Look for bleeding source first / Recheck iron tests later
- *It depends on:* ferritin, transferrin saturation, ejection fraction, recent admission, symptoms, phosphate or infusion reaction history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA/HFSA: heart failure; FDA: ferric carboxymaltose labeling
- <sub>`cardio-080`, checked by an AI acting as a specialist</sub>

**Give stronger diuretics in clinic or at home instead of admitting for fluid overload?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Intravenous diuretic in clinic or at home / Under-the-skin furosemide at home / Raise oral dose with early review / Admit
- *It depends on:* oxygen level and breathing effort, blood pressure, kidney function and potassium, response to oral diuretic, new trigger such as rhythm change, home support
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/HFSA: heart failure; FDA: subcutaneous furosemide labeling
- <sub>`cardio-258`, checked by an AI acting as a specialist</sub>

**Implant a lung artery pressure sensor to guide heart failure care at home?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Implant sensor / Structured phone or weight monitoring / Usual visits
- *It depends on:* admission or natriuretic peptide in past year, symptom class, body size, kidney function, ability to take antiplatelet drug, clinic staff to act on readings
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CMS: implantable pulmonary artery pressure sensor coverage; ACC/AHA/HFSA: heart failure
- <sub>`cardio-259`, checked by an AI acting as a specialist</sub>

**Implant a primary prevention defibrillator when ejection fraction stays low after drug therapy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Implant defibrillator / Implant with resynchronization pacing / Extend drug therapy and re-image / Do not implant
- *It depends on:* repeat ejection fraction, months of optimal drugs, cause and time since heart attack, QRS width and pattern, life expectancy, patient goals
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACC/AHA/HRS: ventricular arrhythmias; CMS: implantable defibrillator coverage
- *Documents:* [2017 AHA/ACC/HRS Guideline for Management of Patients With Ventricular Arrhythmias and the…](https://doi.org/10.1016/j.jacc.2017.10.054) (2018)
- <sub>`cardio-077`, checked by an AI acting as a specialist</sub>

**Offer resynchronization pacing when the QRS is only moderately wide or not left bundle branch block?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Resynchronization device / Conduction system pacing / Defibrillator without resynchronization / Continue drugs and re-image
- *It depends on:* QRS duration, bundle branch pattern, ejection fraction on drugs, symptoms, expected pacing need, atrial fibrillation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HRS: cardiac physiologic pacing; ACC/AHA/HFSA: heart failure
- *Documents:* [2023 HRS/APHRS/LAHRS guideline on cardiac physiologic pacing for the avoidance and mitigation…](https://doi.org/10.1016/j.hrthm.2023.03.1538) (2023)
- <sub>`cardio-083`, checked by an AI acting as a specialist</sub>

**Start a home inotrope infusion for comfort when no pump or transplant is planned?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Home infusion with palliative care / Wean and treat symptoms with hospice / Recheck pump or transplant eligibility first
- *It depends on:* failed attempts to wean, patient goals, defibrillator shocks or arrhythmia, caregiver and line care, hospice rules on infusions, life expectancy
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACC/AHA/HFSA: heart failure
- *Documents:* [Integration of Palliative Care into Heart Failure Care: Consensus-Based Recommendations from…](https://doi.org/10.1016/j.cardfail.2024.10.435) (2025); [Palliative Pharmacotherapy for Cardiovascular Disease: A Scientific Statement From the…](https://doi.org/10.1161/hcq.0000000000000131) (2024)
- <sub>`cardio-260`, checked by an AI acting as a specialist</sub>

**Start an incretin weight-loss drug for obesity with preserved ejection fraction heart failure?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start drug with diuretic review / Exercise and diet program first / Bariatric surgery referral / Do not start
- *It depends on:* body mass index, diabetes, frailty and muscle loss, diuretic dose, eye disease, coverage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC: heart failure with preserved ejection fraction pathway; FDA: semaglutide and tirzepatide labeling
- *Documents:* [Management of Heart Failure With Preserved Ejection Fraction: 2026 ACC Expert Consensus…](https://doi.org/10.1016/j.jacc.2026.06.018) (2026); [The 2026 American College of Cardiology Expert Consensus Decision Pathway for Heart Failure…](https://doi.org/10.1053/j.jvca.2026.08.160) (2027)
- <sub>`cardio-082`, checked by an AI acting as a specialist</sub>

**Switch from an ACE inhibitor to sacubitril-valsartan in reduced ejection fraction?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch after washout / Stay on ACE inhibitor / Optimize other drugs first
- *It depends on:* blood pressure, eGFR, potassium, angioedema history, symptoms, cost and coverage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC: heart failure with reduced ejection fraction pathway; ACC/AHA/HFSA: heart failure
- <sub>`cardio-076`, checked by an AI acting as a specialist</sub>

**Which core drug class should start first in new reduced ejection fraction with low-normal blood pressure?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* SGLT2 inhibitor and mineralocorticoid blocker first / Beta blocker first / Low doses of all four together / Sacubitril-valsartan first
- *It depends on:* systolic pressure, heart rate, eGFR, potassium, congestion, diabetes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC: heart failure with reduced ejection fraction pathway; ACC/AHA/HFSA: heart failure
- <sub>`cardio-078`, checked by an AI acting as a specialist</sub>

**Which drug to start first in a child with chronic heart failure and low ejection fraction?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ACE inhibitor / Sacubitril-valsartan / Diuretic first, then add a blocker / Beta blocker added in small steps
- *It depends on:* age and weight, one or two working ventricles, blood pressure, kidney function and potassium, congestion, cause such as prior anthracycline
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISHLT: pediatric heart failure; FDA: sacubitril-valsartan labeling
- *Documents:* [The International Society for Heart and Lung Transplantation Guidelines for the Management of…](https://doi.org/10.1016/j.healun.2025.06.003) (2025); [Advances and unmet needs in pharmacologic therapy for pediatric heart failure: Insights from…](https://doi.org/10.4103/apc.apc_85_26) (2026)
- <sub>`cardio-261`, checked by an AI acting as a specialist</sub>

**Which drug to start for reduced ejection fraction when eGFR is below 20 or on dialysis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Beta blocker / Hydralazine with nitrate / Low-dose renin-angiotensin drug with potassium checks / No new drug, adjust fluid removal
- *It depends on:* dialysis and remaining urine output, potassium, blood pressure drops on dialysis, heart rate, drugs already taken, nephrology view
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/HFSA: heart failure
- <sub>`cardio-262`, checked by an AI acting as a specialist</sub>

**Which step to take for low sodium in a patient admitted with congested heart failure?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Loop diuretic with fluid limit / Stop thiazide and correct potassium / Concentrated saline with loop diuretic / Short course of vasopressin blocker
- *It depends on:* sodium level and speed of fall, confusion or seizure, volume status, thiazide use, urine sodium, liver disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/HFSA: heart failure; FDA: tolvaptan labeling
- <sub>`cardio-263`, checked by an AI acting as a specialist</sub>

**Continue, halve or stop the beta blocker on admission with worsening heart failure?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue / Halve dose / Stop until stable
- *It depends on:* cool limbs, systolic pressure, heart rate, recent dose increase, inotrope need, heart block
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC: hospitalized heart failure pathway; ACC/AHA/HFSA: heart failure
- *Documents:* [2024 ACC Expert Consensus Decision Pathway on Clinical Assessment, Management, and Trajectory…](https://doi.org/10.1016/j.jacc.2024.06.002) (2024)
- <sub>`cardio-085`, checked by an AI acting as a specialist</sub>

**Escalate diuretics or change strategy when congestion persists after the first intravenous dose?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Raise loop diuretic dose / Add thiazide-type drug or acetazolamide / Assess for low output / Ultrafiltration
- *It depends on:* urine output, urine sodium, creatinine trend, blood pressure, home diuretic dose, lung and neck vein signs
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACC: hospitalized heart failure pathway; ACC/AHA/HFSA: heart failure
- *Documents:* [2024 ACC Expert Consensus Decision Pathway on Clinical Assessment, Management, and Trajectory…](https://doi.org/10.1016/j.jacc.2024.06.002) (2024)
- <sub>`cardio-008`, checked by an AI acting as a specialist</sub>

**Which drug to cut first when a heart failure patient is dizzy with low blood pressure?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop non-heart failure blood pressure drugs / Lower diuretic / Lower or space core drugs / Assess for advanced disease
- *It depends on:* standing blood pressure, congestion, diuretic dose, non-heart blood pressure drugs, eGFR, low output signs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC: heart failure with reduced ejection fraction pathway; ACC/AHA/HFSA: heart failure
- <sub>`cardio-084`, checked by an AI acting as a specialist</sub>

**Change diuretics when an implanted sensor or device alert shows rising congestion?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Raise diuretic dose / Call patient and recheck / Clinic visit / No change
- *It depends on:* pressure or impedance trend, weight, symptoms, kidney function, current diuretic dose
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACC/AHA/HFSA: heart failure
- <sub>`cardio-009`, checked by an AI acting as a specialist</sub>

**Hold the ACE inhibitor or spironolactone when creatinine or potassium rises after starting it?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue and recheck / Reduce dose / Stop and treat / Add potassium binder
- *It depends on:* size of rise, baseline eGFR, volume status, potassium value, interacting drugs, blood pressure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA/HFSA: heart failure; ACC: heart failure with reduced ejection fraction pathway
- <sub>`cardio-086`, checked by an AI acting as a specialist</sub>

**Stop any heart failure drugs once ejection fraction has recovered to normal?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue all / Supervised stepwise withdrawal / Stop only the poorly tolerated drug
- *It depends on:* cause, time since recovery, gene result, natriuretic peptide, drug side effects, pregnancy plans
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/HFSA: heart failure; ACC: heart failure with reduced ejection fraction pathway
- <sub>`cardio-088`, checked by an AI acting as a specialist</sub>

**Which fix when heart failure does not improve after resynchronization pacing?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reprogram timing and raise the paced share / Treat atrial fibrillation or extra beats / Move the lead or add conduction system pacing / Refer for advanced therapy
- *It depends on:* share of beats paced, lead position on X-ray, paced QRS width, atrial fibrillation or extra beats, drug doses, valve leak or ischemia, scar on MRI
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HRS: cardiac physiologic pacing; ACC/AHA/HFSA: heart failure
- *Documents:* [2023 HRS/APHRS/LAHRS guideline on cardiac physiologic pacing for the avoidance and mitigation…](https://doi.org/10.1016/j.hrthm.2023.03.1538) (2023)
- <sub>`cardio-392`, draft</sub>

**Check potassium and kidney function daily, twice daily or less often during intravenous diuresis?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Once a day / Twice a day while doses are rising / Every other day once stable
- *It depends on:* urine output, diuretic dose and combination, starting potassium and kidney function, rhythm problems, other drugs that raise potassium
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC: patients hospitalized with heart failure; HFSA: heart failure care
- <sub>`cardio-422`, draft</sub>

**Change from intravenous to oral diuretic today?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Switch now and watch before discharge / Give one more day by vein / Switch and go home today with an early check
- *It depends on:* weight against dry weight, swelling and neck veins, urine output, kidney function trend, oxygen need, home diuretic dose
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC: patients hospitalized with heart failure
- *Documents:* [2024 ACC Expert Consensus Decision Pathway on Clinical Assessment, Management, and Trajectory…](https://doi.org/10.1016/j.jacc.2024.06.002) (2024)
- <sub>`cardio-423`, draft</sub>

**Raise the next heart failure drug dose this week, or wait longer?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Raise one drug now with early blood tests / Wait and recheck at the next visit / Change a different drug first
- *It depends on:* blood pressure and dizziness, heart rate, potassium and kidney function, congestion, time since last change, access to blood tests
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC: heart failure with reduced ejection fraction treatment; HFSA: drug titration
- <sub>`cardio-426`, draft</sub>

**Is this heart failure patient ready to go home, and how soon should they be seen?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Discharge with visit within a week / Stay longer / Home health or remote monitoring
- *It depends on:* residual congestion, weight trend, kidney function, drugs started, home support, prior admissions
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACC/AHA/HFSA: heart failure; ACC: hospitalized heart failure pathway
- *Documents:* [2024 ACC Expert Consensus Decision Pathway on Clinical Assessment, Management, and Trajectory…](https://doi.org/10.1016/j.jacc.2024.06.002) (2024)
- <sub>`cardio-089`, checked by an AI acting as a specialist</sub>

**Restart heart failure drugs stopped on admission before the patient goes home?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Restart together at lower doses / Restart one at a time before discharge / Leave off with a named person and date to restart
- *It depends on:* reason each was stopped, blood pressure now, potassium and kidney trend, congestion cleared, visit booked within days
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC: patients hospitalized with heart failure
- *Documents:* [2024 ACC Expert Consensus Decision Pathway on Clinical Assessment, Management, and Trajectory…](https://doi.org/10.1016/j.jacc.2024.06.002) (2024)
- <sub>`cardio-427`, draft</sub>

**Who books the repeat echo that decides on a defibrillator after months of drug treatment?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Heart failure clinic books it before discharge / Device clinic tracks it on a registry / Primary care books it with a written due date
- *It depends on:* date drugs reached best dose, last ejection fraction, cause of weak heart, clinic that holds the patient, missed visits, interest in a device
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ACC/HRS: ventricular arrhythmias; AHA/ACC/HFSA: heart failure
- <sub>`cardio-438`, draft</sub>

</details>

<details>
<summary><b>Heart failure after discharge</b> (2)</summary>

**Which response when a heart failure patient phones about sudden weight gain?**

- *When:* Hand over and follow up · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Use the agreed extra diuretic plan and call back next day / See in clinic today or tomorrow / Send to emergency care
- *It depends on:* amount and speed of gain, breathlessness lying flat, missed tablets or salty meals, blood pressure and dizziness, last kidney tests, living alone
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HFSA: heart failure self-care; AHA: heart failure
- <sub>`cardio-424`, draft</sub>

**Who gets the limited heart failure nurse visits after discharge?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Visit at home within days / Phone call and early clinic slot / Routine clinic follow-up
- *It depends on:* earlier admissions, kidney function, drug changes still pending, living alone or poor phone access, readmission score, travel distance
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* HFSA: heart failure disease management; CMS: Hospital Readmissions Reduction Program
- <sub>`cardio-425`, draft</sub>

</details>

<details>
<summary><b>Heart rhythm monitoring in hospital</b> (2)</summary>

**Is this burst of wide beats on the ward monitor a real arrhythmia or movement artifact?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* See the patient at once and treat as real until shown otherwise / Get a 12-lead ECG and electrolytes and keep watching / Record as artifact and replace the electrodes after checking the patient
- *It depends on:* patient awake and well, pulse trace during the burst, normal beats marching through, more than one lead, tremor or toothbrushing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: hospital ECG monitoring practice standards; AACN: alarm management
- <sub>`cardio-406`, draft</sub>

**Take this ward patient off heart monitoring today?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop monitoring now / Continue for a set number of hours then review / Continue until the trigger is treated
- *It depends on:* reason it was started, hours without an event, electrolytes, new rhythm drug or dose change, device status, planned procedures
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: hospital ECG monitoring practice standards
- *Documents:* [Update to Practice Standards for Electrocardiographic Monitoring in Hospital Settings: A…](https://doi.org/10.1161/cir.0000000000000527) (2017)
- <sub>`cardio-405`, draft</sub>

</details>

<details>
<summary><b>Heart scan findings outside the heart</b> (1)</summary>

**Who follows up a lung nodule seen on a heart CT?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Heart clinic orders the follow-up scan and tells the patient / Named lung nodule clinic takes over / Primary care takes over after confirmed acceptance
- *It depends on:* nodule size and type, smoking history, who ordered the scan, whether the patient was told, lung nodule clinic available, old chest scans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: incidental findings on thoracic CT; SCCT: coronary CT reporting
- <sub>`cardio-437`, draft</sub>

</details>

<details>
<summary><b>Heart transplant</b> (4)</summary>

**Admit a heart transplant recipient who calls with fever tonight?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency department and admit / Same-day transplant clinic with cultures / Home with call back tomorrow for minor illness
- *It depends on:* temperature and vital signs, months since transplant, recent rejection treatment, new breathlessness or palpitations, drug levels and missed doses, exposure history
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISHLT: care of heart transplant recipients; AST: infection in transplant recipients
- *Documents:* [ISHLT Guidelines for the Care of Heart Transplant Recipients](https://www.ishlt.org/education-and-publications/standards-guidelines-detail/ishlt-guidelines-for-the-care-of-heart-transplant-recipients) (2022)
- <sub>`cardio-264`, checked by an AI acting as a specialist</sub>

**Treat for antibody rejection when ejection fraction falls but the biopsy shows no cell rejection?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Steroids now, add antibody treatment / Repeat biopsy with antibody stains first / Coronary imaging first / Pump support while treating
- *It depends on:* shock, donor-specific antibodies, antibody stains on biopsy, missed doses and drug levels, donor artery disease, time since transplant
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISHLT: care of heart transplant recipients; AHA: antibody-mediated rejection in heart transplant
- *Documents:* [ISHLT Guidelines for the Care of Heart Transplant Recipients](https://www.ishlt.org/education-and-publications/standards-guidelines-detail/ishlt-guidelines-for-the-care-of-heart-transplant-recipients) (2022)
- <sub>`cardio-265`, checked by an AI acting as a specialist</sub>

**Biopsy the heart or rely on blood tests to look for rejection after transplant?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Heart biopsy / Gene expression and donor DNA blood tests / Echocardiogram and repeat testing
- *It depends on:* time since transplant, prior rejection, new symptoms or ejection fraction fall, donor-specific antibodies, immunosuppressant levels, blood test result
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ISHLT: care of heart transplant recipients
- *Documents:* [ISHLT Guidelines for the Care of Heart Transplant Recipients](https://www.ishlt.org/education-and-publications/standards-guidelines-detail/ishlt-guidelines-for-the-care-of-heart-transplant-recipients) (2022)
- <sub>`cardio-141`, checked by an AI acting as a specialist</sub>

**Switch to sirolimus or everolimus when donor artery disease appears after heart transplant?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch or add the drug / Keep drugs and control risk factors / Stent a tight narrowing / Assess for retransplant
- *It depends on:* severity on angiogram or artery-wall imaging, time since transplant, kidney function and urine protein, wound or planned surgery, rejection history, triglycerides
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISHLT: care of heart transplant recipients
- *Documents:* [ISHLT Guidelines for the Care of Heart Transplant Recipients](https://www.ishlt.org/education-and-publications/standards-guidelines-detail/ishlt-guidelines-for-the-care-of-heart-transplant-recipients) (2022)
- <sub>`cardio-266`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Heart tumors and clots</b> (4)</summary>

**Which test next to tell a heart mass from a clot, tumor or infection?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* cardiac MRI / transesophageal echo / anticoagulate and re-image / PET or biopsy
- *It depends on:* site and movement, atrial fibrillation or weak wall beneath, fever and cultures, known cancer, central line, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: left ventricular thrombus; ASE: cardiac sources of embolism
- *Documents:* [Management of Patients at Risk for and With Left Ventricular Thrombus: A Scientific Statement…](https://doi.org/10.1161/cir.0000000000001092) (2022)
- <sub>`cardio-267`, checked by an AI acting as a specialist</sub>

**How to treat a moving clot in the right heart with lung clots?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* surgical removal / clot-dissolving drug / catheter suction / heparin with intensive monitoring
- *It depends on:* blood pressure and oxygen, right heart strain, clot stuck across a heart hole, bleeding risk, recent surgery, pregnancy, local expertise
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ACC: acute pulmonary embolism
- *Documents:* [2026 AHA/ACC/ACCP/ACEP/CHEST/SCAI/SHM/SIR/SVM/SVN Guideline for the Evaluation and Management…](https://doi.org/10.1016/j.jacc.2025.11.005) (2026); [Intervention in Acute Pulmonary Embolism: A Comparison of the 2026 AHA/ACC and 2019 ESC…](https://doi.org/10.1016/j.jacadv.2026.102957) (2026)
- *Also faced in:* [Pulmonology and sleep](pulmonology-and-sleep.md)
- <sub>`cardio-268`, checked by an AI acting as a specialist</sub>

**Remove a left atrial myxoma at once, or delay after a stroke?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* surgery this admission / delay after a large or bleeding stroke / no surgery and comfort care
- *It depends on:* size and movement, blocked mitral flow, fainting, stroke size and bleeding, coronary disease, surgical risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: secondary stroke prevention; ASE: cardiac sources of embolism
- <sub>`cardio-269`, checked by an AI acting as a specialist</sub>

**Remove a small papillary fibroelastoma or follow it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* surgical removal sparing the valve / antiplatelet drug and repeat echo / follow with echo only
- *It depends on:* stroke or embolus, left or right side, size and movement, surgical risk, other planned heart surgery, clot or infection excluded
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: secondary stroke prevention; ASE: cardiac sources of embolism
- <sub>`cardio-270`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>High blood pressure</b> (7)</summary>

**Look for a narrowed aorta in a child or young adult with high blood pressure?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Echocardiogram first / CT or MR angiography / Usual work-up only
- *It depends on:* arm to leg pressure difference, delayed leg pulse, murmur, bicuspid valve, Turner syndrome, headaches or leg cramps
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: adult congenital heart disease; AAP: high blood pressure in children
- *Documents:* [2025 ACC/AHA/HRS/ISACHD/SCAI Guideline for the Management of Adults With Congenital Heart…](https://doi.org/10.1161/cir.0000000000001402) (2026)
- <sub>`cardio-271`, checked by an AI acting as a specialist</sub>

**Scan the kidney arteries in high blood pressure that is hard to control?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Duplex ultrasound / CT angiography / MR angiography / No scan, keep treating with drugs
- *It depends on:* sudden lung fluid, creatinine rise on an ACE inhibitor, unequal kidney size, age at onset, eGFR and contrast risk, whether a result would change treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: high blood pressure
- *Documents:* [2025 AHA/ACC/AANP/AAPA/ABC/ACCP/ACPM/AGS/AMA/ASPC/NMA/PCNA/SGIM Guideline for the Prevention,…](https://doi.org/10.1161/cir.0000000000001356) (2025)
- <sub>`cardio-272`, checked by an AI acting as a specialist</sub>

**Is blood pressure truly resistant to three drugs, or is another reason keeping it high?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Home or 24-hour monitoring first / Check missed doses by fills or drug levels / Stop interfering drugs / Test for secondary causes
- *It depends on:* home or 24-hour readings, cuff size, pharmacy fill record, NSAID or decongestant use, alcohol and salt, sleep apnea signs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: high blood pressure; AHA: medication adherence and blood pressure
- *Documents:* [2025 AHA/ACC/AANP/AAPA/ABC/ACCP/ACPM/AGS/AMA/ASPC/NMA/PCNA/SGIM Guideline for the Prevention,…](https://doi.org/10.1161/cir.0000000000001356) (2025); [Medication Adherence and Blood Pressure Control: A Scientific Statement From the American…](https://doi.org/10.1161/hyp.0000000000000203) (2022)
- <sub>`cardio-273`, checked by an AI acting as a specialist</sub>

**Balloon open a kidney artery with fibromuscular dysplasia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Balloon angioplasty without a stent / Drugs with regular scans / Surgery for an aneurysm or complex disease
- *It depends on:* age, years of high blood pressure, pressure drop across the narrowing, aneurysm, kidney function, pregnancy plans
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: fibromuscular dysplasia
- <sub>`cardio-274`, checked by an AI acting as a specialist</sub>

**Which drug next when spironolactone fails, causes side effects or raises potassium?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Eplerenone or amiloride / Aldosterone synthase inhibitor / Aprocitentan / Beta blocker or another older drug
- *It depends on:* potassium, eGFR, sodium, breast symptoms, heart failure or swelling, pregnancy potential
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: high blood pressure; FDA: baxdrostat, lorundrostat and aprocitentan labels
- *Documents:* [2025 AHA/ACC/AANP/AAPA/ABC/ACCP/ACPM/AGS/AMA/ASPC/NMA/PCNA/SGIM Guideline for the Prevention,…](https://doi.org/10.1161/cir.0000000000001356) (2025); [Baxdrostat medical review, NDA 219878](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2026/219878Orig1s000MedR.pdf) (2026); [Lorundrostat Gains FDA Approval for Hypertension Treatment](https://www.tctmd.com/news/lorundrostat-gains-fda-approval-hypertension-treatment) (2026)
- <sub>`cardio-275`, checked by an AI acting as a specialist</sub>

**Which treatment next when blood pressure stays high on three drugs?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Confirm readings, adherence and secondary causes first / Add spironolactone / Add an aldosterone synthase inhibitor or aprocitentan / Renal denervation referral
- *It depends on:* home or 24-hour readings, missed doses, aldosterone testing, potassium and eGFR, pregnancy potential, kidney artery anatomy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: high blood pressure; FDA: baxdrostat and aprocitentan labels
- *Documents:* [2025 AHA/ACC/AANP/AAPA/ABC/ACCP/ACPM/AGS/AMA/ASPC/NMA/PCNA/SGIM Guideline for the Prevention,…](https://doi.org/10.1161/cir.0000000000001356) (2025); [Renal Denervation for the Treatment of Hypertension: A Scientific Statement From the American…](https://doi.org/10.1161/hyp.0000000000000240) (2024); [Baxdrostat medical review, NDA 219878](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2026/219878Orig1s000MedR.pdf) (2026)
- <sub>`cardio-090`, checked by an AI acting as a specialist</sub>

**Lower systolic pressure further in coronary disease when diastolic pressure is already low?**

- *When:* Dose and deliver · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Intensify treatment / Hold at current pressure / Reduce drugs / Change drug class
- *It depends on:* diastolic pressure, angina, age, dizziness on standing, kidney function, prior stroke
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: high blood pressure; ACC/AHA: chronic coronary disease
- *Documents:* [2025 AHA/ACC/AANP/AAPA/ABC/ACCP/ACPM/AGS/AMA/ASPC/NMA/PCNA/SGIM Guideline for the Prevention,…](https://doi.org/10.1161/cir.0000000000001356) (2025); [2023 AHA/ACC/ACCP/ASPC/NLA/PCNA Guideline for the Management of Patients With Chronic Coronary…](https://doi.org/10.1161/cir.0000000000001168) (2023)
- <sub>`cardio-091`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>High cholesterol</b> (14)</summary>

**Start a statin after a chest CT done for another reason happens to show coronary calcium?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start statin / Order dedicated calcium scan / Recalculate risk and discuss / No change
- *It depends on:* extent of calcium, age, 10-year risk estimate, LDL cholesterol, statin history, life expectancy
- *AI:* ● recommends. Today: authorized product, such as Bunkerhill iCAC
- *Guidance to check:* ACC/AHA: dyslipidemia; SCCT: coronary calcium reporting on chest CT
- *Documents:* [2026 ACC/AHA/AACVPR/ABC/ACPM/ADA/AGS/APhA/ASPC/NLA/PCNA Guideline on the Management of…](https://doi.org/10.1161/cir.0000000000001423) (2026)
- <sub>`cardio-092`, checked by an AI acting as a specialist</sub>

**Start a statin in a child with suspected familial hypercholesterolemia or try diet first?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start statin / Diet trial and repeat test / Genetic test first / Lipid clinic referral
- *It depends on:* age, repeated LDL cholesterol, family history of early disease, gene result, secondary causes, other risk factors
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAP: lipid screening in children; AHA: familial hypercholesterolemia
- *Documents:* [Update on familial hypercholesterolemia: An expert clinical consensus from the National Lipid…](https://doi.org/10.1016/j.jacl.2026.01.011) (2026)
- <sub>`cardio-093`, checked by an AI acting as a specialist</sub>

**Test close relatives when a patient has high lipoprotein(a)?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Test all first-degree relatives once / Test adult relatives only / Check relatives' cholesterol and risk without this test
- *It depends on:* patient level, early heart disease in the family, relatives' ages, relatives' LDL cholesterol, willingness to act on results
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NLA: lipoprotein(a); ACC/AHA: dyslipidemia
- *Documents:* [A focused update to the 2019 NLA scientific statement on use of lipoprotein(a) in clinical…](https://doi.org/10.1016/j.jacl.2024.03.001) (2024)
- <sub>`cardio-276`, checked by an AI acting as a specialist</sub>

**Set the LDL cholesterol goal under 55 or under 70 after a heart attack or stroke?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Aim under 55 / Aim under 70 / Keep the current statin without a tighter goal
- *It depends on:* number and date of vascular events, diabetes, kidney disease, disease in several arteries, frailty and life expectancy, drug burden
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: dyslipidemia
- *Documents:* [2026 ACC/AHA/AACVPR/ABC/ACPM/ADA/AGS/APhA/ASPC/NLA/PCNA Guideline on the Management of…](https://doi.org/10.1161/cir.0000000000001423) (2026)
- <sub>`cardio-277`, checked by an AI acting as a specialist</sub>

**Add icosapent ethyl when triglycerides stay raised on a statin?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add icosapent ethyl / Lower LDL cholesterol further first / Work on diet, alcohol and glucose first
- *It depends on:* established artery disease or diabetes, LDL cholesterol at goal, atrial fibrillation history, bleeding risk, fish allergy, alcohol and glucose control
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NLA: icosapent ethyl; ACC/AHA: dyslipidemia
- *Documents:* [National Lipid Association Scientific Statement on the use of icosapent ethyl in…](https://doi.org/10.1016/j.jacl.2019.10.014) (2019); [2026 ACC/AHA/AACVPR/ABC/ACPM/ADA/AGS/APhA/ASPC/NLA/PCNA Guideline on the Management of…](https://doi.org/10.1161/cir.0000000000001423) (2026)
- <sub>`cardio-278`, checked by an AI acting as a specialist</sub>

**Intensify LDL cholesterol lowering because lipoprotein(a) is high?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Start or intensify statin / Add nonstatin drug / Order coronary calcium scan first / Lifestyle and usual follow-up
- *It depends on:* lipoprotein(a) level, LDL cholesterol, 10-year and 30-year risk estimates, prior heart attack or stroke, family history of early heart disease, coronary calcium
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: dyslipidemia; NLA: lipoprotein(a)
- *Documents:* [2026 ACC/AHA/AACVPR/ABC/ACPM/ADA/AGS/APhA/ASPC/NLA/PCNA Guideline on the Management of…](https://doi.org/10.1161/cir.0000000000001423) (2026); [A focused update to the 2019 NLA scientific statement on use of lipoprotein(a) in clinical…](https://doi.org/10.1016/j.jacl.2024.03.001) (2024)
- <sub>`cardio-094`, checked by an AI acting as a specialist</sub>

**Start a statin in a patient already on dialysis?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Do not start / Continue one already taken / Start after a recent heart event or for a transplant candidate
- *It depends on:* recent heart attack or stent, statin use before dialysis, transplant candidacy, life expectancy, pill burden, liver disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: dyslipidemia
- *Documents:* [2026 ACC/AHA/AACVPR/ABC/ACPM/ADA/AGS/APhA/ASPC/NLA/PCNA Guideline on the Management of…](https://doi.org/10.1161/cir.0000000000001423) (2026)
- <sub>`cardio-279`, checked by an AI acting as a specialist</sub>

**Stop or continue the statin when a patient plans pregnancy, is pregnant or breastfeeds?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and restart later / Continue after specialist review / Switch to a bile acid binder / Apheresis for severe inherited disease
- *It depends on:* past heart attack or stroke, familial hypercholesterolemia, LDL cholesterol, weeks pregnant, breastfeeding plans, patient wishes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: dyslipidemia; FDA: statin labeling in pregnancy
- *Documents:* [2026 ACC/AHA/AACVPR/ABC/ACPM/ADA/AGS/APhA/ASPC/NLA/PCNA Guideline on the Management of…](https://doi.org/10.1161/cir.0000000000001423) (2026); [Update on familial hypercholesterolemia: An expert clinical consensus from the National Lipid…](https://doi.org/10.1016/j.jacl.2026.01.011) (2026)
- <sub>`cardio-280`, checked by an AI acting as a specialist</sub>

**Which drug next when a patient could not tolerate two statins, one at the lowest dose?**

- *When:* Choose treatment · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Another statin at low or alternate-day dose / Ezetimibe, bempedoic acid or both / PCSK9-targeting injection or tablet
- *It depends on:* symptoms after rechallenge, creatine kinase, thyroid function, interacting drugs, gout or tendon problems, gap from LDL goal
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NLA: statin intolerance; ACC/AHA: dyslipidemia
- *Documents:* [NLA scientific statement on statin intolerance: a new definition and key considerations for…](https://doi.org/10.1016/j.jacl.2022.05.068) (2022)
- <sub>`cardio-281`, checked by an AI acting as a specialist</sub>

**Which drug to add when LDL cholesterol stays above goal on the highest tolerated statin?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ezetimibe / PCSK9-targeting injection or tablet / Bempedoic acid / Fix adherence first
- *It depends on:* gap from LDL goal, recent heart event, familial hypercholesterolemia, adherence, pregnancy plans, coverage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: dyslipidemia; FDA: enlicitide label
- *Documents:* [2026 ACC/AHA/AACVPR/ABC/ACPM/ADA/AGS/APhA/ASPC/NLA/PCNA Guideline on the Management of…](https://doi.org/10.1161/cir.0000000000001423) (2026); [FDA Approves First Oral PCSK9 Inhibitor to Lower LDL Cholesterol in Adults with High…](https://www.fda.gov/news-events/press-announcements/fda-approves-first-oral-pcsk9-inhibitor-lower-ldl-cholesterol-adults-high-cholesterol) (2026)
- <sub>`cardio-010`, checked by an AI acting as a specialist</sub>

**Which step first for fasting triglycerides over 500 without pancreatitis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat the cause and cut dietary fat and alcohol / Add a fibrate or high-dose omega-3 / Add olezarsen / Refer for inherited chylomicron disease
- *It depends on:* triglyceride level, past pancreatitis, alcohol, A1c, estrogen or other causative drug, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: dyslipidemia; FDA: olezarsen label
- *Documents:* [2026 ACC/AHA/AACVPR/ABC/ACPM/ADA/AGS/APhA/ASPC/NLA/PCNA Guideline on the Management of…](https://doi.org/10.1161/cir.0000000000001423) (2026); [FDA approves Tryngolza to reduce triglycerides, pancreatitis risk in hypertriglyceridemia](https://www.healio.com/news/gastroenterology/20260625/fda-approves-tryngolza-to-reduce-triglycerides-pancreatitis-risk-in-hypertriglyceridemia) (2026)
- *Also faced in:* [Nutrition and obesity medicine](nutrition-and-obesity-medicine.md)
- <sub>`cardio-282`, checked by an AI acting as a specialist</sub>

**Which treatment to add in homozygous familial hypercholesterolemia, child or adult?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* PCSK9 antibody trial / Evinacumab / Regular apheresis / Lomitapide, or liver transplant evaluation if all fail
- *It depends on:* age, LDL cholesterol on current drugs, response to PCSK9 drug, liver disease, pregnancy plans, distance to an apheresis center
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NLA: familial hypercholesterolemia; ACC/AHA: dyslipidemia
- *Documents:* [2026 ACC/AHA/AACVPR/ABC/ACPM/ADA/AGS/APhA/ASPC/NLA/PCNA Guideline on the Management of…](https://doi.org/10.1161/cir.0000000000001423) (2026); [Update on familial hypercholesterolemia: An expert clinical consensus from the National Lipid…](https://doi.org/10.1016/j.jacl.2026.01.011) (2026)
- <sub>`cardio-283`, checked by an AI acting as a specialist</sub>

**Is the chart complete enough to win insurer approval for a PCSK9 drug?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Submit now / Add missing drug history or blood test first / Appeal with a letter / Ask for the plan's preferred drug
- *It depends on:* statins tried and doses, side effects recorded, recent LDL cholesterol, vascular disease or inherited diagnosis, plan rules, earlier denial
- *AI:* ■ acts. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`cardio-440`, draft</sub>

**Stop the statin when liver enzymes rise on treatment?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue and recheck / Lower the dose or change statin / Stop and investigate the liver
- *It depends on:* size of the rise, bilirubin, symptoms, alcohol, fatty or viral liver disease, other new drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: dyslipidemia; FDA: statin labeling
- *Documents:* [2026 ACC/AHA/AACVPR/ABC/ACPM/ADA/AGS/APhA/ASPC/NLA/PCNA Guideline on the Management of…](https://doi.org/10.1161/cir.0000000000001423) (2026)
- <sub>`cardio-284`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Holding heart drugs at the bedside</b> (1)</summary>

**Give, hold or query this morning's beta blocker when the pulse or pressure is low?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Give as ordered / Hold this dose and call the prescriber / Recheck by hand in a short while, then decide
- *It depends on:* pulse and rhythm, usual readings, dizziness or cold limbs, reason for the drug, next procedure, written hold limits
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISMP: medication administration safety; Local policy
- <sub>`cardio-428`, draft</sub>

</details>

<details>
<summary><b>Home heart monitor results</b> (2)</summary>

**Fit a new patch when a heart monitor falls off early, or use the days recorded?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Report on what was recorded / Mail or fit a replacement patch / Change to a different or longer-lasting monitor
- *It depends on:* days of usable recording, whether symptoms were captured, how often symptoms occur, reason for the test, skin reaction
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HRS: ambulatory ECG monitoring
- <sub>`cardio-409`, draft</sub>

**Call the patient tonight about an urgent report from the home monitor company?**

- *When:* Diagnose · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call now and send to emergency care / Call now and arrange a visit next day / Leave for the clinic on the next working day
- *It depends on:* rhythm found and its length, symptoms at that moment, fainting history, blood thinner status, awake or asleep, known heart disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HRS: ambulatory ECG monitoring; Local policy
- <sub>`cardio-408`, draft</sub>

</details>

<details>
<summary><b>Hypertrophic cardiomyopathy</b> (14)</summary>

**Offer genetic testing and heart screening to relatives of someone with hypertrophic cardiomyopathy?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Targeted gene test / Repeated ECG and echocardiogram / Release from follow-up
- *It depends on:* gene result in affected relative, relative's age, symptoms, athletic participation, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: hypertrophic cardiomyopathy
- *Documents:* [2024 AHA/ACC/AMSSM/HRS/PACES/SCMR Guideline for the Management of Hypertrophic Cardiomyopathy:…](https://heart.org/-/media/PHD-Files-2/Science-News/2/2024/2024-Guideline-for-HCM-Slide-Set.pdf) (2024)
- <sub>`cardio-095`, checked by an AI acting as a specialist</sub>

**Which treatment first when blood pressure collapses in outflow obstruction?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fluids and leg raise / Pure vasoconstrictor / Vasoconstrictor plus beta blocker / Cardiovert atrial fibrillation
- *It depends on:* murmur and echo gradient, volume loss or bleeding, new atrial fibrillation, recent vasodilator or inotrope, lung fluid, sepsis or anesthesia
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: hypertrophic cardiomyopathy
- *Documents:* [2024 AHA/ACC/AMSSM/HRS/PACES/SCMR Guideline for the Management of Hypertrophic Cardiomyopathy:…](https://heart.org/-/media/PHD-Files-2/Science-News/2/2024/2024-Guideline-for-HCM-Slide-Set.pdf) (2024)
- <sub>`cardio-285`, checked by an AI acting as a specialist</sub>

**Test for a look-alike disease before calling thick heart walls hypertrophic cardiomyopathy?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Gene panel with storage disease tests / Amyloid tests / Treat pressure or stop training and re-image / Accept the diagnosis
- *It depends on:* age at onset, ECG voltage and PR interval, kidney, skin or nerve signs, family pattern, long-standing hypertension or athletic training, MRI scar pattern
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: hypertrophic cardiomyopathy
- *Documents:* [2024 AHA/ACC/AMSSM/HRS/PACES/SCMR Guideline for the Management of Hypertrophic Cardiomyopathy:…](https://heart.org/-/media/PHD-Files-2/Science-News/2/2024/2024-Guideline-for-HCM-Slide-Set.pdf) (2024)
- <sub>`cardio-286`, checked by an AI acting as a specialist</sub>

**Is sudden death risk high enough to offer a defibrillator in hypertrophic cardiomyopathy?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Offer defibrillator / Extended rhythm monitoring and MRI / Reassess at set interval
- *It depends on:* wall thickness, unexplained fainting, family sudden death, nonsustained ventricular tachycardia on monitor, ejection fraction and apical aneurysm, MRI scar extent
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACC/AHA: hypertrophic cardiomyopathy
- *Documents:* [2024 AHA/ACC/AMSSM/HRS/PACES/SCMR Guideline for the Management of Hypertrophic Cardiomyopathy:…](https://heart.org/-/media/PHD-Files-2/Science-News/2/2024/2024-Guideline-for-HCM-Slide-Set.pdf) (2024)
- <sub>`cardio-011`, checked by an AI acting as a specialist</sub>

**Offer a defibrillator to a child with hypertrophic cardiomyopathy and no prior arrest?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Implant defibrillator / Repeat risk review in 1 to 2 years / Loop recorder for unexplained fainting
- *It depends on:* child risk score, wall thickness for body size, fainting, nonsustained ventricular tachycardia, family sudden death, gene result
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACC/AHA: hypertrophic cardiomyopathy; PACES: pediatric cardiac implantable devices
- *Documents:* [2024 AHA/ACC/AMSSM/HRS/PACES/SCMR Guideline for the Management of Hypertrophic Cardiomyopathy:…](https://heart.org/-/media/PHD-Files-2/Science-News/2/2024/2024-Guideline-for-HCM-Slide-Set.pdf) (2024); [2021 PACES Expert Consensus Statement on the Indications and Management of Cardiovascular…](https://doi.org/10.1016/j.hrthm.2021.07.038) (2021)
- <sub>`cardio-287`, checked by an AI acting as a specialist</sub>

**Anticoagulate brief device-detected atrial fibrillation in hypertrophic cardiomyopathy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Direct oral anticoagulant / Extend monitoring / No anticoagulant
- *It depends on:* longest episode, true rhythm on tracing, left atrial size, bleeding risk, age, prior stroke
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: hypertrophic cardiomyopathy; ACC/AHA/ACCP/HRS: atrial fibrillation
- *Documents:* [2024 AHA/ACC/AMSSM/HRS/PACES/SCMR Guideline for the Management of Hypertrophic Cardiomyopathy:…](https://heart.org/-/media/PHD-Files-2/Science-News/2/2024/2024-Guideline-for-HCM-Slide-Set.pdf) (2024)
- <sub>`cardio-288`, checked by an AI acting as a specialist</sub>

**Choose surgical myectomy or alcohol septal ablation for drug-resistant obstruction?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgical myectomy / Alcohol septal ablation / Stay on drugs or try a myosin inhibitor
- *It depends on:* age, septal thickness and shape, mitral valve or papillary muscle abnormality, coronary artery to the septum, conduction disease, surgical risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: hypertrophic cardiomyopathy
- *Documents:* [2024 AHA/ACC/AMSSM/HRS/PACES/SCMR Guideline for the Management of Hypertrophic Cardiomyopathy:…](https://heart.org/-/media/PHD-Files-2/Science-News/2/2024/2024-Guideline-for-HCM-Slide-Set.pdf) (2024)
- <sub>`cardio-289`, checked by an AI acting as a specialist</sub>

**Start a cardiac myosin inhibitor or refer for septal reduction when outflow obstruction symptoms persist?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Myosin inhibitor / Septal reduction referral / Add disopyramide
- *It depends on:* outflow gradient, ejection fraction, age and weight if under 18, pregnancy potential or interacting drugs, response to beta blocker, septal anatomy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: hypertrophic cardiomyopathy; FDA: cardiac myosin inhibitor labeling
- *Documents:* [2024 AHA/ACC/AMSSM/HRS/PACES/SCMR Guideline for the Management of Hypertrophic Cardiomyopathy:…](https://heart.org/-/media/PHD-Files-2/Science-News/2/2024/2024-Guideline-for-HCM-Slide-Set.pdf) (2024); [Camzyos (mavacamten) supplemental approval letter, NDA 214998 S-013](https://www.accessdata.fda.gov/drugsatfda_docs/appletter/2026/214998Orig1s013ltr.pdf) (2026); [Aficamten risk review, NDA 219083](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2026/219083Orig1s000RiskR.pdf) (2026)
- <sub>`cardio-012`, checked by an AI acting as a specialist</sub>

**Which drug to change or start first for symptoms from outflow obstruction?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop the vasodilator or cut the diuretic first / Beta blocker / Verapamil or diltiazem / Add a myosin inhibitor or disopyramide
- *It depends on:* resting and provoked gradient, ejection fraction, blood pressure, heart rate and conduction, asthma, vasodilator or high-dose diuretic use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: hypertrophic cardiomyopathy; FDA: cardiac myosin inhibitor labeling
- *Documents:* [2024 AHA/ACC/AMSSM/HRS/PACES/SCMR Guideline for the Management of Hypertrophic Cardiomyopathy:…](https://heart.org/-/media/PHD-Files-2/Science-News/2/2024/2024-Guideline-for-HCM-Slide-Set.pdf) (2024)
- <sub>`cardio-290`, checked by an AI acting as a specialist</sub>

**Which next step for symptoms in hypertrophic cardiomyopathy without obstruction at rest?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Exercise echo to unmask obstruction / Beta blocker or calcium channel blocker / Add a diuretic / Transplant or trial center referral
- *It depends on:* exercise echo gradient, ejection fraction, congestion, coronary disease, rhythm, exercise test oxygen use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: hypertrophic cardiomyopathy
- *Documents:* [2024 AHA/ACC/AMSSM/HRS/PACES/SCMR Guideline for the Management of Hypertrophic Cardiomyopathy:…](https://heart.org/-/media/PHD-Files-2/Science-News/2/2024/2024-Guideline-for-HCM-Slide-Set.pdf) (2024); [Aficamten shows potential to be first FDA-approved treatment for nonobstructive HCM](https://cardiovascularbusiness.com/topics/clinical/hypertrophic-cardiomyopathy-hcm/aficamten-shows-potential-be-first-fda-approved-treatment-nonobstructive-hcm) (2026)
- <sub>`cardio-291`, checked by an AI acting as a specialist</sub>

**Change heart drugs when a patient with hypertrophic cardiomyopathy plans pregnancy?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue beta blocker with growth scans / Stop myosin inhibitor before conception / Switch anticoagulant / Septal reduction before conception
- *It depends on:* drugs taken now, outflow gradient, symptoms, atrial fibrillation, arrhythmia history, weeks pregnant
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: hypertrophic cardiomyopathy; ACOG: pregnancy and heart disease
- *Documents:* [2024 AHA/ACC/AMSSM/HRS/PACES/SCMR Guideline for the Management of Hypertrophic Cardiomyopathy:…](https://heart.org/-/media/PHD-Files-2/Science-News/2/2024/2024-Guideline-for-HCM-Slide-Set.pdf) (2024)
- <sub>`cardio-292`, checked by an AI acting as a specialist</sub>

**Pause, lower or continue a myosin inhibitor when ejection fraction falls?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Pause and repeat echo / Lower dose / Continue with early echo / Stop for good and refer
- *It depends on:* ejection fraction value, new heart failure symptoms, outflow gradient, new atrial fibrillation or infection, interacting drugs, pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: cardiac myosin inhibitor labeling; ACC/AHA: hypertrophic cardiomyopathy
- *Documents:* [2024 AHA/ACC/AMSSM/HRS/PACES/SCMR Guideline for the Management of Hypertrophic Cardiomyopathy:…](https://heart.org/-/media/PHD-Files-2/Science-News/2/2024/2024-Guideline-for-HCM-Slide-Set.pdf) (2024)
- <sub>`cardio-293`, checked by an AI acting as a specialist</sub>

**Release this month's mavacamten when the safety echocardiogram is overdue?**

- *When:* Monitor · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Hold the supply until the echo is read / Get an echo this week and decide the same day / Ask the program prescriber to review and authorize
- *It depends on:* days overdue, last ejection fraction, new breathlessness, new interacting drugs, soonest echo slot
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* FDA: mavacamten REMS program
- <sub>`cardio-429`, draft</sub>

**Support competitive or vigorous sport for someone with hypertrophic cardiomyopathy?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Support after yearly expert review / Moderate exercise only / Hold until risk review is complete
- *It depends on:* sudden death risk markers, outflow gradient, exercise test response, symptoms, sport type and intensity, patient's values
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: hypertrophic cardiomyopathy; ACC/AHA: competitive athletes with cardiovascular abnormalities
- *Documents:* [2024 AHA/ACC/AMSSM/HRS/PACES/SCMR Guideline for the Management of Hypertrophic Cardiomyopathy:…](https://heart.org/-/media/PHD-Files-2/Science-News/2/2024/2024-Guideline-for-HCM-Slide-Set.pdf) (2024)
- <sub>`cardio-294`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Implanted cardiac devices</b> (17)</summary>

**What first when a pacemaker stops capturing in a patient who depends on it?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Raise output with the programmer / Pace through the skin or a temporary wire / Correct potassium or drug toxicity / Urgent lead revision
- *It depends on:* escape rhythm, potassium and acidosis, antiarrhythmic drug toxicity, days since implant, lead position on X-ray, battery status
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/HRS: bradycardia and conduction delay
- *Documents:* [2018 ACC/AHA/HRS Guideline on the Evaluation and Management of Patients With Bradycardia and…](https://doi.org/10.1016/j.jacc.2018.10.044) (2019)
- <sub>`cardio-295`, checked by an AI acting as a specialist</sub>

**Is a swollen or red new device pocket a blood collection or an infection?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Pressure, blood thinner review and early recheck / Surgical washout of a tense blood collection / Remove the whole system for pocket infection / Short antibiotic course for skin-only redness
- *It depends on:* days since surgery, tense skin or wound opening, fever and blood cultures, blood thinners taken, skin erosion, superficial stitch redness only
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: cardiovascular implantable device infections; HRS: lead management and extraction
- *Documents:* [Update on Cardiovascular Implantable Electronic Device Infections and Their Prevention,…](https://doi.org/10.1161/cir.0000000000001187) (2024); [2026 HRS/AHA/APHRS/EHRA/IDSA/LAHRS/PACES/STS expert consensus statement update on…](https://doi.org/10.1016/j.hrthm.2026.04.015) (2026)
- <sub>`cardio-296`, checked by an AI acting as a specialist</sub>

**Choose a defibrillator without leads in the veins or a transvenous one?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Subcutaneous defibrillator / Extravascular defibrillator / Transvenous defibrillator
- *It depends on:* need for pacing, ventricular tachycardia suited to painless pacing, age, infection risk, vein access, ECG screening result
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/HRS: ventricular arrhythmias; CMS: implantable defibrillator coverage
- *Documents:* [2026 HRS/AHA/APHRS/EHRA/IDSA/LAHRS/PACES/STS expert consensus statement update on…](https://doi.org/10.1016/j.hrthm.2026.04.015) (2026); [2017 AHA/ACC/HRS Guideline for Management of Patients With Ventricular Arrhythmias and the…](https://doi.org/10.1016/j.jacc.2017.10.054) (2018)
- <sub>`cardio-096`, checked by an AI acting as a specialist</sub>

**Remove the whole device system when a patient with a pacemaker has a bloodstream infection?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Extract the whole system / Transesophageal echo or PET and repeat cultures first / Treat the other source and recheck cultures / Long-term suppressive antibiotic when removal is too risky
- *It depends on:* organism, pocket signs, lead vegetation, pacing dependence, lead age and frailty, other infection source
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HRS: lead management and extraction; AHA: cardiovascular implantable device infections
- *Documents:* [2026 HRS/AHA/APHRS/EHRA/IDSA/LAHRS/PACES/STS expert consensus statement update on…](https://doi.org/10.1016/j.hrthm.2026.04.015) (2026); [Update on Cardiovascular Implantable Electronic Device Infections and Their Prevention,…](https://doi.org/10.1161/cir.0000000000001187) (2024)
- *Also faced in:* [Infectious disease](infectious-disease.md)
- <sub>`cardio-013`, checked by an AI acting as a specialist</sub>

**Is this patient eligible yet for a preventive defibrillator under Medicare rules?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Book the implant / Wait out the required period and remeasure / Complete the missing visit or record / Document a listed exception
- *It depends on:* ejection fraction and how measured, weeks since heart attack or stent, months on drug treatment, symptom class, shared decision visit recorded
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* CMS: National Coverage Determination for implantable defibrillators
- <sub>`cardio-439`, draft</sub>

**Move the device, monitor closely or go ahead before radiotherapy near it?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Go ahead with weekly checks / Replan the beam / Move the device first / Monitor every session with a magnet or reprogramming
- *It depends on:* beam distance and planned dose to device, beam energy, pacing dependence, defibrillator or pacemaker, cancer urgency, tumor behind the device
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HRS: MRI and radiation exposure with cardiac devices
- *Documents:* [Management of radiotherapy patients with implanted cardiac pacemakers and defibrillators: A…](https://doi.org/10.1002/mp.13838) (2019)
- <sub>`cardio-297`, checked by an AI acting as a specialist</sub>

**Remove or leave an unused lead during a device change?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Extract the lead / Cap and leave the lead / Refer to an extraction center first
- *It depends on:* lead age, patient age, number of leads and open veins, future MRI need, infection, extraction expertise on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HRS: lead management and extraction; HRS: device upgrades and downgrades
- *Documents:* [2026 HRS/AHA/APHRS/EHRA/IDSA/LAHRS/PACES/STS expert consensus statement update on…](https://doi.org/10.1016/j.hrthm.2026.04.015) (2026); [Cardiac implantable electronic device upgrades and downgrades: a Clinical Consensus Statement…](https://doi.org/10.1093/europace/euaf252) (2025)
- <sub>`cardio-298`, checked by an AI acting as a specialist</sub>

**Act on a loop recorder alert for atrial fibrillation or a pause, or dismiss it as false?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Same-day contact / Routine clinic review / Dismiss as false alert
- *It depends on:* alert type, tracing quality, symptoms, known atrial fibrillation, anticoagulant status, reason for implant
- *AI:* ● recommends. Today: authorized product, such as Medtronic AccuRhythm AI
- *Guidance to check:* HRS: remote monitoring of cardiovascular implantable devices
- <sub>`cardio-097`, checked by an AI acting as a specialist</sub>

**Replace early or only monitor a pacemaker, defibrillator or lead under a safety recall?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Software update and closer remote checks / Replace the generator or lead early / Add a new lead and leave the old one / Extract and replace the lead
- *It depends on:* pacing dependence, past shocks, FDA and maker instructions, software fix available, early failure signs, infection risk and frailty
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: cardiac device recalls; HRS: lead management and extraction
- *Documents:* [2026 HRS/AHA/APHRS/EHRA/IDSA/LAHRS/PACES/STS expert consensus statement update on…](https://doi.org/10.1016/j.hrthm.2026.04.015) (2026); [Boston Scientific pacemakers recalled again: software update now available](https://cardiovascularbusiness.com/node/307706) (2026)
- <sub>`cardio-299`, checked by an AI acting as a specialist</sub>

**Replace, downgrade or not replace a defibrillator when its battery runs out?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Replace with a defibrillator / Downgrade to a pacemaker / Do not replace / Upgrade to resynchronization
- *It depends on:* shocks since implant, ejection fraction now, pacing need, life expectancy and frailty, patient goals, infection risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HRS: device upgrades and downgrades; ACC/AHA/HRS: ventricular arrhythmias
- *Documents:* [Cardiac implantable electronic device upgrades and downgrades: a Clinical Consensus Statement…](https://doi.org/10.1093/europace/euaf252) (2025); [2017 AHA/ACC/HRS Guideline for Management of Patients With Ventricular Arrhythmias and the…](https://doi.org/10.1016/j.jacc.2017.10.054) (2018)
- <sub>`cardio-300`, checked by an AI acting as a specialist</sub>

**Reprogram, treat the rhythm or repair the lead after shocks given in error?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reprogram detection / Treat the atrial arrhythmia / Turn off shocks under monitoring and repair the lead / Avoid the interference source
- *It depends on:* stored tracing, lead impedance and noise, atrial fibrillation rate, T-wave sensing, electrical interference, pacing dependence
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HRS: electrical storm; ACC/AHA/HRS: ventricular arrhythmias
- *Documents:* [Management of patients with an electrical storm or clustered ventricular arrhythmias: a…](https://doi.org/10.1093/europace/euae049) (2024); [2017 AHA/ACC/HRS Guideline for Management of Patients With Ventricular Arrhythmias and the…](https://doi.org/10.1016/j.jacc.2017.10.054) (2018)
- <sub>`cardio-301`, checked by an AI acting as a specialist</sub>

**Upgrade the pacemaker when ejection fraction falls with heavy right ventricular pacing?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Upgrade to biventricular pacing / Upgrade to conduction system pacing / Reprogram to pace less / Heart failure drugs and re-image
- *It depends on:* pacing percentage, drop in ejection fraction, other causes, symptoms, vein patency, battery life
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HRS: cardiac physiologic pacing; ACC/AHA/HRS: bradycardia and conduction delay
- *Documents:* [2023 HRS/APHRS/LAHRS guideline on cardiac physiologic pacing for the avoidance and mitigation…](https://doi.org/10.1016/j.hrthm.2023.03.1538) (2023); [Cardiac implantable electronic device upgrades and downgrades: a Clinical Consensus Statement…](https://doi.org/10.1093/europace/euaf252) (2025)
- <sub>`cardio-098`, checked by an AI acting as a specialist</sub>

**Which remote pacemaker or defibrillator alert should the device nurse work first?**

- *When:* Monitor · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Phone the patient now / Review today with the device doctor / Handle in the routine queue / Close as already known
- *It depends on:* type of alert, shock delivered, lead or battery fault, pacing dependence, new or already known finding, days waiting
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HRS: remote monitoring of cardiac devices
- <sub>`cardio-410`, draft</sub>

**Lower the pacemaker output to save battery, or keep a wider safety margin?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Lower the output now / Keep the current margin and recheck / Turn on automatic adjustment with remote checks
- *It depends on:* capture threshold trend, pacing dependence, time since implant, battery years left, automatic threshold feature reliable
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HRS: device programming
- <sub>`cardio-412`, draft</sub>

**Turn off defibrillator shocks near the end of life?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Deactivate shocks only / Keep active / Revisit after goals conversation
- *It depends on:* patient wishes, capacity, prognosis, recent shocks, pacing dependence, surrogate decision maker
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* HRS: management of implantable devices near end of life
- *Also faced in:* [Geriatrics and palliative care](geriatrics-and-palliative-care.md)
- <sub>`cardio-099`, checked by an AI acting as a specialist</sub>

**Turn off a pacemaker at the request of a patient who depends on it?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Turn off with a symptom plan / Treat distress and revisit soon / Palliative care or ethics consult first / Keep pacing without replacing the battery
- *It depends on:* decision capacity, rhythm without pacing, reason for the request, treatable depression or symptoms, surrogate and family view, symptom plan ready
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* HRS: management of implantable devices near end of life; AHA: palliative care in critical cardiovascular illness
- *Documents:* [Palliative and End-of-Life Care During Critical Cardiovascular Illness: A Scientific Statement…](https://doi.org/10.1161/cir.0000000000001334) (2025)
- <sub>`cardio-398`, draft</sub>

**Which step for a patient whose home device monitor has stopped sending data?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Send a reminder message / Phone and troubleshoot the monitor / Book an in-person device check / Ask family or the primary clinic to help find the patient
- *It depends on:* days since last signal, pacing dependence, recent alerts, lead or battery under advisory, phone contact working, moved or died
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HRS: remote monitoring of cardiac devices
- <sub>`cardio-411`, draft</sub>

</details>

<details>
<summary><b>Inappropriate sinus tachycardia</b> (1)</summary>

**Which treatment for a fast sinus rhythm with no cause found?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove triggers and train exercise / Ivabradine / Beta blocker / Ivabradine plus beta blocker
- *It depends on:* average heart rate over 24 hours, anemia and thyroid tests, stimulants and drugs, standing test, ejection fraction, pregnancy potential, effect on daily life
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HRS: inappropriate sinus tachycardia
- *Documents:* [2015 heart rhythm society expert consensus statement on the diagnosis and treatment of…](https://doi.org/10.1016/j.hrthm.2015.03.029) (2015)
- <sub>`cardio-393`, draft</sub>

</details>

<details>
<summary><b>Inherited arrhythmia</b> (12)</summary>

**Screen close relatives with heart tests after an unexplained sudden death in a young person?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* ECG, exercise test and echocardiogram for relatives now / Same tests plus gene test of the deceased / Wait for the full autopsy when a cause is likely
- *It depends on:* autopsy findings, stored tissue for gene testing, activity at death, relatives' symptoms, relatives' ECGs, relatives' ages
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APHRS/HRS: investigation of sudden unexplained death; HRS: inherited primary arrhythmia syndromes
- *Documents:* [2020 APHRS/HRS expert consensus statement on the investigation of decedents with sudden…](https://doi.org/10.1016/j.hrthm.2020.10.010) (2021); [HRS/EHRA/APHRS expert consensus statement on the diagnosis and management of patients with…](https://doi.org/10.1016/j.hrthm.2013.05.014) (2013)
- <sub>`cardio-014`, checked by an AI acting as a specialist</sub>

**Bring in a person with Brugada syndrome who has a fever?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fever medicine at home with clear return advice / Emergency ECG / Monitored bed until the fever settles
- *It depends on:* temperature and response to medicine, fainting or palpitations, past ECG and arrests, defibrillator in place, drugs taken, distance from hospital
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HRS: inherited primary arrhythmia syndromes; HRS: electrical storm
- *Documents:* [Management of patients with an electrical storm or clustered ventricular arrhythmias: a…](https://doi.org/10.1093/europace/euae049) (2024); [HRS/EHRA/APHRS expert consensus statement on the diagnosis and management of patients with…](https://doi.org/10.1016/j.hrthm.2013.05.014) (2013)
- <sub>`cardio-302`, checked by an AI acting as a specialist</sub>

**Do a sodium channel blocker challenge when Brugada syndrome is suspected but the ECG is not diagnostic?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Drug challenge in monitored setting / Repeat high-lead ECGs / Avoid triggers and observe without challenge
- *It depends on:* resting ECG pattern, high-lead ECG, fainting type, family sudden death, conduction disease, fever or drug trigger
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HRS: inherited primary arrhythmia syndromes
- *Documents:* [2020 APHRS/HRS expert consensus statement on the investigation of decedents with sudden…](https://doi.org/10.1016/j.hrthm.2020.10.010) (2021); [HRS/EHRA/APHRS expert consensus statement on the diagnosis and management of patients with…](https://doi.org/10.1016/j.hrthm.2013.05.014) (2013)
- <sub>`cardio-100`, checked by an AI acting as a specialist</sub>

**Diagnose long QT syndrome from a borderline QT interval on a young person's ECG?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Label and treat / Exercise ECG and genetic test / Remove triggers and repeat ECG
- *It depends on:* repeat QT measurements, fainting history, family sudden death, drugs taken, potassium level, sex
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* HRS: inherited primary arrhythmia syndromes
- *Documents:* [HRS/EHRA/APHRS expert consensus statement on the diagnosis and management of patients with…](https://doi.org/10.1016/j.hrthm.2013.05.014) (2013)
- <sub>`cardio-101`, checked by an AI acting as a specialist</sub>

**Is risk high enough to offer a defibrillator in Brugada syndrome without cardiac arrest?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Defibrillator / Trigger avoidance and follow-up / Implanted loop recorder / Electrophysiology study
- *It depends on:* spontaneous or induced ECG pattern, type of fainting, family history, inducible arrhythmia, age and sex, fever history
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* HRS: inherited primary arrhythmia syndromes; ACC/AHA/HRS: ventricular arrhythmias
- *Documents:* [HRS/EHRA/APHRS expert consensus statement on the diagnosis and management of patients with…](https://doi.org/10.1016/j.hrthm.2013.05.014) (2013); [2017 AHA/ACC/HRS Guideline for Management of Patients With Ventricular Arrhythmias and the…](https://doi.org/10.1016/j.jacc.2017.10.054) (2018)
- <sub>`cardio-102`, checked by an AI acting as a specialist</sub>

**Start a beta blocker in a long QT gene carrier whose resting QT interval is normal?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start beta blocker / Avoid QT-lengthening drugs and repeat ECG yearly / Exercise ECG and monitor first, then decide
- *It depends on:* gene and variant, longest QT ever recorded, exercise ECG, age and sex, past fainting, asthma or slow pulse, pregnancy plans
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* HRS: inherited primary arrhythmia syndromes
- *Documents:* [HRS/EHRA/APHRS expert consensus statement on the diagnosis and management of patients with…](https://doi.org/10.1016/j.hrthm.2013.05.014) (2013); [Independent validation and clinical implications of the risk prediction model for long QT…](https://doi.org/10.1093/europace/euab238) (2022)
- <sub>`cardio-382`, draft</sub>

**Add nerve surgery or a defibrillator when long QT syndrome breaks through a beta blocker?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Restore or change drug treatment / Sympathetic nerve surgery / Defibrillator / Nerve surgery plus defibrillator
- *It depends on:* cardiac arrest or faint, doses missed, QT length, genetic type, age and size, patient and family preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* PACES/HRS: implanted devices in children; HRS: inherited primary arrhythmia syndromes
- *Documents:* [2021 PACES Expert Consensus Statement on the Indications and Management of Cardiovascular…](https://doi.org/10.1016/j.hrthm.2021.07.038) (2021); [HRS/EHRA/APHRS expert consensus statement on the diagnosis and management of patients with…](https://doi.org/10.1016/j.hrthm.2013.05.014) (2013)
- <sub>`cardio-303`, checked by an AI acting as a specialist</sub>

**Add quinidine or ablation when Brugada syndrome keeps causing shocks?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Quinidine / Ablation on the outer right ventricle / Both / Remove triggers and reprogram
- *It depends on:* number of shocks, fever or drug triggers, quinidine tolerance and supply, QT interval, defibrillator accepted or refused, expert center access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HRS: inherited primary arrhythmia syndromes; HRS: electrical storm
- *Documents:* [Management of patients with an electrical storm or clustered ventricular arrhythmias: a…](https://doi.org/10.1093/europace/euae049) (2024); [HRS/EHRA/APHRS expert consensus statement on the diagnosis and management of patients with…](https://doi.org/10.1016/j.hrthm.2013.05.014) (2013)
- <sub>`cardio-304`, checked by an AI acting as a specialist</sub>

**What to add when exercise arrhythmias persist on a beta blocker in catecholaminergic ventricular tachycardia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add flecainide / Change beta blocker / Sympathetic nerve surgery / Defibrillator
- *It depends on:* exercise test result, drug adherence, prior arrest or fainting, current beta blocker, age, defibrillator shock history
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HRS: inherited primary arrhythmia syndromes; PACES/HRS: ventricular arrhythmias in children
- *Documents:* [HRS/EHRA/APHRS expert consensus statement on the diagnosis and management of patients with…](https://doi.org/10.1016/j.hrthm.2013.05.014) (2013); [Management of patients with an electrical storm or clustered ventricular arrhythmias: a…](https://doi.org/10.1093/europace/euae049) (2024)
- <sub>`cardio-103`, checked by an AI acting as a specialist</sub>

**Which beta blocker for long QT syndrome, and add mexiletine or not?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Nadolol / Propranolol / Add mexiletine to a beta blocker
- *It depends on:* genetic type, QT length, age including newborn, past fainting, asthma, missed doses
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HRS: inherited primary arrhythmia syndromes; ACC/AHA/HRS: ventricular arrhythmias
- *Documents:* [HRS/EHRA/APHRS expert consensus statement on the diagnosis and management of patients with…](https://doi.org/10.1016/j.hrthm.2013.05.014) (2013); [2017 AHA/ACC/HRS Guideline for Management of Patients With Ventricular Arrhythmias and the…](https://doi.org/10.1016/j.jacc.2017.10.054) (2018)
- <sub>`cardio-305`, checked by an AI acting as a specialist</sub>

**Keep, change or start a beta blocker through pregnancy and after birth in long QT syndrome?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue the same drug through and after birth / Change to nadolol or propranolol / Start one before delivery
- *It depends on:* genetic type, past fainting or arrest, drug now taken, breastfeeding plan, fetal growth, sleep loss after birth
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HRS: arrhythmias in pregnancy; HRS: inherited primary arrhythmia syndromes
- *Documents:* [2023 HRS expert consensus statement on the management of arrhythmias during pregnancy](https://doi.org/10.1016/j.hrthm.2023.05.017) (2023); [HRS/EHRA/APHRS expert consensus statement on the diagnosis and management of patients with…](https://doi.org/10.1016/j.hrthm.2013.05.014) (2013)
- <sub>`cardio-306`, checked by an AI acting as a specialist</sub>

**Return to competitive sport with long QT or exercise-triggered ventricular tachycardia?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Return with treatment and emergency plan / Lower-intensity sport / Stop competition until controlled
- *It depends on:* past arrest or faint, control on exercise test, drug adherence, emergency plan and defibrillator on site, swimming, athlete and family values
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AHA/ACC: competitive athletes with cardiovascular abnormalities
- *Documents:* [Clinical Considerations for Competitive Sports Participation for Athletes With Cardiovascular…](https://doi.org/10.1016/j.jacc.2024.12.025) (2025)
- <sub>`cardio-307`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Mitral regurgitation</b> (7)</summary>

**Is the leak truly severe when echocardiogram measures disagree?**

- *When:* Risk and prognosis · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Transesophageal echocardiogram / Cardiac MRI / Exercise echocardiogram / Repeat after blood pressure control
- *It depends on:* jet direction, blood pressure at study, ventricular size, image quality, leak duration in the beat, symptoms
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASE: native valvular regurgitation; ACC/AHA: valvular heart disease
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021)
- <sub>`cardio-104`, checked by an AI acting as a specialist</sub>

**Look further for dangerous arrhythmia in a person with mitral valve prolapse?**

- *When:* Risk and prognosis · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* routine valve follow-up only / extended rhythm monitor plus cardiac MRI / refer to rhythm specialist about a defibrillator
- *It depends on:* fainting, complex extra beats, inverted T waves in lower leads, ring detachment on echo, family sudden death, scar on MRI
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HRS: mitral valve prolapse and arrhythmia
- <sub>`cardio-308`, checked by an AI acting as a specialist</sub>

**Offer transcatheter edge-to-edge repair for mitral regurgitation caused by a weak ventricle?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transcatheter repair / Optimize drugs and resynchronization first / Surgical referral / No intervention
- *It depends on:* response to optimized drugs, ejection fraction, ventricular size, leak severity, valve anatomy, pulmonary pressure
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACC/AHA: valvular heart disease; CMS: transcatheter edge-to-edge repair coverage
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021)
- <sub>`cardio-105`, checked by an AI acting as a specialist</sub>

**Operate at once for sudden severe mitral regurgitation, or support the circulation first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* emergency surgery / vasodilator or balloon pump while moving to surgery / transcatheter repair if surgery is prohibitive
- *It depends on:* torn chord, torn muscle or infection, blood pressure, lung fluid and oxygen need, aortic leak, recent heart attack, surgical risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: valvular heart disease; AHA: cardiogenic shock
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021)
- <sub>`cardio-309`, checked by an AI acting as a specialist</sub>

**Repair severe degenerative mitral regurgitation before symptoms appear?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Early surgical repair / Surveillance at set intervals / Transcatheter repair if high surgical risk
- *It depends on:* ejection fraction, ventricular size trend, chance of durable repair, atrial fibrillation, lung pressure, surgical risk
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACC/AHA: valvular heart disease; ACC: mitral regurgitation expert consensus
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021)
- <sub>`cardio-106`, checked by an AI acting as a specialist</sub>

**Treat mitral regurgitation from long-standing atrial fibrillation by rhythm control, clip or surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* restore rhythm and diuretics then re-image / surgical ring repair with rhythm surgery / transcatheter clip
- *It depends on:* time in atrial fibrillation, left atrial size, ring size, ejection fraction, symptoms after diuretics, tricuspid leak, surgical risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: valvular heart disease
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021)
- <sub>`cardio-310`, checked by an AI acting as a specialist</sub>

**Treat a mitral leak that remains or returns after a transcatheter clip?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* heart failure drugs and repeat echo / another clip or plug / surgical or catheter valve replacement at an expert center / palliative care
- *It depends on:* symptoms, leak grade and site, gradient across the valve, clip detachment or infection, ventricular function, surgical risk, frailty and goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: valvular heart disease
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021)
- <sub>`cardio-311`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Mitral stenosis and rheumatic disease</b> (7)</summary>

**Offer a screening echocardiogram for rheumatic disease to a child from a high-risk community?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* screen with handheld echo and confirm / echo only for murmur or past rheumatic fever / no screening
- *It depends on:* community rate of rheumatic fever, age, past rheumatic fever, murmur, family history, access to confirmatory echo and penicillin
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AHA: rheumatic heart disease
- *Documents:* [Contemporary Diagnosis and Management of Rheumatic Heart Disease: Implications for Closing the…](https://doi.org/10.1161/cir.0000000000000921) (2020)
- <sub>`cardio-312`, checked by an AI acting as a specialist</sub>

**Choose balloon valvotomy or surgery for severe rheumatic mitral stenosis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* balloon valvotomy / surgical repair or replacement / anticoagulate until clot clears then balloon / drugs and surveillance
- *It depends on:* valve thickness and calcium, mitral leak grade, clot in the left atrium, other valve disease, symptoms, surgical risk
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACC/AHA: valvular heart disease; AHA: rheumatic heart disease
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021); [Contemporary Diagnosis and Management of Rheumatic Heart Disease: Implications for Closing the…](https://doi.org/10.1161/cir.0000000000000921) (2020)
- <sub>`cardio-313`, checked by an AI acting as a specialist</sub>

**Intervene for severe mitral stenosis caused by calcium in an older adult?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* drugs only / transcatheter mitral valve / surgery at expert center / palliative care
- *It depends on:* symptoms despite rate control and diuretics, calcium extent, outflow blockage risk on CT, frailty, lung pressure, leak grade
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: valvular heart disease
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021); [The American Association for Thoracic Surgery (AATS) 2025 Expert Consensus Document: Surgical…](https://doi.org/10.1016/j.jtcvs.2025.04.003) (2025); [SAPIEN M3 Transcatheter Mitral Valve Replacement System premarket approval P250019](https://www.accessdata.fda.gov/cdrh_docs/pdf25/P250019B.pdf) (2025)
- <sub>`cardio-314`, checked by an AI acting as a specialist</sub>

**Relieve severe mitral stenosis during pregnancy with a balloon, or control it with drugs until birth?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* beta blocker, diuretic and rest / balloon valvotomy at expert center / early planned birth once the baby is mature
- *It depends on:* symptoms on beta blocker and diuretic, weeks of pregnancy, lung pressure, valve shape, clot in the left atrium, heart rhythm
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: valvular heart disease; ACOG: pregnancy and heart disease
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021)
- <sub>`cardio-315`, checked by an AI acting as a specialist</sub>

**Use warfarin or a direct oral anticoagulant for atrial fibrillation with mitral stenosis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* warfarin / direct oral anticoagulant when stenosis is mild or not rheumatic / improve INR support before any change
- *It depends on:* rheumatic or calcium-related cause, stenosis severity, INR control, bleeding risk, kidney function, access to INR checks
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: valvular heart disease; ACC/AHA: atrial fibrillation
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021)
- <sub>`cardio-316`, checked by an AI acting as a specialist</sub>

**Give preventive penicillin by injection or by mouth when rheumatic valve disease is severe?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* injection with fainting precautions / daily oral penicillin / other oral antibiotic if allergic
- *It depends on:* stenosis or leak severity, ejection fraction, symptoms, past faint after injection, penicillin allergy, ability to take daily tablets
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: penicillin reactions in rheumatic heart disease
- *Documents:* [Contemporary Diagnosis and Management of Rheumatic Heart Disease: Implications for Closing the…](https://doi.org/10.1161/cir.0000000000000921) (2020)
- <sub>`cardio-317`, checked by an AI acting as a specialist</sub>

**Stop long-term penicillin prevention after rheumatic fever?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop / continue until the next review / continue for life
- *It depends on:* age, years since last attack, lasting valve damage, contact with children or crowded housing, past valve surgery, missed doses
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: valvular heart disease; AHA: rheumatic heart disease
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021); [Contemporary Diagnosis and Management of Rheumatic Heart Disease: Implications for Closing the…](https://doi.org/10.1161/cir.0000000000000921) (2020)
- <sub>`cardio-318`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Myocarditis</b> (6)</summary>

**Admit to a monitored bed or send home a stable adult with likely myocarditis?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Monitored bed / Transfer to advanced heart center / Home with early MRI and cardiology visit
- *It depends on:* troponin trend, ejection fraction, ECG conduction change, arrhythmia or fainting, blood pressure, access to MRI and follow-up
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC: myocarditis expert consensus
- *Documents:* [2024 ACC Expert Consensus Decision Pathway on Strategies and Criteria for the Diagnosis and…](https://doi.org/10.1016/j.jacc.2024.10.080) (2025)
- <sub>`cardio-319`, checked by an AI acting as a specialist</sub>

**Biopsy the heart in suspected myocarditis, or rely on MRI?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI only / Urgent biopsy / MRI, then biopsy if no recovery
- *It depends on:* shock or rapid decline, heart block or ventricular arrhythmia, checkpoint inhibitor use, eosinophil count, response to usual care, time since onset
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC: myocarditis expert consensus; AHA: fulminant myocarditis
- *Documents:* [2024 ACC Expert Consensus Decision Pathway on Strategies and Criteria for the Diagnosis and…](https://doi.org/10.1016/j.jacc.2024.10.080) (2025)
- <sub>`cardio-320`, checked by an AI acting as a specialist</sub>

**Give high-dose steroids for fulminant myocarditis before the biopsy result is back?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroids now with biopsy planned / Biopsy first / Support without steroids
- *It depends on:* shock stage, fast decline, heart block or ventricular tachycardia, autoimmune disease or checkpoint inhibitor, active infection, biopsy access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC: myocarditis expert consensus; AHA: fulminant myocarditis
- *Documents:* [2024 ACC Expert Consensus Decision Pathway on Strategies and Criteria for the Diagnosis and…](https://doi.org/10.1016/j.jacc.2024.10.080) (2025)
- <sub>`cardio-321`, checked by an AI acting as a specialist</sub>

**Give immunoglobulin, steroids or neither to a child with acute myocarditis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Supportive care alone / Immunoglobulin / Steroids / Both
- *It depends on:* ejection fraction, shock or arrhythmia, features of multisystem inflammatory syndrome or Kawasaki disease, viral test, fluid tolerance, biopsy result
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: myocarditis in children
- <sub>`cardio-322`, checked by an AI acting as a specialist</sub>

**Give another mRNA COVID-19 vaccine dose after vaccine-related myocarditis?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No further mRNA dose / Different vaccine type after recovery / Delay and review each season
- *It depends on:* proof and severity of the first episode, time since recovery, age and sex, current COVID-19 risk, other vaccine type, patient preference
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CDC: COVID-19 vaccine clinical considerations; FDA: mRNA COVID-19 vaccine labeling
- <sub>`cardio-323`, checked by an AI acting as a specialist</sub>

**When can an athlete return to sport after myocarditis?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Return in stages / Extend restriction and retest / Restrict from competition
- *It depends on:* time since illness, troponin, ejection fraction, MRI scar, exercise test arrhythmia, symptoms
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: competitive athletes with cardiovascular abnormalities; ACC: myocarditis expert consensus
- *Documents:* [Clinical Considerations for Competitive Sports Participation for Athletes With Cardiovascular…](https://doi.org/10.1016/j.jacc.2024.12.025) (2025); [2024 ACC Expert Consensus Decision Pathway on Strategies and Criteria for the Diagnosis and…](https://doi.org/10.1016/j.jacc.2024.10.080) (2025)
- <sub>`cardio-107`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pericardial disease</b> (10)</summary>

**Admit a first episode of pericarditis or treat at home?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* treat at home with early recheck / admit for monitoring and cause search / observe overnight with repeat echo
- *It depends on:* fever, large effusion or tamponade signs, anticoagulant use, troponin rise, weak immunity or injury, response to first week of treatment
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC: pericarditis
- *Documents:* [2025 Concise Clinical Guidance: An ACC Expert Consensus Statement on the Diagnosis and…](https://doi.org/10.1016/j.jacc.2025.05.023) (2025)
- <sub>`cardio-324`, checked by an AI acting as a specialist</sub>

**Is it constriction or restrictive heart muscle disease in unexplained right heart failure?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Cardiac MRI or CT / Simultaneous left and right heart catheterization / Heart biopsy
- *It depends on:* prior surgery or radiation, septal bounce, respiratory flow variation, pericardial thickness, natriuretic peptide
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC: pericardial disease; ASE: multimodality imaging of pericardial disease
- <sub>`cardio-108`, checked by an AI acting as a specialist</sub>

**Add an interleukin-1 blocker or steroids when pericarditis keeps returning despite colchicine?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Interleukin-1 blocker / Low-dose steroid / Optimize NSAID and colchicine first / Pericardium removal at expert center
- *It depends on:* number of recurrences, C-reactive protein, MRI inflammation, steroid dependence, infection risk, underlying cause
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC: pericarditis; FDA: rilonacept labeling
- *Documents:* [2025 Concise Clinical Guidance: An ACC Expert Consensus Statement on the Diagnosis and…](https://doi.org/10.1016/j.jacc.2025.05.023) (2025)
- <sub>`cardio-109`, checked by an AI acting as a specialist</sub>

**Drain a large pericardial effusion now or observe?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Emergency drainage / Planned diagnostic drainage / Treat cause and repeat echo
- *It depends on:* blood pressure and pulse, chamber collapse on echo, growth rate, suspected infection or cancer, anticoagulation, aortic dissection signs
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACC: pericardial disease; ASE: multimodality imaging of pericardial disease
- <sub>`cardio-110`, checked by an AI acting as a specialist</sub>

**Drain cardiac tamponade by needle or in the operating room?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* echo-guided needle drain / surgical window / emergency chest opening / small needle removal while moving to surgery
- *It depends on:* aortic dissection or heart rupture, clotted or walled-off fluid, pus, fluid position on echo, blood pressure, INR and platelets
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASE: multimodality imaging of pericardial disease
- <sub>`cardio-325`, checked by an AI acting as a specialist</sub>

**Operate for constrictive pericarditis, or try anti-inflammatory drugs first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* trial of anti-inflammatory drugs then re-image / complete pericardium removal at expert center / diuretics and palliative care
- *It depends on:* C-reactive protein and MRI inflammation, months of symptoms, calcium, past radiation, liver and kidney function, heart muscle function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC: pericarditis; ASE: multimodality imaging of pericardial disease
- *Documents:* [2025 Concise Clinical Guidance: An ACC Expert Consensus Statement on the Diagnosis and…](https://doi.org/10.1016/j.jacc.2025.05.023) (2025)
- <sub>`cardio-326`, checked by an AI acting as a specialist</sub>

**Prevent return of a cancer-related effusion with a longer drain, a window or drug treatment?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* leave drain for several days / surgical window / drug placed in the sac / cancer treatment and comfort care
- *It depends on:* expected survival, tumor type and treatment options, how fast fluid returns, fitness for surgery, anticoagulant use, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`cardio-327`, checked by an AI acting as a specialist</sub>

**Which drug to pair with colchicine for a first episode of pericarditis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* NSAID with stomach protection / aspirin / low-dose steroid / colchicine alone
- *It depends on:* kidney function, recent heart attack, stomach bleeding, pregnancy weeks, anticoagulant use, autoimmune cause, interacting drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC: pericarditis
- *Documents:* [2025 Concise Clinical Guidance: An ACC Expert Consensus Statement on the Diagnosis and…](https://doi.org/10.1016/j.jacc.2025.05.023) (2025)
- <sub>`cardio-328`, checked by an AI acting as a specialist</sub>

**Pause or keep an anticoagulant when pericarditis or a new effusion is found?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* continue with repeat echo / change to intravenous heparin in hospital / pause until the effusion is stable
- *It depends on:* reason for the anticoagulant, effusion size and growth, tamponade signs, recent heart surgery or procedure, mechanical valve, INR
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`cardio-329`, checked by an AI acting as a specialist</sub>

**Allow return to sport or heavy work after pericarditis?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* return in steps now / wait and retest / longer rest with exercise test and monitor if heart muscle was involved
- *It depends on:* weeks since onset, chest pain, C-reactive protein, effusion on echo, troponin rise or MRI heart muscle damage, sport intensity
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ACC: competitive sports with cardiovascular abnormalities
- *Documents:* [Clinical Considerations for Competitive Sports Participation for Athletes With Cardiovascular…](https://doi.org/10.1161/cir.0000000000001297) (2025)
- <sub>`cardio-330`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Peripartum cardiomyopathy</b> (5)</summary>

**Is recovery likely enough to hold off a long-term pump or transplant in severe peripartum disease?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Drugs or temporary support and recheck at a set date / Long-term pump as a bridge to recovery / List for transplant now
- *It depends on:* ejection fraction at diagnosis, left ventricular size, right heart function, weeks since birth, inotrope or pump dependence, response to drugs, antibodies to donor tissue
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISHLT: heart transplant candidacy; AHA: specific dilated cardiomyopathies
- <sub>`cardio-383`, draft</sub>

**Add bromocriptine to heart failure drugs in new peripartum cardiomyopathy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Do not add / Add with anticoagulant after shared decision / Enroll in a trial
- *It depends on:* ejection fraction, days since birth, wish to breastfeed, clot risk and anticoagulant, blood pressure, trial availability
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: specific dilated cardiomyopathies; ACOG: pregnancy and heart disease
- *Documents:* [ACOG Practice Bulletin No. 212: Pregnancy and Heart Disease](https://doi.org/10.1097/aog.0000000000003243) (2019)
- <sub>`cardio-331`, checked by an AI acting as a specialist</sub>

**Deliver now or stabilize first when peripartum cardiomyopathy causes shock before birth?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stabilize on drugs, then deliver / Emergency cesarean / Temporary pump or ECMO first, then deliver
- *It depends on:* weeks of pregnancy, fetal heart tracing, lactate and drug needs, ejection fraction and right heart function, labor, pump team access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: pregnancy and heart disease; AHA: cardiovascular considerations in pregnancy
- *Documents:* [ACOG Practice Bulletin No. 212: Pregnancy and Heart Disease](https://doi.org/10.1097/aog.0000000000003243) (2019); [ELSO 2025 Narrative Guideline on Pregnant and Peripartum Extracorporeal Membrane Oxygenation](https://www.ovid.com/jnls/asaiojournal/fulltext/10.1097/mat.0000000000002556~elso-2025-narrative-guideline-on-pregnant-and-peripartum) (2025)
- <sub>`cardio-332`, checked by an AI acting as a specialist</sub>

**Start an anticoagulant for low ejection fraction around birth when no clot is seen?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Low-molecular-weight heparin / Warfarin after birth / No anticoagulant, repeat echo
- *It depends on:* ejection fraction, time before or after birth, bleeding or recent cesarean, atrial fibrillation, bromocriptine use, contrast echo quality
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: specific dilated cardiomyopathies; ACOG: pregnancy and heart disease
- *Documents:* [ACOG Practice Bulletin No. 212: Pregnancy and Heart Disease](https://doi.org/10.1097/aog.0000000000003243) (2019)
- <sub>`cardio-333`, checked by an AI acting as a specialist</sub>

**Advise for or against another pregnancy after peripartum cardiomyopathy?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Advise against with contraception plan / Specialist pregnancy with close echo follow-up / Retest heart function before deciding
- *It depends on:* current ejection fraction, lowest ejection fraction, time since recovery, current heart drugs, patient wishes, access to specialist care
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: pregnancy and heart disease; AHA: cardiovascular considerations in pregnancy
- *Documents:* [ACOG Practice Bulletin No. 212: Pregnancy and Heart Disease](https://doi.org/10.1097/aog.0000000000003243) (2019)
- <sub>`cardio-111`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Peripheral artery disease</b> (5)</summary>

**Is this cold painful leg viable enough for clot removal, and how fast?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Heparin and emergency surgery or catheter clot removal / Heparin and urgent CT angiography first / Heparin and close watch / Primary amputation
- *It depends on:* sensory loss, muscle weakness, Doppler signals, symptom duration, atrial fibrillation, previous bypass graft
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACC/AHA: peripheral artery disease
- *Documents:* [2024 ACC/AHA/AACVPR/APMA/ABC/SCAI/SVM/SVN/SVS/SIR/VESS Guideline for the Management of Lower…](https://doi.org/10.1161/cir.0000000000001251) (2024); [Peripheral Artery Disease in Acute Care Settings: Diagnosis and Management of Common…](https://doi.org/10.1161/cir.0000000000001479) (2026)
- <sub>`cardio-112`, checked by an AI acting as a specialist</sub>

**Which test next when ankle pressures are too stiff to read, or normal despite walking pain?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Toe pressure / Ankle test after exercise / Artery ultrasound / Look for spine or vein cause
- *It depends on:* ankle-brachial value, foot wound or rest pain, diabetes or kidney disease, pulses, spine symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: peripheral artery disease
- *Documents:* [2024 ACC/AHA/AACVPR/APMA/ABC/SCAI/SVM/SVN/SVS/SIR/VESS Guideline for the Management of Lower…](https://doi.org/10.1161/cir.0000000000001251) (2024)
- <sub>`cardio-334`, checked by an AI acting as a specialist</sub>

**Add low-dose rivaroxaban to aspirin in peripheral artery disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Aspirin plus low-dose rivaroxaban / Single antiplatelet drug / Short dual antiplatelet course
- *It depends on:* recent leg revascularization, bleeding history, kidney function, prior stroke, other antiplatelet drugs, amputation risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: peripheral artery disease; FDA: rivaroxaban labeling
- *Documents:* [2024 ACC/AHA/AACVPR/APMA/ABC/SCAI/SVM/SVN/SVS/SIR/VESS Guideline for the Management of Lower…](https://doi.org/10.1161/cir.0000000000001251) (2024); [Peripheral Artery Disease in Acute Care Settings: Diagnosis and Management of Common…](https://doi.org/10.1161/cir.0000000000001479) (2026)
- <sub>`cardio-015`, checked by an AI acting as a specialist</sub>

**Give cilostazol, exercise or a procedure referral for leg pain on walking?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Supervised or structured home exercise / Exercise plus cilostazol / Vascular referral for a procedure
- *It depends on:* walking distance and work limits, heart failure history, access to supervised exercise, antiplatelet drugs, rest pain or wound, drug interactions
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: peripheral artery disease; FDA: cilostazol label
- *Documents:* [2024 ACC/AHA/AACVPR/APMA/ABC/SCAI/SVM/SVN/SVS/SIR/VESS Guideline for the Management of Lower…](https://doi.org/10.1161/cir.0000000000001251) (2024); [Peripheral Artery Disease in Acute Care Settings: Diagnosis and Management of Common…](https://doi.org/10.1161/cir.0000000000001479) (2026)
- <sub>`cardio-335`, checked by an AI acting as a specialist</sub>

**Which blood thinners after a leg artery stent or bypass, and for how long?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Aspirin plus low-dose rivaroxaban / Two antiplatelet drugs for a set period / One antiplatelet drug / Full-dose anticoagulant with a separate reason
- *It depends on:* stent, vein graft or synthetic graft, bleeding risk, prior stroke, kidney function, another reason for an anticoagulant
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: peripheral artery disease; FDA: rivaroxaban labeling
- *Documents:* [2024 ACC/AHA/AACVPR/APMA/ABC/SCAI/SVM/SVN/SVS/SIR/VESS Guideline for the Management of Lower…](https://doi.org/10.1161/cir.0000000000001251) (2024)
- <sub>`cardio-336`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Preoperative heart assessment</b> (6)</summary>

**Order a stress test before major noncardiac surgery?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Proceed without testing / Natriuretic peptide first / Stress imaging / Coronary CT angiography
- *It depends on:* functional capacity, surgical risk, known coronary disease, new symptoms, urgency, whether the result would change the plan
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACC/AHA: perioperative management for noncardiac surgery; CCS: perioperative cardiac risk
- *Documents:* [2026 AHA/ACC/ACS/ASNC/HRS/SCA/SCCT/SCMR/SVM Guideline for Perioperative Cardiovascular…](https://doi.org/10.1161/cir.0000000000001472) (2026); [Canadian Cardiovascular Society Guidelines on Perioperative Cardiac Risk Assessment and…](https://doi.org/10.1016/j.cjca.2016.09.008) (2017)
- *Also faced in:* [Anesthesia and pain](anesthesia-and-pain.md)
- <sub>`cardio-113`, checked by an AI acting as a specialist</sub>

**Start a beta blocker before major noncardiac surgery?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Do not start / Start well ahead and adjust before surgery / Continue one already taken
- *It depends on:* days until surgery, angina or arrhythmia that needs one anyway, stress test ischemia, resting pulse and blood pressure, prior stroke
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: perioperative management for noncardiac surgery; CCS: perioperative cardiac risk
- *Documents:* [2026 AHA/ACC/ACS/ASNC/HRS/SCA/SCCT/SCMR/SVM Guideline for Perioperative Cardiovascular…](https://doi.org/10.1161/cir.0000000000001472) (2026); [Canadian Cardiovascular Society Guidelines on Perioperative Cardiac Risk Assessment and…](https://doi.org/10.1016/j.cjca.2016.09.008) (2017)
- <sub>`cardio-337`, checked by an AI acting as a specialist</sub>

**Start full-dose heparin for a heart attack in the days after surgery?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Correct bleeding, rate and pressure first / Aspirin alone / Heparin plus aspirin / Urgent angiography
- *It depends on:* ST elevation or shock, bleeding or anemia, wound site such as brain or spine, fast heart rate or low pressure as cause, surgeon view
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: perioperative management for noncardiac surgery; ACC/AHA: acute coronary syndromes
- *Documents:* [2026 AHA/ACC/ACS/ASNC/HRS/SCA/SCCT/SCMR/SVM Guideline for Perioperative Cardiovascular…](https://doi.org/10.1161/cir.0000000000001472) (2026); [Diagnosis and Management of Patients With Myocardial Injury After Noncardiac Surgery: A…](https://doi.org/10.1161/cir.0000000000001024) (2021)
- <sub>`cardio-338`, checked by an AI acting as a specialist</sub>

**Treat severe aortic stenosis before urgent noncardiac surgery, or go ahead with close monitoring?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Go ahead with invasive monitoring / Transcatheter valve first / Balloon opening as a bridge / Smaller or no operation
- *It depends on:* symptoms, ejection fraction, how many days surgery can wait, bleeding risk of surgery, valve anatomy, frailty
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: perioperative management for noncardiac surgery; ACC/AHA: valvular heart disease
- *Documents:* [2026 AHA/ACC/ACS/ASNC/HRS/SCA/SCCT/SCMR/SVM Guideline for Perioperative Cardiovascular…](https://doi.org/10.1161/cir.0000000000001472) (2026); [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021)
- <sub>`cardio-339`, checked by an AI acting as a specialist</sub>

**Delay noncardiac surgery because of a recent coronary stent?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Delay surgery / Proceed on aspirin / Proceed on dual therapy / Bridge with intravenous antiplatelet drug
- *It depends on:* months since stent, reason for stent, harm from waiting, surgical bleeding risk, stent complexity, antiplatelet drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: perioperative management for noncardiac surgery; ACC: antiplatelet therapy in atherosclerotic disease
- *Documents:* [2026 AHA/ACC/ACS/ASNC/HRS/SCA/SCCT/SCMR/SVM Guideline for Perioperative Cardiovascular…](https://doi.org/10.1161/cir.0000000000001472) (2026); [Antiplatelet Therapy in the Management of Atherosclerotic Cardiovascular Disease: 2026 ACC…](https://doi.org/10.1016/j.jacc.2026.05.037) (2026)
- *Also faced in:* [Anesthesia and pain](anesthesia-and-pain.md)
- <sub>`cardio-114`, checked by an AI acting as a specialist</sub>

**Check troponin daily after major surgery in a patient without symptoms?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Daily troponin for two or three days / Test only if symptoms or unstable / No testing
- *It depends on:* age, known vascular disease, natriuretic peptide before surgery, type of surgery, baseline troponin, plan for a raised result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: myocardial injury after noncardiac surgery; CCS: perioperative cardiac risk
- *Documents:* [2026 AHA/ACC/ACS/ASNC/HRS/SCA/SCCT/SCMR/SVM Guideline for Perioperative Cardiovascular…](https://doi.org/10.1161/cir.0000000000001472) (2026); [Diagnosis and Management of Patients With Myocardial Injury After Noncardiac Surgery: A…](https://doi.org/10.1161/cir.0000000000001024) (2021); [Canadian Cardiovascular Society Guidelines on Perioperative Cardiac Risk Assessment and…](https://doi.org/10.1016/j.cjca.2016.09.008) (2017)
- <sub>`cardio-340`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Prosthetic heart valve</b> (11)</summary>

**Is a rising gradient across a tissue valve from clot, wear, infection or a valve that is too small?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Cardiac CT / Transesophageal echocardiogram / Trial of anticoagulant / Repeat echocardiogram
- *It depends on:* gradient at baseline, time since implant, CT leaflet motion, fever and cultures, anticoagulant use, body size
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASE: prosthetic valve evaluation; ACC/AHA: valvular heart disease
- *Documents:* [Cardiac Computed Tomography for Prosthetic Heart Valve Assessment: An Expert Consensus…](https://doi.org/10.1016/j.jacc.2025.05.035) (2025); [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021)
- <sub>`cardio-115`, checked by an AI acting as a specialist</sub>

**Close a leak beside a replacement valve that is causing red cell breakdown or heart failure?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* catheter plug / repeat surgery / iron, folate and transfusion with follow-up
- *It depends on:* blood need and hemolysis tests, heart failure symptoms, active infection, leak size and site, valve rocking, surgical risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: valvular heart disease
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021)
- <sub>`cardio-341`, checked by an AI acting as a specialist</sub>

**Give clot-dissolving drugs or operate for a blocked mechanical valve?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Slow clot-dissolving infusion / Emergency surgery / Heparin with close imaging
- *It depends on:* shock or heart failure severity, clot size, valve side, stroke or bleeding history, INR history, surgical access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: valvular heart disease; ASE: prosthetic valve evaluation
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021)
- <sub>`cardio-117`, checked by an AI acting as a specialist</sub>

**Give warfarin, a direct oral anticoagulant or aspirin in the first months after a tissue valve?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* aspirin alone / warfarin for the first months / direct oral anticoagulant for atrial fibrillation
- *It depends on:* surgical or transcatheter valve, valve position, atrial fibrillation, bleeding risk, recent stent, past clot
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: valvular heart disease
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021)
- <sub>`cardio-342`, checked by an AI acting as a specialist</sub>

**Start an anticoagulant for thickened leaflets seen on CT after a transcatheter valve?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* start warfarin or a direct oral anticoagulant and rescan / keep aspirin and repeat echo / repeat CT before deciding
- *It depends on:* gradient rise, leaflet movement on CT, stroke or mini-stroke, atrial fibrillation, bleeding risk, present blood thinner
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: valvular heart disease; SCCT: CT of prosthetic heart valves
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021); [Cardiac Computed Tomography for Prosthetic Heart Valve Assessment: An Expert Consensus…](https://doi.org/10.1016/j.jacc.2025.05.035) (2025)
- <sub>`cardio-343`, checked by an AI acting as a specialist</sub>

**Treat a worn-out tissue valve with a new valve inside it, or by repeat surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* transcatheter valve inside the old one / repeat surgery / drugs and palliative care
- *It depends on:* valve size and position, coronary blockage risk on CT, infection or leak beside the valve, surgical risk, life expectancy
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACC/AHA: valvular heart disease; SCCT: CT of prosthetic heart valves
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021); [Cardiac Computed Tomography for Prosthetic Heart Valve Assessment: An Expert Consensus…](https://doi.org/10.1016/j.jacc.2025.05.035) (2025)
- <sub>`cardio-344`, checked by an AI acting as a specialist</sub>

**Bridge with heparin when warfarin is stopped for surgery in a mechanical valve patient?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bridge before and after / Stop without bridging / Operate without stopping warfarin / Heparin after surgery only
- *It depends on:* valve position and type, atrial fibrillation, prior clot, ejection fraction, procedure bleeding risk, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: valvular heart disease; CHEST: perioperative antithrombotic management
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021); [2026 AHA/ACC/ACS/ASNC/HRS/SCA/SCCT/SCMR/SVM Guideline for Perioperative Cardiovascular…](https://doi.org/10.1161/cir.0000000000001472) (2026)
- <sub>`cardio-118`, checked by an AI acting as a specialist</sub>

**Continue warfarin or change to heparin in early pregnancy with a mechanical valve?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue low-dose warfarin / Monitored low-molecular-weight heparin early then warfarin / Monitored low-molecular-weight heparin throughout / Intravenous heparin in hospital
- *It depends on:* gestational age, warfarin dose needed, valve position, access to anti-Xa testing, prior valve clot, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: valvular heart disease; ACOG: pregnancy and heart disease
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021)
- <sub>`cardio-119`, checked by an AI acting as a specialist</sub>

**Which INR range, with or without aspirin, for this mechanical valve?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* standard range alone / higher range / standard range plus low-dose aspirin / lower range for an approved aortic model
- *It depends on:* valve position and model, atrial fibrillation, past clot, ejection fraction, bleeding history, separate reason for aspirin
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: valvular heart disease
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021)
- <sub>`cardio-345`, checked by an AI acting as a specialist</sub>

**Reverse warfarin fully in a mechanical valve patient with life-threatening bleeding?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* clotting factor concentrate plus low-dose vitamin K / clotting factor concentrate alone / hold warfarin and control the bleeding site
- *It depends on:* bleeding site and speed, INR, valve position, past valve clot, planned surgery or endoscopy, time since last dose
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: valvular heart disease; ACC: bleeding on oral anticoagulants
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021)
- <sub>`cardio-346`, checked by an AI acting as a specialist</sub>

**When to restart anticoagulation after a brain or gut bleed with a mechanical valve?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* restart intravenous heparin within days / wait one to two weeks and rescan / wait longer with team review
- *It depends on:* bleed site and cause treated or not, repeat brain scan, valve position, atrial fibrillation, past clot, blood pressure control
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: valvular heart disease; AHA/ASA: intracerebral hemorrhage
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021)
- <sub>`cardio-347`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pulmonary embolism</b> (1)</summary>

**Add catheter or clot-dissolving treatment to anticoagulation for a lung clot with right heart strain?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Anticoagulant alone with monitoring / Catheter-directed treatment / Full-dose clot-dissolving drug / Surgical or heart-lung support team call
- *It depends on:* blood pressure and lactate, right ventricle size, troponin, oxygen need, bleeding risk, clot location on CT
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ACC: acute pulmonary embolism
- *Documents:* [2026 AHA/ACC/ACCP/ACEP/CHEST/SCAI/SHM/SIR/SVM/SVN Guideline for the Evaluation and Management…](https://doi.org/10.1016/j.jacc.2025.11.005) (2026); [Top Things to Know: 2026 Guideline for the Evaluation and Management of Acute Pulmonary…](https://professional.heart.org/en/science-news/2026-guideline-for-the-evaluation-and-management-of-acute-pulmonary-embolism/top-things-to-know) (2026); [Intervention in Acute Pulmonary Embolism: A Comparison of the 2026 AHA/ACC and 2019 ESC…](https://doi.org/10.1016/j.jacadv.2026.102957) (2026); [2026 AHA/ACC/ACCP/ACEP/CHEST/SCAI/SHM/SIR/SVM/SVN Guideline for the Evaluation and Management…](https://doi.org/10.1161/cir.0000000000001415) (2026); [ACR Appropriateness Criteria® Management of Acute Pulmonary Embolism](https://doi.org/10.1016/j.jacr.2025.08.039) (2025)
- *Also faced in:* [Critical care](critical-care.md), [Hematology and transfusion](hematology-and-transfusion.md), [Pulmonology and sleep](pulmonology-and-sleep.md), [Radiology](radiology.md)
- <sub>`cardio-348`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pulmonary hypertension</b> (3)</summary>

**Go on to right heart catheterization when an echocardiogram suggests raised lung artery pressure?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Right heart catheterization / Treat left heart or lung disease and re-image / Lung perfusion scan first / Observe
- *It depends on:* estimated pressure, right ventricle size and function, left heart disease, lung disease, scleroderma, unexplained breathlessness
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* CHEST: pulmonary arterial hypertension; AHA: right-sided heart failure
- *Also faced in:* [Pulmonology and sleep](pulmonology-and-sleep.md)
- <sub>`cardio-120`, checked by an AI acting as a specialist</sub>

**Is pulmonary hypertension due to left heart or lung vessel disease when wedge pressure is borderline?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Fluid or exercise challenge / Measure left ventricular pressure directly / Treat as left heart disease / Refer to specialist center
- *It depends on:* wedge pressure tracing, recent diuretics, left atrial size, obesity and diabetes, atrial fibrillation, pulmonary vascular resistance
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CHEST: pulmonary arterial hypertension; ACC: heart failure with preserved ejection fraction pathway
- <sub>`cardio-121`, checked by an AI acting as a specialist</sub>

**Use pulmonary arterial hypertension drugs when left heart disease is also present?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Do not use / Trial of drug at pulmonary hypertension center / Optimize left heart treatment and repeat catheterization
- *It depends on:* wedge pressure, pulmonary vascular resistance, right heart function, response to diuretics, lung clot scan, risk factors for left heart disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CHEST: pulmonary arterial hypertension; ACC: heart failure with preserved ejection fraction pathway
- <sub>`cardio-122`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>QT prolongation</b> (3)</summary>

**Get an ECG before adding a QT-lengthening antibiotic, antifungal or cancer drug?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* ECG before the first dose / Start now and ECG soon after / Choose another drug / No ECG
- *It depends on:* other QT drugs, age and sex, potassium and magnesium, heart failure or slow pulse, kidney or liver disease, past QT value
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AHA: drug-induced arrhythmias
- *Documents:* [Drug-Induced Arrhythmias: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000000905) (2020)
- <sub>`cardio-349`, checked by an AI acting as a specialist</sub>

**What next when torsades keeps returning after intravenous magnesium?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Faster temporary pacing / Isoproterenol for drug-caused cases / Raise potassium and repeat magnesium / Beta blocker for inherited cases
- *It depends on:* heart rate and pauses, potassium, drug-caused or inherited long QT, drug still in the body, pacemaker in place, blood pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: drug-induced arrhythmias; HRS: electrical storm
- *Documents:* [Management of patients with an electrical storm or clustered ventricular arrhythmias: a…](https://doi.org/10.1093/europace/euae049) (2024); [Drug-Induced Arrhythmias: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000000905) (2020)
- <sub>`cardio-350`, checked by an AI acting as a specialist</sub>

**Continue, change or stop a QT-prolonging drug when the corrected QT interval lengthens?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue with repeat ECG / Correct electrolytes and reduce dose / Stop and switch drug / Move to telemetry
- *It depends on:* QT value and change, potassium and magnesium, heart rate and pauses, other QT drugs, need for the drug, bundle branch block
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AHA: drug-induced arrhythmias; FDA: drug labeling
- *Documents:* [Drug-Induced Arrhythmias: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000000905) (2020)
- *Also faced in:* [Medication safety and care transitions](medication-safety-and-care-transitions.md)
- <sub>`cardio-142`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Right heart failure</b> (4)</summary>

**Intubate or avoid intubation in a tiring patient with acute right heart failure?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* High-flow oxygen and vasopressor first / Intubate with vasopressor running / Awake ECMO
- *It depends on:* oxygen and carbon dioxide level, blood pressure on vasopressor, cause such as lung clot, alertness, right ventricle size, ECMO team access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: right-sided heart failure; HFSA: right heart failure
- *Documents:* [HFSA Scientific Statement on Right Heart Failure](https://doi.org/10.1016/j.cardfail.2026.04.026) (2026)
- <sub>`cardio-351`, checked by an AI acting as a specialist</sub>

**Add a right-sided pump when drugs fail in acute right heart failure?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Catheter right-sided pump / Venoarterial ECMO / Pumps for both sides / Continue drugs and inhaled vasodilator
- *It depends on:* cause and chance of recovery, left heart function, oxygenation, lung artery pressure, leg and neck vein access, exit plan
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HFSA: right heart failure; AHA: right-sided heart failure
- *Documents:* [HFSA Scientific Statement on Right Heart Failure](https://doi.org/10.1016/j.cardfail.2026.04.026) (2026)
- <sub>`cardio-352`, checked by an AI acting as a specialist</sub>

**Which step next for leg swelling and ascites that persist in chronic right heart failure?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Combine loop and other diuretics / Drain ascites / Right heart catheterization to find the cause / Refer for tricuspid treatment or palliative care
- *It depends on:* severe tricuspid leak, kidney function, potassium, liver scarring, constriction or left heart disease, diuretic absorption
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HFSA: right heart failure; AHA: right-sided heart failure
- *Documents:* [HFSA Scientific Statement on Right Heart Failure](https://doi.org/10.1016/j.cardfail.2026.04.026) (2026)
- <sub>`cardio-353`, checked by an AI acting as a specialist</sub>

**Give fluid, diuretic or vasopressor first in acute right heart failure with low blood pressure?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Small fluid trial / Diuretic / Vasopressor / Inhaled lung vessel dilator or mechanical support
- *It depends on:* neck vein pressure, right ventricle size on echo, lactate, cause, oxygen level, urine output
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: right-sided heart failure; ACC/AHA/HFSA: heart failure
- *Documents:* [HFSA Scientific Statement on Right Heart Failure](https://doi.org/10.1016/j.cardfail.2026.04.026) (2026)
- <sub>`cardio-123`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Spontaneous coronary dissection</b> (6)</summary>

**Repeat the angiogram when chest pain returns after a spontaneous coronary artery tear?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Urgent repeat angiogram / CT coronary angiography / Stress imaging / Treat spasm or small-vessel pain with drugs
- *It depends on:* days since the tear, ECG and troponin change, artery involved, pain at rest or on effort, wall motion, pain with periods
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: spontaneous coronary artery dissection
- *Documents:* [Spontaneous Coronary Artery Dissection: Current State of the Science: A Scientific Statement…](https://doi.org/10.1161/cir.0000000000000564) (2018)
- <sub>`cardio-354`, checked by an AI acting as a specialist</sub>

**Scan other arteries from head to pelvis after a spontaneous coronary artery tear?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT angiography head to pelvis / MR angiography / Scan only areas with symptoms / No scan
- *It depends on:* headache or pulsing ear noise, high blood pressure, neck or belly bruit, family aneurysm or tears, kidney function, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: spontaneous coronary artery dissection; AHA: fibromuscular dysplasia
- *Documents:* [Spontaneous Coronary Artery Dissection: Current State of the Science: A Scientific Statement…](https://doi.org/10.1161/cir.0000000000000564) (2018)
- <sub>`cardio-355`, checked by an AI acting as a specialist</sub>

**Treat a spontaneous coronary artery tear with drugs alone or try to reopen the artery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Medical therapy with inpatient monitoring / Stenting / Bypass surgery
- *It depends on:* ongoing pain, blood flow in the artery, left main involvement, shock, arrhythmia, recent childbirth
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: spontaneous coronary artery dissection; ACC/AHA: acute coronary syndromes
- *Documents:* [Spontaneous Coronary Artery Dissection: Current State of the Science: A Scientific Statement…](https://doi.org/10.1161/cir.0000000000000564) (2018)
- <sub>`cardio-124`, checked by an AI acting as a specialist</sub>

**Give one or two antiplatelet drugs after a spontaneous coronary artery tear treated without a stent?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Aspirin alone / Two drugs briefly then aspirin / Two drugs for a year / No long-term antiplatelet drug
- *It depends on:* stent or no stent, heavy periods, blood in the artery wall, bleeding risk, recurrence, pregnancy or breastfeeding
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: spontaneous coronary artery dissection
- *Documents:* [Spontaneous Coronary Artery Dissection: Current State of the Science: A Scientific Statement…](https://doi.org/10.1161/cir.0000000000000564) (2018)
- <sub>`cardio-356`, checked by an AI acting as a specialist</sub>

**Stop or keep hormonal contraception or menopause hormones after a spontaneous coronary artery tear?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Change to a non-hormonal option / Hormone-releasing device in the uterus / Keep hormones after shared review
- *It depends on:* type and dose of hormone, pregnancy risk, severity of menopause symptoms, heavy periods on antiplatelet drugs, past recurrence, patient wishes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: spontaneous coronary artery dissection
- *Documents:* [Spontaneous Coronary Artery Dissection: Current State of the Science: A Scientific Statement…](https://doi.org/10.1161/cir.0000000000000564) (2018)
- <sub>`cardio-357`, checked by an AI acting as a specialist</sub>

**Advise against future pregnancy after a spontaneous coronary artery tear?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Advise avoiding pregnancy / Joint cardiology and obstetric counseling / Review contraception choice
- *It depends on:* ejection fraction, recurrence history, link to earlier pregnancy, time since event, current drugs, patient wishes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AHA: spontaneous coronary artery dissection; ACOG: pregnancy and heart disease
- *Documents:* [Spontaneous Coronary Artery Dissection: Current State of the Science: A Scientific Statement…](https://doi.org/10.1161/cir.0000000000000564) (2018)
- <sub>`cardio-125`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Stress testing</b> (3)</summary>

**Exercise on a treadmill or use a drug for this stress test?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Exercise test / Vessel-widening drug / Dobutamine
- *It depends on:* able to walk briskly, bundle branch block or pacing, asthma, recent caffeine, blood pressure, question about exercise symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASNC: stress protocols and tracers; ASE: stress echocardiography
- <sub>`cardio-433`, draft</sub>

**Go ahead with today's stress test after caffeine or a beta blocker that morning?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Go ahead as planned / Switch to a different stressor / Rebook with clearer instructions
- *It depends on:* type of stress planned, hours since caffeine, diagnosing or checking treatment, heart rate at rest, wait for a new slot
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASNC: stress protocols and tracers
- <sub>`cardio-434`, draft</sub>

**Stop this treadmill test before the target heart rate is reached?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop now and recover lying down / Continue this stage with the doctor at the side / Stop and finish with a drug stress test
- *It depends on:* chest pain or dizziness, blood pressure fall or surge, ST change, new arrhythmia, patient asks to stop, information already gained
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: exercise standards for testing
- <sub>`cardio-435`, draft</sub>

</details>

<details>
<summary><b>Supraventricular tachycardia</b> (6)</summary>

**Test pathway risk in a young person with ventricular pre-excitation on ECG but no symptoms?**

- *When:* Risk and prognosis · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Exercise test first / Invasive electrophysiology study with possible ablation / Observe with symptom advice
- *It depends on:* intermittent pre-excitation, loss of pre-excitation on exercise, age, sport or job, structural heart disease, pathway location
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* PACES/HRS: asymptomatic pre-excitation in the young; ACC/AHA/HRS: supraventricular tachycardia
- *Documents:* [Clinical Considerations for Competitive Sports Participation for Athletes With Cardiovascular…](https://doi.org/10.1016/j.jacc.2024.12.025) (2025); [PACES/HRS expert consensus statement on the management of the asymptomatic young patient with…](https://doi.org/10.1016/j.hrthm.2012.03.050) (2012)
- <sub>`cardio-126`, checked by an AI acting as a specialist</sub>

**Ablate or use drugs for atrial tachycardia that keeps returning or weakens the heart?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Catheter ablation / Beta blocker or calcium channel blocker / Antiarrhythmic drug / Observe brief episodes
- *It depends on:* ejection fraction, constant or brief episodes, structural or congenital heart disease, drugs tried, likely site of origin, child or adult
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HRS: atrial tachycardia; ACC/AHA/HRS: supraventricular tachycardia
- *Documents:* [Management of patients with atrial tachycardia: a clinical consensus statement of the European…](https://doi.org/10.1093/europace/euaf324) (2025); [2015 ACC/AHA/HRS Guideline for the Management of Adult Patients With Supraventricular…](https://doi.org/10.1016/j.jacc.2015.08.856) (2016)
- <sub>`cardio-358`, checked by an AI acting as a specialist</sub>

**Offer ablation, daily drugs or self-treatment for recurrent supraventricular tachycardia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Catheter ablation / Daily preventive drug / Pill or etripamil nasal spray when needed / Vagal maneuvers only
- *It depends on:* episode frequency, mechanism, pre-excitation, heart failure or faintness, pregnancy plans, occupation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/HRS: supraventricular tachycardia; FDA: etripamil label
- *Documents:* [2015 ACC/AHA/HRS Guideline for the Management of Adult Patients With Supraventricular…](https://doi.org/10.1016/j.jacc.2015.08.856) (2016); [FDA Update: Agency Approves Etripamil Nasal Spray to Treat Paroxysmal Supraventricular…](https://www.acc.org/Latest-in-Cardiology/Articles/2025/12/16/14/46/FDA-Update-Agency-Approves-Etripamil-Nasal-Spray) (2025)
- <sub>`cardio-127`, checked by an AI acting as a specialist</sub>

**Prevent repeated supraventricular tachycardia in pregnancy with a drug, ablation or treat attacks only?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat attacks only / Daily beta blocker / Flecainide or another specialist drug / Ablation with little or no X-ray
- *It depends on:* trimester, attack frequency and faintness, pre-excitation, heart disease, fetal growth, response to earlier treatment
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HRS: arrhythmias in pregnancy; ACC/AHA/HRS: supraventricular tachycardia
- *Documents:* [2023 HRS expert consensus statement on the management of arrhythmias during pregnancy](https://doi.org/10.1016/j.hrthm.2023.05.017) (2023); [2015 ACC/AHA/HRS Guideline for the Management of Adult Patients With Supraventricular…](https://doi.org/10.1016/j.jacc.2015.08.856) (2016)
- <sub>`cardio-359`, checked by an AI acting as a specialist</sub>

**Slow the rate or only treat the lung illness in multifocal atrial tachycardia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat the lung illness and electrolytes only / Add verapamil or diltiazem / Add cautious beta blocker
- *It depends on:* oxygen level, theophylline or bronchodilator use, potassium and magnesium, blood pressure, wheeze, ejection fraction
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA/HRS: supraventricular tachycardia
- *Documents:* [2015 ACC/AHA/HRS Guideline for the Management of Adult Patients With Supraventricular…](https://doi.org/10.1016/j.jacc.2015.08.856) (2016)
- <sub>`cardio-360`, checked by an AI acting as a specialist</sub>

**Start a preventive drug after an infant's first supraventricular tachycardia, or teach and watch?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Propranolol / Another drug such as flecainide or sotalol, started in hospital / No drug, teach pulse checks and watch
- *It depends on:* age and prematurity, heart failure at presentation, pre-excitation, heart function and structure, blood sugar and feeding, family able to check the pulse
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: arrhythmia drugs in the fetus and newborn
- *Documents:* [Correction to: Pharmacological Management of Cardiac Arrhythmias in the Fetal and Neonatal…](https://doi.org/10.1161/cir.0000000000001226) (2024)
- <sub>`cardio-361`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Takotsubo cardiomyopathy</b> (3)</summary>

**Go to angiography when chest pain after a severe stress looks like takotsubo?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Emergency angiography / CT coronary angiography / Bedside echo and defer angiography
- *It depends on:* ST elevation, troponin compared with wall motion loss, wall motion beyond one artery, bleeding or brain injury, age and sex, ongoing pain
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACC/AHA: acute coronary syndromes; ACC/AHA: evaluation of chest pain
- *Documents:* [2025 ACC/AHA/ACEP/NAEMSP/SCAI Guideline for the Management of Patients With Acute Coronary…](https://doi.org/10.1161/cir.0000000000001309) (2025)
- <sub>`cardio-362`, checked by an AI acting as a specialist</sub>

**Start a short anticoagulant course for takotsubo with a still apex and no visible clot?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Anticoagulate until motion recovers / Repeat contrast echo in days / No anticoagulant
- *It depends on:* ejection fraction, apical motion, troponin level, contrast echo or MRI, bleeding or recent brain bleed, prior clot
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: left ventricular thrombus
- *Documents:* [Management of Patients at Risk for and With Left Ventricular Thrombus: A Scientific Statement…](https://doi.org/10.1161/cir.0000000000001092) (2022)
- <sub>`cardio-363`, checked by an AI acting as a specialist</sub>

**Which support for low blood pressure in takotsubo when the outflow tract may be blocked?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fluids with vasoconstrictor or short beta blocker / Inotrope only once echo excludes obstruction / Temporary pump
- *It depends on:* outflow gradient on echo, mitral leak, congestion, right ventricle involvement, lactate, inotrope already running
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: cardiogenic shock; ACC: cardiogenic shock clinical guidance
- *Documents:* [2025 Concise Clinical Guidance: An ACC Expert Consensus Statement on the Evaluation and…](https://doi.org/10.1016/j.jacc.2025.02.018) (2025)
- <sub>`cardio-364`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Thoracic aortic aneurysm</b> (3)</summary>

**Refer a thoracic aortic aneurysm for planned repair, or keep watching it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgical referral now / Imaging at shorter intervals / Blood pressure control and usual imaging
- *It depends on:* aortic width for body size, growth rate, gene or connective tissue disorder, bicuspid valve, family dissection, surgical risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: aortic disease
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022)
- <sub>`cardio-365`, checked by an AI acting as a specialist</sub>

**How often to image the aorta in an adult with a bicuspid aortic valve?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* repeat yearly / repeat every few years / one CT or MRI then echo follow-up / no routine imaging if width is normal
- *It depends on:* aortic width and place, growth since last scan, family dissection, coarctation, valve disease severity, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: aortic disease; ACC/AHA: valvular heart disease
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022)
- <sub>`cardio-366`, checked by an AI acting as a specialist</sub>

**Is apparent aneurysm growth between two scans real or a measurement difference?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Remeasure side by side / Repeat gated CT or MRI early / Accept growth and refer
- *It depends on:* scan type, ECG gating, measurement level and plane, interval, size of change, reader
- *AI:* ● recommends. Today: authorized product, such as RapidAI Rapid Aortic
- *Guidance to check:* ACC/AHA: aortic disease; SCCT: thoracic aorta CT
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022)
- <sub>`cardio-128`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Tricuspid regurgitation</b> (3)</summary>

**Refer for transcatheter tricuspid treatment when severe leak causes symptoms despite diuretics?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Edge-to-edge repair / Transcatheter replacement / Surgery / Continue diuretics with palliative care
- *It depends on:* right ventricular function, lung pressure, pacing lead across valve, valve anatomy, kidney and liver function, frailty
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACC: tricuspid regurgitation decision pathway; CMS: transcatheter tricuspid valve coverage
- *Documents:* [10 Issues for the Clinician in Tricuspid Regurgitation Evaluation and Management: 2025 ACC…](https://doi.org/10.1016/j.jacc.2025.07.002) (2026)
- <sub>`cardio-016`, checked by an AI acting as a specialist</sub>

**Remove or move a pacing lead that is making the tricuspid valve leak badly?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* extract and place a lead that avoids the valve / keep the lead and treat with diuretics / valve surgery / transcatheter valve after lead planning
- *It depends on:* proof on 3D echo that the lead pins the leaflet, age of the lead, pacing dependence, right heart function, extraction risk, infection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HRS: lead management and extraction; ACC: tricuspid regurgitation decision pathway
- *Documents:* [2026 HRS/AHA/APHRS/EHRA/IDSA/LAHRS/PACES/STS expert consensus statement update on…](https://doi.org/10.1016/j.hrthm.2026.04.015) (2026); [10 Issues for the Clinician in Tricuspid Regurgitation Evaluation and Management: 2025 ACC…](https://doi.org/10.1016/j.jacc.2025.07.002) (2026)
- <sub>`cardio-367`, checked by an AI acting as a specialist</sub>

**Replace damaged valves in carcinoid heart disease, and before or after tumor treatment?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* valve surgery first with hormone cover / control tumor and hormones first / transcatheter valve at expert center / diuretics and palliative care
- *It depends on:* right heart failure symptoms, right ventricular size, tumor control and expected survival, hormone level, liver function, planned liver surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: symptom management of neuroendocrine tumors; NANETS: small bowel neuroendocrine tumors
- *Documents:* [Symptom Management for Well-Differentiated Gastroenteropancreatic Neuroendocrine Tumors: ASCO…](https://doi.org/10.1200/op-25-00133) (2026)
- *Also faced in:* [Oncology](oncology.md)
- <sub>`cardio-368`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Ventricular arrhythmia</b> (11)</summary>

**Which tests after a first sustained ventricular tachycardia when the echocardiogram looks normal?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Cardiac MRI plus coronary imaging / Add PET for sarcoidosis / Add gene test and electrophysiology study / Treat as benign outflow type without more tests
- *It depends on:* ECG shape of the tachycardia, age, family history, heart block or lung disease, coronary risk factors, exercise trigger
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/HRS: ventricular arrhythmias
- *Documents:* [2017 AHA/ACC/HRS Guideline for Management of Patients With Ventricular Arrhythmias and the…](https://doi.org/10.1016/j.jacc.2017.10.054) (2018)
- <sub>`cardio-369`, checked by an AI acting as a specialist</sub>

**Treat a regular wide-complex tachycardia as ventricular or as a supraventricular rhythm?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Immediate cardioversion / Antiarrhythmic infusion / Adenosine trial with pads on
- *It depends on:* blood pressure, prior heart attack, baseline bundle branch block, ECG morphology, accessory pathway history
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACC/AHA/HRS: supraventricular tachycardia; ACC/AHA/HRS: ventricular arrhythmias
- *Documents:* [2017 AHA/ACC/HRS Guideline for Management of Patients With Ventricular Arrhythmias and the…](https://doi.org/10.1016/j.jacc.2017.10.054) (2018); [2015 ACC/AHA/HRS Guideline for the Management of Adult Patients With Supraventricular…](https://doi.org/10.1016/j.jacc.2015.08.856) (2016)
- <sub>`cardio-129`, checked by an AI acting as a specialist</sub>

**Is the risk of collapse high enough to plan a heart pump during ventricular tachycardia ablation?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Ablate in normal rhythm without a pump / Pump on standby / Pump from the start / Treat heart failure first and delay
- *It depends on:* ejection fraction, recent storm or shock, heart failure class, lung disease, rhythm tolerated or not, type of sedation, leg artery disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HRS: catheter ablation of ventricular arrhythmias
- *Documents:* [Periprocedural acute haemodynamic decompensation during substrate-based ablation of…](https://doi.org/10.1093/europace/euae145) (2024)
- <sub>`cardio-385`, draft</sub>

**Ablate or start a drug after the first defibrillator shock for scar-related ventricular tachycardia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Catheter ablation / Amiodarone / Sotalol / Reprogram the device and raise the beta blocker
- *It depends on:* scar cause, ejection fraction, current antiarrhythmic, thyroid and lung disease, kidney function and QT interval, frailty
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/HRS: ventricular arrhythmias; HRS: catheter ablation of ventricular arrhythmias
- *Documents:* [2017 AHA/ACC/HRS Guideline for Management of Patients With Ventricular Arrhythmias and the…](https://doi.org/10.1016/j.jacc.2017.10.054) (2018)
- <sub>`cardio-370`, checked by an AI acting as a specialist</sub>

**Ablate, change drugs or block nerves for repeated defibrillator shocks from ventricular tachycardia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Sedation, beta blocker and antiarrhythmic with reprogramming / Urgent ablation / Nerve block in the neck / Circulatory support as a bridge
- *It depends on:* blood pressure and shock, ischemia, potassium and magnesium, current antiarrhythmic and thyroid state, scar cause, QT interval
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HRS: electrical storm; ACC/AHA/HRS: ventricular arrhythmias
- *Documents:* [Management of patients with an electrical storm or clustered ventricular arrhythmias: a…](https://doi.org/10.1093/europace/euae049) (2024); [2017 AHA/ACC/HRS Guideline for Management of Patients With Ventricular Arrhythmias and the…](https://doi.org/10.1016/j.jacc.2017.10.054) (2018)
- <sub>`cardio-130`, checked by an AI acting as a specialist</sub>

**Give verapamil or shock for ventricular tachycardia from the left bundle fibers in a young adult?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Verapamil in a monitored bed / Synchronized shock / Another antiarrhythmic drug / Ablation referral after conversion
- *It depends on:* blood pressure, ECG pattern confirmed by an expert, known heart disease, past verapamil response, pre-excitation, pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/HRS: ventricular arrhythmias
- *Documents:* [2017 AHA/ACC/HRS Guideline for Management of Patients With Ventricular Arrhythmias and the…](https://doi.org/10.1016/j.jacc.2017.10.054) (2018)
- <sub>`cardio-371`, checked by an AI acting as a specialist</sub>

**Implant a defibrillator after cardiac arrest when a reversible cause was found?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Defibrillator before discharge / Fix the cause and recheck ejection fraction / Wearable defibrillator while waiting / No device
- *It depends on:* cause and how certain it is, hours since heart attack onset, completeness of artery repair, ejection fraction, scar on MRI, brain recovery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/HRS: ventricular arrhythmias
- *Documents:* [2017 AHA/ACC/HRS Guideline for Management of Patients With Ventricular Arrhythmias and the…](https://doi.org/10.1016/j.jacc.2017.10.054) (2018)
- <sub>`cardio-372`, checked by an AI acting as a specialist</sub>

**Treat polymorphic ventricular tachycardia as ischemia, long QT or a primary electrical disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Shock, beta blocker or amiodarone, urgent angiogram / Magnesium and faster pacing / Isoproterenol then quinidine
- *It depends on:* QT interval between episodes, pause or early beat before onset, chest pain or ST change, potassium and magnesium, drugs taken, fever or family history
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HRS: electrical storm; ACC/AHA/HRS: ventricular arrhythmias
- *Documents:* [Management of patients with an electrical storm or clustered ventricular arrhythmias: a…](https://doi.org/10.1093/europace/euae049) (2024); [2017 AHA/ACC/HRS Guideline for Management of Patients With Ventricular Arrhythmias and the…](https://doi.org/10.1016/j.jacc.2017.10.054) (2018)
- <sub>`cardio-373`, checked by an AI acting as a specialist</sub>

**Keep or stop amiodarone when the thyroid becomes overactive or underactive?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue and replace thyroid hormone / Continue and treat overactivity with antithyroid drug or steroid / Stop and switch / Stop and refer for ablation or thyroid surgery
- *It depends on:* thyroid hormone and antibody results, arrhythmia being treated, heart rate and heart failure, months on the drug, goiter or nodules, other rhythm options
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATA: hyperthyroidism; FDA: amiodarone label
- *Documents:* [2016 American Thyroid Association Guidelines for Diagnosis and Management of Hyperthyroidism…](https://doi.org/10.1089/thy.2016.0229) (2016)
- <sub>`cardio-374`, checked by an AI acting as a specialist</sub>

**Wake the on-call cardiologist tonight for a short run of ventricular beats?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call the cardiologist now / Check ECG and electrolytes first, and call if it recurs or they are abnormal / Report at the morning round
- *It depends on:* length and rate of the run, symptoms and blood pressure, ejection fraction, recent heart attack, potassium and magnesium, earlier runs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ACC/HRS: ventricular arrhythmias
- <sub>`cardio-407`, draft</sub>

**When may a patient drive again after a defibrillator shock or arrhythmic faint?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Private driving restriction / Permanent commercial restriction / No restriction
- *It depends on:* shock appropriateness, loss of consciousness, time since event, commercial license, state rules, treatment change
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AHA/HRS: driving with arrhythmia; CCS: fitness to drive
- *Documents:* [Canadian Cardiovascular Society 2023 Guidelines on the Fitness to Drive](https://doi.org/10.1016/j.cjca.2023.09.033) (2024)
- <sub>`cardio-131`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Ventricular ectopy</b> (4)</summary>

**Order cardiac MRI for frequent ventricular extra beats when the echocardiogram is normal?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Cardiac MRI / Exercise test and longer monitor / Reassure and repeat echo later
- *It depends on:* daily beat burden, number of beat shapes, effect of exercise, fainting, family sudden death, ECG repolarization changes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA/HRS: ventricular arrhythmias; HRS: arrhythmogenic cardiomyopathy
- *Documents:* [2017 AHA/ACC/HRS Guideline for Management of Patients With Ventricular Arrhythmias and the…](https://doi.org/10.1016/j.jacc.2017.10.054) (2018); [2019 HRS expert consensus statement on evaluation, risk stratification, and management of…](https://doi.org/10.1016/j.hrthm.2019.05.007) (2019)
- <sub>`cardio-132`, checked by an AI acting as a specialist</sub>

**Let a child or athlete with frequent extra beats keep competing?**

- *When:* Risk and prognosis · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Continue sport with follow-up / Exercise test, monitor and imaging before clearing / Pause sport and refer
- *It depends on:* beats lessen or increase on exercise, beat shape and origin, fainting, family sudden death, echocardiogram or MRI, daily burden
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ACC: competitive athletes with cardiovascular abnormalities
- *Documents:* [Clinical Considerations for Competitive Sports Participation for Athletes With Cardiovascular…](https://doi.org/10.1016/j.jacc.2024.12.025) (2025)
- <sub>`cardio-375`, checked by an AI acting as a specialist</sub>

**Ablate or use drugs for frequent ventricular extra beats with a falling ejection fraction?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Catheter ablation / Antiarrhythmic drug / Beta blocker and heart failure drugs with re-imaging
- *It depends on:* daily beat burden, likely site of origin, scar on MRI, ejection fraction, symptoms, beta blocker response
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/HRS: ventricular arrhythmias; HRS: catheter ablation of ventricular arrhythmias
- *Documents:* [2017 AHA/ACC/HRS Guideline for Management of Patients With Ventricular Arrhythmias and the…](https://doi.org/10.1016/j.jacc.2017.10.054) (2018)
- <sub>`cardio-133`, checked by an AI acting as a specialist</sub>

**Reassure, give a drug or ablate for bothersome extra beats in a normal heart?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reassure and remove triggers / Beta blocker or calcium channel blocker / Flecainide or another class I drug / Catheter ablation
- *It depends on:* symptoms, daily beat burden, likely site of origin, MRI and exercise test results, caffeine, stimulants and thyroid, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA/HRS: ventricular arrhythmias; HRS: catheter ablation of ventricular arrhythmias
- *Documents:* [2017 AHA/ACC/HRS Guideline for Management of Patients With Ventricular Arrhythmias and the…](https://doi.org/10.1016/j.jacc.2017.10.054) (2018)
- <sub>`cardio-376`, checked by an AI acting as a specialist</sub>

</details>

## Documents behind this page

357 of 440 decisions name a document. When one of these changes, the decisions that use it need another look.

<details>
<summary>See all 130 documents</summary>

| Document | From | Decisions | How far AI read it |
| :--- | :--- | ---: | :--- |
| [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021) | ACC/AHA | 37 | AI opened the full text |
| [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1161/cir.0000000000001193) (2024) | ACC/AHA/ACCP/HRS | 32 | AI opened the full text |
| [2017 AHA/ACC/HRS Guideline for Management of Patients With Ventricular Arrhythmias and the Prevention of Sudden Cardiac Death: A Report of the American College of Cardiology/American Heart Association Task Force on Clinical Practice Guidelines and the Heart Rhythm Society](https://doi.org/10.1016/j.jacc.2017.10.054) (2018) | AHA/ACC/HRS | 22 | AI saw it only in search results |
| [2025 ACC/AHA/ACEP/NAEMSP/SCAI Guideline for the Management of Patients With Acute Coronary Syndromes: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1161/cir.0000000000001309) (2025) | ACC/AHA | 21 | AI read the summary |
| [2025 ACC/AHA/HRS/ISACHD/SCAI Guideline for the Management of Adults With Congenital Heart Disease: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1161/cir.0000000000001402) (2026) | ACC/AHA/HRS/ISACHD/SCAI | 14 | AI read the summary |
| [2023 AHA/ACC/ACCP/ASPC/NLA/PCNA Guideline for the Management of Patients With Chronic Coronary Disease: A Report of the American Heart Association/American College of Cardiology Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1161/cir.0000000000001168) (2023) | AHA/ACC | 13 | AI read the summary |
| [2024 AHA/ACC/AMSSM/HRS/PACES/SCMR Guideline for the Management of Hypertrophic Cardiomyopathy: slide set](https://heart.org/-/media/PHD-Files-2/Science-News/2/2024/2024-Guideline-for-HCM-Slide-Set.pdf) (2024) | AHA/ACC | 13 | AI opened the full text |
| [2026 ACC/AHA/AACVPR/ABC/ACPM/ADA/AGS/APhA/ASPC/NLA/PCNA Guideline on the Management of Dyslipidemia: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1161/cir.0000000000001423) (2026) | ACC/AHA | 12 | AI read the summary |
| [HRS/EHRA/APHRS expert consensus statement on the diagnosis and management of patients with inherited primary arrhythmia syndromes: document endorsed by HRS, EHRA, and APHRS in May 2013 and by ACCF, AHA, PACES, and AEPC in June 2013](https://doi.org/10.1016/j.hrthm.2013.05.014) (2013) | HRS/EHRA/APHRS | 11 | AI saw it only in search results |
| [2018 ACC/AHA/HRS Guideline on the Evaluation and Management of Patients With Bradycardia and Cardiac Conduction Delay: A Report of the American College of Cardiology/American Heart Association Task Force on Clinical Practice Guidelines and the Heart Rhythm Society](https://doi.org/10.1016/j.jacc.2018.10.044) (2019) | ACC/AHA/HRS | 9 | AI saw it only in search results |
| [2021 ACC/AHA/SCAI Guideline for Coronary Artery Revascularization: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1161/cir.0000000000001038) (2022) | ACC/AHA/SCAI | 9 | AI saw it only in search results |
| [2025 Concise Clinical Guidance: An ACC Expert Consensus Statement on the Evaluation and Management of Cardiogenic Shock: A Report of the American College of Cardiology Solution Set Oversight Committee](https://doi.org/10.1016/j.jacc.2025.02.018) (2025) | ACC | 9 | AI saw it only in search results |
| [2015 heart rhythm society expert consensus statement on the diagnosis and treatment of postural tachycardia syndrome, inappropriate sinus tachycardia, and vasovagal syncope](https://doi.org/10.1016/j.hrthm.2015.03.029) (2015) | HRS | 7 | AI opened the full text |
| [2019 HRS expert consensus statement on evaluation, risk stratification, and management of arrhythmogenic cardiomyopathy](https://doi.org/10.1016/j.hrthm.2019.05.007) (2019) | HRS | 7 | AI read the summary |
| [2023 ACC Expert Consensus Decision Pathway on Comprehensive Multidisciplinary Care for the Patient With Cardiac Amyloidosis: A Report of the American College of Cardiology Solution Set Oversight Committee](https://doi.org/10.1016/j.jacc.2022.11.022) (2023) | ACC | 7 | AI saw it only in search results |
| [2026 AHA/ACC/ACS/ASNC/HRS/SCA/SCCT/SCMR/SVM Guideline for Perioperative Cardiovascular Management for Noncardiac Surgery: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1161/cir.0000000000001472) (2026) | AHA/ACC | 7 | AI read the summary |
| [2026 HRS/AHA/APHRS/EHRA/IDSA/LAHRS/PACES/STS expert consensus statement update on cardiovascular implantable electronic device lead management and extraction](https://doi.org/10.1016/j.hrthm.2026.04.015) (2026) | HRS/AHA/IDSA/PACES/STS | 7 | AI read the summary |
| [Clinical Considerations for Competitive Sports Participation for Athletes With Cardiovascular Abnormalities: A Scientific Statement From the American Heart Association and American College of Cardiology](https://doi.org/10.1016/j.jacc.2024.12.025) (2025) | AHA/ACC | 7 | AI opened the full text |
| [Management of patients with an electrical storm or clustered ventricular arrhythmias: a clinical consensus statement of the European Heart Rhythm Association of the ESC-endorsed by the Asia-Pacific Heart Rhythm Society, Heart Rhythm Society, and Latin-American Heart Rhythm Society](https://doi.org/10.1093/europace/euae049) (2024) | EHRA/HRS | 7 | AI opened the full text |
| [2024 ACC Expert Consensus Decision Pathway on Strategies and Criteria for the Diagnosis and Management of Myocarditis: A Report of the American College of Cardiology Solution Set Oversight Committee](https://doi.org/10.1016/j.jacc.2024.10.080) (2025) | ACC | 6 | AI saw it only in search results |
| [ACOG Practice Bulletin No. 212: Pregnancy and Heart Disease](https://doi.org/10.1097/aog.0000000000003243) (2019) | ACOG | 6 | AI read the summary |
| [Antiplatelet Therapy in the Management of Atherosclerotic Cardiovascular Disease: 2026 ACC Scientific Statement: A Report of the American College of Cardiology](https://doi.org/10.1016/j.jacc.2026.05.037) (2026) | ACC | 6 | AI read the summary |
| [Peripheral Artery Disease in Acute Care Settings: Diagnosis and Management of Common Presentations and Emergencies: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000001479) (2026) | AHA | 6 | AI opened the full text |
| [Spontaneous Coronary Artery Dissection: Current State of the Science: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000000564) (2018) | AHA | 6 | AI opened the full text |
| [2015 ACC/AHA/HRS Guideline for the Management of Adult Patients With Supraventricular Tachycardia: A Report of the American College of Cardiology/American Heart Association Task Force on Clinical Practice Guidelines and the Heart Rhythm Society](https://doi.org/10.1016/j.jacc.2015.08.856) (2016) | ACC/AHA/HRS | 5 | AI saw it only in search results |
| [2017 ACC/AHA/HRS Guideline for the Evaluation and Management of Patients With Syncope: Executive Summary: A Report of the American College of Cardiology/American Heart Association Task Force on Clinical Practice Guidelines and the Heart Rhythm Society](https://doi.org/10.1161/cir.0000000000000498) (2017) | ACC/AHA/HRS | 5 | AI saw it only in search results |
| [2021 AHA/ACC/ASE/CHEST/SAEM/SCCT/SCMR Guideline for the Evaluation and Diagnosis of Chest Pain: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1161/cir.0000000000001029) (2021) | AHA/ACC/ASE/CHEST/SAEM/SCCT/SCMR | 5 | AI read the summary |
| [2024 ACC Expert Consensus Decision Pathway on Clinical Assessment, Management, and Trajectory of Patients Hospitalized With Heart Failure Focused Update: A Report of the American College of Cardiology Solution Set Oversight Committee](https://doi.org/10.1016/j.jacc.2024.06.002) (2024) | ACC | 5 | AI saw it only in search results |
| [2024 ACC/AHA/AACVPR/APMA/ABC/SCAI/SVM/SVN/SVS/SIR/VESS Guideline for the Management of Lower Extremity Peripheral Artery Disease: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1161/cir.0000000000001251) (2024) | ACC/AHA | 5 | AI opened the full text |
| [2025 AHA/ACC/AANP/AAPA/ABC/ACCP/ACPM/AGS/AMA/ASPC/NMA/PCNA/SGIM Guideline for the Prevention, Detection, Evaluation and Management of High Blood Pressure in Adults: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1161/cir.0000000000001356) (2025) | AHA/ACC | 5 | AI read the summary |
| [2025 Concise Clinical Guidance: An ACC Expert Consensus Statement on the Diagnosis and Management of Pericarditis: A Report of the American College of Cardiology Solution Set Oversight Committee](https://doi.org/10.1016/j.jacc.2025.05.023) (2025) | ACC | 5 | AI saw it only in search results |
| [Diagnosis and Management of Cardiac Sarcoidosis: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000001240) (2024) | AHA | 5 | AI read the summary |
| [Infective Endocarditis: Diagnosis, Antibiotic Therapy, and Management: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000001466) (2026) | AHA | 5 | AI read the summary |
| [Management of Heart Failure With Preserved Ejection Fraction: 2026 ACC Expert Consensus Decision Pathway: A Report of the American College of Cardiology Solution Set Oversight Committee](https://doi.org/10.1016/j.jacc.2026.06.018) (2026) | ACC | 5 | AI saw it only in search results |
| [Management of Patients at Risk for and With Left Ventricular Thrombus: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000001092) (2022) | AHA | 5 | AI read the summary |
| [The 2023 International Society for Heart and Lung Transplantation Guidelines for Mechanical Circulatory Support: A 10- Year Update](https://doi.org/10.1016/j.healun.2022.12.004) (2023) | ISHLT | 5 | AI saw it only in search results |
| [The 2026 American College of Cardiology Expert Consensus Decision Pathway for Heart Failure with Preserved Ejection Fraction: Implications for Cardiothoracic and Vascular Anesthesia](https://doi.org/10.1053/j.jvca.2026.08.160) (2027) | JCVA | 5 | AI read the summary |
| [2023 HRS/APHRS/LAHRS guideline on cardiac physiologic pacing for the avoidance and mitigation of heart failure](https://doi.org/10.1016/j.hrthm.2023.03.1538) (2023) | HRS/APHRS/LAHRS | 4 | AI opened the full text |
| [2024 European Heart Rhythm Association/Heart Rhythm Society/Asia Pacific Heart Rhythm Society/Latin American Heart Rhythm Society expert consensus statement on catheter and surgical ablation of atrial fibrillation](https://doi.org/10.1016/j.hrthm.2024.03.017) (2024) | EHRA/HRS | 4 | AI read the summary |
| [Contemporary Diagnosis and Management of Rheumatic Heart Disease: Implications for Closing the Gap: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000000921) (2020) | AHA | 4 | AI read the summary |
| [HFSA Scientific Statement on Right Heart Failure](https://doi.org/10.1016/j.cardfail.2026.04.026) (2026) | HFSA | 4 | AI read the summary |
| [ISHLT Guidelines for the Care of Heart Transplant Recipients](https://www.ishlt.org/education-and-publications/standards-guidelines-detail/ishlt-guidelines-for-the-care-of-heart-transplant-recipients) (2022) | ISHLT | 4 | AI saw it only in search results |
| [Prevention and Monitoring of Cardiac Dysfunction in Survivors of Adult Cancers: American Society of Clinical Oncology Clinical Practice Guideline](https://doi.org/10.1200/jco.2016.70.5400) (2017) | ASCO | 4 | AI read the summary |
| [2020 APHRS/HRS expert consensus statement on the investigation of decedents with sudden unexplained death and patients with sudden cardiac arrest, and of their families](https://doi.org/10.1016/j.hrthm.2020.10.010) (2021) | APHRS/HRS | 3 | AI opened the full text |
| [2021 PACES Expert Consensus Statement on the Indications and Management of Cardiovascular Implantable Electronic Devices in Pediatric Patients](https://doi.org/10.1016/j.hrthm.2021.07.038) (2021) | PACES | 3 | AI opened the full text |
| [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the American Heart Association/American College of Cardiology Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1161/cir.0000000000001106) (2022) | ACC/AHA | 3 | AI opened the full text |
| [2023 HRS expert consensus statement on the management of arrhythmias during pregnancy](https://doi.org/10.1016/j.hrthm.2023.05.017) (2023) | HRS | 3 | AI read the summary |
| [Canadian Cardiovascular Society Guidelines on Perioperative Cardiac Risk Assessment and Management for Patients Who Undergo Noncardiac Surgery](https://doi.org/10.1016/j.cjca.2016.09.008) (2017) | CCS | 3 | AI read the summary |
| [Cardiac Computed Tomography for Prosthetic Heart Valve Assessment: An Expert Consensus Document of the Society of Cardiovascular Computed Tomography (SCCT), the American College of Cardiology (ACC), the European Society of Cardiovascular Radiology (ESCR), the North American Society of Cardiovascular Imaging (NASCI), the Radiological Society of North America (RSNA), the Society for Cardiovascular Angiography &amp; Interventions (SCAI) and Society of Thoracic Surgeons (STS)](https://doi.org/10.1016/j.jacc.2025.05.035) (2025) | SCCT/ACC and partners | 3 | AI read the summary |
| [Cardiac implantable electronic device upgrades and downgrades: a Clinical Consensus Statement of the European Heart Rhythm Association (EHRA) of the ESC, the Asia Pacific Heart Rhythm Association (APHRS), Canadian Heart Rhythm Society (CHRS), Heart Rhythm Society (HRS), and the Latin American Heart Rhythm Society (LAHRS)](https://doi.org/10.1093/europace/euaf252) (2025) | EHRA/HRS/CHRS | 3 | AI opened the full text |
| [Clinical Considerations for Competitive Sports Participation for Athletes With Cardiovascular Abnormalities: A Scientific Statement From the American Heart Association and American College of Cardiology](https://doi.org/10.1161/cir.0000000000001297) (2025) | AHA/ACC | 3 | AI opened the full text |
| [Drug-Induced Arrhythmias: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000000905) (2020) | AHA | 3 | AI read the summary |
| [State of the Art: Evaluation and Medical Management of Nonobstructive Coronary Artery Disease in Patients With Chest Pain: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000001394) (2025) | AHA | 3 | AI read the summary |
| [Update on familial hypercholesterolemia: An expert clinical consensus from the National Lipid Association](https://doi.org/10.1016/j.jacl.2026.01.011) (2026) | NLA | 3 | AI read the summary |
| [10 Issues for the Clinician in Tricuspid Regurgitation Evaluation and Management: 2025 ACC Expert Consensus Decision Pathway: A Report of the American College of Cardiology Solution Set Oversight Committee](https://doi.org/10.1016/j.jacc.2025.07.002) (2026) | ACC | 2 | AI saw it only in search results |
| [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease: Executive Summary: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1161/cir.0000000000000932) (2021) | ACC/AHA | 2 | AI saw it only in search results |
| [2026 AHA/ACC/ACCP/ACEP/CHEST/SCAI/SHM/SIR/SVM/SVN Guideline for the Evaluation and Management of Acute Pulmonary Embolism in Adults: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1016/j.jacc.2025.11.005) (2026) | AHA/ACC and partners | 2 | AI read the summary |
| [A focused update to the 2019 NLA scientific statement on use of lipoprotein(a) in clinical practice](https://doi.org/10.1016/j.jacl.2024.03.001) (2024) | NLA | 2 | AI read the summary |
| [Baxdrostat medical review, NDA 219878](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2026/219878Orig1s000MedR.pdf) (2026) | FDA | 2 | AI saw it only in search results |
| [Diagnosis and Management of Patients With Myocardial Injury After Noncardiac Surgery: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000001024) (2021) | AHA | 2 | AI read the summary |
| [European Society of Cardiology (ESC) clinical consensus statement on indications for conduction system pacing, with special contribution of the European Heart Rhythm Association of the ESC and endorsed by the Asia Pacific Heart Rhythm Society, the Canadian Heart Rhythm Society, the Heart Rhythm Society, and the Latin American Heart Rhythm Society](https://doi.org/10.1093/europace/euaf050) (2025) | ESC/HRS/CHRS | 2 | AI opened the full text |
| [Integration of Palliative Care into Heart Failure Care: Consensus-Based Recommendations from the Heart Failure Society of America](https://doi.org/10.1016/j.cardfail.2024.10.435) (2025) | HFSA | 2 | AI read the summary |
| [International Society for Heart and Lung Transplantation Guidelines for the Evaluation and Care of Cardiac Transplant Candidates-2024](https://doi.org/10.1016/j.healun.2024.05.010) (2024) | ISHLT | 2 | AI read the summary |
| [Intervention in Acute Pulmonary Embolism: A Comparison of the 2026 AHA/ACC and 2019 ESC Guidelines](https://doi.org/10.1016/j.jacadv.2026.102957) (2026) | JACC Advances authors | 2 | AI opened the full text |
| [Management of patients with atrial tachycardia: a clinical consensus statement of the European Heart Rhythm Association (EHRA) of the ESC, endorsed by the Heart Rhythm Society (HRS), the Asia Pacific Heart Rhythm Society (APHRS), the Latin American Heart Rhythm Society (LAHRS), and the Association for European Paediatric and Congenital Cardiology (AEPC)](https://doi.org/10.1093/europace/euaf324) (2025) | EHRA/HRS | 2 | AI opened the full text |
| [Multidisciplinary Approach to Antiplatelet Management in Coronary Syndromes: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000001478) (2026) | AHA | 2 | AI read the summary |
| [The 2020 Canadian Cardiovascular Society/Canadian Heart Rhythm Society Comprehensive Guidelines for the Management of Atrial Fibrillation](https://doi.org/10.1016/j.cjca.2020.09.001) (2020) | CCS/CHRS | 2 | AI read the summary |
| [Update on Cardiovascular Implantable Electronic Device Infections and Their Prevention, Diagnosis, and Management: A Scientific Statement From the American Heart Association: Endorsed by the International Society for Cardiovascular Infectious Diseases](https://doi.org/10.1161/cir.0000000000001187) (2024) | AHA | 2 | AI read the summary |
| [2016 American Thyroid Association Guidelines for Diagnosis and Management of Hyperthyroidism and Other Causes of Thyrotoxicosis](https://doi.org/10.1089/thy.2016.0229) (2016) | ATA | 1 | AI read the summary |
| [2021 ACC/AHA/SCAI Guideline for Coronary Artery Revascularization: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1016/j.jacc.2021.09.006) (2022) | ACC/AHA/SCAI | 1 | AI read the summary |
| [2026 AHA/ACC/ACCP/ACEP/CHEST/SCAI/SHM/SIR/SVM/SVN Guideline for the Evaluation and Management of Acute Pulmonary Embolism in Adults: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1161/cir.0000000000001415) (2026) | AHA/ACC and partners | 1 | AI read the summary |
| [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline From the American Heart Association/American Stroke Association](https://doi.org/10.1161/str.0000000000000513) (2026) | AHA/ASA | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Management of Acute Pulmonary Embolism](https://doi.org/10.1016/j.jacr.2025.08.039) (2025) | ACR | 1 | AI read the summary |
| [Acute Coronary Syndromes in Premenopausal Women: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000001416) (2026) | AHA | 1 | AI read the summary |
| [Advances and unmet needs in pharmacologic therapy for pediatric heart failure: Insights from the 2025 International Society for Heart and Lung Transplantation Guidelines](https://doi.org/10.4103/apc.apc_85_26) (2026) | Ann Pediatr Cardiol | 1 | AI read the summary |
| [Aficamten risk review, NDA 219083](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2026/219083Orig1s000RiskR.pdf) (2026) | FDA | 1 | AI saw it only in search results |
| [Aficamten shows potential to be first FDA-approved treatment for nonobstructive HCM](https://cardiovascularbusiness.com/topics/clinical/hypertrophic-cardiomyopathy-hcm/aficamten-shows-potential-be-first-fda-approved-treatment-nonobstructive-hcm) (2026) | Cardiovascular Business | 1 | AI saw it only in search results |
| [Atrial Fibrillation Occurring During Acute Hospitalization: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000001133) (2023) | AHA | 1 | AI read the summary |
| [Boston Scientific pacemakers recalled again: software update now available](https://cardiovascularbusiness.com/node/307706) (2026) | FDA (reported by Cardiovascular Business) | 1 | AI saw it only in search results |
| [CAD-RADS™ 2.0 - 2022 Coronary Artery Disease-Reporting and Data System: An Expert Consensus Document of the Society of Cardiovascular Computed Tomography (SCCT), the American College of Cardiology (ACC), the American College of Radiology (ACR), and the North America Society of Cardiovascular Imaging (NASCI)](https://doi.org/10.1016/j.jcct.2022.07.002) (2022) | SCCT/ACC/ACR/NASCI | 1 | AI read the summary |
| [Camzyos (mavacamten) supplemental approval letter, NDA 214998 S-013](https://www.accessdata.fda.gov/drugsatfda_docs/appletter/2026/214998Orig1s013ltr.pdf) (2026) | FDA | 1 | AI saw it only in search results |
| [Canadian Cardiovascular Society 2023 Guidelines on the Fitness to Drive](https://doi.org/10.1016/j.cjca.2023.09.033) (2024) | CCS | 1 | AI read the summary |
| [Canadian Cardiovascular Society Position Statement on Postural Orthostatic Tachycardia Syndrome (POTS) and Related Disorders of Chronic Orthostatic Intolerance](https://doi.org/10.1016/j.cjca.2019.12.024) (2020) | CCS | 1 | AI read the summary |
| [Cardiac treatment for Duchenne muscular dystrophy: consensus recommendations from the ACTION muscular dystrophy committee](https://doi.org/10.1017/s1047951125000587) (2025) | ACTION network | 1 | AI read the summary |
| [Chagas Cardiomyopathy: An Update of Current Clinical Knowledge and Management: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000000599) (2018) | AHA | 1 | AI read the summary |
| [Coronary Artery Revascularization in the Older Adult Population: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000001387) (2025) | AHA | 1 | AI opened the full text |
| [Coronary Atherosclerosis in Patients With Cancer and Survivors: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000001391) (2026) | AHA | 1 | AI read the summary |
| [Correction to: Cardioneuroablation for the treatment of reflex syncope and functional bradyarrhythmias: A Scientific Statement of the European Heart Rhythm Association (EHRA) of the ESC, the Heart Rhythm Society (HRS), the Asia Pacific Heart Rhythm Society (APHRS) and the Latin American Heart Rhythm Society (LAHRS)](https://doi.org/10.1093/europace/euaf023) (2025) | EHRA/HRS | 1 | AI saw it only in search results |
| [Correction to: Pharmacological Management of Cardiac Arrhythmias in the Fetal and Neonatal Periods: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000001226) (2024) | AHA | 1 | AI saw it only in search results |
| [Diagnosis and management of Duchenne muscular dystrophy, part 2: respiratory, cardiac, bone health, and orthopaedic management](https://doi.org/10.1016/s1474-4422%2818%2930025-5) (2018) | DMD Care Considerations Working Group | 1 | AI read the summary |
| [ELSO 2025 Narrative Guideline on Pregnant and Peripartum Extracorporeal Membrane Oxygenation](https://www.ovid.com/jnls/asaiojournal/fulltext/10.1097/mat.0000000000002556~elso-2025-narrative-guideline-on-pregnant-and-peripartum) (2025) | ELSO | 1 | AI saw it only in search results |
| [Early risk stratification in patients with cardiogenic shock irrespective of the underlying cause - the Cardiogenic Shock Score](https://doi.org/10.1002/ejhf.2449) (2022) | Eur J Heart Fail | 1 | AI read the summary |
| [Evaluation and Management of Chronic Heart Failure in Children and Adolescents With Congenital Heart Disease: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000001245) (2024) | AHA | 1 | AI read the summary |
| [FDA Approves First Oral PCSK9 Inhibitor to Lower LDL Cholesterol in Adults with High Cholesterol](https://www.fda.gov/news-events/press-announcements/fda-approves-first-oral-pcsk9-inhibitor-lower-ldl-cholesterol-adults-high-cholesterol) (2026) | FDA | 1 | AI saw it only in search results |
| [FDA Update: Agency Approves Etripamil Nasal Spray to Treat Paroxysmal Supraventricular Tachycardia](https://www.acc.org/Latest-in-Cardiology/Articles/2025/12/16/14/46/FDA-Update-Agency-Approves-Etripamil-Nasal-Spray) (2025) | FDA (reported by ACC) | 1 | AI saw it only in search results |
| [FDA approves Tryngolza to reduce triglycerides, pancreatitis risk in hypertriglyceridemia](https://www.healio.com/news/gastroenterology/20260625/fda-approves-tryngolza-to-reduce-triglycerides-pancreatitis-risk-in-hypertriglyceridemia) (2026) | Healio | 1 | AI saw it only in search results |
| [ISHLT 2024 Infection Definitions for Durable and Acute Mechanical Circulatory Support Devices](https://ishlt.org/list-pages/standards-guidelines) (2024) | ISHLT | 1 | AI saw it only in search results |
| [Identification of patients at risk of sudden cardiac death in congenital heart disease: The PRospEctiVE study on implaNTable cardIOverter defibrillator therapy and suddeN cardiac death in Adults with Congenital Heart Disease (PREVENTION-ACHD)](https://doi.org/10.1016/j.hrthm.2021.01.009) (2021) | Heart Rhythm | 1 | AI read the summary |
| [Independent validation and clinical implications of the risk prediction model for long QT syndrome (1-2-3-LQTS-Risk)](https://doi.org/10.1093/europace/euab238) (2022) | Europace | 1 | AI read the summary |
| [Left Atrial Appendage Closure Noninferior to Blood Thinners for Lowering Stroke Risk, Death in Some Patients with AFib](https://www.acc.org/about-acc/press-releases/2026/03/28/14/32/left-atrial-appendage-closure-noninferior-to-blood-thinners-for-lowering-stroke-risk-death-in-some-patients-with-afib) (2026) | ACC | 1 | AI saw it only in search results |
| [Lorundrostat Gains FDA Approval for Hypertension Treatment](https://www.tctmd.com/news/lorundrostat-gains-fda-approval-hypertension-treatment) (2026) | TCTMD | 1 | AI saw it only in search results |
| [Management of radiotherapy patients with implanted cardiac pacemakers and defibrillators: A Report of the AAPM TG-203†](https://doi.org/10.1002/mp.13838) (2019) | AAPM | 1 | AI saw it only in search results |
| [Masters Athletes With Abnormal Cardiovascular Findings: A Clinical Consensus Statement of the European Association of Preventive Cardiology of the ESC and the American College of Cardiology](https://doi.org/10.1016/j.jacc.2026.03.025) (2026) | EAPC/ACC | 1 | AI opened the full text |
| [Medication Adherence and Blood Pressure Control: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/hyp.0000000000000203) (2022) | AHA | 1 | AI read the summary |
| [NLA scientific statement on statin intolerance: a new definition and key considerations for ASCVD risk reduction in the statin intolerant patient](https://doi.org/10.1016/j.jacl.2022.05.068) (2022) | NLA | 1 | AI read the summary |
| [National Lipid Association Scientific Statement on the use of icosapent ethyl in statin-treated patients with elevated triglycerides and high or very-high ASCVD risk](https://doi.org/10.1016/j.jacl.2019.10.014) (2019) | NLA | 1 | AI read the summary |
| [Obesity and Cardiovascular Disease: An Obesity Medicine Association (OMA) Clinical Practice Statement (CPS) 2026](https://doi.org/10.1016/j.obpill.2026.100283) (2026) | OMA | 1 | AI read the summary |
| [PACES/HRS expert consensus statement on the management of the asymptomatic young patient with a Wolff-Parkinson-White (WPW, ventricular preexcitation) electrocardiographic pattern: developed in partnership between the Pediatric and Congenital Electrophysiology Society (PACES) and the Heart Rhythm Society (HRS). Endorsed by the governing bodies of PACES, HRS, the American College of Cardiology Foundation (ACCF), the American Heart Association (AHA), the American Academy of Pediatrics (AAP), and the Canadian Heart Rhythm Society (CHRS)](https://doi.org/10.1016/j.hrthm.2012.03.050) (2012) | PACES/HRS | 1 | AI saw it only in search results |
| [Palliative Care and Advanced Cardiovascular Disease in Adults: Not Just End-of-Life Care: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000001323) (2025) | AHA | 1 | AI read the summary |
| [Palliative Care in Heart Failure: Challenging Prognostication](https://doi.org/10.7759/cureus.18301) (2021) | Cureus | 1 | AI read the summary |
| [Palliative Pharmacotherapy for Cardiovascular Disease: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/hcq.0000000000000131) (2024) | AHA | 1 | AI read the summary |
| [Palliative and End-of-Life Care During Critical Cardiovascular Illness: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000001334) (2025) | AHA | 1 | AI opened the full text |
| [Perioperative Considerations for Pediatric Patients With Congenital Heart Disease Presenting for Noncardiac Procedures: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/hcq.0000000000000113) (2023) | AHA | 1 | AI read the summary |
| [Periprocedural acute haemodynamic decompensation during substrate-based ablation of scar-related ventricular tachycardia: a rare and unpredictable event](https://doi.org/10.1093/europace/euae145) (2024) | Europace | 1 | AI read the summary |
| [Postural orthostatic tachycardia syndrome (POTS) and dysautonomia: International multidisciplinary expert consensus](https://doi.org/10.1016/j.amjmed.2026.08.012) (2027) | International panel | 1 | AI read the summary |
| [Prevention of Viridans Group Streptococcal Infective Endocarditis: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000000969) (2021) | AHA | 1 | AI read the summary |
| [Pulmonary Hypertension in Congenital Heart Disease: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/hhf.0000000000000080) (2023) | AHA | 1 | AI read the summary |
| [Pulsed field ablation for the interventional treatment of atrial fibrillation: a scientific statement of the European Heart Rhythm Association of the European Society of Cardiology, the Heart Rhythm Society, the Asia Pacific Heart Rhythm Society, the Latin American Heart Rhythm Society, and the Canadian Heart Rhythm Society](https://doi.org/10.1093/europace/euag080) (2026) | EHRA/HRS/CHRS | 1 | AI read the summary |
| [Renal Denervation for the Treatment of Hypertension: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/hyp.0000000000000240) (2024) | AHA | 1 | AI read the summary |
| [Risk Score to Predict Need for Intensive Care in Initially Hemodynamically Stable Adults With Non-ST-Segment-Elevation Myocardial Infarction](https://doi.org/10.1161/JAHA.118.008894) (2018) | J Am Heart Assoc | 1 | AI read the summary |
| [SAPIEN M3 Transcatheter Mitral Valve Replacement System premarket approval P250019](https://www.accessdata.fda.gov/cdrh_docs/pdf25/P250019B.pdf) (2025) | FDA | 1 | AI saw it only in search results |
| [SCCT, SCAI release consensus document on FFR-CT for coronary disease](https://www.auntminnie.com/clinical-news/ct/news/15826874/scct-scai-release-consensus-document-on-ffrct-for-coronary-disease) | SCCT/SCAI (news report) | 1 | AI saw it only in search results |
| [Surviving Pediatric Cardiogenic Shock: Clinical Approach, Improving Outcomes, and Future Directions: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000001461) (2026) | AHA | 1 | AI read the summary |
| [Symptom Management for Well-Differentiated Gastroenteropancreatic Neuroendocrine Tumors: ASCO Guideline](https://doi.org/10.1200/op-25-00133) (2026) | ASCO | 1 | AI read the summary |
| [The American Association for Thoracic Surgery (AATS) 2025 Expert Consensus Document: Surgical management of mitral annular calcification](https://doi.org/10.1016/j.jtcvs.2025.04.003) (2025) | AATS | 1 | AI read the summary |
| [The International Society for Heart and Lung Transplantation Guidelines for the Management of Pediatric Heart Failure (Update From 2014)](https://doi.org/10.1016/j.healun.2025.06.003) (2025) | ISHLT | 1 | AI read the summary |
| [Top Things to Know: 2026 Guideline for the Evaluation and Management of Acute Pulmonary Embolism in Adults](https://professional.heart.org/en/science-news/2026-guideline-for-the-evaluation-and-management-of-acute-pulmonary-embolism/top-things-to-know) (2026) | AHA | 1 | AI saw it only in search results |
| [Trilogy Transcatheter Heart Valve System premarket approval P250024](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfPMA/pma.cfm?id=P250024) (2026) | FDA | 1 | AI saw it only in search results |
| [Trilogy Transcatheter Heart Valve System, P250024, summary of safety and effectiveness](https://www.accessdata.fda.gov/cdrh_docs/pdf25/P250024B.pdf) (2026) | FDA | 1 | AI saw it only in search results |
| [Update to Practice Standards for Electrocardiographic Monitoring in Hospital Settings: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000000527) (2017) | AHA | 1 | AI read the summary |

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Activate the cath lab for an ECG that suggests a blocked artery without classic ST elevation? ([Emergency medicine](emergency-medicine.md))
- Discharge, observe or admit after a faint with no clear cause? ([Emergency medicine](emergency-medicine.md))
- Order CT angiography of the aorta in chest or back pain with a normal chest X-ray? ([Emergency medicine](emergency-medicine.md))
- Add insulin or plasma exchange for pancreatitis caused by very high triglycerides? ([Gastroenterology and liver](gastroenterology-and-liver.md))
- Choose a mechanical or a tissue valve for an adult having surgical valve replacement? ([Heart, chest and vascular surgery](heart-chest-and-vascular-surgery.md))
- Offer a procedure for leg pain on walking, or continue exercise and drug therapy? ([Heart, chest and vascular surgery](heart-chest-and-vascular-surgery.md))
- Operate on this ascending aneurysm now or keep scanning? ([Heart, chest and vascular surgery](heart-chest-and-vascular-surgery.md))
- Repair a leaking tricuspid valve while operating on the left-sided heart valves? ([Heart, chest and vascular surgery](heart-chest-and-vascular-surgery.md))
- Change the BTK inhibitor when new atrial fibrillation or troublesome bruising appears? ([Hematology and transfusion](hematology-and-transfusion.md))
- How to finish endocarditis treatment when a patient who injects drugs wants to leave hospital? ([Infectious disease](infectious-disease.md))
- Which tests when endocarditis looks likely but blood cultures stay negative? ([Infectious disease](infectious-disease.md))
- Give an extra drug for high blood pressure without symptoms on the ward? ([Medication safety and care transitions](medication-safety-and-care-transitions.md))
- Open a narrowed kidney artery with a stent, or treat with drugs alone? ([Nephrology](nephrology.md))
- Close a patent foramen ovale after a stroke with no other cause? ([Neurology and stroke](neurology-and-stroke.md))
- What to change when a stroke happens on an anticoagulant for atrial fibrillation? ([Neurology and stroke](neurology-and-stroke.md))
- Get same-day heart tests for breathlessness late in pregnancy or after birth? ([Obstetrics and gynecology](obstetrics-and-gynecology.md))
- Plan vaginal birth with an epidural or cesarean when the mother has heart disease? ([Obstetrics and gynecology](obstetrics-and-gynecology.md))
- Give fluorouracil or capecitabine again after chest pain during treatment? ([Oncology](oncology.md))
- Diagnose acute rheumatic fever in a child with joint pain weeks after a sore throat? ([Pediatrics and newborn care](pediatrics-and-newborn-care.md))
- Start prostaglandin before an echo in a blue or shocked newborn? ([Pediatrics and newborn care](pediatrics-and-newborn-care.md))
- Is heart failure risk high enough to test an adult with diabetes or hypertension who feels well? ([Primary care and prevention](primary-care-and-prevention.md))
- Order a coronary calcium scan when cardiovascular risk leaves the statin decision unclear? ([Primary care and prevention](primary-care-and-prevention.md))
- Start tablets now for stage 1 hypertension, or try lifestyle change first? ([Primary care and prevention](primary-care-and-prevention.md))
- Stop, switch or rechallenge the statin when a patient reports muscle pain? ([Primary care and prevention](primary-care-and-prevention.md))
- Test for primary aldosteronism or another secondary cause of hypertension? ([Primary care and prevention](primary-care-and-prevention.md))
- Continue a pregnancy in a patient with pulmonary arterial hypertension? ([Pulmonology and sleep](pulmonology-and-sleep.md))
