# Neurology and stroke

[← Critical care](critical-care.md) · [All specialties](README.md) · [Psychiatry and addiction →](psychiatry-and-addiction.md)

[Studies, code and data for this specialty](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/landscape/specialties/neurology-and-stroke.md)

**368 decisions across 68 clinical problems.** Open a problem to see its decisions, in order of care.

■ AI acts, a clinician checks samples: 0 · ● AI recommends, the clinician decides: 169 · ▲ AI informs, the clinician decides: 199

AI might help with 351 of these. The other 17 rest on human judgment.

> **Research only. No clinician has reviewed it. Never use it for patient care.** AI wrote it. Each decision says how far it has been checked.

<details>
<summary><b>Acute ischemic stroke</b> (29)</summary>

**Bypass the nearest stroke hospital for a thrombectomy center when a large clot is suspected?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Go to nearest stroke center then transfer / Go straight to thrombectomy center / Air transfer / Meet a mobile stroke unit
- *It depends on:* field severity score, time last known well, extra transport time, speed of local hospital-to-hospital transfers, airway stability, signs of brain bleeding
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke
- *Documents:* [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline…](https://doi.org/10.1161/str.0000000000000513) (2026)
- <sub>`neurol-001`, checked by an AI acting as a specialist</sub>

**Transfer a stroke patient from a small hospital after telestroke review, or keep them there?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transfer to a thrombectomy center / Keep locally with telestroke follow-up / Transfer to a stroke unit without thrombectomy
- *It depends on:* large vessel blockage, thrombolysis given, severity, local ICU and swallow services, transfer time, patient and family wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke
- *Documents:* [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline…](https://doi.org/10.1161/str.0000000000000513) (2026); [Creating Virtual Stroke Networks: Current and Future Role of Artificial Intelligence, Mobile…](https://doi.org/10.1161/str.0000000000000511) (2026)
- <sub>`neurol-069`, checked by an AI acting as a specialist</sub>

**Which of two stroke alerts arriving together goes into the CT scanner first?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Scan the patient whose treatment window is closing / Scan the more severe or less stable patient / Open a second scanner and a second team
- *It depends on:* time last known well, severity score, airway and blood pressure stability, anticoagulant use, distance still to travel, second scanner nearby
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: acute ischemic stroke care; Local policy
- <sub>`neurol-330`, draft</sub>

**Add perfusion CT or MRI to select treatment when a stroke is found on waking or late?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI to look for recent onset / CT perfusion / Treat on CT and CT angiogram alone
- *It depends on:* time last known well, severity, noncontrast CT, vessel blockage, MRI access, prior disability
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke
- *Documents:* [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline…](https://doi.org/10.1161/str.0000000000000513) (2026)
- <sub>`neurol-002`, checked by an AI acting as a specialist</sub>

**Wait for a creatinine result before CT angiography in a stroke alert?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Scan at once without waiting / Ask about kidney disease and run a bedside test on the way / Do the plain CT first and decide on contrast after it
- *It depends on:* known kidney disease, dialysis, severity score, time last known well, past contrast reaction, bedside creatinine machine
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: acute ischemic stroke imaging; ACR: contrast media and kidney disease
- *Documents:* [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline…](https://doi.org/10.1161/str.0000000000000513) (2026)
- <sub>`neurol-331`, draft</sub>

**Activate the thrombectomy team on a possible large vessel blockage on CT angiogram?**

- *When:* Diagnose · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Activate team now / Radiologist read first / No activation
- *It depends on:* occlusion site, stroke severity, time last known well, scan quality, prior disability
- *AI:* ▲ informs. Today: authorized product, such as Viz LVO
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke
- *Documents:* [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline…](https://doi.org/10.1161/str.0000000000000513) (2026)
- <sub>`neurol-003`, checked by an AI acting as a specialist</sub>

**Treat as stroke or as a mimic when deficits follow a seizure, migraine or low glucose?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat as stroke now / Urgent MRI first / Treat the mimic and observe
- *It depends on:* onset pattern, glucose, seizure witnessed, vessel imaging, diffusion MRI, inconsistent signs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke
- *Documents:* [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline…](https://doi.org/10.1161/str.0000000000000513) (2026)
- <sub>`neurol-004`, checked by an AI acting as a specialist</sub>

**Is early damage on CT too extensive for thrombectomy to help?**

- *When:* Risk and prognosis · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Proceed to thrombectomy / Add perfusion or MRI / Medical care only
- *It depends on:* early ischemic change score, core volume, age, time last known well, prior disability, vessel site
- *AI:* ▲ informs. Today: authorized product, such as Rapid ASPECTS
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke
- *Documents:* [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline…](https://doi.org/10.1161/str.0000000000000513) (2026)
- <sub>`neurol-005`, checked by an AI acting as a specialist</sub>

**Is bleeding risk low enough to give thrombolysis after recent surgery, injury or internal bleeding?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Thrombolysis after review with the surgical team / Thrombectomy without thrombolysis / Medical care without reperfusion
- *It depends on:* how disabling the deficit is, site and date of surgery or bleed, whether that site can be compressed, platelet count and INR, large vessel blockage, hours since onset
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke; FDA: alteplase and tenecteplase labeling
- *Documents:* [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline…](https://doi.org/10.1161/str.0000000000000513) (2026)
- <sub>`neurol-316`, draft</sub>

**Attempt clot removal when the blocked brain artery is medium-sized or distal?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Thrombolysis or medical care alone / Thrombectomy in addition / Thrombectomy only if the deficit persists
- *It depends on:* exact branch blocked, how disabling the deficit is, thrombolysis eligibility, hours since onset, reachable vessel shape, prior disability
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke; Canadian Stroke Best Practices: endovascular thrombectomy
- *Documents:* [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline…](https://doi.org/10.1161/str.0000000000000513) (2026); [Canadian Stroke Best Practice Recommendations: Endovascular Thrombectomy for Acute Ischemic…](https://doi.org/10.1017/cjn.2025.10444) (2025)
- <sub>`neurol-070`, checked by an AI acting as a specialist</sub>

**Give clot-dissolving treatment for a mild stroke that may not be disabling?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Dual antiplatelet therapy / Thrombolysis / Observe and treat if worse
- *It depends on:* specific deficit, occupation, time last known well, vessel blockage, bleeding risk, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke
- *Documents:* [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline…](https://doi.org/10.1161/str.0000000000000513) (2026)
- <sub>`neurol-006`, checked by an AI acting as a specialist</sub>

**Give reperfusion treatment for a disabling stroke during pregnancy or just after birth?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Thrombolysis with thrombectomy if eligible / Thrombectomy alone / Medical care only
- *It depends on:* weeks pregnant or days since birth, clot site, bleeding or cesarean risk, blood pressure, hours since onset, severity
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: maternal stroke; AHA/ASA: early management of acute ischemic stroke
- *Documents:* [Prevention and Treatment of Maternal Stroke in Pregnancy and Postpartum: A Scientific…](https://doi.org/10.1161/str.0000000000000514) (2026)
- <sub>`neurol-071`, checked by an AI acting as a specialist</sub>

**Give thrombolysis before clot removal, or go straight to the procedure?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Thrombolysis then thrombectomy / Thrombectomy alone
- *It depends on:* time last known well, minutes to groin puncture, need for transfer, bleeding risk, clot site, planned stent or antiplatelet drug
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke
- *Documents:* [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline…](https://doi.org/10.1161/str.0000000000000513) (2026)
- <sub>`neurol-072`, checked by an AI acting as a specialist</sub>

**Give thrombolysis when the patient may have taken a direct oral anticoagulant recently?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No thrombolysis and thrombectomy if eligible / Check drug level then decide / Reverse dabigatran then give thrombolysis / Thrombolysis after specialist review
- *It depends on:* which drug, time of last dose, drug-specific level, kidney function, severity, thrombectomy eligibility
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke; FDA: alteplase and tenecteplase labeling
- *Documents:* [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline…](https://doi.org/10.1161/str.0000000000000513) (2026)
- <sub>`neurol-007`, checked by an AI acting as a specialist</sub>

**Offer clot removal for a basilar artery clot when signs are mild or arrival is late?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Thrombectomy with thrombolysis if eligible / Thrombolysis with rescue thrombectomy on worsening / Medical care without reperfusion
- *It depends on:* severity score, hours since onset, brainstem damage on imaging, age, prior disability, fluctuating consciousness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke; Canadian Stroke Best Practices: endovascular thrombectomy
- *Documents:* [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline…](https://doi.org/10.1161/str.0000000000000513) (2026); [Canadian Stroke Best Practice Recommendations: Endovascular Thrombectomy for Acute Ischemic…](https://doi.org/10.1017/cjn.2025.10444) (2025)
- <sub>`neurol-073`, checked by an AI acting as a specialist</sub>

**Offer clot removal to a patient who was already very disabled or had dementia?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Thrombectomy / Thrombolysis or medical care without thrombectomy / Comfort-focused care
- *It depends on:* function before the stroke, known wishes, life expectancy, clot site, infarct size, family or proxy view
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke
- *Documents:* [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline…](https://doi.org/10.1161/str.0000000000000513) (2026)
- <sub>`neurol-074`, checked by an AI acting as a specialist</sub>

**Offer thrombectomy many hours after onset, based on salvageable tissue on perfusion scan?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Thrombectomy / Transfer for thrombectomy / Medical care only
- *It depends on:* core volume, mismatch volume, severity, vessel site, prior disability, age
- *AI:* ▲ informs. Today: authorized product, such as Rapid CTP
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke
- *Documents:* [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline…](https://doi.org/10.1161/str.0000000000000513) (2026)
- <sub>`neurol-008`, checked by an AI acting as a specialist</sub>

**Remove a large vessel clot when the deficit is mild?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Thrombectomy now / Medical care with rescue thrombectomy on worsening / Thrombolysis with close monitoring
- *It depends on:* whether the deficit disables, clot site, perfusion deficit volume, early fluctuation, hours since onset, transfer time if worse
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke
- *Documents:* [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline…](https://doi.org/10.1161/str.0000000000000513) (2026)
- <sub>`neurol-075`, checked by an AI acting as a specialist</sub>

**Which clot-dissolving drug to give, tenecteplase or alteplase?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Tenecteplase as one injection / Alteplase as an infusion
- *It depends on:* time last known well, planned clot removal, need for transfer, certainty of body weight, drug stocked at this hospital, imaging-selected late treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke; FDA: tenecteplase label
- *Documents:* [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline…](https://doi.org/10.1161/str.0000000000000513) (2026)
- <sub>`neurol-076`, checked by an AI acting as a specialist</sub>

**Give urgent stroke treatment when the patient can't consent and no family is reached?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Treat under the emergency consent rule / Keep calling while the drug is prepared / Hold treatment because known wishes are against it
- *It depends on:* eligibility for treatment, time left in the window, understanding shown by the patient, known wishes or directive, phone numbers tried, severity of deficit
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAN: consent for stroke treatment; AHA/ASA: acute ischemic stroke care
- <sub>`neurol-335`, draft</sub>

**How far to lower blood pressure after a brain artery is reopened by catheter?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Keep below the standard upper limit / Lower moderately when bleeding shows on the scan / Allow higher pressure while flow is incomplete
- *It depends on:* how fully flow returned, current blood pressure, thrombolysis given, bleeding on scan after the procedure, narrowed neck or brain artery, infarct size
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke
- *Documents:* [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline…](https://doi.org/10.1161/str.0000000000000513) (2026)
- <sub>`neurol-077`, checked by an AI acting as a specialist</sub>

**Lower blood pressure to make a stroke patient eligible for thrombolysis, or withhold it?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Give fast-acting intravenous drugs, then thrombolysis once under the limit / Go to thrombectomy without thrombolysis / Withhold thrombolysis when pressure stays high
- *It depends on:* blood pressure now and response to first doses, minutes left in the window, vessel blocked and thrombectomy access, aortic dissection signs, kidney function, bleeding risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke; FDA: alteplase and tenecteplase labeling
- *Documents:* [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline…](https://doi.org/10.1161/str.0000000000000513) (2026)
- <sub>`neurol-078`, checked by an AI acting as a specialist</sub>

**Mix the clot-dissolving drug before the CT is read, or wait?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Mix it during transport to CT / Keep the drug and kit at the scanner but unmixed / Mix only once the scan is clear
- *It depends on:* time last known well, chance this is a mimic, anticoagulant history, blood pressure, minutes needed to mix, drug cost and return policy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: acute ischemic stroke care; ISMP: thrombolytic safety
- <sub>`neurol-332`, draft</sub>

**Use a stated, estimated or scale weight to dose the stroke clot drug?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Weigh on a bed or stretcher scale / Use the weight stated by patient or family / Use a recent charted weight / Have two staff agree an estimate
- *It depends on:* patient able to speak, recent charted weight, bed with a working scale, visible obesity or amputation, minutes lost by weighing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISMP: accurate patient weights; AHA/ASA: acute ischemic stroke care
- <sub>`neurol-333`, draft</sub>

**Place a second vein line, bladder tube or arterial line before the clot drug, or give the drug first?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Give the drug first and place only what is urgent after / Place a second vein line first and delay the rest / Place the line while the drug is being mixed
- *It depends on:* lines already working, need for blood pressure infusion, bladder distension, planned clot removal, minutes lost, hard veins
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: acute ischemic stroke care
- <sub>`neurol-334`, draft</sub>

**Intubate early for tongue swelling after thrombolysis, or treat with drugs and watch?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop the infusion and give allergy drugs with close watch / Secure the airway now / Add a bradykinin-blocking drug and prepare the airway
- *It depends on:* speed of swelling, voice change or drooling, oxygen level, ACE inhibitor use, airway team access, infusion still running
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke
- *Documents:* [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline…](https://doi.org/10.1161/str.0000000000000513) (2026)
- <sub>`neurol-079`, checked by an AI acting as a specialist</sub>

**What to do first when a stroke patient gets worse overnight?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Immediate CT with vessel imaging and thrombectomy team alerted / Correct low blood pressure and lie flat, then CT / EEG once CT shows no bleed or blockage
- *It depends on:* consciousness, blood pressure change, thrombolysis or thrombectomy given, known narrowed or blocked vessel, glucose and oxygen, twitching or gaze shift
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke
- *Documents:* [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline…](https://doi.org/10.1161/str.0000000000000513) (2026)
- <sub>`neurol-080`, checked by an AI acting as a specialist</sub>

**Which treatment for a brain bleed found during or after thrombolysis?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop the drug and give cryoprecipitate / Stop the drug and give an antifibrinolytic / Stop the drug, repeat CT and watch
- *It depends on:* bleed size and symptoms, hours since the drug, fibrinogen level, kidney function, other blood thinners, vessel still blocked
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke; NCS: antithrombotic reversal
- *Documents:* [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline…](https://doi.org/10.1161/str.0000000000000513) (2026); [Treatment of Antithrombotic-Associated Intracranial Hemorrhage in Adults: A Focused Guideline…](https://doi.org/10.1007/s12028-026-02601-4) (2026)
- <sub>`neurol-081`, checked by an AI acting as a specialist</sub>

**Which bed and how many checks after thrombolysis for a mild, stable stroke?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* ICU with standard checks / Stroke unit with standard checks / Stroke unit with fewer checks
- *It depends on:* severity score, stable two hours after the drug, blood pressure control, remaining vessel blockage, airway risk, nurse staffing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke
- *Documents:* [Safety and efficacy of low-intensity versus standard monitoring following intravenous…](https://doi.org/10.1016/S0140-6736%2825%2900549-5) (2025)
- <sub>`neurol-322`, draft</sub>

</details>

<details>
<summary><b>Acute myelopathy</b> (5)</summary>

**Get an emergency spine MRI tonight for new leg weakness when back pain is absent?**

- *When:* Triage · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Whole spine MRI tonight / MRI next day / Nerve and muscle workup first
- *It depends on:* sensory level, bladder function, speed of onset, reflexes, cancer or infection history, anticoagulant use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: myelopathy imaging appropriateness
- *Documents:* [ACR Appropriateness Criteria® Myelopathy: 2026 Update](https://doi.org/10.1016/j.jacr.2026.06.003) (2026)
- <sub>`neurol-009`, checked by an AI acting as a specialist</sub>

**Is a slowly worsening swollen cord a dural fistula rather than myelitis?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Spinal angiogram referral / MR angiogram of the spine first / Continue myelitis treatment and rescan
- *It depends on:* age over fifty, worse after exertion or steroids, flow voids on MRI, spinal fluid cells, months of stepwise decline, bladder change
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: myelopathy imaging appropriateness
- *Documents:* [ACR Appropriateness Criteria® Myelopathy: 2026 Update](https://doi.org/10.1016/j.jacr.2026.06.003) (2026)
- <sub>`neurol-082`, checked by an AI acting as a specialist</sub>

**Is sudden leg weakness with a normal first spine MRI a spinal cord stroke?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Repeat MRI with diffusion and image the aorta / Raise blood pressure or drain spinal fluid with vascular team / Treat as inflammation with steroids
- *It depends on:* minutes to hours to worst, back pain at onset, aortic disease or surgery, pain and temperature loss, repeat diffusion MRI, spinal fluid cells
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Characteristics of Spontaneous Spinal Cord Infarction and Proposed Diagnostic Criteria](https://doi.org/10.1001/jamaneurol.2018.2734) (2019)
- <sub>`neurol-083`, checked by an AI acting as a specialist</sub>

**Add plasma exchange when transverse myelitis does not improve on high-dose steroids?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Plasma exchange now / Cyclophosphamide or rituximab for lupus or neuromyelitis / Wait and rehabilitate / Recheck for stroke, fistula or infection
- *It depends on:* walking loss, days since steroids, lesion length, aquaporin-4 or MOG antibody, infection excluded, cord stroke features
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAN: transverse myelitis; ASFA: therapeutic apheresis
- *Documents:* [Evidence-based guideline: clinical evaluation and treatment of transverse myelitis: report of…](https://doi.org/10.1212/wnl.0b013e31823dc535) (2011); [Guidelines on the Use of Therapeutic Apheresis in Clinical Practice - Evidence-Based Approach…](https://doi.org/10.1002/jca.22043) (2023)
- <sub>`neurol-084`, checked by an AI acting as a specialist</sub>

**Treat sudden limp weakness in a child after a cold with immune globulin, or support only?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Supportive care with breathing watch in intensive care / Immune globulin / Steroids or plasma exchange when demyelination is possible
- *It depends on:* gray matter change on MRI, reflexes, breathing and swallowing, hours since onset, spinal fluid cells, enterovirus and polio tests, demyelination not excluded
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: acute flaccid myelitis
- *Documents:* [Acute flaccid myelitis: cause, diagnosis, and management](https://doi.org/10.1016/s0140-6736%2820%2932723-9) (2021)
- <sub>`neurol-085`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Acute vestibular syndrome</b> (3)</summary>

**Rely on bedside eye movement tests, or get an MRI, for sudden constant dizziness?**

- *When:* Triage · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Treat as inner ear cause after trained bedside exam / MRI with vessel imaging / Admit and repeat MRI later
- *It depends on:* head impulse test, nystagmus direction, eye misalignment, ability to walk, new hearing loss, examiner training
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* SAEM: acute dizziness and vertigo in the emergency department
- *Documents:* [Guidelines for reasonable and appropriate care in the emergency department 3 (GRACE-3): Acute…](https://doi.org/10.1111/acem.14728) (2023)
- <sub>`neurol-054`, checked by an AI acting as a specialist</sub>

**Image for stroke when constant vertigo comes with sudden one-sided hearing loss?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI with vessel imaging now / Hearing test and steroid treatment first / Steroid treatment while MRI is arranged
- *It depends on:* eye movement exam, vascular risk factors, ear infection or blisters, ability to walk, facial weakness, hours since onset
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SAEM: acute dizziness and vertigo in the emergency department
- *Documents:* [Guidelines for reasonable and appropriate care in the emergency department 3 (GRACE-3): Acute…](https://doi.org/10.1111/acem.14728) (2023)
- <sub>`neurol-086`, checked by an AI acting as a specialist</sub>

**Accept a normal early MRI as ruling out stroke in constant dizziness?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Admit and repeat MRI in days / CT or MRI of neck and brain vessels / Treat as inner ear cause
- *It depends on:* hours from onset to scan, eye movement exam, ability to walk, vascular risk factors, neck pain or recent neck injury, new hearing loss
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: dizziness and ataxia imaging appropriateness
- *Documents:* [ACR Appropriateness Criteria® Dizziness and Ataxia: 2023 Update](https://doi.org/10.1016/j.jacr.2024.02.018) (2024); [Guidelines for reasonable and appropriate care in the emergency department 3 (GRACE-3): Acute…](https://doi.org/10.1111/acem.14728) (2023)
- <sub>`neurol-087`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Amyotrophic lateral sclerosis</b> (9)</summary>

**Offer gene testing to every patient with amyotrophic lateral sclerosis, or only with a family history?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Offer testing to everyone with counseling / Test only with family history or young onset / Defer and store DNA
- *It depends on:* family history of dementia or motor disease, age at onset, eligibility for gene-targeted treatment, wish to know, effect on relatives, life insurance concerns
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ALS genetics guideline panel: genetic testing and counseling
- *Documents:* [Evidence-based consensus guidelines for ALS genetic testing and counseling](https://doi.org/10.1002/acn3.51895) (2023)
- <sub>`neurol-088`, checked by an AI acting as a specialist</sub>

**Diagnose amyotrophic lateral sclerosis now, or keep looking for a treatable mimic?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Give the diagnosis and offer gene testing / Repeat needle study in weeks / Trial of immune globulin for a mimic
- *It depends on:* upper and lower motor signs, sensory loss, needle study, spine MRI, conduction block, family history
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ALS Association: Gold Coast diagnostic criteria; ALS genetics guideline panel: genetic testing and counseling
- *Documents:* [Evidence-based consensus guidelines for ALS genetic testing and counseling](https://doi.org/10.1002/acn3.51895) (2023)
- <sub>`neurol-010`, checked by an AI acting as a specialist</sub>

**Is decline likely to be fast enough to bring forward breathing, feeding and end-of-life plans?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Full planning talk now with palliative care / Earlier breathing and nutrition checks, then talk / Usual clinic schedule
- *It depends on:* rate of decline so far, vital capacity, speech or swallowing onset, age, signs of frontotemporal dementia, C9orf72 result, wish to know the outlook
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AAN: amyotrophic lateral sclerosis care
- *Documents:* [Prognosis for patients with amyotrophic lateral sclerosis: development and validation of a…](https://doi.org/10.1016/S1474-4422%2818%2930089-9) (2018)
- <sub>`neurol-313`, draft</sub>

**Plan a feeding tube before breathing weakness makes the procedure unsafe?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Feeding tube soon / Diet changes and review / No tube and comfort feeding
- *It depends on:* vital capacity trend, weight loss, choking, meal time, ventilation use, patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAN: amyotrophic lateral sclerosis care
- *Documents:* [Practice parameter update: the care of the patient with amyotrophic lateral sclerosis: drug,…](https://doi.org/10.1212/wnl.0b013e3181bc0141) (2009); [European Academy of Neurology (EAN) guideline on the management of amyotrophic lateral…](https://doi.org/10.1111/ene.16264) (2024)
- *Also faced in:* [Rehabilitation medicine](rehabilitation-medicine.md)
- <sub>`neurol-011`, checked by an AI acting as a specialist</sub>

**Plan for tracheostomy ventilation, or for comfort care, before breathing fails?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Comfort-focused plan with hospice / Mask ventilation only with agreed limits / Tracheostomy with long-term ventilation
- *It depends on:* patient values, thinking and decision ability, hours on mask ventilation, bulbar weakness, caregiver and home support, cost and care setting
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAN: amyotrophic lateral sclerosis care
- *Documents:* [Practice parameter update: the care of the patient with amyotrophic lateral sclerosis: drug,…](https://doi.org/10.1212/wnl.0b013e3181bc0141) (2009); [European Academy of Neurology (EAN) guideline on the management of amyotrophic lateral…](https://doi.org/10.1111/ene.16264) (2024)
- <sub>`neurol-089`, checked by an AI acting as a specialist</sub>

**Start noninvasive ventilation in amyotrophic lateral sclerosis?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start nighttime ventilation / Repeat breathing tests in weeks / Decline ventilation and plan symptom care
- *It depends on:* vital capacity, overnight oxygen and carbon dioxide, breathlessness lying flat, bulbar weakness, cognition, patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAN: amyotrophic lateral sclerosis care
- *Documents:* [Practice parameter update: the care of the patient with amyotrophic lateral sclerosis: drug,…](https://doi.org/10.1212/wnl.0b013e3181bc0141) (2009); [European Academy of Neurology (EAN) guideline on the management of amyotrophic lateral…](https://doi.org/10.1111/ene.16264) (2024)
- <sub>`neurol-055`, checked by an AI acting as a specialist</sub>

**Start riluzole alone, or add edaravone, in newly diagnosed amyotrophic lateral sclerosis?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Riluzole alone / Riluzole plus edaravone / Neither and focus on symptoms / Offer trial enrollment
- *It depends on:* time since onset, vital capacity, liver tests, swallowing, burden of daily drug cycles, cost and patient goals
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN: amyotrophic lateral sclerosis care; FDA: edaravone label
- *Documents:* [Practice parameter update: the care of the patient with amyotrophic lateral sclerosis: drug,…](https://doi.org/10.1212/wnl.0b013e3181bc0141) (2009); [European Academy of Neurology (EAN) guideline on the management of amyotrophic lateral…](https://doi.org/10.1111/ene.16264) (2024)
- <sub>`neurol-090`, checked by an AI acting as a specialist</sub>

**Start tofersen when a SOD1 gene change is found?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start tofersen / Wait for variant review or repeat neurofilament / Refer a symptom-free carrier to a trial / Decline and continue usual care
- *It depends on:* variant proven harmful or uncertain, symptoms present, speed of decline, bleeding risk and spine shape for repeated spinal taps, neurofilament level, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: tofersen label
- *Documents:* [European Academy of Neurology (EAN) guideline on the management of amyotrophic lateral…](https://doi.org/10.1111/ene.16264) (2024)
- <sub>`neurol-091`, checked by an AI acting as a specialist</sub>

**Which treatment for drooling when amyotrophic lateral sclerosis weakens swallowing?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Anticholinergic drug / Botulinum toxin to salivary glands / Low-dose gland radiation / Suction, cough assist and humidity for thick mucus
- *It depends on:* thin saliva or thick mucus, choking, cognition and bladder problems, glaucoma, breathing reserve, cough strength
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN: amyotrophic lateral sclerosis care
- *Documents:* [Practice parameter update: the care of the patient with amyotrophic lateral sclerosis:…](https://doi.org/10.1212/wnl.0b013e3181bc01a4) (2009); [European Academy of Neurology (EAN) guideline on the management of amyotrophic lateral…](https://doi.org/10.1111/ene.16264) (2024)
- <sub>`neurol-092`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Ataxia and gait disorder</b> (3)</summary>

**Order urgent brain imaging in a child with sudden unsteadiness?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* toxicology screen and close watch / urgent MRI / head CT when MRI would cause delay
- *It depends on:* alertness and headache, focal signs or abnormal eye movements, recent infection or chickenpox, possible drug ingestion, head injury, days since onset
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: ataxia in children
- <sub>`neurol-093`, checked by an AI acting as a specialist</sub>

**Which gene test first in an adult with slowly worsening ataxia?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* repeat expansion panel / exome or gene panel / genome sequencing that also detects repeats / test for acquired causes only
- *It depends on:* family history, age at onset, episodes or cough and balance loss, nerve or eye signs, alcohol and vitamin status, MRI pattern
- *AI:* ● recommends. Today: early research
- *Guidance to check:* National Ataxia Foundation: genetic testing
- <sub>`neurol-094`, checked by an AI acting as a specialist</sub>

**Start omaveloxolone in a person with Friedreich ataxia?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* start with liver and heart monitoring / treat liver or heart problem first / supportive care without the drug
- *It depends on:* age against the approved range, liver tests, natriuretic peptide and heart failure, hormonal contraceptive use, interacting drugs, walking ability and goals
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: omaveloxolone label; Friedreich's Ataxia Research Alliance: clinical management
- *Documents:* [Clinical management guidelines for Friedreich ataxia: best practice in rare diseases](https://doi.org/10.1186/s13023-022-02568-3) (2022)
- *Also faced in:* [Genetics and rare disease](genetics-and-rare-disease.md)
- <sub>`neurol-095`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Atypical parkinsonism</b> (3)</summary>

**Order a skin or spinal fluid alpha-synuclein test when the type of parkinsonism is unclear?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* skin biopsy / spinal fluid seeding test / brain MRI or glucose PET for a disease pattern / no test and follow clinically
- *It depends on:* time since onset, red flags on exam, MRI findings, levodopa response, effect on treatment or trial entry, anticoagulant use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`neurol-096`, checked by an AI acting as a specialist</sub>

**Which airway support for noisy breathing during sleep in multiple system atrophy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* positive airway pressure after a throat exam / tracheostomy / comfort-focused care
- *It depends on:* stridor asleep or also awake, vocal cord exam, sleep study and oxygen levels, swallowing and aspiration, floppy epiglottis, goals of care
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neurol-097`, checked by an AI acting as a specialist</sub>

**Stop or raise levodopa after a weak early response in suspected atypical parkinsonism?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* raise slowly to a full trial / taper off and watch for worsening / keep the lowest dose that helps
- *It depends on:* highest dose reached and for how long, standing blood pressure drop, hallucinations, dyskinesia or face spasms, any loss of function when a dose is missed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CurePSP: care of progressive supranuclear palsy
- <sub>`neurol-098`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Autonomic failure and standing intolerance</b> (3)</summary>

**Order a tilt table test or do a bedside standing test for a fast pulse on standing?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* ten-minute standing test in clinic / tilt table test / full autonomic testing / treat dehydration, anemia or drug cause first
- *It depends on:* fainting, blood pressure on standing, resting pulse, anemia, thyroid and pregnancy tests, drugs that raise pulse, joint laxity or recent infection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CCS: postural orthostatic tachycardia syndrome
- *Documents:* [Canadian Cardiovascular Society Position Statement on Postural Orthostatic Tachycardia…](https://doi.org/10.1016/j.cjca.2019.12.024) (2020); [Postural orthostatic tachycardia syndrome (POTS) and dysautonomia: International…](https://doi.org/10.1016/j.amjmed.2026.08.012) (2027)
- <sub>`neurol-099`, checked by an AI acting as a specialist</sub>

**Choose midodrine, droxidopa or fludrocortisone for nerve-related low standing blood pressure?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* midodrine / droxidopa / fludrocortisone / stop drugs that lower pressure and use compression first
- *It depends on:* blood pressure lying flat, heart failure, kidney function and potassium, trouble emptying the bladder, cause such as Parkinson disease, time of worst symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Autonomic Society: neurogenic orthostatic hypotension; FDA: droxidopa and midodrine labels
- *Documents:* [The recommendations of a consensus panel for the screening, diagnosis, and treatment of…](https://doi.org/10.1007/s00415-016-8375-x) (2017)
- <sub>`neurol-100`, checked by an AI acting as a specialist</sub>

**Treat high blood pressure lying down in a person whose pressure drops on standing?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* raise the bed head and move pressor doses earlier / add a short-acting drug at bedtime / lower or stop the pressor drug / accept it and recheck
- *It depends on:* level when lying flat, night falls or bathroom trips, stroke or heart failure, evening pressor doses, home pressure log, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Autonomic Society: neurogenic orthostatic hypotension
- *Documents:* [The recommendations of a consensus panel for the screening, diagnosis, and treatment of…](https://doi.org/10.1007/s00415-016-8375-x) (2017)
- <sub>`neurol-101`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Botulinum toxin clinic</b> (1)</summary>

**Bring the next botulinum toxin visit forward when the effect wears off early?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Keep the planned date / Bring the visit forward within safe limits / Keep the date and adjust dose or muscles / Add a bridging drug
- *It depends on:* weeks of benefit, weeks since last injection, dose so far, side effects last time, condition treated, insurer interval rule
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN: botulinum neurotoxin; FDA: botulinum toxin labels
- <sub>`neurol-370`, draft</sub>

</details>

<details>
<summary><b>Brain death</b> (5)</summary>

**Is anything blocking a valid brain death exam today?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Examine today / Correct temperature, pressure or salts first / Wait or test for drug clearance / Repeat the exam tomorrow
- *It depends on:* core temperature, blood pressure, sedative and paralyzing drug clearance, salts and glucose, hours since injury, brain scan findings
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAN/AAP/CNS/SCCM: brain death criteria
- *Documents:* [Pediatric and Adult Brain Death/Death by Neurologic Criteria Consensus Guideline](https://doi.org/10.1212/wnl.0000000000207740) (2023)
- <sub>`neurol-373`, draft</sub>

**Declare death by neurologic criteria now, or wait and add an ancillary test?**

- *When:* Risk and prognosis · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Complete the clinical exam and apnea test / Wait and correct confounders / Do an ancillary blood flow study
- *It depends on:* cause of coma, temperature and blood pressure, sedative drug levels, brainstem reflexes, apnea test feasibility, age
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAN: brain death determination in adults and children
- *Documents:* [Pediatric and Adult Brain Death/Death by Neurologic Criteria Consensus Guideline](https://doi.org/10.1212/wnl.0000000000207740) (2023); [The 2023 American Academy of Neurology, American Academy of Pediatrics, Child Neurology…](https://doi.org/10.1097/ccm.0000000000006099) (2024)
- *Also faced in:* [Critical care](critical-care.md)
- <sub>`neurol-056`, checked by an AI acting as a specialist</sub>

**Do the apnea test when a patient is on heart-lung support or has chronic high carbon dioxide?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Modified apnea test with adjusted settings and targets / Stabilize and try later / Ancillary blood flow test
- *It depends on:* usual carbon dioxide level, oxygen need, blood pressure support, heart-lung machine settings, high spinal cord injury, age
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAN/AAP/CNS/SCCM: brain death determination
- *Documents:* [Pediatric and Adult Brain Death/Death by Neurologic Criteria Consensus Guideline](https://doi.org/10.1212/wnl.0000000000207740) (2023); [The 2023 American Academy of Neurology, American Academy of Pediatrics, Child Neurology…](https://doi.org/10.1097/ccm.0000000000006099) (2024)
- <sub>`neurol-102`, checked by an AI acting as a specialist</sub>

**Which exams and waiting time before declaring brain death in a baby or child?**

- *When:* Risk and prognosis · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Separate exams by two physicians with a set wait / Longer wait before the first exam / Ancillary blood flow test when the exam is incomplete
- *It depends on:* age including weeks of gestation at birth, cause of coma, time since arrest or rewarming, sedative levels, blood pressure for age, apnea test completed
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAN/AAP/CNS/SCCM: brain death determination
- *Documents:* [Pediatric and Adult Brain Death/Death by Neurologic Criteria Consensus Guideline](https://doi.org/10.1212/wnl.0000000000207740) (2023); [The 2023 American Academy of Neurology, American Academy of Pediatrics, Child Neurology…](https://doi.org/10.1097/ccm.0000000000006099) (2024)
- <sub>`neurol-103`, checked by an AI acting as a specialist</sub>

**Continue ventilator support when a family objects to brain death testing or its result?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Support for a short agreed time, then stop / Ethics and legal review first / Help the family seek transfer / Continue under state accommodation law
- *It depends on:* state law on religious or other objection, hospital policy, testing done or not, pregnancy and weeks, family's request and reasons, time already given
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAN/AAP/CNS/SCCM: brain death determination
- *Documents:* [Pediatric and Adult Brain Death/Death by Neurologic Criteria Consensus Guideline](https://doi.org/10.1212/wnl.0000000000207740) (2023); [The 2023 American Academy of Neurology, American Academy of Pediatrics, Child Neurology…](https://doi.org/10.1097/ccm.0000000000006099) (2024)
- <sub>`neurol-104`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Brain vessel spasm and vasculitis</b> (3)</summary>

**Do a brain biopsy before long-term immune treatment for suspected brain vasculitis?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Targeted biopsy first / Start treatment on imaging and spinal fluid / Repeat angiogram and hold treatment
- *It depends on:* spinal fluid result, angiogram pattern, vessel-wall MRI enhancement, thunderclap headache or trigger, site safe to sample, infection or lymphoma risk, speed of decline
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neurol-105`, checked by an AI acting as a specialist</sub>

**Start steroids for beaded brain arteries, or first exclude reversible constriction?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop triggers, calcium blocker and repeat vessel scan / Steroids now / Spinal fluid and wall imaging before deciding
- *It depends on:* thunderclap headache, trigger drug or recent birth, spinal fluid cells, vessel wall MRI, infarct pattern, speed of onset
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* Local policy
- <sub>`neurol-106`, checked by an AI acting as a specialist</sub>

**Which drugs to stop when MRI shows posterior reversible brain swelling?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lower blood pressure and continue all drugs / Lower pressure and reduce or change the suspected drug / Lower pressure and stop the suspected drug
- *It depends on:* blood pressure, tacrolimus or cyclosporine use, bevacizumab or other chemotherapy, how much the drug is needed, kidney function, seizures
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neurol-107`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Care after stroke clot treatment</b> (3)</summary>

**Stop an alteplase infusion for a mild headache or nausea with an unchanged exam?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop the infusion and scan at once / Pause while a doctor examines the patient / Continue while a doctor is on the way to examine
- *It depends on:* blood pressure trend, severity of headache, vomiting, severity score now, amount already given, scanner free
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: acute ischemic stroke care
- <sub>`neurol-339`, draft</sub>

**How often to wake a stable stroke patient for checks on the second night?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Keep frequent checks all night / Space checks out and cluster them with other care / Check only at the usual vital sign times
- *It depends on:* hours since treatment, size of stroke, bleeding on repeat CT, blood pressure control, delirium risk, unit nurse ratio
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ASA: acute ischemic stroke care; Local policy
- <sub>`neurol-340`, draft</sub>

**Lift the flat bed rest after a groin puncture for clot removal?**

- *When:* Monitor · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Sit up and mobilize now / Raise the head of the bed and recheck the groin / Keep the leg straight and call the procedure team
- *It depends on:* closure device or hand pressure, clot drug given, groin swelling, foot pulses, blood pressure, patient agitation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SNIS: access site care; Local policy
- <sub>`neurol-341`, draft</sub>

</details>

<details>
<summary><b>Carotid stenosis</b> (1)</summary>

**Refer for carotid surgery or stenting within days of a stroke or transient attack?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Urgent surgery referral / Stenting referral / Medical therapy alone
- *It depends on:* degree of narrowing, infarct size, side of symptoms, age, surgical risk, days since event
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AHA/ASA: secondary stroke prevention; SVS: extracranial cerebrovascular disease
- *Documents:* [Society for Vascular Surgery clinical practice guidelines for management of extracranial…](https://doi.org/10.1016/j.jvs.2021.04.073) (2022); [Secondary Prevention of Ischemic Stroke: Updated Guidelines From AHA/ASA](https://www.aafp.org/pubs/afp/issues/2022/0100/p99.html) (2022)
- <sub>`neurol-012`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cerebral amyloid angiopathy</b> (4)</summary>

**Are brief spreading numbness spells in an older adult amyloid spells or transient ischemic attacks?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Blood-sensitive MRI before any antiplatelet drug / Treat as transient ischemic attack / Trial of a seizure or migraine drug
- *It depends on:* spread over minutes, repeated same spells, surface bleeding or iron on MRI, age, artery narrowing, atrial fibrillation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* International CAA Association/World Stroke Organization: cerebral amyloid angiopathy
- *Documents:* [Diagnosis and management of cerebral amyloid angiopathy: a scientific statement from the…](https://doi.org/10.1177/17474930251365861) (2025)
- <sub>`neurol-108`, checked by an AI acting as a specialist</sub>

**Give thrombolysis for acute stroke when an earlier MRI showed many microbleeds or surface iron?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Thrombolysis / Thrombectomy without thrombolysis / Antiplatelet care only
- *It depends on:* number of microbleeds, surface iron staining, disabling deficit, vessel blocked, hours since onset, anti-amyloid antibody use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke
- *Documents:* [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline…](https://doi.org/10.1161/str.0000000000000513) (2026); [Cerebral Amyloid Angiopathy Imaging Markers, Radiological Boston Criteria, and Thrombolysis…](https://doi.org/10.1161/strokeaha.125.054654) (2026)
- <sub>`neurol-109`, checked by an AI acting as a specialist</sub>

**Start an anticoagulant for atrial fibrillation when MRI shows amyloid angiopathy but no past bleed?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Direct oral anticoagulant / Appendage closure / No antithrombotic / Closure with a short antiplatelet course
- *It depends on:* number and site of microbleeds, surface iron staining, stroke risk score, blood pressure control, falls, appendage closure fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* International CAA Association/World Stroke Organization: cerebral amyloid angiopathy; AHA/ASA: spontaneous intracerebral hemorrhage
- *Documents:* [Diagnosis and management of cerebral amyloid angiopathy: a scientific statement from the…](https://doi.org/10.1177/17474930251365861) (2025)
- <sub>`neurol-110`, checked by an AI acting as a specialist</sub>

**Start steroids for suspected inflammatory amyloid angiopathy without a brain biopsy?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Steroid trial with repeat MRI / Biopsy first / Watch with early repeat MRI
- *It depends on:* speed of decline, MRI swelling pattern, microbleed pattern, spinal fluid result, anti-amyloid antibody use, infection or tumor signs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* International CAA Association/World Stroke Organization: cerebral amyloid angiopathy
- *Documents:* [Diagnosis and management of cerebral amyloid angiopathy: a scientific statement from the…](https://doi.org/10.1177/17474930251365861) (2025)
- <sub>`neurol-111`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cerebral venous thrombosis</b> (5)</summary>

**Image the brain veins for an unusual headache when the plain CT is normal?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT venogram now / MRI with venogram / Treat as primary headache with early review
- *It depends on:* estrogen use, pregnancy or recent birth, cancer or clotting disorder, swollen optic discs, seizure or focal sign, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: cerebral venous thrombosis
- *Documents:* [Diagnosis and Management of Cerebral Venous Thrombosis: A Scientific Statement From the…](https://doi.org/10.1161/str.0000000000000456) (2024)
- <sub>`neurol-112`, checked by an AI acting as a specialist</sub>

**Start heparin for a brain vein clot when the CT already shows bleeding?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start heparin / Repeat CT then start / Endovascular treatment referral
- *It depends on:* bleed size, consciousness, pregnancy or postpartum, clot extent, planned surgery, platelet count
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: cerebral venous thrombosis
- *Documents:* [Diagnosis and Management of Cerebral Venous Thrombosis: A Scientific Statement From the…](https://doi.org/10.1161/str.0000000000000456) (2024)
- <sub>`neurol-013`, checked by an AI acting as a specialist</sub>

**Which oral anticoagulant after the first days of heparin for a brain vein clot?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Direct oral anticoagulant / Warfarin / Stay on injected heparin
- *It depends on:* antiphospholipid antibodies, pregnancy or breastfeeding, kidney and liver function, bleed size, age under 18, drug interactions
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ASA: cerebral venous thrombosis
- *Documents:* [Diagnosis and Management of Cerebral Venous Thrombosis: A Scientific Statement From the…](https://doi.org/10.1161/str.0000000000000456) (2024)
- <sub>`neurol-113`, checked by an AI acting as a specialist</sub>

**Stop the anticoagulant after a set time or continue lifelong after a brain vein clot?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop after three to twelve months / Continue indefinitely / Test for clotting disorder then decide
- *It depends on:* temporary trigger such as pill or pregnancy, clotting disorder, past clot, cancer, bleeding risk, vein reopened on scan
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ASA: cerebral venous thrombosis
- *Documents:* [Diagnosis and Management of Cerebral Venous Thrombosis: A Scientific Statement From the…](https://doi.org/10.1161/str.0000000000000456) (2024)
- <sub>`neurol-114`, checked by an AI acting as a specialist</sub>

**Which rescue step when a patient with a brain vein clot worsens on heparin?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Skull decompression surgery / Catheter clot removal / Correct heparin dosing and watch in ICU
- *It depends on:* consciousness, midline shift or herniation, clot spread on repeat scan, bleed size, heparin level reached, center experience
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: cerebral venous thrombosis
- *Documents:* [Diagnosis and Management of Cerebral Venous Thrombosis: A Scientific Statement From the…](https://doi.org/10.1161/str.0000000000000456) (2024)
- <sub>`neurol-115`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Chronic inflammatory nerve disease</b> (5)</summary>

**Accept this diagnosis and treat when nerve tests do not clearly show demyelination?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Repeat tests by an expert laboratory / Send nodal antibodies and blood protein tests for mimics / Time-limited treatment trial with measured strength
- *It depends on:* weakness pattern and reflexes, months of progression, diabetes, spinal fluid protein, blood protein study, nerve ultrasound or MRI
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Peripheral Nerve Society: chronic inflammatory demyelinating polyneuropathy
- *Documents:* [European Academy of Neurology/Peripheral Nerve Society guideline on diagnosis and treatment of…](https://doi.org/10.1111/ene.14959) (2021)
- <sub>`neurol-116`, checked by an AI acting as a specialist</sub>

**Is uneven hand weakness without numbness multifocal motor neuropathy or motor neuron disease?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Immune globulin trial with strength measured / Repeat detailed nerve tests or nerve imaging / Motor neuron disease workup and follow-up
- *It depends on:* conduction block, GM1 antibody, brisk reflexes, muscle wasting, speed of progression, tongue or breathing weakness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Peripheral Nerve Society: multifocal motor neuropathy
- <sub>`neurol-117`, checked by an AI acting as a specialist</sub>

**Start immune globulin, steroids or plasma exchange for new chronic inflammatory neuropathy?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Immune globulin / Steroids / Immune globulin plus steroids / Plasma exchange when both fail
- *It depends on:* weakness severity and speed, purely motor pattern, diabetes and bone risk, clot and kidney risk, vein access, cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Peripheral Nerve Society: chronic inflammatory demyelinating polyneuropathy
- *Documents:* [European Academy of Neurology/Peripheral Nerve Society guideline on diagnosis and treatment of…](https://doi.org/10.1111/ene.14959) (2021)
- <sub>`neurol-118`, checked by an AI acting as a specialist</sub>

**Which maintenance treatment after a good response to immune globulin?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue infusions by vein / Immune globulin under the skin / Efgartigimod injection / Add an immune-suppressing drug to lower the dose
- *It depends on:* dose and interval needed, end-of-dose weakness, vein access, clot risk, travel to infusion center, ability to self-inject
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Peripheral Nerve Society: chronic inflammatory demyelinating polyneuropathy; FDA: efgartigimod and hyaluronidase label
- *Documents:* [European Academy of Neurology/Peripheral Nerve Society guideline on diagnosis and treatment of…](https://doi.org/10.1111/ene.14959) (2021); [FDA Expands Vyvgart Label to All Adult Patients with Generalized Myasthenia Gravis](https://www.biopharminternational.com/view/fda-expands-vyvgart-label-to-all-adult-patients-with-generalized-myasthenia-gravis) (2026)
- <sub>`neurol-119`, checked by an AI acting as a specialist</sub>

**Lower or stop maintenance treatment to see whether it is still needed?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Lower dose or widen interval in steps / Keep current dose / Stop with early recheck
- *It depends on:* months stable, strength and disability scores, dose and interval, past relapse on weaning, job and fall risk, access to rapid retreatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Peripheral Nerve Society: chronic inflammatory demyelinating polyneuropathy
- *Documents:* [European Academy of Neurology/Peripheral Nerve Society guideline on diagnosis and treatment of…](https://doi.org/10.1111/ene.14959) (2021); [Consensus Definitions of Disease Activity and Clinical Outcomes in Patients With Chronic…](https://doi.org/10.1212/wnl.0000000000218159) (2026)
- <sub>`neurol-120`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Coma after cardiac arrest</b> (4)</summary>

**Which test next when the exam three days after cardiac arrest leaves the outlook unclear?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Evoked potentials / EEG without sedation / Brain MRI / Serial blood nerve-injury marker plus another test
- *It depends on:* days since circulation returned or rewarming, sedatives still present, pupil and corneal reflexes, jerking movements, metal implants, tests on site
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AHA: post-cardiac arrest care; NCS: neuroprognostication after cardiac arrest
- *Documents:* [Guidelines for Neuroprognostication in Comatose Adult Survivors of Cardiac Arrest](https://doi.org/10.1007/s12028-023-01688-3) (2023); [Part 11: Post-Cardiac Arrest Care: 2025 American Heart Association Guidelines for…](https://doi.org/10.1161/cir.0000000000001375) (2025)
- <sub>`neurol-121`, checked by an AI acting as a specialist</sub>

**Is there enough evidence to predict poor recovery in coma after cardiac arrest?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Wait and re-examine / Add another test type / Discuss withdrawing life support
- *It depends on:* days since rewarming, sedation, pupil and corneal reflexes, EEG, evoked potentials, brain imaging
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* NCS: neuroprognostication after cardiac arrest; AHA: post-cardiac arrest care
- *Documents:* [Part 11: Post-Cardiac Arrest Care: 2025 American Heart Association Guidelines for…](https://doi.org/10.1161/cir.0000000000001375) (2025); [Guidelines for Neuroprognostication in Comatose Adult Survivors of Cardiac Arrest](https://doi.org/10.1007/s12028-023-01688-3) (2023)
- <sub>`neurol-014`, checked by an AI acting as a specialist</sub>

**Keep waiting beyond the first week when outcome tests disagree after cardiac arrest?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Longer observation with a set review date / Feeding tube and tracheostomy with later review / Discuss comfort care under known wishes
- *It depends on:* number of agreeing tests, sedative clearance with kidney or liver failure, age and prior function, organ failure, prior wishes, family understanding
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* NCS: neuroprognostication after cardiac arrest; AHA: post-cardiac arrest care
- *Documents:* [Guidelines for Neuroprognostication in Comatose Adult Survivors of Cardiac Arrest](https://doi.org/10.1007/s12028-023-01688-3) (2023)
- <sub>`neurol-122`, checked by an AI acting as a specialist</sub>

**Treat early jerking after cardiac arrest with antiseizure drugs, or get an EEG first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* EEG, then treat seizures and keep full care / Drug for jerking that disturbs ventilation / Repeat EEG after sedation clears
- *It depends on:* hours since arrest, EEG background and discharges, whole-body or limb jerks, cause of arrest, sedation, jerks on action when awake
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: post-cardiac arrest care; NCS: neuroprognostication after cardiac arrest
- *Documents:* [Part 11: Post-Cardiac Arrest Care: 2025 American Heart Association Guidelines for…](https://doi.org/10.1161/cir.0000000000001375) (2025); [Guidelines for Neuroprognostication in Comatose Adult Survivors of Cardiac Arrest](https://doi.org/10.1007/s12028-023-01688-3) (2023)
- <sub>`neurol-123`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Dementia</b> (16)</summary>

**Which memory clinic referrals to see first when early treatment could be lost by waiting?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* See within weeks / See in turn with tests done beforehand / Send to a general or geriatric memory service / Advise the family doctor without a visit
- *It depends on:* symptom stage, speed of decline, age, safety problems at home, interest in antibody treatment, blood biomarker result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Alzheimer's Association: evaluation of cognitive decline; AAN: dementia care quality
- <sub>`neurol-371`, draft</sub>

**Offer gene testing when frontotemporal dementia is diagnosed?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* gene panel including repeat expansion, with counseling / test only when family history or weakness is present / store DNA and decide later
- *It depends on:* family history of dementia, ALS or psychosis, age at onset, muscle weakness, capacity to consent, wishes of relatives, trial interest
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Alzheimer's Association: specialist evaluation of cognitive impairment
- *Documents:* [Alzheimer's Association clinical practice guideline for the Diagnostic Evaluation, Testing,…](https://doi.org/10.1002/alz.14333) (2025)
- <sub>`neurol-124`, checked by an AI acting as a specialist</sub>

**Order Alzheimer biomarkers in mild cognitive impairment, and which kind first?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Blood biomarker / Spinal fluid test / Amyloid PET / No biomarker
- *It depends on:* age, clinical pattern, treatment eligibility, kidney function, effect on plan, patient wish to know
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Alzheimer's Association: blood biomarkers in cognitive impairment; Alzheimer's Association: amyloid and tau PET appropriate use
- *Documents:* [Alzheimer's Association Clinical Practice Guideline on the use of blood-based biomarkers in…](https://doi.org/10.1002/alz.70535) (2025); [Alzheimer's Association clinical practice guideline for the Diagnostic Evaluation, Testing,…](https://doi.org/10.1002/alz.14333) (2025)
- *Also faced in:* [Geriatrics and palliative care](geriatrics-and-palliative-care.md)
- <sub>`neurol-016`, checked by an AI acting as a specialist</sub>

**Order a dopamine scan or sleep study when Lewy body dementia is suspected?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* dopamine transporter scan / sleep study with muscle recording / diagnose on clinical features alone
- *It depends on:* visual hallucinations, fluctuating alertness, parkinsonism, acting out dreams, drugs that block the scan, effect on drug choice
- *AI:* ● recommends. Today: early research
- *Guidance to check:* DLB Consortium: diagnosis of dementia with Lewy bodies; FDA: ioflupane label
- *Documents:* [Diagnosis and management of dementia with Lewy bodies: Fourth consensus report of the DLB…](https://doi.org/10.1212/wnl.0000000000004058) (2017)
- <sub>`neurol-125`, checked by an AI acting as a specialist</sub>

**Require an APOE gene test before starting an anti-amyloid antibody?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* test with counseling before treatment / treat as higher risk without the test / decline treatment when risk stays unknown
- *It depends on:* wish to know the result, effect on relatives, baseline microbleeds, how risk would change the choice, access to counseling
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AD and Related Disorders Therapeutic Workgroup: anti-amyloid appropriate use; FDA: anti-amyloid antibody labeling
- *Documents:* [Lecanemab: Appropriate Use Recommendations](https://doi.org/10.14283/jpad.2023.30) (2023); [Donanemab: Appropriate use recommendations](https://doi.org/10.1016/j.tjpad.2025.100150) (2025)
- <sub>`neurol-126`, checked by an AI acting as a specialist</sub>

**Which tests to add when dementia starts before age 65?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI and routine blood tests alone / add Alzheimer spinal fluid or PET tests / add gene panel with counseling / add immune, infectious and metabolic tests
- *It depends on:* speed of decline, family history, behavior or language onset, seizures or movement signs, alcohol, HIV or syphilis risk, MRI pattern
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Alzheimer's Association: specialist evaluation of cognitive impairment; ACR: dementia imaging
- *Documents:* [Alzheimer's Association clinical practice guideline for the Diagnostic Evaluation, Testing,…](https://doi.org/10.1002/alz.14333) (2025); [ACR Appropriateness Criteria® Dementia: 2024 Update](https://doi.org/10.1016/j.jacr.2025.02.031) (2025)
- <sub>`neurol-127`, checked by an AI acting as a specialist</sub>

**Act on an Alzheimer blood test that falls between positive and negative?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* confirm with spinal fluid or amyloid PET / repeat the blood test later / look for other causes and follow clinically
- *It depends on:* test type and its cut-offs, kidney function, body weight, age, how typical symptoms are, treatment interest
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Alzheimer's Association: blood biomarkers in cognitive impairment
- *Documents:* [Alzheimer's Association Clinical Practice Guideline on the use of blood-based biomarkers in…](https://doi.org/10.1002/alz.70535) (2025)
- <sub>`neurol-128`, checked by an AI acting as a specialist</sub>

**Give an anti-amyloid antibody to a person who takes an anticoagulant?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* no antibody and keep the anticoagulant / treat only after the anticoagulant is safely no longer needed / treat with both after specialist review and extra MRI
- *It depends on:* reason for the anticoagulant and clot risk, microbleeds or surface bleeding on MRI, APOE4 status, option to close the heart appendage, dementia stage, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AD and Related Disorders Therapeutic Workgroup: anti-amyloid appropriate use; FDA: anti-amyloid antibody labeling
- *Documents:* [Lecanemab: Appropriate Use Recommendations](https://doi.org/10.14283/jpad.2023.30) (2023)
- <sub>`neurol-129`, checked by an AI acting as a specialist</sub>

**Give clot-dissolving treatment for stroke symptoms in a person on an anti-amyloid antibody?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* emergency MRI to rule out drug-related brain swelling first / thrombectomy without the drug when a large vessel is blocked / clot-dissolving drug after urgent senior review
- *It depends on:* time last known well, weeks since first dose, APOE4 status, large vessel blockage on CT angiogram, MRI available at once, earlier brain swelling or bleeding
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: anti-amyloid antibody labeling; AHA/ASA: early management of acute ischemic stroke
- *Documents:* [Lecanemab: Appropriate Use Recommendations](https://doi.org/10.14283/jpad.2023.30) (2023); [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline…](https://doi.org/10.1161/str.0000000000000513) (2026)
- <sub>`neurol-130`, checked by an AI acting as a specialist</sub>

**Offer an anti-amyloid antibody in early Alzheimer disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Offer an antibody after a shared risk talk / Decline and treat symptoms only / Refer to memory center
- *It depends on:* amyloid confirmation, APOE4 status, microbleeds or surface bleeding on MRI, anticoagulant use, dementia stage, infusion and MRI access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AD and Related Disorders Therapeutic Workgroup: anti-amyloid appropriate use; FDA: anti-amyloid antibody labeling
- *Documents:* [Lecanemab: Appropriate Use Recommendations](https://doi.org/10.14283/jpad.2023.30) (2023); [Donanemab: Appropriate use recommendations](https://doi.org/10.1016/j.tjpad.2025.100150) (2025); [LEQEMBI (lecanemab-irmb) prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=9d1ff786-e577-410a-a273-c4d7d0e4e975) (2026)
- <sub>`neurol-017`, checked by an AI acting as a specialist</sub>

**Which anti-amyloid antibody, lecanemab or donanemab, for early Alzheimer disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lecanemab by infusion or home injection / Donanemab by monthly infusion with a stop rule / Refer to a memory center to decide
- *It depends on:* APOE4 status, microbleeds on MRI, wish for home injection or monthly infusion, amyloid or tau PET access, travel and MRI access, wish to stop once amyloid clears
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AD and Related Disorders Therapeutic Workgroup: anti-amyloid appropriate use; FDA: anti-amyloid antibody labeling
- *Documents:* [Lecanemab: Appropriate Use Recommendations](https://doi.org/10.14283/jpad.2023.30) (2023); [Donanemab: Appropriate use recommendations](https://doi.org/10.1016/j.tjpad.2025.100150) (2025); [LEQEMBI (lecanemab-irmb) prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=9d1ff786-e577-410a-a273-c4d7d0e4e975) (2026)
- <sub>`neurol-131`, checked by an AI acting as a specialist</sub>

**Give lecanemab by home injection or by infusion at a center?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* home injection from the start / infusions for the first 18 months, then home injection / infusions throughout
- *It depends on:* reliable care partner, ability to report symptoms fast, MRI access on schedule, past infusion reaction, APOE4 status, cost and travel
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: lecanemab label
- *Documents:* [LEQEMBI (lecanemab-irmb) prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=9d1ff786-e577-410a-a273-c4d7d0e4e975) (2026)
- <sub>`neurol-132`, checked by an AI acting as a specialist</sub>

**Does a monitoring MRI show swelling or microbleeds that require pausing an anti-amyloid antibody?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Continue with extra MRI / Pause and repeat MRI / Stop for good
- *It depends on:* swelling grade, number of microbleeds, symptoms, APOE4 status, infusion number, anticoagulant use
- *AI:* ▲ informs. Today: authorized product, such as icobrain aria
- *Guidance to check:* FDA: anti-amyloid antibody labeling; AD and Related Disorders Therapeutic Workgroup: anti-amyloid appropriate use
- *Documents:* [Lecanemab: Appropriate Use Recommendations](https://doi.org/10.14283/jpad.2023.30) (2023); [Donanemab: Appropriate use recommendations](https://doi.org/10.1016/j.tjpad.2025.100150) (2025); [FDA to recommend additional, earlier MRI monitoring for patients with Alzheimer's disease…](https://www.fda.gov/drugs/drug-safety-communications/fda-recommend-additional-earlier-mri-monitoring-patients-alzheimers-disease-taking-leqembi-lecanemab) (2025)
- *Also faced in:* [Geriatrics and palliative care](geriatrics-and-palliative-care.md)
- <sub>`neurol-058`, checked by an AI acting as a specialist</sub>

**Stop the anti-amyloid antibody after amyloid clears or dementia advances?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop and follow clinically / move to a maintenance schedule / repeat amyloid PET, then decide
- *It depends on:* which antibody, amyloid PET result, months treated, decline to moderate stage, past brain swelling or bleeding, patient and family goals
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AD and Related Disorders Therapeutic Workgroup: anti-amyloid appropriate use; FDA: anti-amyloid antibody labeling
- *Documents:* [Donanemab: Appropriate use recommendations](https://doi.org/10.1016/j.tjpad.2025.100150) (2025); [LEQEMBI (lecanemab-irmb) prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=9d1ff786-e577-410a-a273-c4d7d0e4e975) (2026)
- <sub>`neurol-133`, checked by an AI acting as a specialist</sub>

**Send for emergency care or a clinic MRI when a patient on an anti-amyloid antibody phones with headache?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Send to the emergency department now / Book an MRI the same day and hold the next dose / Watch with a call back tomorrow
- *It depends on:* weeks since the drug started, confusion or vision change, seizure, APOE result, anticoagulant use, MRI slot today
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Alzheimer's Association: anti-amyloid antibody use; FDA: anti-amyloid antibody labels
- <sub>`neurol-372`, draft</sub>

**Tell a person with dementia the diagnosis when the family asks you not to?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* ask the patient what they want to know, then tell / tell in stages with family present / hold back when the patient declines to know
- *It depends on:* patient's own wish to know, capacity, past reactions and suicide risk, cultural views, treatment or driving choices ahead, legal decision maker
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAN: ethics of dementia diagnosis and care; Alzheimer's Association: diagnosis and disclosure of dementia
- *Documents:* [Alzheimer's Association clinical practice guideline for the Diagnostic Evaluation, Testing,…](https://doi.org/10.1002/alz.14333) (2025); [Ethical Considerations in Dementia Diagnosis and Care: AAN Position Statement](https://doi.org/10.1212/wnl.0000000000012079) (2021)
- *Also faced in:* [Primary care and prevention](primary-care-and-prevention.md)
- <sub>`neurol-134`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Duchenne muscular dystrophy</b> (3)</summary>

**Add givinostat to steroids in a boy with Duchenne?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add givinostat with blood count checks / Steroids alone / Prefer gene-based treatment first when eligible
- *It depends on:* age six or older, walking ability, platelet count, triglycerides, heart rhythm interval, diarrhea and tablet burden
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: givinostat label
- <sub>`neurol-135`, checked by an AI acting as a specialist</sub>

**Offer gene therapy to a boy with Duchenne muscular dystrophy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid and standard care alone / Gene therapy with extra steroids and weekly liver tests if the label is met / Exon-skipping drug if the mutation fits / Givinostat added to steroids
- *It depends on:* still walking and age four or older, liver disease or raised liver tests, antibody titre to the viral vector, deletion of exons 8 or 9, heart function, recent infection or vaccination
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: delandistrogene moxeparvovec label; Parent Project Muscular Dystrophy: gene therapy in Duchenne
- *Documents:* [Consensus recommendations and considerations for the delivery and monitoring of gene therapy…](https://doi.org/10.1016/j.nmd.2025.106208) (2025); [FDA Approves New Safety Warning and Revised Indication that Limits Use for Elevidys Following…](https://www.fda.gov/news-events/press-announcements/fda-approves-new-safety-warning-and-revised-indication-limits-use-elevidys-following-reports-fatal)
- *Also faced in:* [Genetics and rare disease](genetics-and-rare-disease.md), [Rehabilitation medicine](rehabilitation-medicine.md)
- <sub>`neurol-059`, checked by an AI acting as a specialist</sub>

**Stop, lower or continue steroids when a boy with Duchenne can no longer walk?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue at a lower dose / Continue the same dose / Switch to vamorolone or deflazacort / Taper off slowly with stress-dose plan
- *It depends on:* arm and breathing function, heart function, spine curve, fractures and bone density, weight and mood, adrenal suppression
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Duchenne muscular dystrophy care considerations
- *Documents:* [Diagnosis and management of Duchenne muscular dystrophy, part 1: diagnosis, and neuromuscular,…](https://doi.org/10.1016/s1474-4422%2818%2930024-3) (2018)
- <sub>`neurol-137`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Dystonia</b> (5)</summary>

**Choose botulinum toxin or an oral drug for neck dystonia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* botulinum toxin / oral drug such as trihexyphenidyl, baclofen or clonazepam / toxin plus oral drug / physical therapy alone
- *It depends on:* pain and head position, swallowing problems, breathing or nerve-muscle disease, age and memory, spread to other body parts, access to an injector
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN: botulinum toxin for cervical dystonia; FDA: botulinum toxin labels
- <sub>`neurol-138`, checked by an AI acting as a specialist</sub>

**Try levodopa in a child with unexplained limb dystonia before tests are back?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* levodopa trial while tests are pending / MRI and gene panel first / spinal fluid neurotransmitter test first
- *It depends on:* age at onset, worse later in the day, birth injury, MRI result, developmental delay, family history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`neurol-139`, checked by an AI acting as a specialist</sub>

**Which drug when dystonia hurts or limits care in a child with cerebral palsy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* gabapentin / oral baclofen / trihexyphenidyl / botulinum toxin to the worst muscles
- *It depends on:* pain and sleep loss, sleepiness, drooling and constipation, feeding and breathing status, dystonia in few or many muscles, seizures
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AACPDM: dystonia in cerebral palsy
- *Documents:* [Pharmacological and neurosurgical management of cerebral palsy and dystonia: Clinical practice…](https://doi.org/10.1111/dmcn.15921) (2024)
- <sub>`neurol-140`, checked by an AI acting as a specialist</sub>

**Which step for a child in a continuous, severe dystonia attack (dystonic storm)?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* raise oral or tube drugs and treat the trigger with close watch / ICU sedative infusion / intubate and paralyze / urgent brain stimulation or pump repair
- *It depends on:* airway and breathing, temperature, creatine kinase and kidney function, trigger such as infection or pump failure, sedation already given, stimulator status
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neurol-141`, checked by an AI acting as a specialist</sub>

**Which step when botulinum toxin stops working for dystonia?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* change dose or muscles with EMG or ultrasound guidance / switch toxin type / refer for deep brain stimulation / stop toxin and use oral drugs
- *It depends on:* response to the first injections, dose and muscles used, injection interval, change in dystonia pattern, antibody or forehead muscle test, disability
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: botulinum toxin labels; FDA: deep brain stimulation for dystonia device approval
- <sub>`neurol-142`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>EEG service</b> (3)</summary>

**Which hospital patient gets the only free continuous EEG machine tonight?**

- *When:* Choose tests · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Give it to the patient at highest seizure risk / Share it by short recordings in turn / Use a rapid headset for one and the machine for the other / Transfer one patient to a center with more EEG
- *It depends on:* seizures already seen, unexplained coma, paralyzing drug running, sharp waves on routine EEG, recent brain bleed, rapid EEG headset available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACNS: continuous EEG in critically ill patients
- <sub>`neurol-349`, draft</sub>

**Call the EEG technologist in at night, or wait until morning?**

- *When:* Choose tests · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call the technologist in now / Use a rapid EEG headset with remote reading / Transfer now to a hospital with continuous EEG / Treat on the exam and record first thing in the morning
- *It depends on:* still unresponsive after a seizure, subtle jerking or eye movements, sedation running, rapid EEG headset on site, hours to morning, transfer option
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACNS: emergency EEG; AES: status epilepticus
- <sub>`neurol-350`, draft</sub>

**Take EEG leads off for a skin sore or an MRI, or keep recording?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove the leads and restart after / Move or swap only the leads at fault / Delay the MRI and keep recording
- *It depends on:* seizures in the last day, skin break depth, urgency of the MRI, MRI-safe leads available, technologist on site
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACNS: continuous EEG; ACR: MR safety
- <sub>`neurol-351`, draft</sub>

</details>

<details>
<summary><b>Encephalitis</b> (5)</summary>

**How far to search for a hidden tumor in autoimmune encephalitis?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT of chest, belly and pelvis / Pelvic or testicular ultrasound or MRI aimed at teratoma / Add whole-body PET when CT is clear and risk is high / Repeat the search every few months
- *It depends on:* antibody type, age and sex, smoking and weight loss, first CT result, pregnancy, past cancer
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Autoimmune Encephalitis Alliance: autoimmune encephalitis
- *Documents:* [Autoimmune encephalitis: proposed best practice recommendations for diagnosis and acute…](https://doi.org/10.1136/jnnp-2020-325300) (2021); [Updated Diagnostic Criteria for Paraneoplastic Neurologic Syndromes](https://doi.org/10.1212/nxi.0000000000001014) (2021)
- <sub>`neurol-143`, checked by an AI acting as a specialist</sub>

**Act on a positive nerve-antibody panel when the illness does not fit the antibody?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Confirm with a second method in blood and spinal fluid / Treat as autoimmune disease now / Look for degenerative, psychiatric or metabolic causes instead
- *It depends on:* speed of onset, MRI and EEG, spinal fluid cells, blood or spinal fluid positivity, antibody level, cancer risk
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Autoimmune Encephalitis Alliance: autoimmune encephalitis
- *Documents:* [Autoimmune encephalitis: proposed best practice recommendations for diagnosis and acute…](https://doi.org/10.1136/jnnp-2020-325300) (2021); [Updated Diagnostic Criteria for Paraneoplastic Neurologic Syndromes](https://doi.org/10.1212/nxi.0000000000001014) (2021)
- <sub>`neurol-144`, checked by an AI acting as a specialist</sub>

**Is new confusion with seizures autoimmune rather than viral encephalitis?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Continue antiviral and repeat spinal tap / Continue antiviral and send antibody panels in blood and spinal fluid / Add immune therapy once infection looks unlikely
- *It depends on:* speed of onset, fever, spinal fluid cells, herpes test in spinal fluid, MRI pattern, abnormal movements or psychosis
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* IDSA: encephalitis; Autoimmune Encephalitis Alliance: autoimmune encephalitis
- *Documents:* [Autoimmune encephalitis: proposed best practice recommendations for diagnosis and acute…](https://doi.org/10.1136/jnnp-2020-325300) (2021); [A clinical approach to diagnosis of autoimmune encephalitis](https://doi.org/10.1016/s1474-4422%2815%2900401-9) (2016); [The management of encephalitis: clinical practice guidelines by the Infectious Diseases…](https://doi.org/10.1086/589747) (2008)
- <sub>`neurol-018`, checked by an AI acting as a specialist</sub>

**Is worsening weeks after herpes encephalitis returning virus or a new antibody disease?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Restart acyclovir and repeat spinal tap with antibody tests / Add immune treatment once virus is excluded / Treat seizures and drug effects first
- *It depends on:* weeks since acyclovir ended, abnormal movements or psychosis, fever, repeat herpes test, MRI change, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: encephalitis; Autoimmune Encephalitis Alliance: autoimmune encephalitis
- *Documents:* [International Consensus Recommendations for the Treatment of Pediatric NMDAR Antibody…](https://doi.org/10.1212/nxi.0000000000001052) (2021); [The management of encephalitis: clinical practice guidelines by the Infectious Diseases…](https://doi.org/10.1086/589747) (2008)
- <sub>`neurol-145`, checked by an AI acting as a specialist</sub>

**Add a second-line drug when autoimmune encephalitis has not improved after first immune treatment?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Rituximab / Cyclophosphamide / Repeat or combine first-line treatments / Rituximab plus cyclophosphamide in very severe illness
- *It depends on:* weeks since first treatment, severity and ICU need, antibody type, tumor found or removed, infection, fertility wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Autoimmune Encephalitis Alliance: autoimmune encephalitis
- *Documents:* [Autoimmune encephalitis: proposed best practice recommendations for diagnosis and acute…](https://doi.org/10.1136/jnnp-2020-325300) (2021); [International Consensus Recommendations for the Treatment of Pediatric NMDAR Antibody…](https://doi.org/10.1212/nxi.0000000000001052) (2021)
- <sub>`neurol-146`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Epilepsy</b> (27)</summary>

**Change valproate before a planned pregnancy when it is the drug controlling the seizures?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch drug before conception / Lower the dose / Continue after informed discussion
- *It depends on:* epilepsy type, past drug failures, seizure severity, valproate dose, pregnancy timing, contraception
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAN: antiseizure medication in pregnancy; FDA: valproate pregnancy warnings
- *Documents:* [Teratogenesis, Perinatal, and Neurodevelopmental Outcomes After In Utero Exposure to…](https://doi.org/10.1212/wnl.0000000000209279) (2024)
- <sub>`neurol-019`, checked by an AI acting as a specialist</sub>

**Handle a phoned breakthrough seizure by advice, a clinic visit this week or emergency care?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Advise by phone and restart missed doses / See in clinic within days / Send to the emergency department now
- *It depends on:* back to normal now, number of seizures today, missed doses, fever or new drug, head injury, pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AES: seizure action plans; Epilepsy Foundation: when to seek emergency care
- <sub>`neurol-354`, draft</sub>

**Order genetic testing in an infant or child with unexplained epilepsy?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Exome or genome sequencing / Epilepsy gene panel / Wait and watch development
- *It depends on:* age at onset, development, MRI result, drug response, family history, seizure type
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NSGC: genetic testing in unexplained epilepsy; AES: infantile epilepsy treatment
- *Documents:* [Barriers to the implementation of epilepsy genetic testing and counseling guidelines](https://doi.org/10.1002/epi4.70125) (2025); [American Epilepsy Society Clinical Practice Guideline: Infantile Epilepsy](https://doi.org/10.1177/15357597261433266) (2026)
- <sub>`neurol-020`, checked by an AI acting as a specialist</sub>

**Test for an antibody cause in new focal epilepsy that quickly resists drugs?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Blood and spinal fluid antibody panels / Panels plus early immune treatment / Repeat MRI and EEG first
- *It depends on:* speed of onset, brief face and arm jerks, memory or psychiatric change, low sodium, MRI and spinal fluid result, known cancer
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Autoimmune Encephalitis Alliance: autoimmune encephalitis care
- *Documents:* [Autoimmune encephalitis: proposed best practice recommendations for diagnosis and acute…](https://doi.org/10.1136/jnnp-2020-325300) (2021)
- <sub>`neurol-147`, checked by an AI acting as a specialist</sub>

**Check a blood drug level before changing treatment when seizures return?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Check the level first / Change the dose without a level / Ask about missed doses and watch one cycle
- *It depends on:* doses missed, new interacting drug, pregnancy, weight change, side effects, drug with a useful level
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AES: antiseizure drug monitoring
- <sub>`neurol-355`, draft</sub>

**Are the sharp waves on a routine EEG truly epileptic, or a normal variant?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Report as epileptic / Report as normal variant / Repeat sleep-deprived or longer EEG
- *It depends on:* waveform shape, sleep state, spatial field, clinical story, age, medicines
- *AI:* ● recommends. Today: authorized product, such as autoSCORE
- *Guidance to check:* ACNS: EEG reporting; AAN: first unprovoked seizure in adults
- <sub>`neurol-021`, checked by an AI acting as a specialist</sub>

**Refer for video EEG when seizures may be functional rather than epileptic?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Video EEG monitoring / Specialist review of a phone video first / Longer home EEG with video / Explain and treat as functional on clear signs
- *It depends on:* event description or phone video, eye closure, drug response, event frequency, routine EEG, injury or tongue biting
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN: functional seizures
- *Documents:* [Management of Functional Seizures Practice Guideline Executive Summary: Report of the AAN…](https://doi.org/10.1212/wnl.0000000000214466) (2026); [Minimum standards for inpatient long-term video-EEG monitoring: A clinical practice guideline…](https://doi.org/10.1016/j.clinph.2021.07.016) (2022)
- <sub>`neurol-022`, checked by an AI acting as a specialist</sub>

**Is freedom from seizures likely enough to recommend removing the seizure focus?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Resection or laser ablation / Electrodes inside the skull for more mapping / Nerve or brain stimulator / Continue drugs without surgery
- *It depends on:* MRI lesion, EEG and imaging agreement, convulsions as well as focal seizures, seizure frequency, memory and language risk, patient goals
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AES/CNS: epilepsy surgery
- *Documents:* [American Epilepsy Society/Congress of Neurological Surgeons Epilepsy Surgery Clinical Practice…](https://doi.org/10.1177/15357597261465347) (2026); [Prediction tools and risk stratification in epilepsy surgery.](https://doi.org/10.1111/epi.17851) (2024)
- <sub>`neurol-314`, draft</sub>

**Prescribe a home rescue drug for seizure clusters, and by which route?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Nasal benzodiazepine / Rectal diazepam / Oral benzodiazepine for a fully awake patient / First-aid and ambulance plan only
- *It depends on:* usual cluster pattern, age and weight, lung disease or opioid use, nasal problems, trained caregiver present, distance from hospital
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: nasal diazepam and nasal midazolam labels
- *Documents:* [FDA Approves Diazepam Nasal Spray for Children Aged 2 to 5 With Seizure Clusters](https://www.hmpgloballearningnetwork.com/site/neuro/news/fda-approves-diazepam-nasal-spray-children-aged-2-5-seizure-clusters)
- <sub>`neurol-148`, checked by an AI acting as a specialist</sub>

**Refer for epilepsy surgery evaluation after two antiseizure drugs have failed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer now to a comprehensive epilepsy center / Confirm diagnosis and missed doses, then refer / Try another drug while referral proceeds
- *It depends on:* number of adequate drug trials, seizure type and frequency, MRI lesion, EEG localisation, injuries, age under three
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AES/CNS: epilepsy surgery; National Association of Epilepsy Centers: epilepsy center care
- *Documents:* [American Epilepsy Society/Congress of Neurological Surgeons Epilepsy Surgery Clinical Practice…](https://doi.org/10.1177/15357597261465347) (2026); [American Epilepsy Society Clinical Practice Guideline: Infantile Epilepsy](https://doi.org/10.1177/15357597261433266) (2026)
- <sub>`neurol-060`, checked by an AI acting as a specialist</sub>

**Which add-on for focal seizures when two drugs have failed and surgery is not an option now?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cenobamate with slow build-up / Another add-on drug / Nerve or brain stimulator referral / Diet therapy with a dietitian
- *It depends on:* current drugs that interact, liver function, short QT interval, past severe drug rash, mood or aggression, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN: treatment-resistant epilepsy drug treatment; FDA: cenobamate label
- <sub>`neurol-149`, checked by an AI acting as a specialist</sub>

**Which contraception for a woman taking lamotrigine or an enzyme-inducing antiseizure drug?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Intrauterine device / Injected progestin / Combined pill with a lamotrigine dose and level check / Change the antiseizure drug
- *It depends on:* antiseizure drug and dose, seizure control, pregnancy plans, migraine with aura or clot risk, lamotrigine level, method preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: contraceptive eligibility criteria; AAN: antiseizure medication in pregnancy
- *Documents:* [U.S. Medical Eligibility Criteria for Contraceptive Use, 2024](https://www.cdc.gov/mmwr/volumes/73/rr/rr7304a1.htm) (2024)
- <sub>`neurol-150`, checked by an AI acting as a specialist</sub>

**Which first antiseizure drug for an infant with new focal seizures that are not spasms?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Oxcarbazepine or carbamazepine / Levetiracetam / Topiramate / Lacosamide
- *It depends on:* focal or generalized pattern, signs or gene result of Dravet syndrome, other channel gene result, irritability, heart rhythm disease, swallowing and drug form
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AES: infantile epilepsy treatment
- *Documents:* [American Epilepsy Society Clinical Practice Guideline: Infantile Epilepsy](https://doi.org/10.1177/15357597261433266) (2026)
- <sub>`neurol-151`, checked by an AI acting as a specialist</sub>

**Which first antiseizure drug suits this adult with newly diagnosed epilepsy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Levetiracetam / Lamotrigine with slow build-up / Lacosamide or oxcarbazepine for focal epilepsy only / Valproate for generalized epilepsy when pregnancy is not possible
- *It depends on:* focal, generalized or unclear seizure type, age over 60, pregnancy potential, mood or aggression history, kidney, liver or heart rhythm disease, interacting drugs
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAN: new-onset epilepsy drug treatment; AAN: antiseizure medication in pregnancy
- *Documents:* [Practice guideline update summary: Efficacy and tolerability of the new antiepileptic drugs I:…](https://doi.org/10.1212/wnl.0000000000005755) (2018); [Teratogenesis, Perinatal, and Neurodevelopmental Outcomes After In Utero Exposure to…](https://doi.org/10.1212/wnl.0000000000209279) (2024)
- <sub>`neurol-152`, checked by an AI acting as a specialist</sub>

**Raise the lamotrigine dose during pregnancy as blood levels fall?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Raise dose now / Repeat level in weeks / Keep dose and plan postpartum review
- *It depends on:* pre-pregnancy level, current level, trimester, seizure change, side effects, other drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN: antiseizure medication in pregnancy
- *Also faced in:* [Medication safety and care transitions](medication-safety-and-care-transitions.md)
- <sub>`neurol-023`, checked by an AI acting as a specialist</sub>

**Which way to give seizure drugs when a patient with epilepsy cannot swallow or is fasting?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Same drug by vein / By feeding tube / Another intravenous drug as a bridge / Usual tablets with a sip of water
- *It depends on:* drugs taken and their intravenous forms, hours since last dose, recent seizure control, kidney function, expected fasting time, feeding tube in place
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neurol-153`, checked by an AI acting as a specialist</sub>

**Switch a seizure-free patient to another maker's version when the pharmacy changes supply?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Accept the new version and tell the patient / Order the same maker's version / Switch with a level before and after
- *It depends on:* time seizure-free, effect of a past switch, drug with a narrow safe range, other formulation only or other maker, days of supply left, driving license at stake
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AES: generic antiseizure drug substitution; FDA: generic drug equivalence
- <sub>`neurol-356`, draft</sub>

**Run IV phenytoin through this small hand vein, or change the line or the drug?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Use the line with close site checks / Place a larger line first / Use fosphenytoin or another seizure drug instead
- *It depends on:* vein size and site, patient able to report pain, other lines present, seizure still going on, fosphenytoin or other drug in stock
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISMP: vesicant and IV drug safety; INS: infusion therapy standards
- <sub>`neurol-357`, draft</sub>

**Change the antiseizure drug when anger, low mood or suicidal thoughts appear?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Same-day psychiatric assessment and drug change / Switch to a drug kinder to mood / Keep the drug and treat depression / Lower the dose and review soon
- *It depends on:* suicidal plan or intent, timing after start or dose rise, which drug, past psychiatric illness, seizure control now, seizures just before the mood change
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: antiseizure drug suicidality warning; Epilepsy Foundation: depression and mood in epilepsy
- <sub>`neurol-154`, checked by an AI acting as a specialist</sub>

**Change valproate or topiramate when pregnancy is already confirmed?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep the drug at the lowest effective dose / Add a safer drug, then taper / Keep the drug until urgent specialist review
- *It depends on:* weeks of pregnancy, past convulsions off or on other drugs, epilepsy type, current dose, number of drugs, patient's own priorities
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAN: antiseizure medication in pregnancy
- *Documents:* [Teratogenesis, Perinatal, and Neurodevelopmental Outcomes After In Utero Exposure to…](https://doi.org/10.1212/wnl.0000000000209279) (2024)
- <sub>`neurol-155`, checked by an AI acting as a specialist</sub>

**Raise the dose, switch or add a drug when seizures continue on the first drug?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Fix missed doses and triggers first / Raise the dose / Switch to another single drug / Add a second drug
- *It depends on:* missed doses and blood level, certainty of diagnosis and seizure type, side effects now, partial benefit so far, sleep loss or alcohol, interacting drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN: treatment-resistant epilepsy drug treatment
- <sub>`neurol-156`, checked by an AI acting as a specialist</sub>

**Stop an antiseizure drug at once when rash comes with fever or swollen glands?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop now, cover with an unrelated drug and admit / Stop now, cover, blood tests today and daily review / Hold the next dose until seen the same day
- *It depends on:* weeks since starting, mouth or eye sores, facial swelling, liver tests and eosinophil count, seizure risk if stopped, valproate use together
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: levetiracetam and clobazam hypersensitivity warning; FDA: lamotrigine label
- *Documents:* [FDA Publishes Drug Safety Communication for Antiseizure Drugs](https://www.techtarget.com/pharmalifesciences/news/366606284/FDA-Publishes-Drug-Safety-Communication-for-Antiseizure-Drugs); [Drug News and FDA Alerts](https://aesnet.org/clinical-care/treatments/fda-news-and-alerts) (2026)
- <sub>`neurol-157`, checked by an AI acting as a specialist</sub>

**Stop antiseizure drugs after several years without a seizure?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Taper slowly / Continue / Repeat EEG then decide
- *It depends on:* years seizure-free, epilepsy type, EEG, MRI lesion, driving needs, past relapse
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AAN: antiseizure medication withdrawal
- *Documents:* [Antiseizure Medication Withdrawal in Seizure-Free Patients: Practice Advisory Update Summary:…](https://doi.org/10.1212/wnl.0000000000012944) (2021)
- <sub>`neurol-024`, checked by an AI acting as a specialist</sub>

**Use a seizure alarm at home for a patient with convulsions during sleep?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Wrist or limb alarm / Bed or room monitor / No device, work on seizure control and night supervision
- *It depends on:* seizure type, lives or sleeps alone, someone able to respond, false alarm burden, seizure control still improvable, insurance cover
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AES/Epilepsy Foundation: seizure detection devices
- *Documents:* [Position Statement on Noninvasive Seizure Detection/Alerting Devices: A Joint Statement of the…](https://doi.org/10.1177/15357597261459793) (2026)
- <sub>`neurol-158`, checked by an AI acting as a specialist</sub>

**Clear a patient to drive after a seizure, or advise stopping?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Advise no driving / Report to licensing agency / Support return to driving
- *It depends on:* state or provincial rules, seizure-free time, awareness during seizures, cause, medicine adherence, commercial license
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAN: driving and seizures; Canadian Medical Association: medical fitness to drive
- *Documents:* [Seizures, Driver Licensure, and Medical Reporting Update: An AAN Position Statement](https://doi.org/10.1212/wnl.0000000000213459) (2025)
- <sub>`neurol-025`, checked by an AI acting as a specialist</sub>

**Tell a patient or parents about the risk of sudden death in epilepsy at diagnosis?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Tell now with steps that lower risk / Tell at a later visit once treatment is settled / Tell in stages, led by what the patient asks
- *It depends on:* convulsion frequency, seizures in sleep, missed doses, lives or sleeps alone, anxiety and wish to know, child or adult
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAN/AES: sudden unexpected death in epilepsy
- *Documents:* [Practice guideline summary: Sudden unexpected death in epilepsy incidence rates and risk…](https://doi.org/10.1212/wnl.0000000000003685) (2017)
- <sub>`neurol-159`, checked by an AI acting as a specialist</sub>

**Move a teenager with childhood epilepsy to adult care now, or wait?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Joint visit, then move / Wait with a dated readiness plan / Move to primary care with neurology backup when seizure-free
- *It depends on:* seizure control, epilepsy type and treatments, learning or behavior needs, self-care skills, driving and pregnancy plans, adult clinic access
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* Child Neurology Foundation: transition to adult care
- <sub>`neurol-326`, draft</sub>

</details>

<details>
<summary><b>Essential tremor</b> (3)</summary>

**Is a new action tremor from a drug, thyroid disease or essential tremor?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* stop or lower the suspect drug and recheck / thyroid, metabolic and copper blood tests first / treat as essential tremor / refer to a movement specialist
- *It depends on:* new drugs such as valproate or lithium, thyroid signs, age under 40 with liver or mood signs, tremor pattern, family history, alcohol response
- *AI:* ● recommends. Today: early research
- *Guidance to check:* MDS: classification of tremors
- <sub>`neurol-160`, checked by an AI acting as a specialist</sub>

**Which first treatment for essential tremor that limits daily tasks?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* propranolol / primidone / topiramate / adaptive tools without a drug
- *It depends on:* asthma, heart rate and blood pressure, age and fall risk, warfarin and other interacting drugs, depression, tasks affected
- *AI:* ● recommends. Today: early research
- *Guidance to check:* MDS: medical treatment of essential tremor; FDA: propranolol label
- *Documents:* [Update on Medical Treatments for Essential Tremor: An International Parkinson and Movement…](https://doi.org/10.1002/mds.70184) (2026)
- <sub>`neurol-161`, checked by an AI acting as a specialist</sub>

**Which step when propranolol and primidone fail or are not tolerated?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* combine both drugs / topiramate / botulinum toxin / refer for ultrasound or stimulator treatment
- *It depends on:* dose reached, tremor site such as hand, head or voice, kidney stones, pregnancy plans, grip strength needs, disability
- *AI:* ● recommends. Today: early research
- *Guidance to check:* MDS: medical treatment of essential tremor
- *Documents:* [Update on Medical Treatments for Essential Tremor: An International Parkinson and Movement…](https://doi.org/10.1002/mds.70184) (2026)
- <sub>`neurol-162`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>First seizure</b> (6)</summary>

**Admit after a first unprovoked seizure when the patient is back to normal?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Discharge with urgent neurology visit / Observe for hours / Admit
- *It depends on:* return to baseline, CT result, electrolytes and glucose, alcohol or drug use, home supervision, repeat seizures
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACEP: seizures in the emergency department
- *Documents:* [Clinical Policy: Critical Issues in the Management of Adult Patients Presenting to the…](https://doi.org/10.1016/j.annemergmed.2024.02.018) (2024)
- <sub>`neurol-026`, checked by an AI acting as a specialist</sub>

**Order CT now, urgent MRI or outpatient MRI for an adult after a first seizure?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT now, then MRI / Urgent MRI / Outpatient MRI only
- *It depends on:* return to normal, focal weakness or focal onset, head injury or anticoagulant, cancer or HIV, fever or headache, MRI wait
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: seizure and epilepsy imaging appropriateness; AAN: first seizure evaluation
- <sub>`neurol-163`, checked by an AI acting as a specialist</sub>

**Call a blackout with jerking a seizure or a faint, and test the heart or the brain first?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* ECG and heart tests first / EEG and MRI first / Both together / No tests after a clear simple faint
- *It depends on:* trigger and warning, length of jerking, confusion afterwards, side tongue bite, ECG, heart disease or family sudden death
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACC/AHA/HRS: syncope evaluation; AAN: first seizure evaluation
- <sub>`neurol-164`, checked by an AI acting as a specialist</sub>

**Give long-term medicine after a seizure clearly caused by alcohol, low sodium, low sugar or a drug?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Correct the cause only / Short course, then stop / Treat as epilepsy
- *It depends on:* proof and size of the trigger, past seizures without trigger, brain lesion on scan, EEG result, chance the trigger returns, driving needs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACEP: seizures in the emergency department
- *Documents:* [Clinical Policy: Critical Issues in the Management of Adult Patients Presenting to the…](https://doi.org/10.1016/j.annemergmed.2024.02.018) (2024)
- <sub>`neurol-165`, checked by an AI acting as a specialist</sub>

**Start an antiseizure drug after one unprovoked seizure?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start drug now / Wait for a second seizure / Repeat EEG then decide
- *It depends on:* EEG result, MRI lesion, seizure from sleep, driving or job needs, age, patient preference
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAN: first unprovoked seizure in adults
- *Documents:* [Evidence-based guideline: Management of an unprovoked first seizure in adults: Report of the…](https://doi.org/10.1212/wnl.0000000000001487) (2015)
- *Also faced in:* [Emergency medicine](emergency-medicine.md)
- <sub>`neurol-027`, checked by an AI acting as a specialist</sub>

**Start long-term antiseizure treatment after one late seizure following a stroke?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start one drug now / Wait for a second seizure / EEG first, then decide
- *It depends on:* weeks since stroke, bleed or cortical damage, EEG result, anticoagulant interactions, driving needs, falls and frailty
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN: first unprovoked seizure in adults
- *Documents:* [Evidence-based guideline: Management of an unprovoked first seizure in adults: Report of the…](https://doi.org/10.1212/wnl.0000000000001487) (2015)
- <sub>`neurol-166`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Functional neurological disorder</b> (4)</summary>

**Give more sedatives for a long shaking spell that looks functional, or hold back?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Calm support without sedatives / Rapid EEG before more drugs / Treat as status epilepticus
- *It depends on:* oxygen level and breathing, eyes closed and resisting, stop-and-start movements, known video EEG result, doses already given, pregnancy or low glucose
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAN: functional seizures; AES: convulsive status epilepticus
- *Documents:* [Management of Functional Seizures Practice Guideline Executive Summary: Report of the AAN…](https://doi.org/10.1212/wnl.0000000000214466) (2026); [Evidence-Based Guideline: Treatment of Convulsive Status Epilepticus in Children and Adults:…](https://doi.org/10.5698/1535-7597-16.1.48) (2016)
- <sub>`neurol-167`, checked by an AI acting as a specialist</sub>

**Diagnose functional weakness, tremor or gait from positive signs, or do more tests first?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Explain the diagnosis now on positive signs / One targeted MRI, then explain / Treat as possible stroke first
- *It depends on:* weakness that clears on distraction tests, tremor that follows tapping, minutes or days since onset, stroke risk, other brain or nerve disease, past episodes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* American Neuropsychiatric Association: functional neurologic disorder
- <sub>`neurol-168`, checked by an AI acting as a specialist</sub>

**Refer functional weakness or movement disorder for physical rehabilitation, talk therapy or both?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Specialized physical therapy / Cognitive behavioral therapy / Combined rehabilitation program / Treat depression or pain first
- *It depends on:* main symptom, acceptance of the diagnosis, pain and fatigue, depression or trauma, loss of independence, local expertise
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Neuropsychiatric Association: functional neurologic disorder
- <sub>`neurol-169`, checked by an AI acting as a specialist</sub>

**Taper antiseizure drugs once video EEG shows functional seizures?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Taper all antiseizure drugs / Taper to one while epilepsy is checked / Keep the drug for another illness
- *It depends on:* all event types recorded, epilepsy also present, other use such as migraine or mood, long-term benzodiazepine use, number of drugs, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN: functional seizures
- *Documents:* [Management of Functional Seizures Practice Guideline Executive Summary: Report of the AAN…](https://doi.org/10.1212/wnl.0000000000214466) (2026)
- <sub>`neurol-170`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Guillain-Barre syndrome</b> (7)</summary>

**Move to ICU before breathing fails in Guillain-Barre syndrome?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ward with frequent breathing tests / Step-down unit / ICU now / Elective intubation
- *It depends on:* vital capacity trend, days from onset, neck and facial weakness, swallowing, autonomic instability, cough strength
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* NCS: acute non-traumatic weakness
- *Documents:* [European Academy of Neurology/Peripheral Nerve Society Guideline on diagnosis and treatment of…](https://doi.org/10.1111/ene.16073) (2023)
- <sub>`neurol-028`, checked by an AI acting as a specialist</sub>

**Treat on the exam alone, or wait for spinal fluid and nerve tests in suspected Guillain-Barre?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start treatment on clinical grounds and test in parallel / Spinal tap and nerve tests first when mild or atypical / Spine MRI first when a cord cause is possible
- *It depends on:* speed of weakness, reflexes, breathing and swallowing, sensory level or bladder loss, days since onset, recent infection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Peripheral Nerve Society: Guillain-Barre syndrome
- *Documents:* [European Academy of Neurology/Peripheral Nerve Society Guideline on diagnosis and treatment of…](https://doi.org/10.1111/ene.16073) (2023)
- <sub>`neurol-171`, checked by an AI acting as a specialist</sub>

**Is worsening beyond eight weeks after Guillain-Barre really a chronic inflammatory neuropathy?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Start treatment for the chronic disease / Repeat nerve tests and antibodies first / Retreat as fluctuating Guillain-Barre
- *It depends on:* weeks from onset, number of worsenings after treatment, cranial nerve or breathing involvement, repeat nerve tests, nodal antibodies, drug or toxin exposure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Peripheral Nerve Society: Guillain-Barre syndrome
- *Documents:* [European Academy of Neurology/Peripheral Nerve Society Guideline on diagnosis and treatment of…](https://doi.org/10.1111/ene.16073) (2023)
- <sub>`neurol-172`, checked by an AI acting as a specialist</sub>

**Is long ventilator support likely enough in Guillain-Barre syndrome to do a tracheostomy early?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Early tracheostomy / Keep the tube and retest breathing in days / Try extubation with mask and cough support
- *It depends on:* days on the ventilator, arm strength after the first week, nerves that do not respond on testing, age and lung disease, cough and swallowing, blood pressure swings
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neurol-312`, draft</sub>

**Treat Guillain-Barre syndrome with immune globulin or plasma exchange, or only watch?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Immune globulin / Plasma exchange / Supportive care and monitoring
- *It depends on:* ability to walk, days since onset, speed of progression, kidney function and clot risk, autonomic instability, line access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Peripheral Nerve Society: Guillain-Barre syndrome; ASFA: therapeutic apheresis
- *Documents:* [European Academy of Neurology/Peripheral Nerve Society Guideline on diagnosis and treatment of…](https://doi.org/10.1111/ene.16073) (2023); [Guidelines on the Use of Therapeutic Apheresis in Clinical Practice - Evidence-Based Approach…](https://doi.org/10.1002/jca.22043) (2023)
- <sub>`neurol-061`, checked by an AI acting as a specialist</sub>

**Treat again when a patient with Guillain-Barre has not improved after immune globulin?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No second course and continue supportive care / Repeat treatment only for a relapse after early improvement / Recheck the diagnosis
- *It depends on:* days since first course, still worsening or improved then fell back, ventilator need, prognosis score, clot risk, weeks from onset
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Peripheral Nerve Society: Guillain-Barre syndrome
- *Documents:* [European Academy of Neurology/Peripheral Nerve Society Guideline on diagnosis and treatment of…](https://doi.org/10.1111/ene.16073) (2023)
- <sub>`neurol-173`, checked by an AI acting as a specialist</sub>

**Treat swings in blood pressure and heart rate in Guillain-Barre, or remove triggers and watch?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove triggers and monitor in ICU / Short-acting drug with continuous monitoring / Temporary pacing for dangerous slow rhythms
- *It depends on:* size and speed of swings, slow heart episodes with suction, pain, full bladder or bowel, chest pain or ECG change, ventilation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Peripheral Nerve Society: Guillain-Barre syndrome
- *Documents:* [European Academy of Neurology/Peripheral Nerve Society Guideline on diagnosis and treatment of…](https://doi.org/10.1111/ene.16073) (2023)
- <sub>`neurol-174`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Headache</b> (9)</summary>

**Send a new headache for emergency brain imaging, or manage without a scan?**

- *When:* Triage · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Emergency CT with vessel imaging / Urgent MRI with vein imaging / Outpatient MRI / No imaging
- *It depends on:* onset speed, age over 50, neurologic exam or swollen optic discs, fever, cancer or immune suppression, pregnancy or postpartum
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACEP: acute headache; ACR: headache imaging appropriateness
- *Documents:* [ACR Appropriateness Criteria® Headache: 2022 Update](https://doi.org/10.1016/j.jacr.2023.02.018) (2023); [Clinical Policy: Critical Issues in the Evaluation and Management of Adult Patients Presenting…](https://doi.org/10.1016/j.annemergmed.2019.07.009) (2019)
- <sub>`neurol-029`, checked by an AI acting as a specialist</sub>

**Order contrast MRI of brain and spine for a headache that worsens on standing?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI of brain and whole spine / MRI of brain only / Rest, fluids and caffeine first / Standing heart rate test first
- *It depends on:* relief within hours of lying flat, no recent spinal puncture, loose joints or connective tissue disease, hearing change, pulse rise on standing, sudden onset
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: suspected intracranial hypotension imaging
- *Documents:* [Multidisciplinary consensus guideline for the diagnosis and management of spontaneous…](https://doi.org/10.1136/jnnp-2023-331166) (2023)
- <sub>`neurol-175`, checked by an AI acting as a specialist</sub>

**Try indomethacin for a strictly one-sided headache that may be a hemicrania?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Indomethacin trial with stomach protection / MRI before any trial / Treat as cluster headache or migraine
- *It depends on:* constant or attack pattern, attack length and number, red or tearing eye, stomach ulcer or kidney disease, blood thinner use, MRI result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`neurol-176`, checked by an AI acting as a specialist</sub>

**Do an untargeted blood patch, or search for the leak first, in spontaneous spinal fluid leak?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Untargeted blood patch / Repeat untargeted patch / Myelogram, then targeted patch, surgery or vein closure / Short trial of rest and fluids
- *It depends on:* weeks of symptoms, spinal fluid collection on MRI, response to earlier patches, blood thinner use, new confusion or subdural blood, access to leak specialists
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Multidisciplinary consensus guideline for the diagnosis and management of spontaneous…](https://doi.org/10.1136/jnnp-2023-331166) (2023); [Recommendations for the Management of Spontaneous Intracranial Hypotension With Spinal…](https://doi.org/10.1212/wnl.0000000000218638) (2026)
- <sub>`neurol-177`, checked by an AI acting as a specialist</sub>

**Drain a subdural collection or treat the spinal fluid leak first when both are present?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat the leak and watch the collection / Drain and treat the leak together / Drain first in an emergency
- *It depends on:* drowsiness or falling alertness, size and brain shift, headache worse upright, sagging brain on MRI, blood thinner use, head injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Multidisciplinary consensus guideline for the diagnosis and management of spontaneous…](https://doi.org/10.1136/jnnp-2023-331166) (2023)
- <sub>`neurol-178`, checked by an AI acting as a specialist</sub>

**Stop overused headache drugs at once, taper them, or start prevention first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start prevention and stop at once / Start prevention and limit use / Supervised taper or admission
- *It depends on:* drug class overused, opioid or butalbital dose, days used each month, depression, past failed withdrawal, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN/AHS: migraine prevention
- *Documents:* [Pharmacologic Treatment for Migraine Prevention in Adults Practice Guideline Recommendations:…](https://doi.org/10.1212/wnl.0000000000214881) (2026)
- <sub>`neurol-179`, checked by an AI acting as a specialist</sub>

**Which bridge treatment while cluster headache prevention takes effect?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid injection near the occipital nerve / Short oral steroid course / Galcanezumab for episodic cluster / Prevention alone with acute treatment
- *It depends on:* attacks per day, diabetes, past steroid courses, infection or bone damage from steroids, blood thinner use, episodic or chronic pattern
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHS: cluster headache treatment; FDA: galcanezumab label
- *Documents:* [The American Headache Society Cluster Guidelines](https://doi.org/10.1111/head.12867) (2016)
- <sub>`neurol-180`, checked by an AI acting as a specialist</sub>

**Which fast treatment for an acute cluster headache attack?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* High-flow oxygen by mask / Injected sumatriptan / Nasal triptan / Vagus nerve stimulator held to the neck
- *It depends on:* heart or stroke disease, attacks per day, lung disease with carbon dioxide retention, home oxygen access, smoking near oxygen, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHS: cluster headache treatment
- *Documents:* [The American Headache Society Cluster Guidelines](https://doi.org/10.1111/head.12867) (2016)
- <sub>`neurol-181`, checked by an AI acting as a specialist</sub>

**Raise, hold or replace verapamil in cluster headache after the repeat ECG?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Raise the dose, then repeat the ECG / Hold at this dose / Change to another preventive such as lithium
- *It depends on:* PR interval and heart block, heart rate and blood pressure, attacks per day, dose so far, beta blocker or interacting drugs, constipation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHS: cluster headache treatment; FDA: verapamil label
- *Documents:* [The American Headache Society Cluster Guidelines](https://doi.org/10.1111/head.12867) (2016)
- <sub>`neurol-182`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Huntington disease chorea</b> (4)</summary>

**Place a feeding tube or continue adapted oral feeding as weight falls in late Huntington disease?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* adapted oral feeding with high-calorie food / feeding tube / hospice with comfort feeding
- *It depends on:* weight trend, choking and pneumonia, earlier stated wishes, capacity, care setting, expected survival
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* HDSA: clinical care
- <sub>`neurol-183`, checked by an AI acting as a specialist</sub>

**Treat chorea in Huntington disease, or leave it alone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* no drug and recheck / transporter-blocking drug / antipsychotic when psychosis or irritability is also present
- *It depends on:* how much chorea bothers or injures, depression or suicidal thoughts, psychosis or irritability, liver disease, QT interval, swallowing and stiffness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HDSA: clinical care; FDA: valbenazine and deutetrabenazine labels
- *Documents:* [INGREZZA (valbenazine) prescribing information](https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/209241s029lbl.pdf) (2025); [AUSTEDO XR and AUSTEDO (deutetrabenazine) prescribing information](https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/208082s018,216354s008lbl.pdf) (2025)
- <sub>`neurol-184`, checked by an AI acting as a specialist</sub>

**Which treatment for irritability or aggression in Huntington disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* change routines and coach caregivers / antidepressant of the SSRI type / antipsychotic / psychiatric admission when danger is high
- *It depends on:* safety of family, triggers such as pain or hunger, depression or psychosis, chorea severity, current drugs, weight
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HDSA: clinical care
- <sub>`neurol-185`, checked by an AI acting as a specialist</sub>

**Stop the transporter-blocking drug when mood drops during chorea treatment?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop the drug and get urgent psychiatric review / lower the dose and treat depression / keep the dose with close mental health follow-up when no suicidal thoughts
- *It depends on:* suicidal thoughts or plan, timing after a dose change, past depression, interacting antidepressant, chorea severity, home support
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: valbenazine and deutetrabenazine labels
- *Documents:* [INGREZZA (valbenazine) prescribing information](https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/209241s029lbl.pdf) (2025); [AUSTEDO XR and AUSTEDO (deutetrabenazine) prescribing information](https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/208082s018,216354s008lbl.pdf) (2025)
- <sub>`neurol-186`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Idiopathic intracranial hypertension</b> (4)</summary>

**Refer for urgent surgery when vision is failing in idiopathic intracranial hypertension?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Urgent shunt or optic nerve surgery referral / Venous sinus stent referral / Spinal drain as a bridge to surgery / High-dose acetazolamide with eye checks within days
- *It depends on:* visual field loss, optic disc swelling grade, speed of decline, opening pressure, venous sinus narrowing, pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Idiopathic intracranial hypertension: consensus guidelines on management](https://doi.org/10.1136/jnnp-2017-317440) (2018); [Diagnosis, treatment and monitoring of idiopathic intracranial hypertension: Consensus…](https://doi.org/10.1177/03331024251391374) (2025)
- <sub>`neurol-062`, checked by an AI acting as a specialist</sub>

**Start acetazolamide or rely on weight loss in idiopathic intracranial hypertension with safe vision?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Acetazolamide plus weight loss / Weight loss with close eye checks / Topiramate plus weight loss / Weight-loss drug or surgery referral
- *It depends on:* visual field loss, optic disc swelling grade, headache burden, body weight and recent gain, kidney stones or kidney disease, drug causes such as tetracycline
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Idiopathic intracranial hypertension: consensus guidelines on management](https://doi.org/10.1136/jnnp-2017-317440) (2018); [Diagnosis, treatment and monitoring of idiopathic intracranial hypertension: Consensus…](https://doi.org/10.1177/03331024251391374) (2025)
- *Also faced in:* [Ophthalmology](ophthalmology.md)
- <sub>`neurol-187`, checked by an AI acting as a specialist</sub>

**Continue acetazolamide or topiramate in pregnancy with idiopathic intracranial hypertension?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop the drug with monthly eye checks / Continue acetazolamide after counseling / Spinal taps or urgent surgery if vision falls
- *It depends on:* weeks of pregnancy, visual field loss, optic disc swelling, which drug, headache, weight gain
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: headaches in pregnancy and postpartum
- *Documents:* [Diagnosis, treatment and monitoring of idiopathic intracranial hypertension: Consensus…](https://doi.org/10.1177/03331024251391374) (2025)
- <sub>`neurol-188`, checked by an AI acting as a specialist</sub>

**Taper treatment once optic disc swelling has gone in intracranial hypertension?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Slow taper with eye checks / Continue the same dose / Treat remaining headache as migraine
- *It depends on:* months without swelling, visual field stability, weight change, headache type now, side effects, earlier relapse
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Idiopathic intracranial hypertension: consensus guidelines on management](https://doi.org/10.1136/jnnp-2017-317440) (2018); [Diagnosis, treatment and monitoring of idiopathic intracranial hypertension: Consensus…](https://doi.org/10.1177/03331024251391374) (2025)
- <sub>`neurol-189`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>In-hospital stroke</b> (3)</summary>

**Call a stroke alert for a hospital inpatient with sudden weakness, speech trouble or confusion?**

- *When:* Triage · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Stroke alert now / Rapid response team first, with stroke alert if any focal sign / Correct glucose, oxygen or drug effect and recheck within minutes
- *It depends on:* last known well, focal sign or confusion alone, glucose and oxygen, recent surgery or procedure, atrial fibrillation or stopped blood thinner, sedatives or infection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: in-hospital stroke
- *Documents:* [Identifying Best Practices to Improve Evaluation and Management of In-Hospital Stroke: A…](https://doi.org/10.1161/STR.0000000000000402) (2022)
- <sub>`neurol-320`, draft</sub>

**Who leaves the emergency department to attend an inpatient stroke alert when one team is on duty?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Send the stroke doctor now / Send the rapid response team with telestroke support / Call in the backup neurologist
- *It depends on:* active cases in the emergency department, severity of the inpatient alert, time last seen well, telestroke available, rapid response team skills
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: in-hospital stroke
- *Documents:* [Identifying Best Practices to Improve Evaluation and Management of In-Hospital Stroke: A…](https://doi.org/10.1161/STR.0000000000000402) (2022)
- <sub>`neurol-337`, draft</sub>

**Stand down an inpatient stroke alert after the first exam, or go on to imaging?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stand down and treat the cause found / Go on to CT with vessel imaging / Recheck the exam within minutes with the team still present
- *It depends on:* glucose, sedatives given, time last seen well, one-sided signs, blood pressure, anticoagulant held for a procedure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: in-hospital stroke
- *Documents:* [Identifying Best Practices to Improve Evaluation and Management of In-Hospital Stroke: A…](https://doi.org/10.1161/STR.0000000000000402) (2022)
- <sub>`neurol-338`, draft</sub>

</details>

<details>
<summary><b>Infantile spasms</b> (4)</summary>

**Use hormone therapy or vigabatrin first for infantile spasms?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Corticotropin injection / High-dose oral steroid / Vigabatrin / Hormone plus vigabatrin together
- *It depends on:* tuberous sclerosis, age, infection risk, blood pressure, days since onset, eye monitoring access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAN/CNS: medical treatment of infantile spasms; FDA: corticotropin and vigabatrin labels
- <sub>`neurol-030`, checked by an AI acting as a specialist</sub>

**Give hormone treatment to a baby with spasms who has recent infection or high blood pressure?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hormone treatment with close checks / Vigabatrin instead / Treat the infection briefly, then start
- *It depends on:* fever or known infection, blood pressure, heart muscle disease, recent live vaccine, tuberous sclerosis, days of spasms so far
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: corticotropin and vigabatrin labels
- <sub>`neurol-190`, checked by an AI acting as a specialist</sub>

**Repeat an overnight EEG before calling infantile spasms cured?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Overnight video EEG / Short EEG that includes sleep / Rely on family report and recheck soon
- *It depends on:* spasms seen by family, days since treatment began, first EEG pattern, development, drug taper due, access to video EEG
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Child Neurology Foundation: infantile spasms
- <sub>`neurol-191`, checked by an AI acting as a specialist</sub>

**Which treatment next when spasms or the EEG pattern persist after two weeks of the first drug?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch between hormone and vigabatrin / Use both together / Early epilepsy surgery evaluation / Ketogenic diet
- *It depends on:* first drug and dose reached, tuberous sclerosis, focal lesion on MRI, gene or metabolic result, infection or blood pressure problems, vision test access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAN/CNS: medical treatment of infantile spasms; FDA: corticotropin and vigabatrin labels
- <sub>`neurol-192`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Intracerebral hemorrhage</b> (11)</summary>

**Search for a vessel or tumor cause of a brain bleed, and with which scan?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT angiogram and venogram only / Add catheter angiogram / MRI now and again after the blood clears / No further search
- *It depends on:* age, bleed site, high blood pressure history, blood in ventricles, kidney function, MRI signs of small vessel disease
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AHA/ASA: spontaneous intracerebral hemorrhage
- *Documents:* [2026 Guideline for the Management of Spontaneous Intracerebral Hemorrhage: A Guideline From…](https://doi.org/10.1161/str.0000000000000541) (2026)
- <sub>`neurol-193`, checked by an AI acting as a specialist</sub>

**Call a stroke alert for a possible small bleed flagged on head CT, or treat it as artifact?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Alert the stroke team now / Repeat or dual-energy CT / MRI to clarify / No action
- *It depends on:* density and location, scan motion, prior CT, anticoagulant use, new deficit, recent contrast
- *AI:* ▲ informs. Today: authorized product, such as Viz ICH
- *Guidance to check:* AHA/ASA: spontaneous intracerebral hemorrhage
- *Documents:* [2026 Guideline for the Management of Spontaneous Intracerebral Hemorrhage: A Guideline From…](https://doi.org/10.1161/str.0000000000000541) (2026)
- <sub>`neurol-031`, checked by an AI acting as a specialist</sub>

**Hold off on new treatment limits during the first days after a severe brain bleed?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Full care for a set period then review / Follow existing directive / Limit care now
- *It depends on:* prior directives, hematoma size and site, age, consciousness, brainstem signs, family understanding
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AHA/ASA: spontaneous intracerebral hemorrhage
- *Documents:* [2026 Guideline for the Management of Spontaneous Intracerebral Hemorrhage: A Guideline From…](https://doi.org/10.1161/str.0000000000000541) (2026)
- <sub>`neurol-032`, checked by an AI acting as a specialist</sub>

**Is this brain bleed likely enough to keep growing to need an ICU bed or transfer now?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* ICU bed here with early repeat CT / Transfer to a neurosurgical center / Stroke unit with close checks
- *It depends on:* hours since onset, blood thinner use, bleed volume, contrast leak or uneven density on CT, bleed site, alertness, current blood pressure
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AHA/ASA: spontaneous intracerebral hemorrhage
- *Documents:* [Absolute risk and predictors of the growth of acute spontaneous intracerebral haemorrhage: a…](https://doi.org/10.1016/S1474-4422%2818%2930253-9) (2018)
- <sub>`neurol-311`, draft</sub>

**Give a preventive seizure drug after a brain bleed when no seizure has occurred?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No drug / Continuous EEG first then decide / Short course of a seizure drug
- *It depends on:* bleed near the brain surface, EEG pattern, alertness out of proportion to CT, planned surgery, age, kidney function
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AHA/ASA: spontaneous intracerebral hemorrhage
- *Documents:* [2026 Guideline for the Management of Spontaneous Intracerebral Hemorrhage: A Guideline From…](https://doi.org/10.1161/str.0000000000000541) (2026)
- <sub>`neurol-194`, checked by an AI acting as a specialist</sub>

**Give platelets or desmopressin for a brain bleed in a patient on antiplatelet drugs?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No platelets and no desmopressin / Platelets only before neurosurgery / Desmopressin
- *It depends on:* which antiplatelet drugs, planned surgery, bleed size and growth, platelet count, heart failure or low sodium risk, recent stent
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: spontaneous intracerebral hemorrhage; NCS: antithrombotic reversal
- *Documents:* [2026 Guideline for the Management of Spontaneous Intracerebral Hemorrhage: A Guideline From…](https://doi.org/10.1161/str.0000000000000541) (2026); [Treatment of Antithrombotic-Associated Intracranial Hemorrhage in Adults: A Focused Guideline…](https://doi.org/10.1007/s12028-026-02601-4) (2026)
- *Also faced in:* [Hematology and transfusion](hematology-and-transfusion.md), [Neurosurgery and spine](neurosurgery-and-spine.md)
- <sub>`neurol-195`, checked by an AI acting as a specialist</sub>

**Reverse the anticoagulant in an acute brain bleed, and with which agent?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Prothrombin complex concentrate, with vitamin K for warfarin / Idarucizumab for dabigatran / Protamine for heparin / No reversal
- *It depends on:* drug taken, time of last dose, INR or drug level, kidney function, recent clotting event, mechanical valve
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: spontaneous intracerebral hemorrhage; NCS: antithrombotic reversal
- *Documents:* [2026 Guideline for the Management of Spontaneous Intracerebral Hemorrhage: A Guideline From…](https://doi.org/10.1161/str.0000000000000541) (2026); [Treatment of Antithrombotic-Associated Intracranial Hemorrhage in Adults: A Focused Guideline…](https://doi.org/10.1007/s12028-026-02601-4) (2026)
- <sub>`neurol-033`, checked by an AI acting as a specialist</sub>

**How fast and how far to lower very high blood pressure in a large brain bleed?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Usual target within the first hour / Slower and smaller fall / Target set by brain pressure monitoring
- *It depends on:* arrival blood pressure, bleed size, hours since onset, raised brain pressure, planned surgery, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: spontaneous intracerebral hemorrhage
- *Documents:* [2026 Guideline for the Management of Spontaneous Intracerebral Hemorrhage: A Guideline From…](https://doi.org/10.1161/str.0000000000000541) (2026)
- <sub>`neurol-196`, checked by an AI acting as a specialist</sub>

**Restart an anticoagulant after a brain bleed in a patient with atrial fibrillation?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Restart after some weeks / No anticoagulant / Left atrial appendage closure referral
- *It depends on:* bleed location, amyloid angiopathy markers on MRI, stroke risk score, blood pressure control, weeks since bleed, mechanical valve
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: spontaneous intracerebral hemorrhage
- *Documents:* [2026 Guideline for the Management of Spontaneous Intracerebral Hemorrhage: A Guideline From…](https://doi.org/10.1161/str.0000000000000541) (2026)
- <sub>`neurol-034`, checked by an AI acting as a specialist</sub>

**Restart aspirin or clopidogrel after a brain bleed?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Restart one drug after some weeks / Restart within days / Stay off for good
- *It depends on:* reason for the drug, recent stent, lobar site or microbleeds, weeks since bleed, blood pressure control, need for an anticoagulant
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: spontaneous intracerebral hemorrhage
- *Documents:* [2026 Guideline for the Management of Spontaneous Intracerebral Hemorrhage: A Guideline From…](https://doi.org/10.1161/str.0000000000000541) (2026)
- <sub>`neurol-197`, checked by an AI acting as a specialist</sub>

**Continue or stop the statin after a lobar brain bleed?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue the same statin / Stop the statin / Change to another cholesterol drug / Offer trial enrollment
- *It depends on:* past heart attack or stroke, microbleeds or surface iron on MRI, cholesterol level, APOE result when known, life expectancy, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ASA: spontaneous intracerebral hemorrhage
- *Documents:* [Rationale and Design of the Statin Use in Intracerebral Hemorrhage Patients (SATURN) Trial.](https://doi.org/10.1159/000538195) (2025)
- <sub>`neurol-324`, draft</sub>

</details>

<details>
<summary><b>Intracranial artery narrowing</b> (3)</summary>

**Offer a balloon or stent when strokes recur from a narrowed brain artery despite full treatment?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue intensive medical treatment / Balloon angioplasty plus medical treatment / Stent plus medical treatment
- *It depends on:* number of strokes on treatment, degree of narrowing, low flow or plaque debris pattern, small branch vessels nearby, days since last stroke, center experience
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAN: symptomatic intracranial atherosclerosis; FDA: Wingspan stent labeling
- <sub>`neurol-198`, checked by an AI acting as a specialist</sub>

**Which antiplatelet plan after a stroke from severe narrowing of a brain artery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Aspirin plus clopidogrel for three months then one drug / Aspirin plus ticagrelor for a short course then one drug / One antiplatelet drug
- *It depends on:* degree of narrowing, days since stroke, bleeding history, clopidogrel gene result, infarct size, failure on past drug
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN: symptomatic intracranial atherosclerosis; AHA/ASA: secondary stroke prevention
- *Documents:* [Secondary Prevention of Ischemic Stroke: Updated Guidelines From AHA/ASA](https://www.aafp.org/pubs/afp/issues/2022/0100/p99.html) (2022)
- <sub>`neurol-199`, checked by an AI acting as a specialist</sub>

**Allow higher blood pressure when low flow through a narrowed brain artery causes symptoms?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Hold blood pressure drugs for now / Lower slowly to the usual goal / Raise pressure in hospital under monitoring
- *It depends on:* symptoms on standing, days since stroke, perfusion scan, current drugs, heart failure, bleeding on scan
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAN: symptomatic intracranial atherosclerosis; AHA/ASA: secondary stroke prevention
- <sub>`neurol-200`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Lambert-Eaton and botulism</b> (2)</summary>

**Keep looking for lung cancer when the first chest CT is clear in Lambert-Eaton syndrome?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat CT every few months / Add whole-body PET now / Stop routine scans when risk is low
- *It depends on:* smoking history, age, weight loss, SOX1 antibody, tumor risk score, time since onset
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Local policy
- *Documents:* [Updated Diagnostic Criteria for Paraneoplastic Neurologic Syndromes](https://doi.org/10.1212/nxi.0000000000001014) (2021)
- <sub>`neurol-201`, checked by an AI acting as a specialist</sub>

**Give human botulism immune globulin to a floppy infant before the stool test is back?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give immune globulin now after expert call / Collect stool and watch in intensive care first / Test for other causes first when the picture does not fit
- *It depends on:* constipation then weak suck and droopy lids, age, breathing and airway reflexes, honey or soil exposure, speed of onset, other causes excluded
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: botulism; FDA: botulism immune globulin label
- <sub>`neurol-202`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Leg jerks and sleep behavior</b> (2)</summary>

**Are new jerks in a hospital patient from a drug, kidney failure or seizures?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* stop or lower the suspect drug / EEG now to look for seizures / treat with levetiracetam or clonazepam / correct the metabolic cause
- *It depends on:* kidney function, opioid, gabapentin or cefepime use, alertness, recent cardiac arrest, ammonia and carbon dioxide, rhythm of the jerks
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neurol-203`, checked by an AI acting as a specialist</sub>

**Choose botulinum toxin or nerve surgery for one-sided face twitching (hemifacial spasm)?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* repeat botulinum toxin injections / surgery to move the vessel off the nerve / carbamazepine or similar drug / no treatment
- *It depends on:* MRI for a vessel or tumor on the nerve, age and surgical fitness, hearing on that side, effect on sight and work, response to earlier injections, willingness to repeat injections
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: botulinum toxin labels
- <sub>`neurol-204`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Low-potassium paralysis</b> (1)</summary>

**Replace potassium by mouth or by vein in sudden paralysis with low potassium?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Oral potassium with repeat levels / Vein replacement with heart monitoring / Beta blocker plus small potassium doses for thyroid cause
- *It depends on:* potassium level, ECG, breathing or swallowing weakness, thyroid signs, kidney or bowel losses, past attacks or family history
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neurol-206`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Lumbar puncture</b> (4)</summary>

**Do a lumbar puncture today in a patient taking clopidogrel or an anticoagulant?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Go ahead today / Wait out the drug and book it / Reverse or bridge with a specialist's advice / Use imaging or blood tests instead
- *It depends on:* drug and last dose time, kidney function, urgency of the result, reason for the drug, recent stent or clot, platelet count
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASRA: regional anesthesia and antithrombotics; SIR: periprocedural bleeding risk
- <sub>`neurol-358`, draft</sub>

**Try again, call a senior or send for X-ray guidance after a failed bedside lumbar puncture?**

- *When:* Choose tests · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Try one other level or position / Call a more experienced operator / Book image guidance and treat meanwhile
- *It depends on:* number of attempts, body size or spine surgery, urgency of the result, antibiotics already given, patient distress, radiology hours
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`neurol-359`, draft</sub>

**Which spinal fluid tests to run first when only a small amount was collected?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Run cell count, culture, protein and glucose first / Put the specific virus or antibody test first / Hold the sample and repeat the puncture
- *It depends on:* leading diagnosis, immune status, antibiotics given, tests that can't be added later, volume each test needs, repeat puncture acceptable
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: encephalitis and meningitis testing; ASM: specimen use
- <sub>`neurol-360`, draft</sub>

**Is blood in the spinal fluid from the needle or from a brain bleed?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Accept a needle cause and stop the workup / Order CT angiography now / Repeat the puncture at another level later
- *It depends on:* cell count change between first and last tubes, yellow color, hours since headache began, CT timing, number of attempts
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACEP: acute headache; AHA/ASA: aneurysmal subarachnoid hemorrhage
- <sub>`neurol-361`, draft</sub>

</details>

<details>
<summary><b>Malignant stroke edema</b> (1)</summary>

**Call neurosurgery early for a large middle cerebral artery stroke before drowsiness appears?**

- *When:* Risk and prognosis · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Early surgical consult / ICU with repeat CT / Transfer to neurosurgical center / Comfort-focused care
- *It depends on:* infarct volume, age, severity score, midline shift, hours since onset, prior wishes
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke; NCS: large hemispheric infarction
- *Documents:* [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline…](https://doi.org/10.1161/str.0000000000000513) (2026)
- <sub>`neurol-035`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Migraine</b> (11)</summary>

**Change migraine prevention before a planned pregnancy, and when?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop before conception with an acute plan / Switch to a drug with better pregnancy data / Nerve blocks or devices instead
- *It depends on:* current preventive, months until trying, topiramate or valproate use, headache days, high blood pressure, contraception now
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN/AHS: migraine prevention; ACOG: headaches in pregnancy and postpartum
- *Documents:* [Pharmacologic Treatment for Migraine Prevention in Adults Practice Guideline Recommendations:…](https://doi.org/10.1212/wnl.0000000000214881) (2026)
- <sub>`neurol-207`, checked by an AI acting as a specialist</sub>

**Start a CGRP-targeting drug for prevention before trying older oral drugs?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* CGRP-targeting drug first / Older oral drug first / Botulinum toxin for chronic migraine
- *It depends on:* headache days per month, other illnesses, pregnancy plans, past drug failures, cost and insurance rules, blood pressure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN/AHS: migraine prevention; ACP: episodic migraine prevention
- *Documents:* [Pharmacologic Treatment for Migraine Prevention in Adults Practice Guideline Recommendations:…](https://doi.org/10.1212/wnl.0000000000214881) (2026); [Calcitonin gene-related peptide-targeting therapies are a first-line option for the prevention…](https://doi.org/10.1111/head.14692) (2024); [Prevention of Episodic Migraine Headache Using Pharmacologic Treatments in Outpatient…](https://doi.org/10.7326/annals-24-01052) (2025); [Updated Canadian Headache Society Migraine Prevention Guideline with Systematic Review and…](https://doi.org/10.1017/cjn.2024.285) (2025)
- <sub>`neurol-036`, checked by an AI acting as a specialist</sub>

**Start botulinum toxin, a CGRP-targeting drug or an oral drug for chronic migraine?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Botulinum toxin injections / CGRP-targeting drug / Topiramate or another oral drug / Toxin plus CGRP drug after partial benefit
- *It depends on:* headache and migraine days per month, overused acute drugs, past drug failures, pregnancy plans, neck weakness or muscle disease, visit and insurance limits
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN/AHS: migraine prevention; Canadian Headache Society: migraine prevention
- *Documents:* [Pharmacologic Treatment for Migraine Prevention in Adults Practice Guideline Recommendations:…](https://doi.org/10.1212/wnl.0000000000214881) (2026); [Updated Canadian Headache Society Migraine Prevention Guideline with Systematic Review and…](https://doi.org/10.1017/cjn.2024.285) (2025)
- <sub>`neurol-208`, checked by an AI acting as a specialist</sub>

**Which acute drug for migraine in a child or teenager?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ibuprofen / Acetaminophen / Nasal or tablet triptan / Triptan plus naproxen
- *It depends on:* age and weight, vomiting, speed of attack, what failed before, weakness with aura, kidney disease or fluid loss
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN/AHS: acute migraine treatment in children
- *Documents:* [Practice guideline update summary: Acute treatment of migraine in children and adolescents:…](https://doi.org/10.1212/wnl.0000000000008095) (2019)
- <sub>`neurol-209`, checked by an AI acting as a specialist</sub>

**Which acute drug is safe for a severe migraine attack during pregnancy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Acetaminophen with antiemetic / Triptan / Nerve block
- *It depends on:* trimester, blood pressure, aura, vomiting, prior drug response, secondary headache signs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: headaches in pregnancy and postpartum
- *Documents:* [Sex-specific management of migraine a systematic review and consensus statement from the…](https://doi.org/10.1186/s10194-026-02350-x) (2026)
- <sub>`neurol-037`, checked by an AI acting as a specialist</sub>

**Which next acute drug when triptans fail, or are unsafe, in migraine?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Gepant / Another triptan plus an anti-inflammatory drug / Lasmiditan / Dihydroergotamine by nose or injection
- *It depends on:* heart, stroke or limb artery disease, must drive within hours, vomiting early, drugs that block liver enzymes, treatment days per month, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHS: acute migraine treatment
- *Documents:* [The American Headache Society Consensus Statement: Update on integrating new migraine…](https://doi.org/10.1111/head.14153) (2021). **Caution:** newer version exists
- <sub>`neurol-210`, checked by an AI acting as a specialist</sub>

**Which prevention for frequent migraine in a child or teenager?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lifestyle plan and cognitive behavioral therapy / Amitriptyline plus cognitive behavioral therapy / Topiramate / Fremanezumab when age and weight allow
- *It depends on:* headache days and missed school, age and weight, depression or anxiety, pregnancy potential, sleep and missed meals, family view of drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN/AHS: migraine prevention in children; FDA: fremanezumab label
- *Documents:* [Pediatric information added to labeling of over 141 drugs, biologics in 2025](https://www.fda.gov/media/195690/download) (2026)
- <sub>`neurol-211`, checked by an AI acting as a specialist</sub>

**Which preventive fits migraine with obesity, high blood pressure, depression or fibromyalgia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Candesartan or a beta blocker / Topiramate / Venlafaxine or amitriptyline / CGRP-targeting drug
- *It depends on:* blood pressure and pulse, weight, depression or anxiety, asthma, kidney stones, pregnancy potential
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN/AHS: migraine prevention; ACP: episodic migraine prevention
- *Documents:* [Pharmacologic Treatment for Migraine Prevention in Adults Practice Guideline Recommendations:…](https://doi.org/10.1212/wnl.0000000000214881) (2026); [Prevention of Episodic Migraine Headache Using Pharmacologic Treatments in Outpatient…](https://doi.org/10.7326/annals-24-01052) (2025)
- <sub>`neurol-212`, checked by an AI acting as a specialist</sub>

**Treat a migraine that has lasted days at home, in an infusion clinic or in the emergency department?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Phone in a short home plan / Book a same-day infusion visit / Send to the emergency department / Admit for repeated infusions
- *It depends on:* new features or fever, vomiting, drugs already taken, heart disease or pregnancy, infusion slot today, someone to drive
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHS: acute migraine treatment
- <sub>`neurol-369`, draft</sub>

**Stop the migraine preventive after months of good control?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Taper and watch / Continue and review later / Stretch the dosing interval
- *It depends on:* months of control, headache days before and now, side effects, relapse on earlier stops, pregnancy plans, coming stressful period
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN/AHS: migraine prevention
- *Documents:* [Pharmacologic Treatment for Migraine Prevention in Adults Practice Guideline Recommendations:…](https://doi.org/10.1212/wnl.0000000000214881) (2026)
- <sub>`neurol-213`, checked by an AI acting as a specialist</sub>

**Which step when a CGRP-targeting drug has not helped enough?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue longer before judging / Switch to a CGRP drug with another target / Change to another class / Add botulinum toxin in chronic migraine
- *It depends on:* months on treatment, change in headache days, partial or no benefit, overused acute drugs, constipation or raised blood pressure, episodic or chronic pattern
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN/AHS: migraine prevention; AHS: CGRP-targeting drugs for prevention
- *Documents:* [Pharmacologic Treatment for Migraine Prevention in Adults Practice Guideline Recommendations:…](https://doi.org/10.1212/wnl.0000000000214881) (2026)
- <sub>`neurol-214`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>MOG antibody disease</b> (2)</summary>

**Accept a low-level positive MOG antibody test as the diagnosis?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Accept and treat as this disease / Repeat by cell-based test and look for supporting features / Treat as a false positive and pursue another diagnosis
- *It depends on:* antibody level, test method, attack type, age, MRI features of multiple sclerosis, timing of sample to attack
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* International MOGAD Panel: diagnostic criteria
- *Documents:* [Diagnosis of myelin oligodendrocyte glycoprotein antibody-associated disease: International…](https://doi.org/10.1016/s1474-4422%2822%2900431-8) (2023)
- <sub>`neurol-215`, checked by an AI acting as a specialist</sub>

**Start long-term prevention after a first attack, or only if a relapse follows?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Slow steroid taper then watch / Watch without long steroids in a child who recovered / Start immune globulin, rituximab or an interleukin-6 blocker now
- *It depends on:* recovery from attack, attack site and severity, age, relapse during steroid taper, repeat antibody result, infection risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neurol-216`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Multiple sclerosis</b> (19)</summary>

**Give needed vaccines before starting a B-cell-depleting or other immune-suppressing drug?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaccinate first, then start after the advised gap / Start now and give non-live vaccines later / Choose a drug that allows vaccines sooner
- *It depends on:* planned drug and how urgent, disease activity, vaccine and infection history, live or non-live vaccine needed, hepatitis B and chickenpox immunity, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN: immunization in multiple sclerosis
- *Documents:* [Practice guideline update summary: Vaccine-preventable infections and immunization in multiple…](https://doi.org/10.1212/wnl.0000000000008157) (2019); [ECTRIMS/EAN consensus on vaccination in people with multiple sclerosis: Improving immunization…](https://doi.org/10.1177/13524585231168043) (2023)
- <sub>`neurol-217`, checked by an AI acting as a specialist</sub>

**Test for aquaporin-4 and MOG antibodies in a first attack of optic neuritis or myelitis?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Test both antibodies now / Test aquaporin-4 now and MOG only if features fit / No antibody test when the picture is typical of multiple sclerosis
- *It depends on:* lesion length, optic nerve pattern, age, brain MRI, severity of loss, vomiting or hiccups
- *AI:* ● recommends. Today: early research
- *Guidance to check:* International MOGAD Panel: diagnostic criteria; AAN: transverse myelitis
- *Documents:* [Diagnosis of myelin oligodendrocyte glycoprotein antibody-associated disease: International…](https://doi.org/10.1016/s1474-4422%2822%2900431-8) (2023); [Evidence-based guideline: clinical evaluation and treatment of transverse myelitis: report of…](https://doi.org/10.1212/wnl.0b013e31823dc535) (2011)
- <sub>`neurol-038`, checked by an AI acting as a specialist</sub>

**Diagnose multiple sclerosis after a first attack, or wait for more evidence?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Diagnose and offer treatment / Spinal fluid or optic nerve tests / Repeat MRI in months
- *It depends on:* lesion locations, enhancing lesions, spinal fluid bands, central vein sign, age, migraine or vascular disease
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* National MS Society: multiple sclerosis diagnosis; AAN: disease-modifying therapy in multiple sclerosis
- *Documents:* [Diagnosis of multiple sclerosis: 2024 revisions of the McDonald criteria](https://doi.org/10.1016/s1474-4422%2825%2900270-4) (2025)
- <sub>`neurol-039`, checked by an AI acting as a specialist</sub>

**Treat, test further or only watch when typical lesions are found by chance on MRI?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Spine MRI and spinal fluid to see if criteria are met / Repeat MRI on a schedule without drug / Start a disease-modifying drug
- *It depends on:* age, spinal cord lesions, enhancing or new lesions, spinal fluid bands or light chains, central vein sign, migraine or vascular disease
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* National MS Society: multiple sclerosis diagnosis
- *Documents:* [Diagnosis of multiple sclerosis: 2024 revisions of the McDonald criteria](https://doi.org/10.1016/s1474-4422%2825%2900270-4) (2025); [The radiologically isolated syndrome: revised diagnostic criteria](https://doi.org/10.1093/brain/awad073) (2023)
- <sub>`neurol-218`, checked by an AI acting as a specialist</sub>

**Give high-dose steroids for worsening symptoms, or first rule out infection or heat as the cause?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Look for and treat infection then recheck / High-dose steroids by vein or mouth / Observe with rehabilitation when mild / MRI with contrast before deciding
- *It depends on:* fever or urine infection, new symptom or return of an old one, effect on walking vision or work, days since onset, diabetes or past mood reaction to steroids, recent MRI
- *AI:* ● recommends. Today: early research
- *Guidance to check:* National MS Society: relapse management
- <sub>`neurol-219`, checked by an AI acting as a specialist</sub>

**Offer plasma exchange when a disabling relapse has not improved after high-dose steroids?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Plasma exchange / Second or longer steroid course / Rehabilitation and recheck
- *It depends on:* weeks since steroids, vision or walking lost, aquaporin-4 and MOG antibody results, enhancing lesion on MRI, line access and clot risk, infection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASFA: therapeutic apheresis
- *Documents:* [Guidelines on the Use of Therapeutic Apheresis in Clinical Practice - Evidence-Based Approach…](https://doi.org/10.1002/jca.22043) (2023)
- <sub>`neurol-220`, checked by an AI acting as a specialist</sub>

**Refer for stem cell transplant when relapsing disease breaks through a high-efficacy drug?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer to a transplant center / Switch to another high-efficacy drug first / Offer trial enrollment
- *It depends on:* age, disease duration, relapses and enhancing lesions, walking ability, other illness, fertility wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* National MS Society: stem cell transplant for multiple sclerosis
- *Documents:* [Autologous Hematopoietic Stem Cell Transplant in Multiple Sclerosis: Recommendations of the…](https://doi.org/10.1001/jamaneurol.2020.4025) (2021)
- <sub>`neurol-221`, checked by an AI acting as a specialist</sub>

**Start a disease-modifying drug when disability creeps up without relapses?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Ocrelizumab for primary progressive disease / Siponimod or similar drug when scans are active / Rehabilitation and symptom care without a drug / Refer to a clinical trial
- *It depends on:* primary or secondary progressive course, age, new or enhancing lesions, ability to walk, infection risk, trial access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAN: disease-modifying therapy in multiple sclerosis; FDA: ocrelizumab and siponimod labels
- *Documents:* [Practice guideline recommendations summary: Disease-modifying therapies for adults with…](https://doi.org/10.1212/wnl.0000000000005347) (2018); [Tolebrutinib Receives FDA CRL for Nonrelapsing Secondary Progressive Multiple Sclerosis](https://www.pharmacytimes.com/view/tolebrutinib-receives-fda-crl-for-nonrelapsing-secondary-progressive-multiple-sclerosis) (2026)
- <sub>`neurol-222`, checked by an AI acting as a specialist</sub>

**Start with a high-efficacy drug or a moderate one in newly diagnosed relapsing disease?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* High-efficacy drug first / Moderate drug with early MRI check / Defer treatment
- *It depends on:* lesion load, spinal lesions, age, infection risk, pregnancy plans, attack recovery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAN: disease-modifying therapy in multiple sclerosis
- *Documents:* [Practice guideline recommendations summary: Disease-modifying therapies for adults with…](https://doi.org/10.1212/wnl.0000000000005347) (2018)
- <sub>`neurol-040`, checked by an AI acting as a specialist</sub>

**Which treatment plan suits a woman with multiple sclerosis who wants to become pregnant soon?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stay on interferon or glatiramer until conception / Give B-cell drug then time conception / Clear a harmful drug and bridge / Continue natalizumab into pregnancy
- *It depends on:* relapse and MRI activity, current drug and its washout time, risk of rebound, past pregnancies, breastfeeding plan, age and fertility
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAN: disease-modifying therapy in multiple sclerosis; FDA: drug labels for multiple sclerosis
- *Documents:* [Practice guideline recommendations summary: Disease-modifying therapies for adults with…](https://doi.org/10.1212/wnl.0000000000005347) (2018)
- <sub>`neurol-223`, checked by an AI acting as a specialist</sub>

**How soon to start the next drug after stopping fingolimod or natalizumab?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start within weeks to prevent rebound / Wait for lymphocytes to recover / MRI and spinal fluid check for infection before starting
- *It depends on:* lymphocyte count, JC virus antibody index, recent MRI, reason for stopping, relapse history, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: fingolimod and natalizumab labels
- <sub>`neurol-224`, checked by an AI acting as a specialist</sub>

**Give today's scheduled antibody infusion, or hold it for a cough, fever or low counts?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Give it today / Postpone until the infection clears / Test first and rebook within days
- *It depends on:* temperature, signs of urinary or chest infection, lymphocyte and antibody levels, hepatitis B status, recent relapses, days overdue
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: multiple sclerosis drug labels; National MS Society: disease-modifying therapy
- <sub>`neurol-362`, draft</sub>

**Give steroids for a relapse as tablets at home, clinic infusions or a hospital stay?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Prescribe high-dose tablets at home / Book daily infusion visits / Admit for treatment and therapy
- *It depends on:* walking and self-care, diabetes, past mood reaction to steroids, swallowing, infusion slots, help at home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* National MS Society: relapse management
- <sub>`neurol-363`, draft</sub>

**Continue a B-cell-depleting drug when antibody levels fall or infections keep coming back?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue with closer watch / Extend the dosing interval / Switch to a lower-risk drug / Pause and refer to immunology for immune globulin
- *It depends on:* immunoglobulin level and trend, number and severity of infections, age, disability and wheelchair use, years on treatment, recent relapse or MRI activity
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: ocrelizumab label
- <sub>`neurol-225`, checked by an AI acting as a specialist</sub>

**Continue natalizumab when the JC virus antibody test turns positive or its index rises?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue with frequent MRI / Extend the dosing interval / Switch to another high-efficacy drug
- *It depends on:* JC virus antibody index, months on treatment, prior immunosuppressant use, disease activity, MRI surveillance result, dosing interval
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* FDA: natalizumab label; AAN: disease-modifying therapy in multiple sclerosis
- *Documents:* [Practice guideline recommendations summary: Disease-modifying therapies for adults with…](https://doi.org/10.1212/wnl.0000000000005347) (2018)
- <sub>`neurol-063`, checked by an AI acting as a specialist</sub>

**Is a new symptom or lesion on natalizumab a relapse or a dangerous JC virus brain infection?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Hold drug and send MRI and spinal fluid virus test now / Hold drug and repeat both when first tests are negative / Treat as relapse once infection is excluded
- *It depends on:* months on treatment, JC virus antibody index, prior immune suppressants, lesion shape and location, behavior or language change, spinal fluid virus test
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: natalizumab label; AAN: disease-modifying therapy in multiple sclerosis
- *Documents:* [Practice guideline recommendations summary: Disease-modifying therapies for adults with…](https://doi.org/10.1212/wnl.0000000000005347) (2018)
- <sub>`neurol-226`, checked by an AI acting as a specialist</sub>

**Stop disease-modifying treatment in an older adult after years of stable disease?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue / Stop and repeat MRI within months / Change to a lower-risk drug
- *It depends on:* age, years since last relapse or new lesion, drug class and rebound risk, infections, disability type, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAN: disease-modifying therapy in multiple sclerosis
- *Documents:* [Practice guideline recommendations summary: Disease-modifying therapies for adults with…](https://doi.org/10.1212/wnl.0000000000005347) (2018)
- <sub>`neurol-227`, checked by an AI acting as a specialist</sub>

**Switch drugs when a routine MRI shows new lesions but there were no attacks?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch to stronger drug / Repeat MRI sooner / Continue current drug
- *It depends on:* number of new lesions, baseline scan date, adherence, drug class, disability change, infection risk
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAN: disease-modifying therapy in multiple sclerosis
- *Documents:* [Practice guideline recommendations summary: Disease-modifying therapies for adults with…](https://doi.org/10.1212/wnl.0000000000005347) (2018)
- <sub>`neurol-041`, checked by an AI acting as a specialist</sub>

**What to do when a patient's safety blood test or brain MRI is overdue on a high-risk drug?**

- *When:* Monitor · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Send a reminder and keep supplying / Supply a short amount until the test is done / Pause the next dose and call the patient
- *It depends on:* weeks overdue, drug and its main danger, last result trend, number of reminders sent, doses left at home, risk of rebound if stopped
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: risk management programs and drug labels; National MS Society: disease-modifying therapy
- <sub>`neurol-364`, draft</sub>

</details>

<details>
<summary><b>Myasthenia gravis</b> (10)</summary>

**Admit now for worsening swallowing, speech or neck weakness in known myasthenia?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Admit to step-down unit or ICU and start rapid treatment / Observe in emergency department with repeat breathing tests / Adjust drugs at home with next-day visit
- *It depends on:* choking or weak cough, vital capacity trend, neck strength, infection or new drug, recent steroid start, distance from hospital
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* MGFA: myasthenia gravis management
- *Documents:* [Comprehensive Care Goals in Myasthenia Gravis: Expert Consensus Recommendations Using the…](https://doi.org/10.1212/cpj.0000000000200644) (2026)
- <sub>`neurol-228`, checked by an AI acting as a specialist</sub>

**Which test next when myasthenia is suspected but the acetylcholine receptor antibody is negative?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Send MuSK antibody and cell-based tests / Repetitive stimulation or single-fiber study / Bedside ice test then pyridostigmine trial / Brain and orbit MRI
- *It depends on:* eye-only or general weakness, swallowing or neck weakness, test method used, droopy lid for ice test, statin or checkpoint drug, access to an expert laboratory
- *AI:* ● recommends. Today: early research
- *Guidance to check:* MGFA: myasthenia gravis management
- *Documents:* [International Consensus Guidance for Management of Myasthenia Gravis: 2020 Update](https://doi.org/10.1212/wnl.0000000000011124) (2021)
- <sub>`neurol-229`, checked by an AI acting as a specialist</sub>

**Add an older steroid-sparing drug or go straight to a targeted drug in generalized myasthenia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Azathioprine or mycophenolate / Targeted antibody or complement drug early / Continue steroids and lower slowly
- *It depends on:* severity and speed needed, antibody type, steroid harm, pregnancy plans, liver and blood tests, insurance rules
- *AI:* ● recommends. Today: early research
- *Guidance to check:* MGFA: myasthenia gravis management; FDA: efgartigimod label
- *Documents:* [Comprehensive Care Goals in Myasthenia Gravis: Expert Consensus Recommendations Using the…](https://doi.org/10.1212/cpj.0000000000200644) (2026)
- <sub>`neurol-230`, checked by an AI acting as a specialist</sub>

**Start steroids for eye-only myasthenia when pyridostigmine has not controlled double vision?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Low-dose steroids / Prism, patch or lid crutch with pyridostigmine / Steroid-sparing drug / Discuss thymus removal when drugs fail or are refused
- *It depends on:* effect on driving and work, antibody status, diabetes, bone or eye pressure risk, time since onset, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* MGFA: myasthenia gravis management
- *Documents:* [International Consensus Guidance for Management of Myasthenia Gravis: 2020 Update](https://doi.org/10.1212/wnl.0000000000011124) (2021)
- <sub>`neurol-231`, checked by an AI acting as a specialist</sub>

**Start steroids plus plasma exchange or immune globulin at once for checkpoint inhibitor myasthenia?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* High-dose steroids with plasma exchange or immune globulin now / High-dose steroids alone with ICU watch / Hold cancer drug and give pyridostigmine when signs are eye-only
- *It depends on:* breathing and swallowing, troponin and ECG, creatine kinase, days since last cancer dose, cancer status, antibody result
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* MGFA: myasthenia gravis management; ASCO: immune-related adverse events
- *Documents:* [International Consensus Guidance for Management of Myasthenia Gravis: 2020 Update](https://doi.org/10.1212/wnl.0000000000011124) (2021)
- <sub>`neurol-232`, checked by an AI acting as a specialist</sub>

**Treat myasthenic crisis with plasma exchange or immune globulin first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Plasma exchange / Immune globulin / Either one plus steroids with breathing watched in ICU
- *It depends on:* breathing trend, antibody type, kidney function, clotting history, line access, sepsis
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* MGFA: myasthenia gravis management
- *Documents:* [Comprehensive Care Goals in Myasthenia Gravis: Expert Consensus Recommendations Using the…](https://doi.org/10.1212/cpj.0000000000200644) (2026)
- <sub>`neurol-042`, checked by an AI acting as a specialist</sub>

**Which targeted drug when standard treatment fails in generalized myasthenia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Neonatal Fc receptor blocker / Complement blocker or cemdisiran after vaccination / Rituximab for MuSK disease / Inebilizumab
- *It depends on:* acetylcholine receptor, MuSK or no antibody, meningococcal vaccine status, infections, swallowing weakness, pregnancy plans, infusion or self-injection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* MGFA: myasthenia gravis management; FDA: labels of targeted myasthenia drugs
- *Documents:* [International Consensus Guidance for Management of Myasthenia Gravis: 2020 Update](https://doi.org/10.1212/wnl.0000000000011124) (2021); [FDA expands Vyvgart and Vyvgart Hytrulo approval in generalized myasthenia gravis](https://www.epocrates.com/online/article/fda-expands-vyvgart-and-vyvgart-hytrulo-approval-in-generalized-myasthenia-gravis) (2026); [NeurologyLive Year in Review 2026: Rare Disease Breakthroughs](https://www.neurologylive.com/view/neurologylive-year-in-review-2026-rare-disease-breakthroughs-this-year) (2026)
- <sub>`neurol-233`, checked by an AI acting as a specialist</sub>

**Give an antibiotic or magnesium that can worsen myasthenia when the illness is serious?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Choose a safer drug / Give it with ICU-level breathing checks / Ask neurology before the first dose
- *It depends on:* infection severity, safer choices and allergies, current breathing and swallowing, kidney function, ventilator access, eclampsia or low magnesium
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: fluoroquinolone labels; MGFA: cautionary drugs
- <sub>`neurol-234`, checked by an AI acting as a specialist</sub>

**Lower steroids or other immune drugs once myasthenia symptoms are minimal?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Lower steroid slowly and keep the sparing drug / Lower the sparing drug first when harmful / Hold steady for now
- *It depends on:* months with minimal symptoms, current dose, past flares on lowering, thymus removal, planned surgery or infection, drug side effects
- *AI:* ● recommends. Today: early research
- *Guidance to check:* MGFA: myasthenia gravis management
- *Documents:* [Comprehensive Care Goals in Myasthenia Gravis: Expert Consensus Recommendations Using the…](https://doi.org/10.1212/cpj.0000000000200644) (2026)
- <sub>`neurol-235`, checked by an AI acting as a specialist</sub>

**How long to monitor a newborn whose mother has myasthenia gravis?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Special care monitoring for several days / Rooming-in with frequent feeding and breathing checks / Intensive care and neostigmine trial when weak
- *It depends on:* feeding and cry strength, breathing effort, earlier affected baby, mother's antibody type, reduced movements before birth, mother's drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* MGFA: myasthenia gravis management
- <sub>`neurol-236`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Neck artery dissection</b> (4)</summary>

**Give thrombolysis or clot removal when the stroke comes from a torn neck artery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Thrombolysis / Thrombectomy with stent if needed / Thrombolysis then thrombectomy / Antithrombotic treatment only
- *It depends on:* aortic dissection excluded, extension inside the skull, brain vessel blocked, hours since onset, severity, bleeding on CT
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: cervical artery dissection
- *Documents:* [Treatment and Outcomes of Cervical Artery Dissection in Adults: A Scientific Statement From…](https://doi.org/10.1161/str.0000000000000457) (2024)
- <sub>`neurol-237`, checked by an AI acting as a specialist</sub>

**Start antiplatelet treatment or an anticoagulant for a new neck artery tear?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Short two-drug antiplatelet course then one drug / One antiplatelet drug / Anticoagulant
- *It depends on:* stroke or no stroke, clot inside the vessel, severe narrowing or blockage, extension inside the skull, infarct size, bleeding risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: cervical artery dissection
- *Documents:* [Treatment and Outcomes of Cervical Artery Dissection in Adults: A Scientific Statement From…](https://doi.org/10.1161/str.0000000000000457) (2024)
- <sub>`neurol-238`, checked by an AI acting as a specialist</sub>

**Stop, change or continue the antithrombotic some months after a neck artery tear?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop all / Change to long-term single antiplatelet drug / Continue and repeat imaging
- *It depends on:* healing on repeat scan, remaining narrowing or bulge, new symptoms, vascular risk factors, connective tissue disease, bleeding
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ASA: cervical artery dissection
- *Documents:* [Treatment and Outcomes of Cervical Artery Dissection in Adults: A Scientific Statement From…](https://doi.org/10.1161/str.0000000000000457) (2024)
- <sub>`neurol-239`, checked by an AI acting as a specialist</sub>

**Allow contact sport, heavy lifting or neck manipulation after a neck artery tear?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Avoid neck manipulation and return to other activity / Hold contact sport until healing is shown / Lifelong limits on high-risk activity
- *It depends on:* months since tear, healing on scan, connective tissue disease, past tear, sport or job, anticoagulant use
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AHA/ASA: cervical artery dissection
- *Documents:* [Treatment and Outcomes of Cervical Artery Dissection in Adults: A Scientific Statement From…](https://doi.org/10.1161/str.0000000000000457) (2024)
- <sub>`neurol-240`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Nerve and muscle weakness in hospital</b> (3)</summary>

**Use arm veins or place a central line for a course of plasma exchange?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Use arm veins / Place a neck line / Try arm veins with ultrasound and keep a line as backup
- *It depends on:* arm vein size, number of sessions planned, bleeding risk, bloodstream infection risk, need to start tonight, trained vein access staff
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASFA: therapeutic apheresis; INS: infusion therapy standards
- <sub>`neurol-366`, draft</sub>

**How often to measure breathing strength on the ward in myasthenia or Guillain-Barre syndrome?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Measure every few hours day and night / Measure once a shift / Measure once a day and follow symptoms / Move to ICU for closer checks
- *It depends on:* last readings and trend, neck weakness, swallowing trouble, days since onset, mask seal with a weak face, treatment started, swings in heart rate and blood pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neurol-365`, draft</sub>

**Slow, pause or stop an immune globulin infusion when headache or chills start?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Slow the rate and treat the symptom / Pause and restart lower once settled / Stop and call the doctor
- *It depends on:* blood pressure and temperature, rash or wheeze, current rate, neck stiffness, clot or kidney risk, past reactions
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AANEM: immune globulin in neuromuscular disease; FDA: immune globulin labels
- <sub>`neurol-367`, draft</sub>

</details>

<details>
<summary><b>Nerve conduction clinic</b> (1)</summary>

**Which nerve and needle test referrals get the earliest slots?**

- *When:* Choose tests · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Test within days / Test within weeks / Routine slot / Return with advice because the test won't help
- *It depends on:* speed of weakness, muscle wasting, breathing or swallowing trouble, planned surgery date, weeks since injury, sensory symptoms only
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AANEM: appropriate electrodiagnostic testing
- <sub>`neurol-368`, draft</sub>

</details>

<details>
<summary><b>Neurology on-call</b> (1)</summary>

**Come in, advise by phone or see in the morning for an overnight neurology call?**

- *When:* Triage · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Come in now / Examine by video and advise / Give a plan and see first thing / Tell the caller to transfer
- *It depends on:* speed of change, level of alertness, skill of the caller, video exam possible, imaging done, treatment window open
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAN: inpatient neurology and teleneurology
- <sub>`neurol-374`, draft</sub>

</details>

<details>
<summary><b>Neurology referral</b> (1)</summary>

**Which slot suits a new neurology referral: same day, urgent, routine or advice only?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Same-day emergency assessment / Urgent clinic within weeks / Routine visit / Written advice to the referring clinician
- *It depends on:* new weakness or vision loss, speed of change, seizures or blackouts, headache warning signs, walking or swallowing loss, tests already done
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neurol-321`, draft</sub>

</details>

<details>
<summary><b>Neuromyelitis optica</b> (5)</summary>

**Change drugs when the aquaporin-4 test turns positive in someone treated for multiple sclerosis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop it and start a neuromyelitis drug / Repeat by cell-based test then switch if confirmed / Keep a B-cell-depleting drug and review dosing
- *It depends on:* current drug, test method, attack pattern, spinal lesion length, brain MRI, recent disease activity
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: aquaporin-4 positive neuromyelitis drug labels
- *Documents:* [Update on the diagnosis and treatment of neuromyelitis optica spectrum disorders (NMOSD) -…](https://doi.org/10.1007/s00415-023-11910-z) (2024)
- <sub>`neurol-241`, checked by an AI acting as a specialist</sub>

**Continue preventive treatment through pregnancy in neuromyelitis optica?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue a compatible drug with specialist obstetric care / Give a long-acting B-cell drug before conception / Swap a harmful drug before conception / Pause and restart soon after birth
- *It depends on:* antibody status, time since last attack, current drug and its fetal risk, gestation, past attacks after birth, fetal growth
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Update on the diagnosis and treatment of neuromyelitis optica spectrum disorders (NMOSD) -…](https://doi.org/10.1007/s00415-023-11910-z) (2024)
- <sub>`neurol-242`, checked by an AI acting as a specialist</sub>

**Start plasma exchange together with steroids in a severe attack, or wait to see if steroids work?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Steroids plus early plasma exchange / Steroids first and add exchange within days if poor response / Plasma exchange first when it worked before
- *It depends on:* legs or vision lost, days since onset, response in earlier attacks, spinal lesion length, blood pressure stability, line access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASFA: therapeutic apheresis
- *Documents:* [Update on the diagnosis and treatment of neuromyelitis optica spectrum disorders (NMOSD) -…](https://doi.org/10.1007/s00415-023-11910-z) (2024); [Guidelines on the Use of Therapeutic Apheresis in Clinical Practice - Evidence-Based Approach…](https://doi.org/10.1002/jca.22043) (2023)
- <sub>`neurol-243`, checked by an AI acting as a specialist</sub>

**Which preventive drug to start after a first attack with aquaporin-4 antibodies?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Complement blocker with vaccine and antibiotic cover / Inebilizumab or rituximab / Satralizumab / Azathioprine or mycophenolate where antibodies are not available
- *It depends on:* attack severity and recovery, meningococcal vaccine status, hepatitis B and tuberculosis tests, pregnancy plans, other autoimmune disease, drug access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: eculizumab, ravulizumab, inebilizumab and satralizumab labels
- *Documents:* [Update on the diagnosis and treatment of neuromyelitis optica spectrum disorders (NMOSD) -…](https://doi.org/10.1007/s00415-023-11910-z) (2024)
- <sub>`neurol-244`, checked by an AI acting as a specialist</sub>

**Stop preventive treatment after years without an attack in neuromyelitis optica?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue for life / Switch to a safer drug / Stop with close watch when antibody negative and attacks were mild
- *It depends on:* aquaporin-4 antibody status, severity of past attacks, years stable, serious infections, age, patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Update on the diagnosis and treatment of neuromyelitis optica spectrum disorders (NMOSD) -…](https://doi.org/10.1007/s00415-023-11910-z) (2024)
- <sub>`neurol-245`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Parkinson disease</b> (15)</summary>

**Treat fever, rigidity and confusion after missed Parkinson drugs as a withdrawal crisis?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* restore dopamine drugs now with cooling, fluids and infection workup / add dantrolene or bromocriptine in ICU / treat infection or serotonin syndrome while keeping usual doses
- *It depends on:* time since last dose or pump failure, temperature and rigidity, blood pressure swings, creatine kinase, antipsychotic or antidepressant exposure, signs of infection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Parkinson's Foundation: hospital care
- <sub>`neurol-246`, checked by an AI acting as a specialist</sub>

**Offer gene testing to an adult with Parkinson disease?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* gene panel with counseling / free or research program testing / no test now
- *It depends on:* age at onset, family history, ancestry, interest in gene-based trials, wish to know, likely effect on relatives
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Parkinson's Foundation: genetic testing and counseling
- <sub>`neurol-247`, checked by an AI acting as a specialist</sub>

**Order a dopamine transporter scan when the cause of a tremor is unclear?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No scan and follow clinically / Dopamine transporter scan / Trial of levodopa
- *It depends on:* slowness on exam, tremor type, dopamine-blocking drugs, levodopa response, disease duration, effect on treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SNMMI: dopaminergic imaging in parkinsonian syndromes; FDA: ioflupane label
- *Documents:* [EANM practice guideline/SNMMI procedure standard for dopaminergic imaging in Parkinsonian…](https://doi.org/10.1007/s00259-020-04817-8) (2020)
- <sub>`neurol-043`, checked by an AI acting as a specialist</sub>

**Is parkinsonism due to a drug or an atypical disorder rather than Parkinson disease?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Stop or change suspect drug and review / Dopamine transporter scan / Treat as Parkinson disease / MRI and movement specialist referral
- *It depends on:* drug history, mental health risk of stopping the drug, symmetry, early falls and blood pressure drop, levodopa response, eye movements
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SNMMI: dopaminergic imaging in parkinsonian syndromes
- *Documents:* [EANM practice guideline/SNMMI procedure standard for dopaminergic imaging in Parkinsonian…](https://doi.org/10.1007/s00259-020-04817-8) (2020)
- <sub>`neurol-044`, checked by an AI acting as a specialist</sub>

**Is Parkinson disease advanced enough to add palliative care or move to hospice?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Add palliative care to neurology care / Refer to hospice / Continue usual care with a set review date
- *It depends on:* falls and loss of walking, choking or pneumonia, weight loss, dementia or hallucinations, hospital stays, caregiver strain, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CMS: hospice benefit
- *Documents:* [Comparison of Integrated Outpatient Palliative Care With Standard Care in Patients With…](https://doi.org/10.1001/jamaneurol.2019.4992) (2020)
- <sub>`neurol-318`, draft</sub>

**Refer for deep brain stimulation or an infusion therapy when Parkinson drugs wear off?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Adjust oral drugs / Deep brain stimulation referral / Continuous levodopa or apomorphine infusion / Focused ultrasound referral
- *It depends on:* off time and dyskinesia, levodopa response, cognition, age, hallucinations, speech and balance problems
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CNS: deep brain stimulation for Parkinson disease; FDA: foscarbidopa and foslevodopa label
- *Documents:* [Update on Treatments for Parkinson's Disease Motor Fluctuations - An International Parkinson…](https://doi.org/10.1002/mds.30162) (2025)
- <sub>`neurol-064`, checked by an AI acting as a specialist</sub>

**Which first drug for Parkinson movement symptoms: levodopa, an agonist or an MAO-B inhibitor?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* levodopa / dopamine agonist, older type or tavapadon / MAO-B inhibitor / no drug yet, with exercise and an early recheck
- *It depends on:* age and dyskinesia risk, limits on work or daily life, memory loss or hallucinations, past impulse control problems, sleepiness and driving, standing blood pressure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN: dopaminergic therapy in early Parkinson disease; FDA: tavapadon label
- *Documents:* [Dopaminergic Therapy for Motor Symptoms in Early Parkinson Disease Practice Guideline Summary:…](https://doi.org/10.1212/wnl.0000000000012868) (2021); [International Parkinson and movement disorder society evidence-based medicine review: Update…](https://doi.org/10.1002/mds.27372) (2018); [FDA Approves Tavapadon for the Treatment of Parkinson Disease](https://www.neurologylive.com/view/fda-approves-tavapadon-for-the-treatment-of-parkinson-disease) (2026)
- <sub>`neurol-248`, checked by an AI acting as a specialist</sub>

**Which first treatment for depression in Parkinson disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* adjust Parkinson drugs when mood falls with off time / antidepressant / cognitive behavioral therapy / electroconvulsive therapy when severe
- *It depends on:* suicidal thoughts, mood drops during off time, MAO-B inhibitor use, cognition, standing blood pressure and heart rhythm, past treatment response
- *AI:* ● recommends. Today: early research
- *Guidance to check:* MDS: nonmotor symptoms of Parkinson disease
- *Documents:* [Update on treatments for nonmotor symptoms of Parkinson's disease-an evidence-based medicine…](https://doi.org/10.1002/mds.27602) (2019)
- <sub>`neurol-249`, checked by an AI acting as a specialist</sub>

**Which step for freezing of gait and falls in Parkinson disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* raise or retime levodopa plus gait training with cues / lower dopamine drugs plus gait training when freezing happens while on / gait training and home safety alone / reprogram the stimulator
- *It depends on:* freezing in the off or on state, levodopa dose and timing, standing blood pressure, thinking and attention, stimulator settings, injuries from falls
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APTA: physical therapy for Parkinson disease; MDS: motor symptoms of Parkinson disease
- *Documents:* [International Parkinson and movement disorder society evidence-based medicine review: Update…](https://doi.org/10.1002/mds.27372) (2018); [Physical Therapist Management of Parkinson Disease: A Clinical Practice Guideline From the…](https://doi.org/10.1093/ptj/pzab302) (2022)
- *Also faced in:* [Rehabilitation medicine](rehabilitation-medicine.md)
- <sub>`neurol-250`, checked by an AI acting as a specialist</sub>

**Which step for hallucinations in Parkinson disease once infection and delirium are ruled out?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* watch and educate when insight is kept / lower or stop other Parkinson drugs one by one / add pimavanserin / add quetiapine or clozapine
- *It depends on:* insight and distress, danger to self or others, current Parkinson and anticholinergic drugs, dementia, QT interval, white cell count
- *AI:* ● recommends. Today: early research
- *Guidance to check:* MDS: nonmotor symptoms of Parkinson disease; FDA: pimavanserin label
- *Documents:* [Update on treatments for nonmotor symptoms of Parkinson's disease-an evidence-based medicine…](https://doi.org/10.1002/mds.27602) (2019)
- <sub>`neurol-251`, checked by an AI acting as a specialist</sub>

**How to give Parkinson drugs when a hospital patient cannot swallow?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Levodopa by feeding tube / Rotigotine patch / Injected or infused apomorphine or foslevodopa / Speech therapy review and oral trial
- *It depends on:* usual regimen, time since last dose, feeding tube, confusion or hallucinations, expected fasting time, gut absorption
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Parkinson's Foundation: hospital care
- <sub>`neurol-045`, checked by an AI acting as a specialist</sub>

**Which antiemetic for a hospital patient with Parkinson disease?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ondansetron / domperidone where it is available / trimethobenzamide / treat the cause and adjust Parkinson drugs only
- *It depends on:* apomorphine use, QT interval, constipation, kidney and liver function, cause of vomiting, drugs on the local formulary
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Parkinson's Foundation: hospital care; FDA: apomorphine label
- <sub>`neurol-252`, checked by an AI acting as a specialist</sub>

**Taper the dopamine agonist when gambling, spending or sexual urges appear?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* taper off with levodopa cover / lower the dose with family oversight / add cognitive behavioral therapy during a slower taper
- *It depends on:* harm to money, family or legal standing, agonist dose and duration, past agonist withdrawal, mood and suicidal thoughts, movement control, family oversight
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN: dopaminergic therapy in early Parkinson disease; MDS: nonmotor symptoms of Parkinson disease
- *Documents:* [Update on treatments for nonmotor symptoms of Parkinson's disease-an evidence-based medicine…](https://doi.org/10.1002/mds.27602) (2019)
- <sub>`neurol-253`, checked by an AI acting as a specialist</sub>

**Treat troublesome dyskinesia by adding amantadine or by changing the levodopa schedule?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* leave alone when not bothersome / give smaller, more frequent levodopa doses / add amantadine / refer for stimulation or infusion treatment
- *It depends on:* how much movements bother the patient, timing against each dose, kidney function, hallucinations or confusion, other Parkinson drugs, off time
- *AI:* ● recommends. Today: early research
- *Guidance to check:* MDS: motor symptoms of Parkinson disease; FDA: amantadine extended-release label
- *Documents:* [International Parkinson and movement disorder society evidence-based medicine review: Update…](https://doi.org/10.1002/mds.27372) (2018)
- <sub>`neurol-254`, checked by an AI acting as a specialist</sub>

**Which drug change when levodopa wears off before the next dose?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* give levodopa more often or as a longer-acting form / add a COMT inhibitor, MAO-B inhibitor or istradefylline / add a dopamine agonist / add rescue inhaled levodopa or injected apomorphine
- *It depends on:* off hours per day, dyskinesia, dose timing and meals, hallucinations, standing blood pressure, past impulse control problems
- *AI:* ● recommends. Today: early research
- *Guidance to check:* MDS: motor fluctuations in Parkinson disease
- *Documents:* [Update on Treatments for Parkinson's Disease Motor Fluctuations - An International Parkinson…](https://doi.org/10.1002/mds.30162) (2025)
- <sub>`neurol-255`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Patent foramen ovale stroke</b> (1)</summary>

**Close a patent foramen ovale after a stroke with no other cause?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Device closure / Antiplatelet alone / Anticoagulant alone
- *It depends on:* age, shunt size, septal aneurysm, vascular risk factors, infarct pattern, atrial fibrillation search
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AAN: patent foramen ovale and stroke; AHA/ASA: secondary stroke prevention
- *Documents:* [Secondary Prevention of Ischemic Stroke: Updated Guidelines From AHA/ASA](https://www.aafp.org/pubs/afp/issues/2022/0100/p99.html) (2022)
- *Also faced in:* [Cardiology](cardiology.md)
- <sub>`neurol-046`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pediatric concussion</b> (4)</summary>

**Order a head scan for a child whose headache worsens days after a concussion?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* emergency head CT / MRI within days / no scan with early recheck and return advice
- *It depends on:* vomiting or drowsiness, focal signs or seizure, bleeding disorder or anticoagulant, second blow, headache on waking, earlier imaging
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: head trauma in children; CDC: mild traumatic brain injury in children
- *Documents:* [Centers for Disease Control and Prevention Guideline on the Diagnosis and Management of Mild…](https://doi.org/10.1001/jamapediatrics.2018.2853) (2018)
- <sub>`neurol-256`, checked by an AI acting as a specialist</sub>

**Is a child's risk of lasting concussion symptoms high enough to refer to a specialist clinic early?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Primary care follow-up with activity advice / Recheck in one to two weeks, then decide / Refer to a concussion clinic now
- *It depends on:* age and sex, earlier concussion with slow recovery, migraine history, headache and noise sensitivity, slow answers, balance test errors
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Ontario Neurotrauma Foundation: pediatric concussion; CDC: mild traumatic brain injury in children
- *Documents:* [Clinical Risk Score for Persistent Postconcussion Symptoms Among Children With Acute…](https://doi.org/10.1001/jama.2016.1203) (2016)
- <sub>`neurol-317`, draft</sub>

**Advise a teenager to give up contact sport after repeated concussions?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* stop contact sport for good / rest for a season, then review / return with informed consent after full recovery / switch to a lower-contact role or sport
- *It depends on:* number and spacing of concussions, less force causing each one, recovery time, lasting school or mood problems, scan findings, the teenager's own goals
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Ontario Neurotrauma Foundation: pediatric concussion
- *Documents:* [Living Guideline for Pediatric Concussion Care (summary on the ASHA site)](https://apps.asha.org/EvidenceMaps/Articles/ArticleSummary/2216f789-723b-47ae-9218-4075dc4e704f) (2024)
- <sub>`neurol-257`, checked by an AI acting as a specialist</sub>

**Clear a child to return to school and sport after a concussion?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Back to school with supports, no contact sport yet / Stepwise return to sport once symptom-free on exertion / Hold contact sport and refer to a concussion clinic
- *It depends on:* current symptoms, symptoms on exertion, prior concussions, sport type, days since injury, school performance
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: mild traumatic brain injury in children; Ontario Neurotrauma Foundation: pediatric concussion
- *Documents:* [Centers for Disease Control and Prevention Guideline on the Diagnosis and Management of Mild…](https://doi.org/10.1001/jamapediatrics.2018.2853) (2018)
- <sub>`neurol-065`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pediatric stroke</b> (6)</summary>

**Get an emergency MRI with vessel imaging in a child with sudden one-sided weakness?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI with vessel imaging now / CT with CT angiogram when MRI is delayed / Observe as migraine or postseizure weakness
- *It depends on:* time of onset, headache or migraine history, seizure at onset, heart disease or sickle cell disease, need for sedation, CT access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: stroke in neonates and children; AHA/ASA: early management of acute ischemic stroke
- *Documents:* [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline…](https://doi.org/10.1161/str.0000000000000513) (2026); [ACR Appropriateness Criteria® Cerebrovascular Disease-Child](https://doi.org/10.1016/j.jacr.2020.01.036) (2020)
- <sub>`neurol-258`, checked by an AI acting as a specialist</sub>

**Go to a catheter angiogram when a child's brain bleed has no cause on CT or MRI scans?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Catheter angiogram now / Repeat MRI and angiogram after the blood clears / Stop after clotting tests explain it
- *It depends on:* bleed site, CT or MR angiogram result, clotting tests, platelet count, family vessel malformation, stability and sedation risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: stroke in neonates and children
- *Documents:* [Pediatric Intracerebral Hemorrhage Management-Consensus Statement of the International…](https://doi.org/10.1161/jaha.124.039594) (2026)
- <sub>`neurol-259`, checked by an AI acting as a specialist</sub>

**Add steroids for a child's stroke from one-sided brain artery narrowing after infection?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Aspirin alone with repeat vessel imaging / Aspirin plus short steroid course / Add antiviral treatment
- *It depends on:* recent chickenpox or cold, vessel wall MRI, narrowing getting worse, spinal fluid, moyamoya signs, other infection risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: stroke in neonates and children
- <sub>`neurol-260`, checked by an AI acting as a specialist</sub>

**Give an anticoagulant or only supportive care to a newborn with an arterial stroke?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Supportive care and seizure treatment / Heparin for a heart clot or repeat stroke / Aspirin
- *It depends on:* heart disease or clot source, clotting disorder, infarct size and bleeding, recurrent stroke, seizures, gestational age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: stroke in neonates and children; CHEST: antithrombotic therapy in neonates and children
- <sub>`neurol-261`, checked by an AI acting as a specialist</sub>

**Offer thrombectomy or thrombolysis to a child with an acute arterial stroke?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transfer to a pediatric stroke center / Thrombectomy / Thrombolysis / Antithrombotic and supportive care
- *It depends on:* age and size, vessel blocked, hours since onset, MRI confirmation, heart disease or arteriopathy, pediatric neurovascular team access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke; AHA/ASA: stroke in neonates and children
- *Documents:* [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline…](https://doi.org/10.1161/str.0000000000000513) (2026)
- <sub>`neurol-066`, checked by an AI acting as a specialist</sub>

**Start aspirin or an anticoagulant after a child's arterial stroke?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Aspirin / Low molecular weight heparin / Heparin until cause is known then aspirin / No antithrombotic
- *It depends on:* heart disease, neck artery tear, clotting disorder, narrowed brain arteries, infarct size and bleeding, sickle cell disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: stroke in neonates and children; CHEST: antithrombotic therapy in neonates and children
- <sub>`neurol-262`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Peripheral neuropathy</b> (5)</summary>

**Send a patient with new numbness and weakness to neurology this week rather than routinely?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency department today / Neurology within days with nerve tests / Routine blood tests and referral
- *It depends on:* days or weeks to worsen, uneven or one-nerve pattern, foot or wrist drop, lost reflexes, rash, weight loss or eosinophils, breathing or bladder symptoms
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neurol-263`, checked by an AI acting as a specialist</sub>

**Order nerve conduction studies for numb feet, or stop at blood tests?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Blood tests only / Nerve conduction and needle study / Skin biopsy for small fibers
- *It depends on:* symmetry, weakness, speed of progression, diabetes, reflexes, alcohol or drug exposure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN: distal symmetric polyneuropathy evaluation
- *Documents:* [Practice Parameter: evaluation of distal symmetric polyneuropathy: role of laboratory and…](https://doi.org/10.1212/01.wnl.0000336370.51010.a1) (2009)
- <sub>`neurol-047`, checked by an AI acting as a specialist</sub>

**Test for transthyretin amyloid in an older adult whose neuropathy keeps progressing?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Gene test plus light chain tests / Biopsy fat, nerve or skin / Heart bone-tracer scan / Watch when mild and explained by another cause
- *It depends on:* carpal tunnel on both sides, low standing pressure, weight loss or diarrhea, heart failure, family history, blood and urine light chains
- *AI:* ● recommends. Today: early research
- *Guidance to check:* US expert panel: hereditary transthyretin amyloid neuropathy
- *Documents:* [Diagnosis and treatment of hereditary transthyretin amyloidosis with polyneuropathy in the…](https://doi.org/10.1002/mus.28026) (2024)
- <sub>`neurol-264`, checked by an AI acting as a specialist</sub>

**Biopsy a nerve before strong immune treatment when vasculitis is suspected?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Nerve and muscle biopsy within days, then treat / Start steroids now and biopsy soon after / Biopsy another affected organ / Treat without biopsy when vasculitis is already proven
- *It depends on:* painful stepwise nerve loss, foot or wrist drop, speed of worsening, ANCA, hepatitis and cryoglobulin tests, other organs affected, diabetes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Peripheral Nerve Society: nonsystemic vasculitic neuropathy
- <sub>`neurol-327`, draft</sub>

**Lower, delay or stop chemotherapy when numbness begins to affect walking or hand use?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Lower the dose or delay / Switch to another drug / Stop that drug / Continue with weekly checks when mild and cure is the goal
- *It depends on:* drug and total dose, cure or palliative aim, function lost, pain, diabetes or earlier neuropathy, cycles left
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: chemotherapy-induced peripheral neuropathy
- *Documents:* [Prevention and Management of Chemotherapy-Induced Peripheral Neuropathy in Survivors of Adult…](https://doi.org/10.1200/jco.20.01399) (2020)
- <sub>`neurol-265`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Rapidly progressive dementia</b> (4)</summary>

**Which tests in the first days when dementia worsens over weeks?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI with diffusion, EEG, blood tests and spinal fluid together / MRI and blood tests first, then spinal fluid / same tests plus body scan for cancer / transfer to a center that can do them
- *It depends on:* speed of decline, seizures or jerks, fever or low immunity, cancer history, new drugs and metabolic results, anticoagulant use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neurol-266`, checked by an AI acting as a specialist</sub>

**Accept Creutzfeldt-Jakob disease when MRI looks typical but the prion fluid test is negative?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* repeat the prion test and keep looking for treatable causes / accept as probable and plan comfort care / send prion gene test
- *It depends on:* MRI pattern, days since fluid was taken, blood in the sample, EEG, seizures or antibody results, speed of decline, family history
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: Creutzfeldt-Jakob disease diagnostic criteria
- *Documents:* [CJD Diagnostic Criteria](https://www.cdc.gov/creutzfeldt-jakob/hcp/clinical-overview/diagnosis.html)
- <sub>`neurol-267`, checked by an AI acting as a specialist</sub>

**Give immune treatment before antibody results in rapidly progressive dementia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* steroids or immune globulin now, after samples are taken / wait for antibody and prion results / no trial when prion disease is confirmed
- *It depends on:* spinal fluid cells and infection tests, seizures or face-arm jerks, low sodium, MRI pattern, prion test, diabetes and infection risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neurol-268`, checked by an AI acting as a specialist</sub>

**Go ahead with brain biopsy when Creutzfeldt-Jakob disease has not been ruled out?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* wait for the prion test / biopsy with single-use or quarantined instruments / no biopsy and treat on best evidence
- *It depends on:* prion test result or wait time, MRI pattern, chance of a treatable cause, single-use instruments, hospital infection control advice, surgical risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: Creutzfeldt-Jakob disease infection control
- *Documents:* [Infection Control for CJD](https://www.cdc.gov/creutzfeldt-jakob/hcp/infection-control/index.html)
- <sub>`neurol-269`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Secondary stroke prevention</b> (16)</summary>

**Order rare-cause tests in a young adult with an unexplained stroke?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Antiphospholipid antibodies only / Add gene tests for small vessel or Fabry disease / Stop after standard vessel and heart tests
- *It depends on:* age, past clots or miscarriages, migraine and family history of stroke or dementia, white matter pattern, kidney or skin or nerve signs, vessel and heart imaging result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ASA: secondary stroke prevention
- <sub>`neurol-270`, checked by an AI acting as a specialist</sub>

**Use an implanted heart monitor after a stroke with no cause found?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Implanted loop recorder / Wearable patch for weeks / No further monitoring
- *It depends on:* age, infarct pattern, left atrial size, short-term monitor result, ability to take anticoagulants, patent foramen ovale
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AHA/ASA: secondary stroke prevention
- *Documents:* [Secondary Prevention of Ischemic Stroke: Updated Guidelines From AHA/ASA](https://www.aafp.org/pubs/afp/issues/2022/0100/p99.html) (2022)
- <sub>`neurol-048`, checked by an AI acting as a specialist</sub>

**Search for hidden cancer after a stroke with no cause found?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Routine age-based screening only / CT of chest, belly and pelvis / Whole-body PET when CT is clear and suspicion is high
- *It depends on:* strokes in several artery territories, D-dimer, weight loss or anemia, age and smoking, routine cancer screening up to date, vein clot
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ASA: ischemic stroke in active cancer
- <sub>`neurol-328`, draft</sub>

**Keep a recovered stroke patient in hospital for a heart ultrasound, or book it after discharge?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Do it before discharge / Send home with a dated clinic booking / Ask for a focused bedside heart scan now
- *It depends on:* cause already found, heart murmur or fever, age, recent heart attack, days to a clinic slot, chance the patient will attend
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ASA: secondary stroke prevention; ASE: echocardiography for stroke
- <sub>`neurol-346`, draft</sub>

**Add asundexian to antiplatelet treatment after a recent stroke not caused by a heart clot?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antiplatelet treatment alone / Asundexian plus one antiplatelet drug / Asundexian plus a short two-drug antiplatelet course
- *It depends on:* days since stroke, severity, age over 75, artery plaque on imaging, atrial fibrillation, liver disease, past bleeding
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: asundexian label
- *Documents:* [FDA Approves Asundexian, First FXIa Inhibitor to Prevent Repeat Stroke](https://www.ajmc.com/view/fda-approves-asundexian-first-fxia-inhibitor-to-prevent-repeat-stroke) (2026)
- <sub>`neurol-271`, checked by an AI acting as a specialist</sub>

**Give an anticoagulant after stroke when the left ventricle is weak but no clot is seen?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antiplatelet drug / Anticoagulant / Repeat heart imaging for clot then decide
- *It depends on:* ejection fraction, wall motion defect, contrast echo or heart MRI result, other stroke cause, bleeding risk, coronary stent
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: stroke risk with left ventricular dysfunction
- *Documents:* [Management of Patients at Risk of Ischemic Stroke With Left Ventricular Systolic Dysfunction…](https://doi.org/10.1161/str.0000000000000528) (2026)
- <sub>`neurol-272`, checked by an AI acting as a specialist</sub>

**Give an anticoagulant for a stroke of unknown source when the left atrium looks diseased?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antiplatelet drug and longer rhythm monitoring / Anticoagulant / Antiplatelet drug alone
- *It depends on:* left atrial size, heart rhythm monitoring so far, infarct pattern, bleeding risk, patent foramen ovale, cancer
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ASA: secondary stroke prevention
- *Documents:* [Secondary Prevention of Ischemic Stroke: Updated Guidelines From AHA/ASA](https://www.aafp.org/pubs/afp/issues/2022/0100/p99.html) (2022)
- <sub>`neurol-273`, checked by an AI acting as a specialist</sub>

**Stop estrogen contraception or menopause hormones after a stroke, or allow a safer form?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and use a nonhormonal option / Change to progestin-only contraception / Continue skin estrogen after shared review
- *It depends on:* stroke type, hormone and route, migraine with aura, smoking and blood pressure, pregnancy risk, severity of hot flashes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: secondary stroke prevention; CDC: contraceptive eligibility criteria
- <sub>`neurol-274`, checked by an AI acting as a specialist</sub>

**Use an antiplatelet drug or an anticoagulant after a stroke linked to active cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antiplatelet drug / Low molecular weight heparin / Direct oral anticoagulant
- *It depends on:* cancer type and spread, strokes in several artery territories, D-dimer, platelet count and bleeding, vein clot elsewhere, life expectancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: ischemic stroke in active cancer
- *Documents:* [Classification and Management of Ischemic Stroke in Patients With Active Cancer: A Scientific…](https://doi.org/10.1161/str.0000000000000517) (2026)
- <sub>`neurol-275`, checked by an AI acting as a specialist</sub>

**When to start an anticoagulant after a stroke caused by atrial fibrillation?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start within days / Delay about two weeks / Repeat scan before deciding
- *It depends on:* infarct size, bleeding on repeat CT, severity, kidney function, blood pressure, mechanical valve
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke
- *Documents:* [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline…](https://doi.org/10.1161/str.0000000000000513) (2026)
- <sub>`neurol-049`, checked by an AI acting as a specialist</sub>

**How low to set the long-term blood pressure goal after a stroke or brain bleed?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Standard goal reached over weeks / Stricter goal after a brain bleed / Looser goal when frail, dizzy or flow is limited
- *It depends on:* stroke or bleed type, severe artery narrowing, pressure drop on standing, age and frailty, kidney function, home readings
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ASA: secondary stroke prevention; AHA/ASA: spontaneous intracerebral hemorrhage
- <sub>`neurol-325`, draft</sub>

**Change the antiplatelet plan when a stroke happens on daily aspirin?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep aspirin and treat the cause / Switch to clopidogrel / Short two-drug course then one drug / Add asundexian
- *It depends on:* missed doses, stroke cause on new testing, intracranial narrowing, bleeding history, days since stroke, interacting drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ASA: secondary stroke prevention; FDA: asundexian label
- *Documents:* [Secondary Prevention of Ischemic Stroke: Updated Guidelines From AHA/ASA](https://www.aafp.org/pubs/afp/issues/2022/0100/p99.html) (2022); [FDA Approves Asundexian, First FXIa Inhibitor to Prevent Repeat Stroke](https://www.ajmc.com/view/fda-approves-asundexian-first-fxia-inhibitor-to-prevent-repeat-stroke) (2026)
- <sub>`neurol-276`, checked by an AI acting as a specialist</sub>

**What to change when a stroke happens on an anticoagulant for atrial fibrillation?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue the same drug and fix dose or adherence / Switch to another anticoagulant / Add an antiplatelet drug / Add appendage closure
- *It depends on:* missed doses, dose against kidney function and weight, drug interactions, carotid or small vessel cause, cancer, heart clot on echo
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: secondary stroke prevention; ACC/AHA/ACCP/HRS: atrial fibrillation
- *Documents:* [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024)
- *Also faced in:* [Cardiology](cardiology.md)
- <sub>`neurol-277`, checked by an AI acting as a specialist</sub>

**End hospital heart rhythm monitoring one day after a stroke, or keep it on?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop monitoring now / Keep it on until discharge / Swap to a wearable monitor and free the bed
- *It depends on:* cause already found, atrial fibrillation or pauses seen, hours of clean recording, heart disease, planned long-term monitor, beds with monitoring
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ASA: acute ischemic stroke care; AHA: hospital ECG monitoring
- <sub>`neurol-345`, draft</sub>

**Who acts when a home heart monitor reports atrial fibrillation weeks after a stroke?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Monitor clinic calls the patient the same day / Send to the stroke team inbox with a deadline / Send to the family doctor with direct confirmation
- *It depends on:* ordering doctor still involved, length of the episode, current antithrombotic, recent brain bleed, patient reached by phone, next visit date
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HRS: remote monitoring; AHA/ASA: secondary stroke prevention
- <sub>`neurol-347`, draft</sub>

**Which stroke patients get a nurse phone call first in the week after discharge?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Call within two days / Call within the week / Send a message and call only if no reply
- *It depends on:* went home alone, new anticoagulant, unfilled prescriptions, tests still pending, speech trouble, past missed visits
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ASA: stroke systems of care; AHRQ: post-discharge follow-up calls
- <sub>`neurol-348`, draft</sub>

</details>

<details>
<summary><b>Severe childhood epilepsy syndromes</b> (7)</summary>

**Send a Dravet gene test after a baby's first long or one-sided seizure with fever?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Send the gene test now / Wait for a second seizure / MRI and EEG first
- *It depends on:* age in months, seizure length and side, recent vaccine, other cause such as infection, development, repeat seizures with fever
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Dravet Syndrome Foundation: Dravet syndrome diagnosis and management
- *Documents:* [International consensus on diagnosis and management of Dravet syndrome](https://doi.org/10.1111/epi.17274) (2022)
- <sub>`neurol-278`, checked by an AI acting as a specialist</sub>

**Offer brain-dividing surgery (callosotomy) or a vagus nerve stimulator for uncontrolled drop attacks?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Callosotomy / Vagus nerve stimulator / Focal removal if one source is found / Another drug or diet first
- *It depends on:* injuries from falls, age, a lesion that could be removed, speech and thinking level, drugs and diets tried, family view of surgical risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AES/CNS: epilepsy surgery
- *Documents:* [American Epilepsy Society/Congress of Neurological Surgeons Epilepsy Surgery Clinical Practice…](https://doi.org/10.1177/15357597261465347) (2026)
- <sub>`neurol-279`, checked by an AI acting as a specialist</sub>

**Start a daily drug or only watch a child with self-limited focal (rolandic) epilepsy?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch with a rescue plan / Start a daily drug / Overnight sleep EEG first if learning slips
- *It depends on:* number of seizures, convulsions or only face twitching, daytime seizures, learning or speech change, typical EEG, family worry
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Epilepsy Foundation: self-limited epilepsy with centrotemporal spikes
- <sub>`neurol-280`, checked by an AI acting as a specialist</sub>

**Which diet therapy, if any, for a child under three whose seizures resist drugs?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Classic ketogenic diet / Modified Atkins or low glycemic diet / Surgery evaluation before diet / Another drug
- *It depends on:* age under two, metabolic disease that makes fat unsafe, glucose transporter defect, tube or bottle feeding, kidney stones or topiramate use, possible surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AES: infantile epilepsy treatment
- *Documents:* [American Epilepsy Society Clinical Practice Guideline: Infantile Epilepsy](https://doi.org/10.1177/15357597261433266) (2026)
- <sub>`neurol-281`, checked by an AI acting as a specialist</sub>

**Which drug to add when first drugs do not control Dravet syndrome?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fenfluramine with heart scans / Stiripentol with clobazam / Cannabidiol / Ketogenic diet
- *It depends on:* clobazam and valproate use, heart valve disease or lung pressure, appetite and weight, liver tests, sleepiness, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Dravet Syndrome Foundation: Dravet syndrome diagnosis and management; FDA: fenfluramine, stiripentol and cannabidiol labels
- *Documents:* [International consensus on diagnosis and management of Dravet syndrome](https://doi.org/10.1111/epi.17274) (2022); [Optimizing polytherapy management for Dravet syndrome in the United States: A National Expert…](https://doi.org/10.1002/epi4.70286) (2026)
- <sub>`neurol-282`, checked by an AI acting as a specialist</sub>

**Which first drug for childhood absence epilepsy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ethosuximide / Valproate / Lamotrigine
- *It depends on:* convulsions as well as absences, attention problems, sex and nearness to puberty, liver disease, weight concerns, EEG pattern
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN: new-onset epilepsy drug treatment
- *Documents:* [Practice guideline update summary: Efficacy and tolerability of the new antiepileptic drugs I:…](https://doi.org/10.1212/wnl.0000000000005755) (2018)
- <sub>`neurol-283`, checked by an AI acting as a specialist</sub>

**Which next drug for drop attacks in Lennox-Gastaut syndrome?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Clobazam / Rufinamide / Cannabidiol / Fenfluramine with heart scans
- *It depends on:* drugs already tried, short QT interval, liver tests with valproate, appetite and weight, sleepiness and secretions, heart valve disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: clobazam, rufinamide, cannabidiol and fenfluramine labels
- *Documents:* [Antiseizure medications for Lennox-Gastaut Syndrome: Comprehensive review and proposed…](https://doi.org/10.1016/j.yebeh.2024.110261) (2025)
- <sub>`neurol-284`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Silent brain infarct</b> (1)</summary>

**Start aspirin for an old silent brain infarct found by chance on a scan?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Treat vascular risk factors without aspirin / Look for atrial fibrillation and artery narrowing first / Start aspirin
- *It depends on:* infarct site and number, atrial fibrillation, neck or brain artery narrowing, microbleeds, blood pressure and diabetes, bleeding risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ASA: silent cerebrovascular disease
- <sub>`neurol-329`, draft</sub>

</details>

<details>
<summary><b>Spinal muscular atrophy</b> (5)</summary>

**Add apitegromab to nusinersen or risdiplam in a child or adult with spinal muscular atrophy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add apitegromab with bone health checks / Continue the current drug alone / Change the gene-targeted drug first
- *It depends on:* age two or older, current gene-targeted drug and time on it, motor function trend, bone density and past fractures, walking status, infusion access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: apitegromab label
- <sub>`neurol-285`, checked by an AI acting as a specialist</sub>

**Which drug for a teenager or adult with spinal muscular atrophy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Risdiplam by mouth / Nusinersen by spinal injection / Spinal-route gene therapy when label criteria are met / No drug with best supportive care
- *It depends on:* spine fusion or curve, walking or arm function, pregnancy or fatherhood plans, liver disease, travel for infusions, vector antibody level
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Cure SMA: treatment of spinal muscular atrophy; FDA: nusinersen, risdiplam and intrathecal onasemnogene labels
- *Documents:* [Spinal Muscular Atrophy Update in Best Practices: Recommendations for Treatment Considerations](https://doi.org/10.1212/cpj.0000000000200374) (2025); [2026 Year in Review: Month-by-Month in Neurology](https://www.neurologylive.com/view/2026-year-review-month-month-neurology) (2026)
- <sub>`neurol-286`, checked by an AI acting as a specialist</sub>

**Which treatment should an infant with spinal muscular atrophy found on newborn screening start?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Gene replacement therapy / Risdiplam or nusinersen as a bridge then gene therapy / Risdiplam alone / Nusinersen alone
- *It depends on:* SMN2 copy number, age in days, symptoms present, antibody titre to the viral vector, liver function, family preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Cure SMA: treatment of spinal muscular atrophy; FDA: onasemnogene abeparvovec label
- *Documents:* [Spinal Muscular Atrophy Update in Best Practices: Recommendations for Treatment Considerations](https://doi.org/10.1212/cpj.0000000000200374) (2025); [Onasemnogene abeparvovec gene therapy for treatment of patients with spinal muscular atrophy:…](https://doi.org/10.1177/22143602251391258) (2026)
- *Also faced in:* [Genetics and rare disease](genetics-and-rare-disease.md), [Pediatrics and newborn care](pediatrics-and-newborn-care.md)
- <sub>`neurol-067`, checked by an AI acting as a specialist</sub>

**Delay gene therapy for a cold or raised vector antibodies, and bridge with another drug meanwhile?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Bridge with risdiplam or nusinersen and retest / Short delay until well / Give now as planned / Change to a non-viral drug for good
- *It depends on:* SMN2 copy number, symptoms, antibody level and trend, fever or infection, liver tests and platelets, age and weight
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Cure SMA: treatment of spinal muscular atrophy; FDA: onasemnogene abeparvovec label
- *Documents:* [Onasemnogene abeparvovec gene therapy for treatment of patients with spinal muscular atrophy:…](https://doi.org/10.1177/22143602251391258) (2026)
- <sub>`neurol-287`, checked by an AI acting as a specialist</sub>

**Taper steroids after gene therapy when liver enzymes are still raised?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Continue current steroid dose / Raise dose and call liver specialist / Start a slow taper once enzymes are near normal
- *It depends on:* enzyme level and trend, bilirubin and clotting, weeks since infusion, body weight, vomited doses, platelets and urine
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: onasemnogene abeparvovec label; Cure SMA: treatment of spinal muscular atrophy
- *Documents:* [Onasemnogene abeparvovec gene therapy for treatment of patients with spinal muscular atrophy:…](https://doi.org/10.1177/22143602251391258) (2026)
- <sub>`neurol-288`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Status epilepticus</b> (6)</summary>

**Is a patient who stays confused after a convulsion still seizing on EEG?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat as ongoing seizure / Give a drug trial during EEG / Continue EEG and look for another cause
- *It depends on:* time since convulsion, EEG pattern, sedatives given, subtle twitching, response to benzodiazepine, prior EEG
- *AI:* ▲ informs. Today: authorized product, such as Ceribell Clarity
- *Guidance to check:* NCS: status epilepticus; ACNS: critical care EEG
- *Documents:* [510(k) K223504: Ceribell Status Epilepticus Monitor](https://www.accessdata.fda.gov/cdrh_docs/pdf22/K223504.pdf) (2023)
- <sub>`neurol-050`, checked by an AI acting as a specialist</sub>

**Treat periodic EEG discharges as seizures, or keep recording, in a confused patient?**

- *When:* Risk and prognosis · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Benzodiazepine or other drug trial during EEG / Add a non-sedating antiseizure drug / Continue EEG and treat the cause
- *It depends on:* discharge rate and pattern, twitching in time with discharges, acute brain injury, kidney failure or cefepime, unexplained drowsiness, response to a test dose
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACNS: critical care EEG; NCS: status epilepticus
- <sub>`neurol-289`, checked by an AI acting as a specialist</sub>

**Is seizure risk low enough to stop continuous EEG after a short recording without seizures?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Stop after a short clear recording / Record for a full day / Record longer in coma or while sedation is lowered
- *It depends on:* sharp waves or periodic discharges, past seizures, coma, sedation being lowered, acute brain injury, unexplained twitching
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACNS: critical care EEG
- <sub>`neurol-319`, draft</sub>

**Start immune treatment before results return in new refractory status with no cause found?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Steroid pulse, immune globulin or both now / Plasma exchange / Wait for infection results on antivirals / Interleukin blocker or rituximab when first treatment fails
- *It depends on:* days since onset, fever in the days before, infection tests so far, cancer or autoimmune disease, spinal fluid cells, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [International consensus recommendations for management of New Onset Refractory Status…](https://doi.org/10.1111/epi.17391) (2022)
- <sub>`neurol-290`, checked by an AI acting as a specialist</sub>

**Which second drug should follow when a benzodiazepine fails to stop a seizure?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Levetiracetam / Fosphenytoin / Valproate / Intubate and give anesthetic
- *It depends on:* current antiseizure drugs, liver or mitochondrial disease, pregnancy potential, heart block or low blood pressure, kidney function, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AES: convulsive status epilepticus; NCS: status epilepticus
- *Documents:* [Evidence-Based Guideline: Treatment of Convulsive Status Epilepticus in Children and Adults:…](https://doi.org/10.5698/1535-7597-16.1.48) (2016)
- <sub>`neurol-051`, checked by an AI acting as a specialist</sub>

**Which first benzodiazepine and route for a convulsion over five minutes with no vein access?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Midazolam into muscle / Nasal or buccal midazolam / Rectal diazepam / Bone needle or line, then intravenous lorazepam
- *It depends on:* age and weight, ambulance or hospital setting, rescue doses already given, breathing, time to get a line, drugs on hand
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AES: convulsive status epilepticus; NCS: status epilepticus
- *Documents:* [Evidence-Based Guideline: Treatment of Convulsive Status Epilepticus in Children and Adults:…](https://doi.org/10.5698/1535-7597-16.1.48) (2016)
- <sub>`neurol-291`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Stroke transfer</b> (1)</summary>

**Repeat the brain scan when a transferred stroke patient arrives, or go straight to the angiography suite?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Go straight to the angiography suite / Repeat a plain CT first / Repeat CT with vessel imaging / Do a quick CT inside the angiography suite
- *It depends on:* hours since the first scan, change in severity score, clot drug given before transfer, size of early damage, first images visible, angiography room ready
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: endovascular thrombectomy; SNIS: stroke transfer and workflow
- <sub>`neurol-336`, draft</sub>

</details>

<details>
<summary><b>Stroke unit complications</b> (9)</summary>

**Use compression sleeves, low-dose heparin or both in a stroke patient who cannot walk?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Intermittent compression sleeves / Low-dose heparin / Compression plus low-dose heparin
- *It depends on:* leg weakness, hemorrhagic change on CT, thrombolysis in the last day, kidney function, leg skin or artery disease, past clot
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke
- *Documents:* [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline…](https://doi.org/10.1161/str.0000000000000513) (2026); [Addressing Systemic Complications of Acute Stroke: A Scientific Statement From the American…](https://doi.org/10.1161/str.0000000000000477) (2025)
- <sub>`neurol-292`, checked by an AI acting as a specialist</sub>

**Is later epilepsy likely enough to keep a seizure drug going after a first-week stroke seizure?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Stop after a short course / Continue and review in clinic / No daily drug and a seizure action plan
- *It depends on:* seizure day and type, status epilepticus, stroke severity, damage to the brain surface, large artery cause, drug side effects and interactions
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke
- *Documents:* [Association of the Timing and Type of Acute Symptomatic Seizures With Poststroke Epilepsy and…](https://doi.org/10.1161/STROKEAHA.124.050045) (2025)
- <sub>`neurol-315`, draft</sub>

**Is pneumonia likely enough after this stroke to step up prevention and checks?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Usual ward care / Add mouth care, upright feeding and early swallow review / Add closer breathing and temperature checks with low threshold for a chest X-ray
- *It depends on:* age, severity score, swallowing trouble, atrial fibrillation, sex, oxygen need
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AHA: systemic complications of acute stroke
- *Documents:* [Addressing Systemic Complications of Acute Stroke: A Scientific Statement From the American…](https://doi.org/10.1161/str.0000000000000477) (2025)
- <sub>`neurol-343`, draft</sub>

**Try life support for a set period, or move to comfort care, after a devastating ischemic stroke?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Time-limited trial then review / Comfort-focused care / Full treatment without limits
- *It depends on:* prior directives, infarct size and site, age and earlier function, consciousness, certainty of prognosis, family understanding
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AHA/ASA: palliative and end-of-life care in stroke
- *Documents:* [Palliative and End-of-Life Care in Stroke: A Scientific Statement From the American Heart…](https://doi.org/10.1161/str.0000000000000479) (2025)
- <sub>`neurol-293`, checked by an AI acting as a specialist</sub>

**Which stroke patient gets the only free stroke unit bed tonight?**

- *When:* Choose treatment · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Give it to the newest or least stable patient / Move out the most stable patient to make room / Board one patient elsewhere with stroke nurse checks
- *It depends on:* hours since onset, clot treatment given, swallowing trouble, risk of brain swelling, need for heart monitoring, stroke skills on the other ward
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: stroke systems of care; Joint Commission: stroke center certification
- <sub>`neurol-344`, draft</sub>

**Control high glucose after stroke with an insulin infusion or a looser plan?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Injected insulin to a moderate target / Insulin infusion to a moderate target / Monitor without insulin
- *It depends on:* glucose trend, known diabetes, tube or oral feeding, ICU staffing, past low glucose, home diabetes drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke
- *Documents:* [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline…](https://doi.org/10.1161/str.0000000000000513) (2026)
- <sub>`neurol-294`, checked by an AI acting as a specialist</sub>

**Place a nasal feeding tube in the first days when swallowing fails after a stroke?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Nasal feeding tube within days / Modified diet with supervised meals / Fluids and repeat swallow test soon / Comfort feeding
- *It depends on:* swallow test result, alertness, expected recovery, nutrition before the stroke, aspiration signs, prior wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke; Canadian Stroke Best Practices: dysphagia
- *Documents:* [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline…](https://doi.org/10.1161/str.0000000000000513) (2026); [Addressing Systemic Complications of Acute Stroke: A Scientific Statement From the American…](https://doi.org/10.1161/str.0000000000000477) (2025)
- <sub>`neurol-295`, checked by an AI acting as a specialist</sub>

**Repeat a failed swallow screen tonight, or keep nothing by mouth until the therapist comes?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat the nurse screen once the patient is more awake / Keep nothing by mouth and book the therapist first thing / Call the on-call therapist or doctor tonight
- *It depends on:* alertness now, voice and cough, severity score, hours to the next therapist visit, essential tablets due, breathing rate
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ASA: dysphagia screening after stroke; ASHA: adult dysphagia
- <sub>`neurol-342`, draft</sub>

**Stop, delay or continue the antithrombotic when repeat CT shows bleeding into the infarct?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue unchanged / Pause and repeat CT in days / Switch to a single antiplatelet drug / Stop for weeks
- *It depends on:* petechial or large bleed, new symptoms, reason for the drug, mechanical valve or stent, infarct size, blood pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke
- *Documents:* [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline…](https://doi.org/10.1161/str.0000000000000513) (2026); [Addressing Systemic Complications of Acute Stroke: A Scientific Statement From the American…](https://doi.org/10.1161/str.0000000000000477) (2025)
- <sub>`neurol-296`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Subarachnoid hemorrhage</b> (4)</summary>

**Is falling sodium after an aneurysm bleed from salt loss or from water retention?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Salt and fluid replacement with or without fludrocortisone / Concentrated saline / Limit free water only while keeping blood volume normal
- *It depends on:* fluid balance and weight, urine volume and sodium, blood pressure, vessel spasm risk, rate of sodium fall, alertness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: aneurysmal subarachnoid hemorrhage; NCS: aneurysmal subarachnoid hemorrhage
- *Documents:* [2023 Guideline for the Management of Patients With Aneurysmal Subarachnoid Hemorrhage: A…](https://doi.org/10.1161/str.0000000000000436) (2023)
- <sub>`neurol-297`, checked by an AI acting as a specialist</sub>

**Give a preventive seizure drug after an aneurysm bleed, and for how long?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No drug / Short course around aneurysm repair / Longer course
- *It depends on:* seizure at onset, aneurysm secured, blood or clot in brain tissue, planned open surgery, alertness and EEG, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCS: seizure prophylaxis in subarachnoid hemorrhage; AHA/ASA: aneurysmal subarachnoid hemorrhage
- *Documents:* [Guidelines for Seizure Prophylaxis in Patients with Aneurysmal Subarachnoid Hemorrhage: A…](https://doi.org/10.1007/s12028-026-02614-z) (2026)
- <sub>`neurol-298`, checked by an AI acting as a specialist</sub>

**Continue nimodipine when it drops the blood pressure after an aneurysm bleed?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Split into smaller more frequent doses / Continue with a vasopressor / Pause then restart / Stop
- *It depends on:* size of pressure drop, aneurysm secured, vessel narrowing signs, vasopressor need, fluid balance, days since bleed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: aneurysmal subarachnoid hemorrhage
- *Documents:* [2023 Guideline for the Management of Patients With Aneurysmal Subarachnoid Hemorrhage: A…](https://doi.org/10.1161/str.0000000000000436) (2023)
- <sub>`neurol-299`, checked by an AI acting as a specialist</sub>

**Treat new drowsiness days after aneurysm rupture as delayed brain ischemia?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Raise blood pressure and get vessel imaging / CT for hydrocephalus or rebleed first / Angiography for vessel treatment
- *It depends on:* days since bleed, transcranial Doppler velocities, CT angiogram or perfusion, sodium and fever, hydrocephalus on CT, aneurysm secured
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: aneurysmal subarachnoid hemorrhage; NCS: aneurysmal subarachnoid hemorrhage
- *Documents:* [2023 Guideline for the Management of Patients With Aneurysmal Subarachnoid Hemorrhage: A…](https://doi.org/10.1161/str.0000000000000436) (2023)
- <sub>`neurol-068`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Tourette syndrome and tics</b> (3)</summary>

**Are sudden, complex tics in a teenager functional rather than Tourette syndrome?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* explain functional tics and start psychological therapy / treat as Tourette syndrome / treat both together / test for drug or immune causes
- *It depends on:* speed and age of onset, simple tics in early childhood, videos of tics watched, anxiety or recent stress, urge and ability to suppress, self-injury
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Tourette Association of America: functional tic-like behaviors
- <sub>`neurol-300`, checked by an AI acting as a specialist</sub>

**Treat tics now, or teach and watch?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* teach, inform school and watch / behavioral tic therapy / start a medicine
- *It depends on:* pain or injury, distress and bullying, school problems, attention or obsessive symptoms, age, access to behavior therapy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN: treatment of tics in Tourette syndrome
- *Documents:* [Practice guideline recommendations summary: Treatment of tics in people with Tourette syndrome…](https://doi.org/10.1212/wnl.0000000000007466) (2019)
- *Also faced in:* [Psychiatry and addiction](psychiatry-and-addiction.md)
- <sub>`neurol-301`, checked by an AI acting as a specialist</sub>

**Which medicine for bothersome tics when behavior therapy is not enough?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* guanfacine or clonidine / topiramate / antipsychotic such as aripiprazole / botulinum toxin for a single tic
- *It depends on:* attention deficit symptoms, blood pressure and sleepiness, weight and glucose, kidney stones, pregnancy potential, one tic or many
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN: treatment of tics in Tourette syndrome; FDA: aripiprazole label
- *Documents:* [Practice guideline recommendations summary: Treatment of tics in people with Tourette syndrome…](https://doi.org/10.1212/wnl.0000000000007466) (2019)
- <sub>`neurol-302`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Transient global amnesia</b> (1)</summary>

**Is sudden memory loss with repeated questions a harmless spell, a stroke or a seizure?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Watch until clear, then reassure / Diffusion MRI, repeated in days if normal / EEG when spells are short or repeated / Treat as stroke now
- *It depends on:* witness account, length of spell, any other focal sign, short spells or spells on waking, head injury or drug use, vascular risk factors
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Diagnostic Yield of Diffusion-Weighted Brain Magnetic Resonance Imaging in Patients with…](https://doi.org/10.3348/kjr.2020.1462) (2021)
- <sub>`neurol-323`, draft</sub>

</details>

<details>
<summary><b>Transient ischemic attack</b> (5)</summary>

**Get an MRI soon after a transient attack when the first CT is normal?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Diffusion MRI within a day / Outpatient MRI in days / No MRI and treat on clinical grounds
- *It depends on:* hours since symptoms, symptom type and duration, CT angiogram result, atrial fibrillation, pacemaker or MRI barrier, effect on treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACEP: suspected transient ischemic attack; AHA/ASA: secondary stroke prevention
- *Documents:* [Diagnosis, Workup, Risk Reduction of Transient Ischemic Attack in the Emergency Department…](https://doi.org/10.1161/str.0000000000000418) (2023); [Secondary Prevention of Ischemic Stroke: Updated Guidelines From AHA/ASA](https://www.aafp.org/pubs/afp/issues/2022/0100/p99.html) (2022)
- <sub>`neurol-303`, checked by an AI acting as a specialist</sub>

**Run a clopidogrel gene test before choosing the second antiplatelet drug?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Start clopidogrel without testing / Test and change if poor activator / Start ticagrelor without testing
- *It depends on:* ancestry, hours since onset, test turnaround, bleeding history, interacting drugs, intracranial narrowing
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: clopidogrel label; AHA/ASA: secondary stroke prevention
- <sub>`neurol-304`, checked by an AI acting as a specialist</sub>

**Are brief limb-shaking spells from poor blood flow or from seizures?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Urgent vessel imaging and avoid low blood pressure / EEG and antiseizure drug / Vessel imaging and EEG together
- *It depends on:* spells on standing, neck artery narrowing, march or loss of awareness, blood pressure drugs, EEG, length of spell
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: secondary stroke prevention
- <sub>`neurol-305`, checked by an AI acting as a specialist</sub>

**Use two antiplatelet drugs rather than one after a high-risk attack or minor stroke?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Aspirin plus clopidogrel short course / Aspirin plus ticagrelor short course / Single antiplatelet / Two-drug course plus asundexian
- *It depends on:* hours since onset, risk score, artery narrowing, bleeding history, atrial fibrillation, clopidogrel gene result
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke; FDA: asundexian label
- *Documents:* [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline…](https://doi.org/10.1161/str.0000000000000513) (2026); [FDA Approves Asundexian, First FXIa Inhibitor to Prevent Repeat Stroke](https://www.ajmc.com/view/fda-approves-asundexian-first-fxia-inhibitor-to-prevent-repeat-stroke) (2026)
- <sub>`neurol-053`, checked by an AI acting as a specialist</sub>

**Stop the second antiplatelet drug after about three weeks, or continue longer?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop at about three weeks / Continue to three months / Stop early for bleeding
- *It depends on:* severe intracranial narrowing, neck artery stent, bleeding history, age, which drug pair, new attack on treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ASA: secondary stroke prevention
- *Documents:* [Secondary Prevention of Ischemic Stroke: Updated Guidelines From AHA/ASA](https://www.aafp.org/pubs/afp/issues/2022/0100/p99.html) (2022)
- <sub>`neurol-306`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Trigeminal neuralgia</b> (1)</summary>

**Which first drug for trigeminal neuralgia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Carbamazepine / Oxcarbazepine / Lamotrigine or gabapentin / Early surgery referral when drugs are not tolerated
- *It depends on:* age and falls, sodium level, gene test result in Asian ancestry, interacting drugs or anticoagulant, heart block, numbness or multiple sclerosis
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN: trigeminal neuralgia diagnosis and treatment; FDA: carbamazepine label
- <sub>`neurol-307`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Video EEG monitoring stay</b> (2)</summary>

**How fast to lower seizure drugs during a planned video EEG stay?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Lower quickly from the first day / Lower step by step each day / Keep the doses and wait or use sleep loss
- *It depends on:* usual seizure frequency, past status epilepticus, convulsion history, drug type, nights booked, overnight watcher present
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AES: epilepsy monitoring units; NAEC: epilepsy center standards
- *Documents:* [Minimum standards for inpatient long-term video-EEG monitoring: A clinical practice guideline…](https://doi.org/10.1016/j.clinph.2021.07.016) (2022)
- <sub>`neurol-352`, draft</sub>

**Send home the day seizure drugs restart after a video EEG stay, or keep another night?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Send home today with a rescue drug / Keep one more night on full doses / Give a loading dose and observe for some hours
- *It depends on:* hours since the last convulsion, doses back to full, drug that needs slow rebuilding, rescue drug in hand, adult at home, travel distance
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AES: epilepsy monitoring units
- <sub>`neurol-353`, draft</sub>

</details>

<details>
<summary><b>White matter and neurocutaneous disease</b> (2)</summary>

**Which step for unexplained white matter spots on an adult's brain MRI?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* treat vascular risks and no more scans / repeat MRI after an interval / refer for spinal fluid or gene testing / no action
- *It depends on:* age, blood pressure, diabetes and smoking, migraine, spot shape and site, stepwise cognitive or walking decline, family history of early stroke or dementia
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ASA: silent cerebrovascular disease
- <sub>`neurol-308`, checked by an AI acting as a specialist</sub>

**Continue trofinetide in Rett syndrome when diarrhea or weight loss appears?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop laxatives and treat diarrhea at the same dose / lower or pause the dose / stop for good
- *It depends on:* weight trend, dehydration, laxative use, kidney function, change in communication or hand use, family goals
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: trofinetide label
- <sub>`neurol-310`, checked by an AI acting as a specialist</sub>

</details>

## Documents behind this page

256 of 368 decisions name a document. When one of these changes, the decisions that use it need another look.

<details>
<summary>See all 146 documents</summary>

| Document | From | Decisions | How far AI read it |
| :--- | :--- | ---: | :--- |
| [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline From the American Heart Association/American Stroke Association](https://doi.org/10.1161/str.0000000000000513) (2026) | AHA/ASA | 33 | AI read the summary |
| [2026 Guideline for the Management of Spontaneous Intracerebral Hemorrhage: A Guideline From the American Heart Association/American Stroke Association](https://doi.org/10.1161/str.0000000000000541) (2026) | AHA/ASA | 9 | AI read the summary |
| [Secondary Prevention of Ischemic Stroke: Updated Guidelines From AHA/ASA](https://www.aafp.org/pubs/afp/issues/2022/0100/p99.html) (2022) | AHA/ASA, summarized by American Family Physician | 8 | AI saw it only in search results |
| [Pharmacologic Treatment for Migraine Prevention in Adults Practice Guideline Recommendations: Report of the AAN Guidelines Subcommittee and the American Headache Society](https://doi.org/10.1212/wnl.0000000000214881) (2026) | AAN/AHS | 7 | AI read the summary |
| [Practice guideline recommendations summary: Disease-modifying therapies for adults with multiple sclerosis: Report of the Guideline Development, Dissemination, and Implementation Subcommittee of the American Academy of Neurology](https://doi.org/10.1212/wnl.0000000000005347) (2018) | AAN | 7 | AI read the summary |
| [European Academy of Neurology (EAN) guideline on the management of amyotrophic lateral sclerosis in collaboration with European Reference Network for Neuromuscular Diseases (ERN EURO-NMD)](https://doi.org/10.1111/ene.16264) (2024) | EAN | 6 | AI opened the full text |
| [European Academy of Neurology/Peripheral Nerve Society Guideline on diagnosis and treatment of Guillain-Barré syndrome](https://doi.org/10.1111/ene.16073) (2023) | EAN/Peripheral Nerve Society | 6 | AI read the summary |
| [Lecanemab: Appropriate Use Recommendations](https://doi.org/10.14283/jpad.2023.30) (2023) | AD and Related Disorders Therapeutic Workgroup | 6 | AI read the summary |
| [Autoimmune encephalitis: proposed best practice recommendations for diagnosis and acute management](https://doi.org/10.1136/jnnp-2020-325300) (2021) | Autoimmune Encephalitis Alliance Clinicians Network | 5 | AI opened the full text |
| [Diagnosis and Management of Cerebral Venous Thrombosis: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/str.0000000000000456) (2024) | AHA | 5 | AI read the summary |
| [Donanemab: Appropriate use recommendations](https://doi.org/10.1016/j.tjpad.2025.100150) (2025) | AD and Related Disorders Therapeutic Workgroup | 5 | AI read the summary |
| [Pediatric and Adult Brain Death/Death by Neurologic Criteria Consensus Guideline](https://doi.org/10.1212/wnl.0000000000207740) (2023) | AAN/AAP/CNS/SCCM | 5 | AI read the summary |
| [Update on the diagnosis and treatment of neuromyelitis optica spectrum disorders (NMOSD) - revised recommendations of the Neuromyelitis Optica Study Group (NEMOS). Part II: Attack therapy and long-term management](https://doi.org/10.1007/s00415-023-11910-z) (2024) | NEMOS | 5 | AI opened the full text |
| [Addressing Systemic Complications of Acute Stroke: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/str.0000000000000477) (2025) | AHA | 4 | AI read the summary |
| [Alzheimer's Association clinical practice guideline for the Diagnostic Evaluation, Testing, Counseling, and Disclosure of Suspected Alzheimer's Disease and Related Disorders (DETeCD-ADRD): Executive summary of recommendations for primary care](https://doi.org/10.1002/alz.14333) (2025) | Alzheimer's Association | 4 | AI opened the full text |
| [American Epilepsy Society Clinical Practice Guideline: Infantile Epilepsy](https://doi.org/10.1177/15357597261433266) (2026) | AES | 4 | AI opened the full text |
| [Comprehensive Care Goals in Myasthenia Gravis: Expert Consensus Recommendations Using the RAND/UCLA Appropriateness Method](https://doi.org/10.1212/cpj.0000000000200644) (2026) | International expert panel | 4 | AI opened the full text |
| [Diagnosis, treatment and monitoring of idiopathic intracranial hypertension: Consensus recommendations of the Austrian IIH network (AN4IH)](https://doi.org/10.1177/03331024251391374) (2025) | Austrian network | 4 | AI read the summary |
| [European Academy of Neurology/Peripheral Nerve Society guideline on diagnosis and treatment of chronic inflammatory demyelinating polyradiculoneuropathy: Report of a joint Task Force-Second revision](https://doi.org/10.1111/ene.14959) (2021) | EAN/PNS | 4 | AI read the summary |
| [Guidelines for Neuroprognostication in Comatose Adult Survivors of Cardiac Arrest](https://doi.org/10.1007/s12028-023-01688-3) (2023) | NCS | 4 | AI opened the full text |
| [Guidelines on the Use of Therapeutic Apheresis in Clinical Practice - Evidence-Based Approach from the Writing Committee of the American Society for Apheresis: The Ninth Special Issue](https://doi.org/10.1002/jca.22043) (2023) | ASFA | 4 | AI read the summary |
| [International Consensus Guidance for Management of Myasthenia Gravis: 2020 Update](https://doi.org/10.1212/wnl.0000000000011124) (2021) | MGFA task force | 4 | AI opened the full text |
| [LEQEMBI (lecanemab-irmb) prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=9d1ff786-e577-410a-a273-c4d7d0e4e975) (2026) | FDA (DailyMed) | 4 | AI saw it only in search results |
| [Practice parameter update: the care of the patient with amyotrophic lateral sclerosis: drug, nutritional, and respiratory therapies (an evidence-based review): report of the Quality Standards Subcommittee of the American Academy of Neurology](https://doi.org/10.1212/wnl.0b013e3181bc0141) (2009) | AAN | 4 | AI read the summary |
| [The 2023 American Academy of Neurology, American Academy of Pediatrics, Child Neurology Society, and Society of Critical Care Medicine Pediatric and Adult Brain Death/Death by Neurologic Criteria Determination Consensus Guidelines: What the Critical Care Team Needs to Know](https://doi.org/10.1097/ccm.0000000000006099) (2024) | SCCM | 4 | AI read the summary |
| [Treatment and Outcomes of Cervical Artery Dissection in Adults: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/str.0000000000000457) (2024) | AHA | 4 | AI read the summary |
| [2023 Guideline for the Management of Patients With Aneurysmal Subarachnoid Hemorrhage: A Guideline From the American Heart Association/American Stroke Association](https://doi.org/10.1161/str.0000000000000436) (2023) | AHA/ASA | 3 | AI read the summary |
| [American Epilepsy Society/Congress of Neurological Surgeons Epilepsy Surgery Clinical Practice Guideline](https://doi.org/10.1177/15357597261465347) (2026) | AES/CNS (neurosurgeons) | 3 | AI opened the full text |
| [Diagnosis and management of cerebral amyloid angiopathy: a scientific statement from the International CAA Association and the World Stroke Organization](https://doi.org/10.1177/17474930251365861) (2025) | International CAA Association and World Stroke Organization | 3 | AI read the summary |
| [Evidence-Based Guideline: Treatment of Convulsive Status Epilepticus in Children and Adults: Report of the Guideline Committee of the American Epilepsy Society](https://doi.org/10.5698/1535-7597-16.1.48) (2016) | AES | 3 | AI read the summary |
| [FDA Approves Asundexian, First FXIa Inhibitor to Prevent Repeat Stroke](https://www.ajmc.com/view/fda-approves-asundexian-first-fxia-inhibitor-to-prevent-repeat-stroke) (2026) | FDA (seen in trade news) | 3 | AI saw it only in search results |
| [Guidelines for reasonable and appropriate care in the emergency department 3 (GRACE-3): Acute dizziness and vertigo in the emergency department](https://doi.org/10.1111/acem.14728) (2023) | SAEM | 3 | AI read the summary |
| [Identifying Best Practices to Improve Evaluation and Management of In-Hospital Stroke: A Scientific Statement From the American Heart Association.](https://doi.org/10.1161/STR.0000000000000402) (2022) | AHA | 3 | AI read the summary |
| [Idiopathic intracranial hypertension: consensus guidelines on management](https://doi.org/10.1136/jnnp-2017-317440) (2018) | UK consensus group | 3 | AI read the summary |
| [International Parkinson and movement disorder society evidence-based medicine review: Update on treatments for the motor symptoms of Parkinson's disease](https://doi.org/10.1002/mds.27372) (2018) | Movement Disorder Society | 3 | AI read the summary |
| [Management of Functional Seizures Practice Guideline Executive Summary: Report of the AAN Guidelines Subcommittee](https://doi.org/10.1212/wnl.0000000000214466) (2026) | AAN | 3 | AI read the summary |
| [Multidisciplinary consensus guideline for the diagnosis and management of spontaneous intracranial hypotension](https://doi.org/10.1136/jnnp-2023-331166) (2023) | UK multidisciplinary group | 3 | AI opened the full text |
| [Onasemnogene abeparvovec gene therapy for treatment of patients with spinal muscular atrophy: Updated real-world practical considerations](https://doi.org/10.1177/22143602251391258) (2026) | International expert panel | 3 | AI opened the full text |
| [Part 11: Post-Cardiac Arrest Care: 2025 American Heart Association Guidelines for Cardiopulmonary Resuscitation and Emergency Cardiovascular Care](https://doi.org/10.1161/cir.0000000000001375) (2025) | AHA | 3 | AI read the summary |
| [Teratogenesis, Perinatal, and Neurodevelopmental Outcomes After In Utero Exposure to Antiseizure Medication: Practice Guideline From the AAN, AES, and SMFM](https://doi.org/10.1212/wnl.0000000000209279) (2024) | AAN/AES/SMFM | 3 | AI read the summary |
| [The American Headache Society Cluster Guidelines](https://doi.org/10.1111/head.12867) (2016) | AHS | 3 | AI saw it only in search results |
| [Treatment of Antithrombotic-Associated Intracranial Hemorrhage in Adults: A Focused Guideline Update from the Neurocritical Care Society and the Society of Critical Care Medicine](https://doi.org/10.1007/s12028-026-02601-4) (2026) | Neurocritical Care Society and SCCM | 3 | AI opened the full text |
| [Update on treatments for nonmotor symptoms of Parkinson's disease-an evidence-based medicine review](https://doi.org/10.1002/mds.27602) (2019) | Movement Disorder Society | 3 | AI read the summary |
| [Updated Diagnostic Criteria for Paraneoplastic Neurologic Syndromes](https://doi.org/10.1212/nxi.0000000000001014) (2021) | PNS-Care panel | 3 | AI read the summary |
| [ACR Appropriateness Criteria® Myelopathy: 2026 Update](https://doi.org/10.1016/j.jacr.2026.06.003) (2026) | ACR | 2 | AI read the summary |
| [AUSTEDO XR and AUSTEDO (deutetrabenazine) prescribing information](https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/208082s018,216354s008lbl.pdf) (2025) | FDA | 2 | AI saw it only in search results |
| [Alzheimer's Association Clinical Practice Guideline on the use of blood-based biomarkers in the diagnostic workup of suspected Alzheimer's disease within specialized care settings](https://doi.org/10.1002/alz.70535) (2025) | Alzheimer's Association | 2 | AI read the summary |
| [Canadian Stroke Best Practice Recommendations: Endovascular Thrombectomy for Acute Ischemic Stroke, Interim Update 2025](https://doi.org/10.1017/cjn.2025.10444) (2025) | Canadian Stroke Best Practices | 2 | AI read the summary |
| [Centers for Disease Control and Prevention Guideline on the Diagnosis and Management of Mild Traumatic Brain Injury Among Children](https://doi.org/10.1001/jamapediatrics.2018.2853) (2018) | CDC | 2 | AI saw it only in search results |
| [Clinical Policy: Critical Issues in the Management of Adult Patients Presenting to the Emergency Department With Seizures: Approved by the ACEP Board of Directors, April 17, 2024](https://doi.org/10.1016/j.annemergmed.2024.02.018) (2024) | ACEP | 2 | AI saw it only in search results |
| [Diagnosis of multiple sclerosis: 2024 revisions of the McDonald criteria](https://doi.org/10.1016/s1474-4422%2825%2900270-4) (2025) | McDonald criteria panel | 2 | AI read the summary |
| [Diagnosis of myelin oligodendrocyte glycoprotein antibody-associated disease: International MOGAD Panel proposed criteria](https://doi.org/10.1016/s1474-4422%2822%2900431-8) (2023) | International MOGAD Panel | 2 | AI read the summary |
| [EANM practice guideline/SNMMI procedure standard for dopaminergic imaging in Parkinsonian syndromes 1.0](https://doi.org/10.1007/s00259-020-04817-8) (2020) | EANM/SNMMI | 2 | AI read the summary |
| [Evidence-based consensus guidelines for ALS genetic testing and counseling](https://doi.org/10.1002/acn3.51895) (2023) | ALS genetics guideline group | 2 | AI read the summary |
| [Evidence-based guideline: Management of an unprovoked first seizure in adults: Report of the Guideline Development Subcommittee of the American Academy of Neurology and the American Epilepsy Society](https://doi.org/10.1212/wnl.0000000000001487) (2015) | AAN/AES | 2 | AI read the summary |
| [Evidence-based guideline: clinical evaluation and treatment of transverse myelitis: report of the Therapeutics and Technology Assessment Subcommittee of the American Academy of Neurology](https://doi.org/10.1212/wnl.0b013e31823dc535) (2011) | AAN | 2 | AI read the summary |
| [INGREZZA (valbenazine) prescribing information](https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/209241s029lbl.pdf) (2025) | FDA | 2 | AI saw it only in search results |
| [International Consensus Recommendations for the Treatment of Pediatric NMDAR Antibody Encephalitis](https://doi.org/10.1212/nxi.0000000000001052) (2021) | International panel | 2 | AI opened the full text |
| [International consensus on diagnosis and management of Dravet syndrome](https://doi.org/10.1111/epi.17274) (2022) | Dravet Syndrome Foundation panel | 2 | AI read the summary |
| [Minimum standards for inpatient long-term video-EEG monitoring: A clinical practice guideline of the international league against epilepsy and international federation of clinical neurophysiology](https://doi.org/10.1016/j.clinph.2021.07.016) (2022) | ILAE/IFCN | 2 | AI read the summary |
| [Practice guideline recommendations summary: Treatment of tics in people with Tourette syndrome and chronic tic disorders](https://doi.org/10.1212/wnl.0000000000007466) (2019) | AAN | 2 | AI read the summary |
| [Practice guideline update summary: Efficacy and tolerability of the new antiepileptic drugs I: Treatment of new-onset epilepsy: Report of the Guideline Development, Dissemination, and Implementation Subcommittee of the American Academy of Neurology and the American Epilepsy Society](https://doi.org/10.1212/wnl.0000000000005755) (2018) | AAN/AES | 2 | AI read the summary |
| [Prevention of Episodic Migraine Headache Using Pharmacologic Treatments in Outpatient Settings: A Clinical Guideline From the American College of Physicians](https://doi.org/10.7326/annals-24-01052) (2025) | ACP | 2 | AI read the summary |
| [Spinal Muscular Atrophy Update in Best Practices: Recommendations for Treatment Considerations](https://doi.org/10.1212/cpj.0000000000200374) (2025) | Cure SMA working group | 2 | AI opened the full text |
| [The management of encephalitis: clinical practice guidelines by the Infectious Diseases Society of America](https://doi.org/10.1086/589747) (2008) | IDSA | 2 | AI read the summary |
| [The recommendations of a consensus panel for the screening, diagnosis, and treatment of neurogenic orthostatic hypotension and associated supine hypertension](https://doi.org/10.1007/s00415-016-8375-x) (2017) | American Autonomic Society and National Parkinson Foundation panel | 2 | AI opened the full text |
| [Update on Medical Treatments for Essential Tremor: An International Parkinson and Movement Disorder Society Evidence-Based Medicine Review](https://doi.org/10.1002/mds.70184) (2026) | Movement Disorder Society | 2 | AI read the summary |
| [Update on Treatments for Parkinson's Disease Motor Fluctuations - An International Parkinson and Movement Disorder Society Evidence-Based Medicine Review](https://doi.org/10.1002/mds.30162) (2025) | Movement Disorder Society | 2 | AI read the summary |
| [Updated Canadian Headache Society Migraine Prevention Guideline with Systematic Review and Meta-analysis](https://doi.org/10.1017/cjn.2024.285) (2025) | Canadian Headache Society | 2 | AI read the summary |
| [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1161/cir.0000000000001193) (2024) | ACC/AHA/ACCP/HRS | 1 | AI opened the full text |
| [2026 Year in Review: Month-by-Month in Neurology](https://www.neurologylive.com/view/2026-year-review-month-month-neurology) (2026) | NeurologyLive (news) | 1 | AI saw it only in search results |
| [510(k) K223504: Ceribell Status Epilepticus Monitor](https://www.accessdata.fda.gov/cdrh_docs/pdf22/K223504.pdf) (2023) | FDA | 1 | AI saw it only in search results |
| [A clinical approach to diagnosis of autoimmune encephalitis](https://doi.org/10.1016/s1474-4422%2815%2900401-9) (2016) | Graus et al. | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Cerebrovascular Disease-Child](https://doi.org/10.1016/j.jacr.2020.01.036) (2020) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Dementia: 2024 Update](https://doi.org/10.1016/j.jacr.2025.02.031) (2025) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Dizziness and Ataxia: 2023 Update](https://doi.org/10.1016/j.jacr.2024.02.018) (2024) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Headache: 2022 Update](https://doi.org/10.1016/j.jacr.2023.02.018) (2023) | ACR | 1 | AI read the summary |
| [Absolute risk and predictors of the growth of acute spontaneous intracerebral haemorrhage: a systematic review and meta-analysis of individual patient data.](https://doi.org/10.1016/S1474-4422%2818%2930253-9) (2018) | Individual patient data collaboration | 1 | AI read the summary |
| [Acute flaccid myelitis: cause, diagnosis, and management](https://doi.org/10.1016/s0140-6736%2820%2932723-9) (2021) | Murphy et al. | 1 | AI read the summary |
| [Antiseizure Medication Withdrawal in Seizure-Free Patients: Practice Advisory Update Summary: Report of the AAN Guideline Subcommittee](https://doi.org/10.1212/wnl.0000000000012944) (2021) | AAN | 1 | AI read the summary |
| [Antiseizure medications for Lennox-Gastaut Syndrome: Comprehensive review and proposed consensus treatment algorithm](https://doi.org/10.1016/j.yebeh.2024.110261) (2025) | US expert panel | 1 | AI read the summary |
| [Association of the Timing and Type of Acute Symptomatic Seizures With Poststroke Epilepsy and Mortality.](https://doi.org/10.1161/STROKEAHA.124.050045) (2025) | Multicenter stroke seizure cohort | 1 | AI read the summary |
| [Autologous Hematopoietic Stem Cell Transplant in Multiple Sclerosis: Recommendations of the National Multiple Sclerosis Society](https://doi.org/10.1001/jamaneurol.2020.4025) (2021) | National MS Society | 1 | AI read the summary |
| [Barriers to the implementation of epilepsy genetic testing and counseling guidelines](https://doi.org/10.1002/epi4.70125) (2025) | NSGC/AES | 1 | AI read the summary |
| [CJD Diagnostic Criteria](https://www.cdc.gov/creutzfeldt-jakob/hcp/clinical-overview/diagnosis.html) | CDC | 1 | AI saw it only in search results |
| [Calcitonin gene-related peptide-targeting therapies are a first-line option for the prevention of migraine: An American Headache Society position statement update](https://doi.org/10.1111/head.14692) (2024) | AHS | 1 | AI read the summary |
| [Canadian Cardiovascular Society Position Statement on Postural Orthostatic Tachycardia Syndrome (POTS) and Related Disorders of Chronic Orthostatic Intolerance](https://doi.org/10.1016/j.cjca.2019.12.024) (2020) | CCS | 1 | AI read the summary |
| [Cerebral Amyloid Angiopathy Imaging Markers, Radiological Boston Criteria, and Thrombolysis Outcomes in Ischemic Stroke](https://doi.org/10.1161/strokeaha.125.054654) (2026) | AcT trial analysis | 1 | AI read the summary |
| [Characteristics of Spontaneous Spinal Cord Infarction and Proposed Diagnostic Criteria](https://doi.org/10.1001/jamaneurol.2018.2734) (2019) | Zalewski et al. (Mayo Clinic) | 1 | AI read the summary |
| [Classification and Management of Ischemic Stroke in Patients With Active Cancer: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/str.0000000000000517) (2026) | AHA | 1 | AI read the summary |
| [Clinical Policy: Critical Issues in the Evaluation and Management of Adult Patients Presenting to the Emergency Department With Acute Headache](https://doi.org/10.1016/j.annemergmed.2019.07.009) (2019) | ACEP | 1 | AI saw it only in search results |
| [Clinical Risk Score for Persistent Postconcussion Symptoms Among Children With Acute Concussion in the ED.](https://doi.org/10.1001/jama.2016.1203) (2016) | Pediatric Emergency Research Canada | 1 | AI read the summary |
| [Clinical management guidelines for Friedreich ataxia: best practice in rare diseases](https://doi.org/10.1186/s13023-022-02568-3) (2022) | International expert panel | 1 | AI read the summary |
| [Comparison of Integrated Outpatient Palliative Care With Standard Care in Patients With Parkinson Disease and Related Disorders: A Randomized Clinical Trial.](https://doi.org/10.1001/jamaneurol.2019.4992) (2020) | Parkinson palliative care trial | 1 | AI read the summary |
| [Consensus Definitions of Disease Activity and Clinical Outcomes in Patients With Chronic Inflammatory Demyelinating Polyradiculoneuropathy](https://doi.org/10.1212/wnl.0000000000218159) (2026) | GBS\|CIDP Foundation International | 1 | AI read the summary |
| [Consensus recommendations and considerations for the delivery and monitoring of gene therapy in patients with Duchenne muscular dystrophy](https://doi.org/10.1016/j.nmd.2025.106208) (2025) | MDA/PPMD | 1 | AI read the summary |
| [Creating Virtual Stroke Networks: Current and Future Role of Artificial Intelligence, Mobile Imaging Applications, and Telehealth in Triage and Treatment of Acute Ischemic Stroke: A Scientific Statement From the American Heart Association: The American Academy of Neurology affirms the value of this statement as an educational tool for neurologists](https://doi.org/10.1161/str.0000000000000511) (2026) | AHA | 1 | AI read the summary |
| [Diagnosis and management of Duchenne muscular dystrophy, part 1: diagnosis, and neuromuscular, rehabilitation, endocrine, and gastrointestinal and nutritional management](https://doi.org/10.1016/s1474-4422%2818%2930024-3) (2018) | DMD Care Considerations Working Group | 1 | AI read the summary |
| [Diagnosis and management of dementia with Lewy bodies: Fourth consensus report of the DLB Consortium](https://doi.org/10.1212/wnl.0000000000004058) (2017) | DLB Consortium | 1 | AI read the summary |
| [Diagnosis and treatment of hereditary transthyretin amyloidosis with polyneuropathy in the United States: Recommendations from a panel of experts](https://doi.org/10.1002/mus.28026) (2024) | US expert panel | 1 | AI read the summary |
| [Diagnosis, Workup, Risk Reduction of Transient Ischemic Attack in the Emergency Department Setting: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/str.0000000000000418) (2023) | AHA | 1 | AI read the summary |
| [Diagnostic Yield of Diffusion-Weighted Brain Magnetic Resonance Imaging in Patients with Transient Global Amnesia: A Systematic Review and Meta-Analysis.](https://doi.org/10.3348/kjr.2020.1462) (2021) | Imaging meta-analysis | 1 | AI read the summary |
| [Dopaminergic Therapy for Motor Symptoms in Early Parkinson Disease Practice Guideline Summary: A Report of the AAN Guideline Subcommittee](https://doi.org/10.1212/wnl.0000000000012868) (2021) | AAN | 1 | AI read the summary |
| [Drug News and FDA Alerts](https://aesnet.org/clinical-care/treatments/fda-news-and-alerts) (2026) | AES | 1 | AI saw it only in search results |
| [ECTRIMS/EAN consensus on vaccination in people with multiple sclerosis: Improving immunization strategies in the era of highly active immunotherapeutic drugs](https://doi.org/10.1177/13524585231168043) (2023) | ECTRIMS/EAN | 1 | AI opened the full text |
| [Ethical Considerations in Dementia Diagnosis and Care: AAN Position Statement](https://doi.org/10.1212/wnl.0000000000012079) (2021) | AAN | 1 | AI read the summary |
| [FDA Approves Diazepam Nasal Spray for Children Aged 2 to 5 With Seizure Clusters](https://www.hmpgloballearningnetwork.com/site/neuro/news/fda-approves-diazepam-nasal-spray-children-aged-2-5-seizure-clusters) | HMP Global (news of FDA action) | 1 | AI saw it only in search results |
| [FDA Approves New Safety Warning and Revised Indication that Limits Use for Elevidys Following Reports of Fatal Liver Injury](https://www.fda.gov/news-events/press-announcements/fda-approves-new-safety-warning-and-revised-indication-limits-use-elevidys-following-reports-fatal) | FDA | 1 | AI saw it only in search results |
| [FDA Approves Tavapadon for the Treatment of Parkinson Disease](https://www.neurologylive.com/view/fda-approves-tavapadon-for-the-treatment-of-parkinson-disease) (2026) | NeurologyLive (news of FDA action) | 1 | AI saw it only in search results |
| [FDA Expands Vyvgart Label to All Adult Patients with Generalized Myasthenia Gravis](https://www.biopharminternational.com/view/fda-expands-vyvgart-label-to-all-adult-patients-with-generalized-myasthenia-gravis) (2026) | BioPharm International (news) | 1 | AI saw it only in search results |
| [FDA Publishes Drug Safety Communication for Antiseizure Drugs](https://www.techtarget.com/pharmalifesciences/news/366606284/FDA-Publishes-Drug-Safety-Communication-for-Antiseizure-Drugs) | TechTarget (news of FDA action) | 1 | AI saw it only in search results |
| [FDA expands Vyvgart and Vyvgart Hytrulo approval in generalized myasthenia gravis](https://www.epocrates.com/online/article/fda-expands-vyvgart-and-vyvgart-hytrulo-approval-in-generalized-myasthenia-gravis) (2026) | Epocrates (news) | 1 | AI saw it only in search results |
| [FDA to recommend additional, earlier MRI monitoring for patients with Alzheimer's disease taking Leqembi (lecanemab)](https://www.fda.gov/drugs/drug-safety-communications/fda-recommend-additional-earlier-mri-monitoring-patients-alzheimers-disease-taking-leqembi-lecanemab) (2025) | FDA | 1 | AI saw it only in search results |
| [Guidelines for Seizure Prophylaxis in Patients with Aneurysmal Subarachnoid Hemorrhage: A Statement for Healthcare Professionals from the Neurocritical Care Society](https://doi.org/10.1007/s12028-026-02614-z) (2026) | NCS | 1 | AI read the summary |
| [Infection Control for CJD](https://www.cdc.gov/creutzfeldt-jakob/hcp/infection-control/index.html) | CDC | 1 | AI saw it only in search results |
| [International consensus recommendations for management of New Onset Refractory Status Epilepticus (NORSE) including Febrile Infection-Related Epilepsy Syndrome (FIRES): Summary and Clinical Tools](https://doi.org/10.1111/epi.17391) (2022) | International Delphi panel | 1 | AI read the summary |
| [Living Guideline for Pediatric Concussion Care (summary on the ASHA site)](https://apps.asha.org/EvidenceMaps/Articles/ArticleSummary/2216f789-723b-47ae-9218-4075dc4e704f) (2024) | Ontario Neurotrauma Foundation | 1 | AI saw it only in search results |
| [Management of Patients at Risk of Ischemic Stroke With Left Ventricular Systolic Dysfunction in the Absence of Intracardiac Thrombus: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/str.0000000000000528) (2026) | AHA | 1 | AI read the summary |
| [NeurologyLive Year in Review 2026: Rare Disease Breakthroughs](https://www.neurologylive.com/view/neurologylive-year-in-review-2026-rare-disease-breakthroughs-this-year) (2026) | NeurologyLive (news) | 1 | AI saw it only in search results |
| [Optimizing polytherapy management for Dravet syndrome in the United States: A National Expert Consensus](https://doi.org/10.1002/epi4.70286) (2026) | US expert panel | 1 | AI read the summary |
| [Palliative and End-of-Life Care in Stroke: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/str.0000000000000479) (2025) | AHA | 1 | AI read the summary |
| [Pediatric Intracerebral Hemorrhage Management-Consensus Statement of the International Pediatric Stroke Organization-Part 1: Acute Phase and Workup](https://doi.org/10.1161/jaha.124.039594) (2026) | International Pediatric Stroke Organization | 1 | AI read the summary |
| [Pediatric information added to labeling of over 141 drugs, biologics in 2025](https://www.fda.gov/media/195690/download) (2026) | FDA | 1 | AI saw it only in search results |
| [Pharmacological and neurosurgical management of cerebral palsy and dystonia: Clinical practice guideline update](https://doi.org/10.1111/dmcn.15921) (2024) | International expert panel | 1 | AI opened the full text |
| [Physical Therapist Management of Parkinson Disease: A Clinical Practice Guideline From the American Physical Therapy Association](https://doi.org/10.1093/ptj/pzab302) (2022) | APTA | 1 | AI read the summary |
| [Position Statement on Noninvasive Seizure Detection/Alerting Devices: A Joint Statement of the American Epilepsy Society, the Epilepsy Foundation, and the Danny Did Foundation](https://doi.org/10.1177/15357597261459793) (2026) | AES/Epilepsy Foundation | 1 | AI opened the full text |
| [Postural orthostatic tachycardia syndrome (POTS) and dysautonomia: International multidisciplinary expert consensus](https://doi.org/10.1016/j.amjmed.2026.08.012) (2027) | International panel | 1 | AI read the summary |
| [Practice Parameter: evaluation of distal symmetric polyneuropathy: role of laboratory and genetic testing (an evidence-based review). Report of the American Academy of Neurology, American Association of Neuromuscular and Electrodiagnostic Medicine, and American Academy of Physical Medicine and Rehabilitation](https://doi.org/10.1212/01.wnl.0000336370.51010.a1) (2009) | AAN/AANEM/AAPMR | 1 | AI read the summary |
| [Practice guideline summary: Sudden unexpected death in epilepsy incidence rates and risk factors: Report of the Guideline Development, Dissemination, and Implementation Subcommittee of the American Academy of Neurology and the American Epilepsy Society](https://doi.org/10.1212/wnl.0000000000003685) (2017) | AAN/AES | 1 | AI read the summary |
| [Practice guideline update summary: Acute treatment of migraine in children and adolescents: Report of the Guideline Development, Dissemination, and Implementation Subcommittee of the American Academy of Neurology and the American Headache Society](https://doi.org/10.1212/wnl.0000000000008095) (2019) | AAN/AHS | 1 | AI read the summary |
| [Practice guideline update summary: Vaccine-preventable infections and immunization in multiple sclerosis: Report of the Guideline Development, Dissemination, and Implementation Subcommittee of the American Academy of Neurology](https://doi.org/10.1212/wnl.0000000000008157) (2019) | AAN | 1 | AI read the summary |
| [Practice parameter update: the care of the patient with amyotrophic lateral sclerosis: multidisciplinary care, symptom management, and cognitive/behavioral impairment (an evidence-based review): report of the Quality Standards Subcommittee of the American Academy of Neurology](https://doi.org/10.1212/wnl.0b013e3181bc01a4) (2009) | AAN | 1 | AI read the summary |
| [Prediction tools and risk stratification in epilepsy surgery.](https://doi.org/10.1111/epi.17851) (2024) | Multicenter epilepsy surgery cohort | 1 | AI read the summary |
| [Prevention and Management of Chemotherapy-Induced Peripheral Neuropathy in Survivors of Adult Cancers: ASCO Guideline Update](https://doi.org/10.1200/jco.20.01399) (2020) | ASCO | 1 | AI read the summary |
| [Prevention and Treatment of Maternal Stroke in Pregnancy and Postpartum: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/str.0000000000000514) (2026) | AHA | 1 | AI read the summary |
| [Prognosis for patients with amyotrophic lateral sclerosis: development and validation of a personalised prediction model.](https://doi.org/10.1016/S1474-4422%2818%2930089-9) (2018) | European ALS centres | 1 | AI read the summary |
| [Rationale and Design of the Statin Use in Intracerebral Hemorrhage Patients (SATURN) Trial.](https://doi.org/10.1159/000538195) (2025) | SATURN trial | 1 | AI read the summary |
| [Recommendations for the Management of Spontaneous Intracranial Hypotension With Spinal Longitudinal Epidural CSF Collection: A Delphi Study](https://doi.org/10.1212/wnl.0000000000218638) (2026) | International Delphi panel | 1 | AI read the summary |
| [Safety and efficacy of low-intensity versus standard monitoring following intravenous thrombolytic treatment in patients with acute ischaemic stroke (OPTIMISTmain): an international, pragmatic, stepped-wedge, cluster-randomised, controlled non-inferiority trial.](https://doi.org/10.1016/S0140-6736%2825%2900549-5) (2025) | OPTIMISTmain trial | 1 | AI read the summary |
| [Seizures, Driver Licensure, and Medical Reporting Update: An AAN Position Statement](https://doi.org/10.1212/wnl.0000000000213459) (2025) | AAN/AES/Epilepsy Foundation | 1 | AI read the summary |
| [Sex-specific management of migraine a systematic review and consensus statement from the European Headache Federation (EHF)](https://doi.org/10.1186/s10194-026-02350-x) (2026) | European Headache Federation | 1 | AI read the summary |
| [Society for Vascular Surgery clinical practice guidelines for management of extracranial cerebrovascular disease](https://doi.org/10.1016/j.jvs.2021.04.073) (2022) | SVS | 1 | AI read the summary |
| [The American Headache Society Consensus Statement: Update on integrating new migraine treatments into clinical practice](https://doi.org/10.1111/head.14153) (2021). **Caution:** newer version exists | AHS | 1 | AI read the summary |
| [The radiologically isolated syndrome: revised diagnostic criteria](https://doi.org/10.1093/brain/awad073) (2023) | Lebrun-Frenay et al. | 1 | AI read the summary |
| [Tolebrutinib Receives FDA CRL for Nonrelapsing Secondary Progressive Multiple Sclerosis](https://www.pharmacytimes.com/view/tolebrutinib-receives-fda-crl-for-nonrelapsing-secondary-progressive-multiple-sclerosis) (2026) | Pharmacy Times (news) | 1 | AI saw it only in search results |
| [U.S. Medical Eligibility Criteria for Contraceptive Use, 2024](https://www.cdc.gov/mmwr/volumes/73/rr/rr7304a1.htm) (2024) | CDC | 1 | AI saw it only in search results |

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Start heart drugs in a boy with Duchenne before ejection fraction falls? ([Cardiology](cardiology.md))
- Which drug to add when postural tachycardia persists despite fluids, salt and reclined exercise? ([Cardiology](cardiology.md))
- Discharge with rapid clinic follow-up or admit after stroke symptoms that fully resolved? ([Emergency medicine](emergency-medicine.md))
- Do a lumbar puncture in a young child after a febrile seizure? ([Emergency medicine](emergency-medicine.md))
- Do a lumbar puncture or CT angiogram after a normal early head CT? ([Emergency medicine](emergency-medicine.md))
- Which first treatment for a severe migraine attack in the emergency department? ([Emergency medicine](emergency-medicine.md))
- Use everolimus or embolization for a growing or bleeding kidney tumor in tuberous sclerosis? ([Genetics and rare disease](genetics-and-rare-disease.md))
- Screen an older adult with no complaints for memory problems at a yearly visit? ([Geriatrics and palliative care](geriatrics-and-palliative-care.md))
- Offer a procedure or drugs alone for a tight carotid narrowing with no symptoms? ([Heart, chest and vascular surgery](heart-chest-and-vascular-surgery.md))
- Start regular transfusions after an abnormal brain artery ultrasound in a child with sickle cell disease? ([Hematology and transfusion](hematology-and-transfusion.md))
- Get a head CT before lumbar puncture in suspected meningitis? ([Infectious disease](infectious-disease.md))
- Stop acyclovir after one negative herpes test of the spinal fluid? ([Infectious disease](infectious-disease.md))
- Evacuate a brain bleed above the tentorium by minimally invasive surgery? ([Neurosurgery and spine](neurosurgery-and-spine.md))
- Is the risk of delayed brain ischemia low enough to leave ICU early after aneurysm repair? ([Neurosurgery and spine](neurosurgery-and-spine.md))
- Repeat catheter angiography after a subarachnoid hemorrhage with a normal first angiogram? ([Neurosurgery and spine](neurosurgery-and-spine.md))
- Which procedure for disabling essential tremor that drugs no longer control? ([Neurosurgery and spine](neurosurgery-and-spine.md))
- Which program for a teenager whose concussion symptoms last beyond four weeks? ([Pediatrics and newborn care](pediatrics-and-newborn-care.md))
- Tell a patient with dream-enacting sleep about the later risk of Parkinson disease? ([Pulmonology and sleep](pulmonology-and-sleep.md))
- Which treatment for an adult who acts out dreams and has injured a bed partner? ([Pulmonology and sleep](pulmonology-and-sleep.md))
- Start high-dose steroids before testing for suspected giant cell arteritis? ([Rheumatology](rheumatology.md))
- Request botulism antitoxin before laboratory confirmation? ([Toxicology and poisoning](toxicology-and-poisoning.md))
