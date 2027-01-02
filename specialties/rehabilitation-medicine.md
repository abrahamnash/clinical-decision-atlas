# Rehabilitation medicine

[← Dental and oral health](dental-and-oral-health.md) · [All specialties](README.md) · [Radiology →](radiology.md)

[Studies, code and data for this specialty](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/landscape/specialties/rehabilitation-medicine.md)

**304 decisions across 54 clinical problems.** Open a problem to see its decisions, in order of care.

■ AI acts, a clinician checks samples: 6 · ● AI recommends, the clinician decides: 185 · ▲ AI informs, the clinician decides: 113

AI might help with 289 of these. The other 15 rest on human judgment.

> **Research only. No clinician has reviewed it. Never use it for patient care.** AI wrote it. Each decision says how far it has been checked.

<details>
<summary><b>Amputation</b> (14)</summary>

**Order a heart test before prosthetic walking training after amputation for artery disease?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Start training with heart rate and symptom monitoring / Drug or arm-exercise stress test first / Cardiology review before training
- *It depends on:* chest pain or breathlessness, past heart attack, heart function, amputation level, exercise tolerance on arm work, planned training intensity
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* VA/DoD: lower limb amputation rehabilitation
- *Documents:* [Clinician's Guide to the 2024 VA/DoD Clinical Practice Guideline for the Rehabilitation of…](https://doi.org/10.1097/phm.0000000000002995) (2026)
- <sub>`rehabi-068`, checked by an AI acting as a specialist</sub>

**Is new pain in a residual limb coming from a nerve lump, infection or poor socket fit?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Adjust or remake socket / Ultrasound with trial nerve block / X-ray and infection tests / Blood flow tests and surgical review
- *It depends on:* tapping tenderness, skin marks, limb volume change, time in socket, infection signs, skin blood flow
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: lower limb amputation rehabilitation
- *Documents:* [Clinician's Guide to the 2024 VA/DoD Clinical Practice Guideline for the Rehabilitation of…](https://doi.org/10.1097/phm.0000000000002995) (2026)
- <sub>`rehabi-001`, checked by an AI acting as a specialist</sub>

**Aim for walking with a prosthesis, or for wheelchair life, in a frail person after amputation?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Trial of a preparatory prosthesis with a review date / Wheelchair and transfer training as the main aim / Light prosthesis for transfers or looks only
- *It depends on:* walking before surgery, dialysis or heart failure, one or both legs, memory and learning, transfer ability, personal goals
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* VA/DoD: lower limb amputation rehabilitation
- *Documents:* [Clinician's Guide to the 2024 VA/DoD Clinical Practice Guideline for the Rehabilitation of…](https://doi.org/10.1097/phm.0000000000002995) (2026)
- <sub>`rehabi-069`, checked by an AI acting as a specialist</sub>

**Does this patient have the mobility potential to justify a more advanced prosthetic knee?**

- *When:* Risk and prognosis · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Basic knee / Microprocessor knee / Preparatory device then reassess / Wheelchair as main mobility
- *It depends on:* mobility test score, prior walking, heart and lung fitness, other leg, thinking, falls
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* VA/DoD: lower limb amputation rehabilitation; CMS: lower limb prostheses coverage
- *Documents:* [Lower Limb Prostheses LCD (L33787), final](https://www.cgsmedicare.com/jc/pubs/news/2024/07/cope159483b.html) (2024); [Clinician's Guide to the 2024 VA/DoD Clinical Practice Guideline for the Rehabilitation of…](https://doi.org/10.1097/phm.0000000000002995) (2026)
- <sub>`rehabi-002`, checked by an AI acting as a specialist</sub>

**Offer a bone-anchored leg prosthesis when sockets keep failing?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* New socket design or suspension / Bone-anchored implant referral / Stump revision surgery / Wheelchair as main mobility
- *It depends on:* amputation level and cause, sockets already tried, bone length and quality, smoking or diabetes, immune suppression, ability to do daily skin care
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: OPRA implant system approval; VA/DoD: lower limb amputation rehabilitation
- <sub>`rehabi-070`, checked by an AI acting as a specialist</sub>

**Reroute the cut nerves during a planned amputation to prevent later nerve pain?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Standard nerve cut and bury / Nerve rerouting or nerve-muscle graft at the same operation / Nerve surgery later only if pain persists
- *It depends on:* amputation level, pain before surgery, blood flow and infection, extra operating time tolerated, surgeon with nerve training, prosthesis goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* VA/DoD: lower limb amputation rehabilitation
- *Documents:* [Clinician's Guide to the 2024 VA/DoD Clinical Practice Guideline for the Rehabilitation of…](https://doi.org/10.1097/phm.0000000000002995) (2026)
- <sub>`rehabi-071`, checked by an AI acting as a specialist</sub>

**Which arm prosthesis first: body-powered, motor-driven, single-task or none?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Body-powered device / Motor-driven device with trial fitting / Single-task device / One-handed training without a prosthesis
- *It depends on:* amputation level, muscle signals in the stump, work and hobbies, one or both arms lost, skin and nerve pain, training access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: upper limb amputation rehabilitation
- *Documents:* [Management of Upper Limb Amputation Rehabilitation: Synopsis of the 2022 US Department of…](https://doi.org/10.1097/phm.0000000000002164) (2023)
- <sub>`rehabi-072`, checked by an AI acting as a specialist</sub>

**Which treatment first for phantom limb pain?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Mirror or graded imagery therapy / Nerve pain drug / Nerve stimulation device / Nerve surgery referral
- *It depends on:* pain type, kidney function, mood, opioid exposure, residual limb findings, time since surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: lower limb amputation rehabilitation
- *Documents:* [Clinician's Guide to the 2024 VA/DoD Clinical Practice Guideline for the Rehabilitation of…](https://doi.org/10.1097/phm.0000000000002995) (2026)
- <sub>`rehabi-003`, checked by an AI acting as a specialist</sub>

**Cover a new below-knee stump with a rigid removable dressing, or a soft one?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Removable rigid dressing / Soft dressing then shrinker sock / Cast changed on a schedule / Temporary prosthesis fitted at surgery
- *It depends on:* wound drainage and infection, skin blood flow, feeling in the limb, knee bending contracture, fall risk, staff trained to fit it
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: lower limb amputation rehabilitation
- *Documents:* [Clinician's Guide to the 2024 VA/DoD Clinical Practice Guideline for the Rehabilitation of…](https://doi.org/10.1097/phm.0000000000002995) (2026)
- <sub>`rehabi-073`, checked by an AI acting as a specialist</sub>

**Fit the first leg prosthesis now, or wait for more healing?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Cast a preparatory prosthesis now / Continue shrinking and strengthening then recheck / Refer back to surgeon for a slow wound
- *It depends on:* wound closure, stump swelling and shape, hip and knee contracture, strength of the other leg, skin blood flow, thinking and motivation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: lower limb amputation rehabilitation
- *Documents:* [Clinician's Guide to the 2024 VA/DoD Clinical Practice Guideline for the Rehabilitation of…](https://doi.org/10.1097/phm.0000000000002995) (2026)
- <sub>`rehabi-074`, checked by an AI acting as a specialist</sub>

**How fast to build up daily wearing time for a first artificial leg?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Add time each day / Hold the same hours / Cut back and check the fit / Stop and see the clinic
- *It depends on:* skin redness lasting after removal, weeks since wound healing, feeling in the stump, pain, diabetes, volume change through the day
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: lower limb amputation rehabilitation
- <sub>`rehabi-301`, draft</sub>

**Revise the stump of a growing child when bone presses under the skin?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refit or pad the socket and watch / Surgical bone revision / Revision with a cap on the bone end
- *It depends on:* age and growth left, skin over the bone tip, pain, bone or joint-level amputation, socket fit, past revisions
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rehabi-075`, checked by an AI acting as a specialist</sub>

**Stop wearing a prosthesis because of a blister or open sore on the stump?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop wearing until healed and refit the socket / Shorter wear with padding and socket adjustment / Urgent infection and blood flow tests / Surgical review of the stump
- *It depends on:* sore depth and site, spreading redness or fever, blood flow, diabetes and feeling, stump volume change, need to walk for work
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: lower limb amputation rehabilitation
- *Documents:* [Clinician's Guide to the 2024 VA/DoD Clinical Practice Guideline for the Rehabilitation of…](https://doi.org/10.1097/phm.0000000000002995) (2026)
- <sub>`rehabi-076`, checked by an AI acting as a specialist</sub>

**Add socks, adjust or replace the socket when an artificial leg feels loose?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add socks and recheck / Pad or adjust the socket / Cast a new socket / Treat swelling first
- *It depends on:* number of sock layers now, weeks since first fitting, weight or swelling change, dialysis, skin marks, age of the socket
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: lower limb amputation rehabilitation; CMS: lower limb prostheses coverage
- <sub>`rehabi-302`, draft</sub>

</details>

<details>
<summary><b>Aphasia and communication loss</b> (4)</summary>

**Record a person's voice now, or wait, when a disease is expected to take away speech?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Voice recording now / Recorded phrases and messages only / Start with a device when speech slows
- *It depends on:* current speech clarity, speed of decline, breath support, hand and eye function, wish to keep own voice, device access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASHA: augmentative and alternative communication
- <sub>`rehabi-077`, checked by an AI acting as a specialist</sub>

**Add a speech-generating device to speech therapy, or use simple aids first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Speech therapy with a picture or letter board / Speech therapy plus a device trial / Device as the main means of communication
- *It depends on:* speech understood by strangers, understanding of words and pictures, hand and eye control, vision, expected recovery or decline, partner support
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASHA: augmentative and alternative communication; CMS: speech generating device coverage
- <sub>`rehabi-078`, checked by an AI acting as a specialist</sub>

**Let a patient with severe aphasia make this treatment decision, or turn to a surrogate?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Supported conversation, then patient decides / Formal capacity review with speech therapist / Surrogate decides for this question / Delay if safe until language improves
- *It depends on:* understanding with pictures and yes-no checks, consistency on repeat asking, risk of the decision, urgency, hearing and language, named proxy
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASHA: aphasia
- <sub>`rehabi-079`, checked by an AI acting as a specialist</sub>

**Which dose and format of speech therapy for aphasia after stroke?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Frequent one-to-one sessions / One-to-one plus group sessions / One-to-one plus tablet practice / Lighter schedule until stamina improves
- *It depends on:* aphasia type and severity, weeks since stroke, stamina and attention, practice partner, tablet skill, travel and coverage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASHA: aphasia; Canadian Stroke Best Practices: stroke rehabilitation
- *Documents:* [Canadian Stroke Best Practice Recommendations Rehabilitation, Recovery, and Community…](https://doi.org/10.1097/phm.0000000000002821) (2026); [European Stroke Organisation (ESO) guideline on aphasia rehabilitation](https://doi.org/10.1177/23969873241311025) (2025)
- <sub>`rehabi-080`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Autonomic dysreflexia</b> (4)</summary>

**Give a preventive drug before cystoscopy or bowel care in a person prone to dysreflexia?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Numbing gel and blood pressure checks only / Preventive blood pressure drug plus checks / Spinal or general anesthesia with monitoring / Change the procedure or bowel method
- *It depends on:* injury at or above T6, past attack severity, procedure type, usual blood pressure, erection drug use, monitoring on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Paralyzed Veterans of America: autonomic dysreflexia; AUA: adult neurogenic lower urinary tract dysfunction
- *Documents:* [The AUA/SUFU Guideline on Adult Neurogenic Lower Urinary Tract Dysfunction: Treatment and…](https://doi.org/10.1097/ju.0000000000002239) (2021)
- <sub>`rehabi-081`, checked by an AI acting as a specialist</sub>

**Give a fast blood pressure drug before the cause of a dysreflexia attack is found?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Sit up and clear the bladder first / Give a short-acting drug now while searching / Call emergency transfer
- *It depends on:* systolic pressure against baseline, level of injury, catheter flow, bowel check, recent erectile drug or nitrate use, pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Paralyzed Veterans of America: autonomic dysreflexia
- *Documents:* [Clinical Practice Guidelines (publications list)](https://pva.org/publications/clinical-practice-guidelines)
- <sub>`rehabi-004`, checked by an AI acting as a specialist</sub>

**What to check next when the catheter drains freely but the blood pressure stays high?**

- *When:* Triage · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Give a fast drug, then numb and check the rectum / Search skin, clothing and limbs for a trigger / Emergency transfer with belly, bone and stone imaging / Pregnancy and labor check
- *It depends on:* blood pressure trend, last bowel care, skin, toenails and clothing, recent fall or swollen leg, belly pain, pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Paralyzed Veterans of America: autonomic dysreflexia
- *Documents:* [Clinical Practice Guidelines (publications list)](https://pva.org/publications/clinical-practice-guidelines)
- <sub>`rehabi-082`, checked by an AI acting as a specialist</sub>

**Which fast-acting drug for a dysreflexia attack that persists after the first checks?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Nitrate paste that can be wiped off / Short-acting nifedipine / Captopril / Intravenous drip in a monitored unit
- *It depends on:* recent erection drug use, usual blood pressure, heart disease, pregnancy, intravenous access, drugs in stock
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Paralyzed Veterans of America: autonomic dysreflexia
- *Documents:* [Clinical Practice Guidelines (publications list)](https://pva.org/publications/clinical-practice-guidelines)
- <sub>`rehabi-083`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Baclofen pump problem</b> (7)</summary>

**Send a baclofen pump patient with new itching, fever and rising spasms to a pump center now?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Start bridging drugs and transfer at once to a pump center / Bridging drugs and restore pump delivery on site if a pump team is there / ICU care on site with sepsis treatment while the pump is checked
- *It depends on:* last refill date, pump alarm, temperature, mental state, blood pressure, muscle enzyme level
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: intrathecal baclofen label
- <sub>`rehabi-005`, checked by an AI acting as a specialist</sub>

**Stop the pump at once in a drowsy pump patient who is breathing slowly?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Support breathing, stop the pump and transfer to ICU / Support breathing and empty the pump reservoir / Same plus spinal fluid removal when severe / Support breathing with head CT and drug screen while the pump is checked
- *It depends on:* breathing rate and carbon dioxide, last refill, dose change or pump test, other sedatives, seizure or shunt problem, time to a pump team
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: intrathecal baclofen label
- <sub>`rehabi-084`, checked by an AI acting as a specialist</sub>

**Which test when the pump no longer controls spasticity?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Search for triggers and read the pump log / X-rays of pump and catheter / Test dose through the pump or by spinal tap / Catheter fluid draw then dye study
- *It depends on:* speed of change, withdrawal signs, reservoir volume against expected, pump log and alarms, infection, stool or skin trigger
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: intrathecal baclofen label
- <sub>`rehabi-085`, checked by an AI acting as a specialist</sub>

**Is a mismatch in pump volume at refill a small error, a leak or a pump fault?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Accept it and recheck at the next refill / Re-access and remeasure now / Image the pump and catheter / Keep under observation and call the implant team
- *It depends on:* expected and drawn volumes, past mismatches, more spasms or drowsiness, recent MRI, needle position during refill, programming record
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: implanted infusion pump safety
- <sub>`rehabi-296`, draft</sub>

**Remove an infected baclofen pump or try to save it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove pump and catheter with oral or external spinal baclofen cover / Antibiotics alone for a shallow wound with close review / Wash out and keep the pump / Remove the pump and keep or replace the catheter later
- *It depends on:* depth of infection, spinal fluid results, exposed hardware, germ found, withdrawal risk, days since implant
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: healthcare-associated ventriculitis and meningitis
- *Documents:* [2017 Infectious Diseases Society of America's Clinical Practice Guidelines for…](https://doi.org/10.1093/cid/ciw861) (2017)
- <sub>`rehabi-086`, checked by an AI acting as a specialist</sub>

**Go ahead with an MRI today in a patient with an implanted baclofen pump?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Scan now with a pump check right after / Check or empty the pump first as its maker requires / Use CT instead / Move to a center with pump support
- *It depends on:* pump maker and model, active alarm, scanner strength, pump team on site to check it afterward, urgency, last refill
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: implanted infusion pumps in the MRI environment
- *Documents:* [Medtronic SynchroMed II pump recall detail, reference 32182](https://www.medsafe.govt.nz/hot/Recalls/RecallDetail.asp?ID=32182)
- <sub>`rehabi-087`, checked by an AI acting as a specialist</sub>

**Bring a baclofen pump refill forward, or keep the booked date?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Refill today / Move the visit earlier this week / Keep the date and check by phone / Send to emergency care for withdrawal signs
- *It depends on:* low-volume alarm date, days of drug left, alarm sounding now, spasms or itching, battery end date, storm or travel plans
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: implanted infusion pump safety; Local policy
- <sub>`rehabi-295`, draft</sub>

</details>

<details>
<summary><b>Birth brachial plexus injury</b> (1)</summary>

**Refer a baby with a weak arm from birth to a nerve surgery center?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Urgent specialty referral / Therapy with repeat exam in weeks / Therapy at home with routine review
- *It depends on:* age in months, elbow bending, hand grasp, drooping eyelid, clavicle fracture, range of motion
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Canadian OBPI Working Group: birth brachial plexus injury
- <sub>`rehabi-006`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Bone loss after paralysis</b> (5)</summary>

**Clear a patient with thin leg bones for standing, stepping or muscle stimulation?**

- *When:* Prevent and screen · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Supervised program with slow build-up / Bone drug and scan before starting / Arm and seated exercise instead / Standing frame only
- *It depends on:* knee bone density, past low-energy fracture, years without weight bearing, joint contracture, blood pressure on standing, session goals
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Paralyzed Veterans of America: bone health and osteoporosis
- <sub>`rehabi-088`, checked by an AI acting as a specialist</sub>

**Start a bone drug for thinning leg bones after spinal cord injury?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Vitamin D and calcium correction only / Bisphosphonate / Denosumab with a plan for stopping / Refer to bone specialist
- *It depends on:* bone density at hip and knee, prior low-energy fracture, vitamin D level, kidney function, time since injury, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Paralyzed Veterans of America: bone health and osteoporosis
- <sub>`rehabi-007`, checked by an AI acting as a specialist</sub>

**Scan the hip alone, or the knee too, for bone loss after spinal cord injury?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Hip and knee bone density scan / Hip and spine scan only / CT-based knee measure / No scan and act on fracture history
- *It depends on:* years since injury, complete injury, past leg fracture, hip hardware or new bone, scanner able to do knee, age and hormones
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Paralyzed Veterans of America: bone health and osteoporosis
- <sub>`rehabi-089`, checked by an AI acting as a specialist</sub>

**Splint or operate on a low-energy leg fracture in a paralyzed patient?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Padded removable splint with skin checks / Surgical fixation / Well-padded split cast with frequent checks / Short trial of splint then fix if it shifts
- *It depends on:* fracture site and displacement, skin and circulation, standing or transfer needs, bone density, spasms, surgical risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Paralyzed Veterans of America: bone health and osteoporosis
- *Documents:* [Acute Lower Extremity Fracture Management in Chronic Spinal Cord Injury: 2022 Delphi Consensus…](https://doi.org/10.2106/jbjs.oa.21.00152) (2022)
- <sub>`rehabi-233`, checked by an AI acting as a specialist</sub>

**Stop, continue or switch a bone drug after several years in a paralyzed patient?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Pause and rescan / Continue the same drug / Change to a bone-building drug / Give follow-on drug before stopping denosumab
- *It depends on:* current drug and years taken, new fracture, bone density trend, eGFR, jaw or thigh symptoms, missed or late injections
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Paralyzed Veterans of America: bone health and osteoporosis; FDA: denosumab label
- <sub>`rehabi-090`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Burn rehabilitation</b> (5)</summary>

**X-ray a burned elbow that keeps losing motion, or push therapy harder?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* X-ray now with gentle range work / Continue therapy and splinting / CT and surgical referral / Nerve studies plus X-ray
- *It depends on:* burn size, days in bed or on a ventilator, hard end-feel, ring and little finger numbness, scar tightness, infection signs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rehabi-091`, checked by an AI acting as a specialist</sub>

**Start supervised strength training after a large burn, in a child or adult?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Supervised strength and aerobic program / Home exercise with video checks / Usual therapy until wounds close
- *It depends on:* weeks since discharge, open wounds, muscle loss, heat tolerance, heart rate at rest, distance to a gym
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ABA: exercise after burn injury
- <sub>`rehabi-092`, checked by an AI acting as a specialist</sub>

**Which treatment for a raised, tight burn scar: pressure garment, silicone, injection or laser?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pressure garment plus silicone / Steroid injection into scar / Laser treatment referral / Massage, stretching and moisturizer only
- *It depends on:* scar age, thickness and color, itch and pain, site over a joint, skin type, child or adult
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ABA: silicone and pressure therapy after burn injury
- <sub>`rehabi-056`, checked by an AI acting as a specialist</sub>

**Splint a burned joint day and night, at night only, or rely on movement?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Active movement with positioning / Night splint only / Continuous splint with set breaks / Serial casting for lost range
- *It depends on:* joint and burn depth, alertness and ability to move, recent graft, nerve pressure risk, loss of range, child or adult
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Clinical practice recommendations for positioning of the burn patient](https://doi.org/10.1016/j.burns.2015.10.007) (2016)
- <sub>`rehabi-093`, checked by an AI acting as a specialist</sub>

**Start moving or walking a patient soon after a skin graft, or keep the limb still?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Early walking with compression / Splint and rest then start on a set day / Bed-level exercise away from the graft
- *It depends on:* days since graft, graft site and whether it crosses a joint, graft type, dressing and compression, swelling, patient alertness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ABA: early ambulation after lower extremity grafts; ABA: early mobilization and rehabilitation in burn intensive care
- *Documents:* [Clinical Practice Guideline: Early Mobilization and Rehabilitation of Critically Ill Burn…](https://doi.org/10.1093/jbcr/irac008) (2023)
- <sub>`rehabi-057`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cancer rehabilitation</b> (8)</summary>

**Admit to inpatient rehab when cancer has weakened the legs and life may be short?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Short rehab stay with set goals / Home with equipment and hospice or home therapy / Nursing facility with palliative care / Palliative care unit
- *It depends on:* expected survival, therapy tolerance, pain control, radiation or drug schedule, caregiver training needs, patient goals
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CMS: inpatient rehabilitation facility coverage
- <sub>`rehabi-094`, checked by an AI acting as a specialist</sub>

**Inject botulinum toxin for neck spasm years after head and neck radiation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stretching and posture therapy / Toxin injection / Scan for recurrence first / Neck support and shoulder strengthening
- *It depends on:* swallowing trouble, head drop or neck weakness, tumor recurrence excluded, skin and scar tightness, breathing reserve, artery disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: head and neck cancer survivorship care
- *Documents:* [American Cancer Society Head and Neck Cancer Survivorship Care Guideline](https://acsjournals.onlinelibrary.wiley.com/doi/full/10.3322/caac.21343) (2016)
- <sub>`rehabi-095`, checked by an AI acting as a specialist</sub>

**Refer for supervised exercise, or advise home exercise, during curative cancer treatment?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home aerobic and strength plan / Supervised cancer exercise program / Supervised start then home plan / Medical rehab clearance first
- *It depends on:* heart-toxic drugs, bone metastases, numb feet and falls, blood counts, fitness, distance to a program
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: exercise during cancer treatment
- *Documents:* [Exercise, Diet, and Weight Management During Cancer Treatment: ASCO Guideline](https://doi.org/10.1200/jco.22.00687) (2022)
- <sub>`rehabi-096`, checked by an AI acting as a specialist</sub>

**Start duloxetine for painful numb feet after chemotherapy?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Duloxetine trial / Balance and strength training without a drug / Ask oncology to change the causing drug / Look for another nerve cause
- *It depends on:* pain or only numbness, liver and kidney function, other serotonin drugs or tamoxifen, falls, treatment ongoing, mood
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: chemotherapy-induced peripheral neuropathy
- *Documents:* [Prevention and Management of Chemotherapy-Induced Peripheral Neuropathy in Survivors of Adult…](https://doi.org/10.1200/jco.20.01399) (2020)
- <sub>`rehabi-097`, checked by an AI acting as a specialist</sub>

**Which first help for fatigue while cancer treatment is still going on?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Exercise program / Cognitive behavioral or mindfulness program / Tai chi or qigong / Treat anemia, thyroid or sleep cause first
- *It depends on:* anemia or thyroid problem, sleep and mood, pain, treatment phase, exercise limits, life expectancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO/SIO: cancer-related fatigue
- *Documents:* [Management of Fatigue in Adult Survivors of Cancer: ASCO-Society for Integrative Oncology…](https://doi.org/10.1200/jco.24.00541) (2024)
- <sub>`rehabi-098`, checked by an AI acting as a specialist</sub>

**Which treatment for arm swelling after breast cancer surgery or radiation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Compression sleeve and exercise / Full decongestive therapy with bandaging / Imaging for clot or recurrence first / Surgical referral for lymph bypass or node transfer
- *It depends on:* limb volume difference, skin thickening or pitting, past skin infections, signs of clot or cancer return, hand function, ability to wear garments
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APTA: breast cancer-related lymphedema
- <sub>`rehabi-099`, checked by an AI acting as a specialist</sub>

**Clear a patient with spine or leg bone metastases for weight-bearing exercise?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Protected weight bearing until surgical review / Modified exercise plan / Full program with monitoring
- *It depends on:* lesion size and site, pain with movement, spinal stability score, fracture risk score, blood counts, radiation timing
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACSM: exercise for cancer survivors
- <sub>`rehabi-008`, checked by an AI acting as a specialist</sub>

**Start full shoulder exercises right after breast cancer surgery, or wait for drains to come out?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Gentle movement now and full range later / Supervised program from the first weeks / Wait for surgeon clearance / Self-directed leaflet only
- *It depends on:* type of breast and armpit surgery, reconstruction, drain output, wound healing, shoulder stiffness before surgery, radiation date
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACS: exercises after breast cancer surgery
- <sub>`rehabi-100`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Central pain</b> (2)</summary>

**Which drug first for burning nerve pain after spinal cord injury or stroke?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Gabapentin or pregabalin / Antidepressant with pain effect / Lamotrigine / Non-drug pain program alone or with a drug
- *It depends on:* cause (cord injury or stroke), kidney function, sedation and breathing disease, mood, heart rhythm, drugs tried
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Paralyzed Veterans of America: pain after spinal cord injury; AHA/ASA: adult stroke rehabilitation and recovery
- *Documents:* [The CanPain SCI clinical practice guidelines for rehabilitation management of neuropathic pain…](https://doi.org/10.1038/s41393-021-00744-z) (2022); [Evaluation and Management of Pain After Spinal Cord Injury](https://pva.org/wp-content/uploads/2021/09/CPG_Pain_digital_FINAL.pdf)
- <sub>`rehabi-009`, checked by an AI acting as a specialist</sub>

**Taper a nerve pain drug after months of stable pain in spinal cord injury or stroke?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue the same dose with a review date / Taper slowly with a plan to restart / Lower the dose to ease side effects / Switch to another treatment
- *It depends on:* pain level and change since starting, drowsiness, falls and swelling, kidney function, seizure history, opioid use, fear of pain return
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rehabi-261`, draft</sub>

</details>

<details>
<summary><b>Cerebral palsy</b> (12)</summary>

**Order a hip x-ray now or at the next interval in a child with cerebral palsy?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* X-ray now / X-ray at next scheduled interval / Examine only and no film
- *It depends on:* age, gross motor function level, last migration percentage, hip abduction range, pain, time since last film
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AACPDM: hip surveillance in cerebral palsy
- *Documents:* [Care Pathways (index of current pathways)](https://www.aacpdm.org/publications/care-pathways)
- <sub>`rehabi-010`, checked by an AI acting as a specialist</sub>

**Order a gait laboratory study before leg surgery in a walking child with cerebral palsy?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Laboratory gait study first / Video and exam only / Repeat study after growth / Continue therapy without surgery
- *It depends on:* walking level, number of joints involved, past surgery, age and growth left, exam and video agreement, access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APTA: gait analysis in cerebral palsy
- *Documents:* [Three-Dimensional Instrumented Gait Analysis for Children With Cerebral Palsy: An…](https://doi.org/10.1097/pep.0000000000001101) (2024)
- <sub>`rehabi-101`, checked by an AI acting as a specialist</sub>

**Order a neck MRI when an adult with cerebral palsy loses walking or hand skill?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Neck MRI now / Pain, joint and fatigue assessment first / Whole spine MRI / Urgent spine surgery review with imaging
- *It depends on:* speed of loss, neck movements from dystonia, new bladder change, reflexes, joint pain and fatigue, falls
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: myelopathy imaging appropriateness
- *Documents:* [ACR Appropriateness Criteria® Myelopathy: 2026 Update](https://doi.org/10.1016/j.jacr.2026.06.003) (2026)
- <sub>`rehabi-102`, checked by an AI acting as a specialist</sub>

**Which source to check first when a non-speaking child with cerebral palsy seems in pain?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Head-to-toe exam with hip x-ray / Treat constipation or reflux / Shunt or pump check now / Dental exam
- *It depends on:* hip range, teeth, bowel pattern, reflux or feeding tube, shunt or pump, fracture or skin wound
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: medical home for children with cerebral palsy; AACPDM: hip surveillance in cerebral palsy
- *Documents:* [Providing a Primary Care Medical Home for Children and Youth With Cerebral Palsy](https://doi.org/10.1542/peds.2022-060055) (2022)
- <sub>`rehabi-103`, checked by an AI acting as a specialist</sub>

**Refer a child with cerebral palsy to surgery when the hip is moving out of joint?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Orthopedic referral now / Repeat x-ray at shorter interval / Tone treatment with continued surveillance
- *It depends on:* migration percentage, rate of change, age, gross motor level, pain, spine curve
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AACPDM: hip surveillance in cerebral palsy
- *Documents:* [Care Pathways (index of current pathways)](https://www.aacpdm.org/publications/care-pathways)
- <sub>`rehabi-011`, checked by an AI acting as a specialist</sub>

**Constraint therapy or two-handed practice for a young child with one weak hand?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Constraint of the strong hand / Two-handed task practice / Constraint then two-handed practice / Home program with coaching
- *It depends on:* age, grasp in weak hand, attention and tolerance, family time, seizures, child's goals
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: medical home for children with cerebral palsy
- *Documents:* [Providing a Primary Care Medical Home for Children and Youth With Cerebral Palsy](https://doi.org/10.1542/peds.2022-060055) (2022)
- <sub>`rehabi-104`, checked by an AI acting as a specialist</sub>

**Offer nerve root surgery or a baclofen pump to a child with leg spasticity from cerebral palsy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Botulinum toxin, bracing and therapy / Selective dorsal rhizotomy / Baclofen pump / Orthopedic surgery
- *It depends on:* gross motor level, spasticity versus dystonia, leg strength and control, age, hip and spine status, brain MRI pattern, family ability to do rehab
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AACPDM: dystonia in cerebral palsy; CPS: cerebral palsy care
- *Documents:* [Pharmacological and neurosurgical management of cerebral palsy and dystonia: Clinical practice…](https://doi.org/10.1111/dmcn.15921) (2024)
- <sub>`rehabi-012`, checked by an AI acting as a specialist</sub>

**Offer spine fusion for severe scoliosis in a non-walking child with cerebral palsy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Spine fusion / Seating changes and brace for comfort / Improve nutrition and lungs, then decide / No surgery with comfort focus
- *It depends on:* curve size and growth left, sitting and skin problems, lung function, nutrition, seizures, family goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CPS: cerebral palsy care
- *Documents:* [Care for children and youth with cerebral palsy (GMFCS levels III to V)](https://cps.ca/en/documents/position/care-for-children-and-youth-with-cerebral-palsy) (2023)
- <sub>`rehabi-105`, checked by an AI acting as a specialist</sub>

**Start a bone-strengthening drug in a non-walking child with cerebral palsy after a fracture?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Nutrition, vitamin D and standing program / Same plus bisphosphonate / Bone specialist referral / Check for abuse as well
- *It depends on:* force of fracture, earlier fractures, bone density by age, vitamin D and calcium, seizure drugs, kidney function and dental health
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AACPDM: osteoporosis in cerebral palsy
- *Documents:* [Care Pathways (index of current pathways)](https://www.aacpdm.org/publications/care-pathways)
- <sub>`rehabi-106`, checked by an AI acting as a specialist</sub>

**Which treatment for drooling in a child with cerebral palsy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Positioning and oral-motor therapy / Glycopyrrolate or patch / Botulinum toxin to saliva glands / Gland or duct surgery
- *It depends on:* skin and social burden, chest infections, constipation and urine retention, seizures, swallowing safety, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AACPDM: sialorrhea in cerebral palsy
- *Documents:* [Care Pathways (index of current pathways)](https://www.aacpdm.org/publications/care-pathways)
- <sub>`rehabi-107`, checked by an AI acting as a specialist</sub>

**Repeat botulinum toxin or stop in a child whose calf muscles keep tightening?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat with casting and therapy / Lengthen the interval / Stop and brace / Orthopedic or nerve root surgery referral
- *It depends on:* age, benefit from last dose, fixed tightness, walking level, swallowing and breathing problems, muscle wasting
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CPS: cerebral palsy care; FDA: botulinum toxin labels
- *Documents:* [Care for children and youth with cerebral palsy (GMFCS levels III to V)](https://cps.ca/en/documents/position/care-for-children-and-youth-with-cerebral-palsy) (2023)
- <sub>`rehabi-108`, checked by an AI acting as a specialist</sub>

**What to advise when parents ask about paid stem cell treatment for cerebral palsy?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Advise against unapproved paid treatment / Refer to a registered trial / Review proven therapies not yet tried
- *It depends on:* clinic type and product, trial registration, travel and cost, child's age and infection risk, treatments delayed, hopes
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* FDA: unapproved regenerative medicine products
- <sub>`rehabi-109`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cervical myelopathy</b> (1)</summary>

**Refer clumsy hands and an unsteady walk for spinal cord compression despite little neck pain?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Neck MRI soon then surgical referral / Same-day MRI and surgical call / Nerve testing for another cause / Brain imaging and blood tests for a mimic
- *It depends on:* reflexes, hand dexterity, gait, bladder change, MRI cord signal, symptom progression
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CSRS/AO Spine: degenerative cervical myelopathy; ACR: myelopathy imaging appropriateness
- *Documents:* [A Clinical Practice Guideline for the Management of Patients With Degenerative Cervical…](https://journals.sagepub.com/doi/10.1177/2192568217701914) (2017); [ACR Appropriateness Criteria® Myelopathy: 2026 Update](https://doi.org/10.1016/j.jacr.2026.06.003) (2026)
- <sub>`rehabi-013`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Concussion</b> (9)</summary>

**Order a head CT after a sports blow or fall when an adult is awake and talking?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Emergency head CT / Brain-wave device or blood protein test to help decide / Observe with return warnings / Home with clinic review
- *It depends on:* age, consciousness score, loss of consciousness or amnesia, vomiting, anticoagulant use, signs of skull fracture, dangerous mechanism
- *AI:* ▲ informs. Today: authorized product, such as BrainScope TBI
- *Guidance to check:* ACEP: mild traumatic brain injury
- *Documents:* [Clinical Policy: Critical Issues in the Management of Adult Patients Presenting to the…](https://doi.org/10.1016/j.annemergmed.2023.01.014) (2023)
- <sub>`rehabi-014`, checked by an AI acting as a specialist</sub>

**Order an MRI when concussion symptoms last months and the first CT was normal?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No imaging, treat symptoms / Standard brain MRI / Neck imaging for neck-related signs / Neuropsychology testing
- *It depends on:* new or worsening signs, focal exam findings, seizure, symptom pattern, cognitive test results, legal or work pressure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: head trauma imaging appropriateness; VA/DoD: mild traumatic brain injury
- *Documents:* [ACR Appropriateness Criteria® Head Trauma: 2021 Update](https://doi.org/10.1016/j.jacr.2021.01.006) (2021)
- <sub>`rehabi-110`, checked by an AI acting as a specialist</sub>

**Which treatment for dizziness that lasts weeks after a concussion?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Head repositioning maneuver / Balance and eye movement therapy / Neck therapy / Treat migraine or low standing pressure
- *It depends on:* spinning with head position, eye movement exam, neck pain and range, standing blood pressure, migraine features, anxiety
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: mild traumatic brain injury; Living Concussion Guidelines: adult concussion
- <sub>`rehabi-111`, checked by an AI acting as a specialist</sub>

**Which treatment for headaches lasting months after a concussion?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cut back overused pain medicine / Migraine preventive drug / Neck therapy and exercise / Nerve block at the back of the head
- *It depends on:* migraine or tension pattern, days of pain medicine use, neck findings, mood and sleep, pregnancy plans, warning signs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: mild traumatic brain injury; Living Concussion Guidelines: adult concussion
- <sub>`rehabi-112`, checked by an AI acting as a specialist</sub>

**Advise rest or light activity in the first days after an adult concussion?**

- *When:* Dose and deliver · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* A day or two of relative rest, then light activity / Light aerobic activity now below symptom limit / Longer time off hazardous tasks with recheck
- *It depends on:* days since injury, symptom level with activity, balance and fall risk, job hazards, bleeding risk, past concussions
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: mild traumatic brain injury; Living Concussion Guidelines: adult concussion
- <sub>`rehabi-113`, checked by an AI acting as a specialist</sub>

**Advise an adult to leave contact sport or high-exposure duty after repeated concussions?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Return after full recovery with shared review / Longer break, then retest / Change to a lower-exposure role / Retire from exposure
- *It depends on:* number and spacing, longer recovery or lighter blows each time, lasting symptoms, imaging abnormality, livelihood, personal values
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AMSSM: sport-related concussion; VA/DoD: mild traumatic brain injury
- *Documents:* [Consensus Statement on Traumatic Brain Injury in First Responders: The 1st International…](https://doi.org/10.1097/htr.0000000000001221) (2026)
- <sub>`rehabi-114`, checked by an AI acting as a specialist</sub>

**Clear an athlete to return to contact sport after a concussion?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Hold and continue graded steps / Clear for non-contact training / Clear for full contact
- *It depends on:* symptoms at rest and with exertion, balance and thinking tests against baseline, prior concussions, age, days since injury, school or work tolerance
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AMSSM: sport-related concussion; CDC: pediatric mild traumatic brain injury
- *Documents:* [Centers for Disease Control and Prevention Guideline on the Diagnosis and Management of Mild…](https://doi.org/10.1001/jamapediatrics.2018.2853) (2018)
- <sub>`rehabi-058`, checked by an AI acting as a specialist</sub>

**Refer an adult whose concussion symptoms last beyond a month?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Primary care plan with graded activity and recheck / Targeted therapy for the main symptom / Mental health referral / Multidisciplinary clinic
- *It depends on:* main symptom group, mood, sleep, neck exam, dizziness on testing, prior migraine
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: mild traumatic brain injury; Living Concussion Guidelines: adult concussion
- <sub>`rehabi-015`, checked by an AI acting as a specialist</sub>

**Send a child back to school after concussion now, with supports, or keep home longer?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Return now with a lighter load and breaks / Part days, then build up / Stay home a few more days and recheck / Refer when symptoms pass a month
- *It depends on:* days since injury, symptoms with reading or screens, headache and sleep, school demands and exams, prior concussions, mood
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: pediatric mild traumatic brain injury
- *Documents:* [Centers for Disease Control and Prevention Guideline on the Diagnosis and Management of Mild…](https://doi.org/10.1001/jamapediatrics.2018.2853) (2018)
- <sub>`rehabi-115`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Disorders of consciousness</b> (7)</summary>

**Treat as minimally conscious when bedside exams conflict after severe brain injury?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Clear sedating drugs, then repeat standardized exams / Repeat exams plus brain wave test or functional MRI / Treat as possibly aware while testing continues
- *It depends on:* serial standardized exam scores, visual tracking, sedating drugs, seizures, language or hearing loss, paralysis
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AAN: disorders of consciousness; ACRM: disorders of consciousness
- *Documents:* [Practice guideline update recommendations summary: Disorders of consciousness: Report of the…](https://doi.org/10.1212/wnl.0000000000005926) (2018)
- <sub>`rehabi-016`, checked by an AI acting as a specialist</sub>

**Check for hidden awareness through eye movement before calling a silent, still patient unconscious?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Test eye and blink commands now and set up a yes-no code / Clear sedating drugs then repeat the exam / Brain MRI plus brain wave test
- *It depends on:* stroke or injury in the brainstem, up and down eye movement, blinking to command, sedating or paralyzing drugs, hearing and language, repeat exam results
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAN: disorders of consciousness
- <sub>`rehabi-255`, draft</sub>

**Continue life support and rehab when recovery after severe brain injury is still uncertain?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Continue with a set review date / Specialized rehab program / Comfort-focused care
- *It depends on:* weeks since injury, trauma or oxygen loss cause, exam trend, MRI, patient values, complications
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAN: disorders of consciousness; ACRM: disorders of consciousness
- *Documents:* [Practice guideline update recommendations summary: Disorders of consciousness: Report of the…](https://doi.org/10.1212/wnl.0000000000005926) (2018)
- <sub>`rehabi-017`, checked by an AI acting as a specialist</sub>

**Start amantadine for a patient still barely conscious weeks after trauma?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start amantadine / Remove sedating drugs first / Continue therapy and observe
- *It depends on:* weeks since injury, seizure history, kidney function, agitation, exam score, cause of injury
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN: disorders of consciousness; ACRM: disorders of consciousness
- *Documents:* [Practice guideline update recommendations summary: Disorders of consciousness: Report of the…](https://doi.org/10.1212/wnl.0000000000005926) (2018)
- <sub>`rehabi-018`, checked by an AI acting as a specialist</sub>

**Try a second drug when amantadine has not helped a patient with a disorder of consciousness?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No further drug, continue therapy / Supervised single-dose zolpidem test / Stimulant or dopamine-type drug trial / Refer to a specialized center or trial
- *It depends on:* exam score trend, weeks since injury, cause, seizure risk, sedating drugs, family view of an uncertain benefit
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN: disorders of consciousness; ACRM: disorders of consciousness
- *Documents:* [Practice guideline update recommendations summary: Disorders of consciousness: Report of the…](https://doi.org/10.1212/wnl.0000000000005926) (2018)
- <sub>`rehabi-116`, checked by an AI acting as a specialist</sub>

**Treat for pain when an unresponsive patient grimaces or has a fast pulse during care?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Find and treat the source first / Pain medicine before care / Trial of regular pain medicine with repeat scoring
- *It depends on:* pain behavior scale, contracture, fracture or pressure wound, spasticity, storming spells, sedation effect on exams
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAN: disorders of consciousness; ACRM: disorders of consciousness
- *Documents:* [Practice guideline update recommendations summary: Disorders of consciousness: Report of the…](https://doi.org/10.1212/wnl.0000000000005926) (2018)
- <sub>`rehabi-117`, checked by an AI acting as a specialist</sub>

**Send a nursing facility resident labelled unaware for a fresh specialist review?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat standardized exams on site / Referral to a specialized program / Video specialist review / Keep current care with a set review date
- *It depends on:* time since injury, trauma or oxygen loss, new tracking or responses seen by family, sedating drugs, last standardized exam, medical stability
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN: disorders of consciousness; ACRM: disorders of consciousness
- *Documents:* [Practice guideline update recommendations summary: Disorders of consciousness: Report of the…](https://doi.org/10.1212/wnl.0000000000005926) (2018)
- <sub>`rehabi-118`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Electrodiagnostic testing</b> (7)</summary>

**Add nerve ultrasound when a nerve study is normal or cannot find the trapped site?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Nerve ultrasound of the suspected site / Repeat the nerve study with extra comparisons / MRI of the nerve / Treat without more tests
- *It depends on:* clear symptoms with normal study, past nerve surgery, swelling or lump, injury, severe nerve loss, trained operator
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AANEM: neuromuscular ultrasound in carpal tunnel syndrome
- <sub>`rehabi-119`, checked by an AI acting as a specialist</sub>

**Do nerve and needle studies on a weak infant, or send gene tests first?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Gene tests first / Nerve and needle studies now / Both together with emergency treatment for a likely cause / Brain MRI first
- *It depends on:* age and speed of onset, reflexes, newborn screen result, breathing or feeding trouble, constipation or honey exposure, family history
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AANEM: pediatric electrodiagnostic testing
- *Documents:* [Utility and practice of electrodiagnostic testing in the pediatric population: An AANEM…](https://doi.org/10.1002/mus.26752) (2020)
- <sub>`rehabi-120`, checked by an AI acting as a specialist</sub>

**Test now or wait three weeks after a new nerve injury before nerve and needle studies?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Wait until changes can show / Early baseline study now then repeat / Nerve ultrasound now / Urgent surgical exploration without waiting for tests
- *It depends on:* days since injury, weakness severity, open wound or fracture, surgery planned, need for a baseline, pain
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AANEM: recommended policy for electrodiagnostic medicine
- <sub>`rehabi-059`, checked by an AI acting as a specialist</sub>

**Which test next when the needle study shows a muscle disease pattern?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Antibody tests then muscle biopsy / Gene panel / Muscle MRI to choose a biopsy site / Stop the suspected drug and recheck
- *It depends on:* speed of onset, muscle enzyme level, statin or steroid use, skin rash, family history, swallowing or breathing weakness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AANEM: genetic testing in neuromuscular disease
- *Documents:* [The utility of genetic testing in neuromuscular disease: A consensus statement from the AANEM…](https://doi.org/10.1002/mus.25387) (2016)
- <sub>`rehabi-121`, checked by an AI acting as a specialist</sub>

**Does a normal needle study rule out a pinched nerve root?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Act on symptoms and MRI / Repeat the study in weeks / Look for a joint, muscle or vessel cause / Order the missing MRI
- *It depends on:* weeks since onset, weakness on exam, MRI match, number of muscles tested, past spine surgery, sensory symptoms only
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AANEM: cervical radiculopathy electrodiagnosis; NASS: lumbar disc herniation with radiculopathy
- <sub>`rehabi-122`, checked by an AI acting as a specialist</sub>

**Go ahead with nerve stimulation in a patient with a pacemaker, defibrillator or outside heart wire?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Usual study away from the device / Study with heart monitoring and cardiology advice / Needle study or ultrasound only / Defer the study
- *It depends on:* implanted or outside wire, device type, stimulation site near the chest, pacing dependence, need for the result, heart monitoring
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AANEM: risks in electrodiagnostic medicine
- <sub>`rehabi-123`, checked by an AI acting as a specialist</sub>

**Needle deep or paraspinal muscles in a patient on blood thinners or with low platelets?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Full study with small needle and pressure / Limit to superficial muscles / Nerve conduction only and defer needle study
- *It depends on:* anticoagulant and INR, platelet count, muscles needed for the diagnosis, lung or vessel nearby, prior bleeding, lymphedema
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AANEM: risks in electrodiagnostic medicine
- <sub>`rehabi-060`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Forms and certificates</b> (2)</summary>

**Sign a disabled parking permit as temporary, permanent or not at all?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Temporary with an end date / Permanent / Decline and explain / See the patient first
- *It depends on:* walking distance, oxygen or heart limits, expected recovery, aid used, state or provincial rule, still driving
- *AI:* ■ acts. Today: early research
- *Guidance to check:* State or provincial motor vehicle agency: parking permits; Local policy
- <sub>`rehabi-307`, draft</sub>

**Who checks that a home equipment order has arrived and fits before the patient leaves?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Delay discharge for the key item / Go home and the supplier delivers the same day / Lend hospital stock / Therapist checks fit at the first home visit
- *It depends on:* items not delivered, discharge date, supplier confirmation, training still needed, weekend discharge, item needed for safe transfers
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: discharge planning; Joint Commission: care transitions
- <sub>`rehabi-308`, draft</sub>

</details>

<details>
<summary><b>Goals of rehab</b> (1)</summary>

**Which goals to work on when the patient, the family and the team want different things?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Put the patient's goal first / Trial the disputed goal for a set time / Hold a family meeting / Bring in a mediator or ethics advice
- *It depends on:* patient's own priorities, able to decide, likely recovery, weeks of therapy left, home and carer limits, past roles and work
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CARF: rehabilitation standards; Local policy
- <sub>`rehabi-306`, draft</sub>

</details>

<details>
<summary><b>Hemiplegic shoulder pain</b> (4)</summary>

**Which support for a weak shoulder that is slipping out of joint after stroke?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Sling only when upright / Arm tray and positioning in chair and bed / Electrical stimulation plus positioning / Shoulder strapping
- *It depends on:* gap size, pain, arm swelling, walking or wheelchair use, spasticity, returning movement
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ASA: adult stroke rehabilitation and recovery
- *Documents:* [2026 Guideline for Adult Stroke Rehabilitation and Recovery: A Guideline From the American…](https://doi.org/10.1161/str.0000000000000536) (2026)
- <sub>`rehabi-124`, checked by an AI acting as a specialist</sub>

**Which check comes first for new pain in the weak shoulder after stroke?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Exam and shoulder ultrasound / X-ray for fracture or dislocation / Treat as regional pain syndrome from exam / Nerve studies for plexus injury
- *It depends on:* fall or pulled arm, gap at the joint, rotation range, muscle tone, hand swelling or color change, burning quality
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ASA: adult stroke rehabilitation and recovery; ACR: acute shoulder pain imaging appropriateness
- *Documents:* [2026 Guideline for Adult Stroke Rehabilitation and Recovery: A Guideline From the American…](https://doi.org/10.1161/str.0000000000000536) (2026)
- <sub>`rehabi-125`, checked by an AI acting as a specialist</sub>

**Offer a nerve stimulator for shoulder pain lasting months after stroke?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat injection with therapy / Temporary nerve stimulator / Permanent nerve stimulator / Surgical release for fixed tightness
- *It depends on:* months of pain, response to injections, tone and range, infection or bleeding risk, implanted devices, ability to manage a device
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ASA: adult stroke rehabilitation and recovery; FDA: peripheral nerve stimulator clearances for pain
- *Documents:* [2026 Guideline for Adult Stroke Rehabilitation and Recovery: A Guideline From the American…](https://doi.org/10.1161/str.0000000000000536) (2026)
- <sub>`rehabi-126`, checked by an AI acting as a specialist</sub>

**Which injection for hemiplegic shoulder pain that blocks therapy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Botulinum toxin to shoulder muscles / Nerve block above the shoulder blade / Steroid injection / No injection and continue therapy
- *It depends on:* spastic muscles, ultrasound findings, diabetes, anticoagulant use, prior injection response, range of motion
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ASA: adult stroke rehabilitation and recovery
- *Documents:* [2026 Guideline for Adult Stroke Rehabilitation and Recovery: A Guideline From the American…](https://doi.org/10.1161/str.0000000000000536) (2026)
- <sub>`rehabi-019`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hereditary nerve and muscle rehab</b> (5)</summary>

**Accept new weakness decades after polio as late decline, or look for another cause?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Needle study and spine MRI / Sleep and breathing tests / Pacing, braces and light exercise with recheck / Blood tests and drug review
- *It depends on:* speed and pattern of loss, numbness or reflex change, pain and overuse, sleep and breathing symptoms, thyroid and muscle enzyme tests, spine disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rehabi-127`, checked by an AI acting as a specialist</sub>

**Plan a long rehab stay early for a person who can't walk in the first week of Guillain-Barre?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Start the rehab hospital referral now / Ward therapy and repeat the score in days / Ventilator-capable rehab or long-term acute care / Home with outpatient therapy if walking returns
- *It depends on:* age, diarrhea before onset, limb strength score, breathing support, blood pressure and heart rate swings, therapy tolerance
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* Local policy
- *Documents:* [Predicting Outcome in Guillain-Barré Syndrome: International Validation of the Modified…](https://doi.org/10.1212/WNL.0000000000013139) (2022)
- <sub>`rehabi-250`, draft</sub>

**Operate on a growing spine curve in a boy with Duchenne who no longer walks?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Spinal fusion before lungs weaken / Watch with regular x-rays / Seating support without surgery
- *It depends on:* curve size and speed, lung capacity, heart pumping function, bone density and steroid use, sitting pain and balance, family goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* DMD Care Considerations Working Group: orthopedic and surgical management
- *Documents:* [Diagnosis and management of Duchenne muscular dystrophy, part 2: respiratory, cardiac, bone…](https://doi.org/10.1016/s1474-4422%2818%2930025-5) (2018)
- <sub>`rehabi-128`, checked by an AI acting as a specialist</sub>

**Which exercise plan for inherited muscle disease without causing overwork damage?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Moderate aerobic plan / Light strength work in stronger muscles plus aerobic / Stretching, water exercise and activity pacing only / Hold until heart and muscle breakdown tests are back
- *It depends on:* diagnosis, muscle strength grade, dark urine or cramps after effort, heart test results, fatigue, falls
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN: facioscapulohumeral muscular dystrophy; DMD Care Considerations Working Group: rehabilitation
- *Documents:* [Diagnosis and management of Duchenne muscular dystrophy, part 1: diagnosis, and neuromuscular,…](https://doi.org/10.1016/s1474-4422%2818%2930024-3) (2018)
- <sub>`rehabi-129`, checked by an AI acting as a specialist</sub>

**Which support for foot drop and ankle sprains in Charcot-Marie-Tooth disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Light off-the-shelf brace / Custom carbon brace / Shoe insert and high-top shoe with balance training / Foot surgery referral
- *It depends on:* calf and shin strength, foot flexible or fixed, skin feeling and sores, hand strength for straps, falls, activity goals
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rehabi-130`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Heterotopic ossification</b> (4)</summary>

**Give a drug to prevent new bone growth in the first weeks after spinal cord injury?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No drug and watch hip motion / Anti-inflammatory course with stomach protection / Bisphosphonate course
- *It depends on:* complete injury, spasticity, pressure wound or clot, kidney function and bleeding risk, blood thinner use, healing spine fusion
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Effectiveness of Prophylactic Interventions in Neurogenic Heterotopic Ossification (NHO): A…](https://doi.org/10.7759/cureus.27683) (2022); [The role of Bisphosphonates in the prevention and treatment of Heterotopic Ossification…](https://doi.org/10.1016/j.injury.2025.112357) (2025); [Risk factors and clinical correlations of heterotopic ossification following spinal cord…](https://doi.org/10.1186/s13018-026-06947-5) (2026)
- <sub>`rehabi-131`, checked by an AI acting as a specialist</sub>

**Which test when hip motion drops but the first x-ray is normal after spinal cord injury?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Bone scan / MRI or CT / Ultrasound of the hip / Repeat x-ray and blood tests in weeks
- *It depends on:* weeks since injury, warmth and swelling, clot test result, alkaline phosphatase and creatine kinase, fever, other fractures
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rehabi-132`, checked by an AI acting as a specialist</sub>

**Operate on new bone that locks a hip or elbow after spinal cord injury, brain injury or burn?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Range program and seating changes without surgery / Surgical removal now with a plan to prevent regrowth / Set a later surgery date and rescan / Early removal for nerve or skin damage
- *It depends on:* function loss, bone maturity on imaging, nerve or skin pressure, time since injury, spasticity, infection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Recurrence of neurogenic heterotopic ossification after surgical excision and preventive…](https://doi.org/10.1080/10790268.2025.2571821) (2026)
- <sub>`rehabi-020`, checked by an AI acting as a specialist</sub>

**Which plan to stop regrowth after surgery to remove unwanted bone?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Anti-inflammatory drug / Single radiation treatment / Bisphosphonate / Early motion with no added treatment
- *It depends on:* bone activity before surgery, wound healing and infection, kidney function and ulcer risk, age and pregnancy plans, blood thinner use, past regrowth
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Recurrence of neurogenic heterotopic ossification after surgical excision and preventive…](https://doi.org/10.1080/10790268.2025.2571821) (2026)
- <sub>`rehabi-133`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Infant torticollis</b> (1)</summary>

**Order imaging or refer an infant with a tilted head, or start therapy alone?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Physical therapy and home program / Neck ultrasound or x-ray first / Refer to specialist for non-muscular cause
- *It depends on:* age, neck mass, range of rotation, skull shape, hip exam, eye or neurologic signs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APTA: congenital muscular torticollis
- *Documents:* [Physical Therapy Management of Congenital Muscular Torticollis: A 2024 Evidence-Based Clinical…](https://doi.org/10.1097/pep.0000000000001114) (2024)
- <sub>`rehabi-061`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Knee osteoarthritis</b> (1)</summary>

**Which injection or nerve procedure, if any, for knee arthritis pain despite exercise?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue exercise, weight loss and anti-inflammatory drug / Steroid injection / Knee nerve ablation after a test block / Joint replacement referral
- *It depends on:* x-ray severity, joint swelling, diabetes control, body weight, planned knee replacement date, prior injection response
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOS: knee osteoarthritis; ACR (rheumatology): osteoarthritis
- *Documents:* [AAOS Clinical Practice Guideline Summary: Management of Osteoarthritis of the Knee…](https://doi.org/10.5435/jaaos-d-21-01233) (2022); [2019 American College of Rheumatology/Arthritis Foundation Guideline for the Management of…](https://doi.org/10.1002/art.41142) (2020)
- <sub>`rehabi-134`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Limb difference in children</b> (1)</summary>

**Fit a first artificial arm on a baby born without a hand, or wait?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Simple passive arm around the time of sitting / Therapy without a device and regular review / Activity-specific device later when the child asks
- *It depends on:* age and sitting balance, level of the missing limb, one or both sides, skin feeling used for play, family wishes, access to a children's limb clinic
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rehabi-266`, draft</sub>

</details>

<details>
<summary><b>Long COVID and chronic fatigue</b> (3)</summary>

**Test the heart and lungs before rehab in long COVID with breathlessness or chest pain?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* ECG, blood tests and walking oxygen first / Echocardiogram and lung function tests / Emergency clot or heart evaluation / Begin gentle paced activity
- *It depends on:* oxygen drop on walking, chest pain or fainting, hospital stay for COVID, leg swelling, heart rate on standing, past heart or lung disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAPM&amp;R: long COVID breathing discomfort; ACC: cardiovascular sequelae of COVID-19
- <sub>`rehabi-135`, checked by an AI acting as a specialist</sub>

**Use pacing or gradual exercise for fatigue that lasts after COVID-19?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pacing within energy limits / Slow symptom-limited exercise / Reclined exercise with heart rate limits / Treat sleep, pain or anemia first
- *It depends on:* crash a day after effort, heart rate on standing, sleep, mood, heart or lung injury, activity on a normal day
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAPM&amp;R: long COVID fatigue; CDC: chronic fatigue syndrome
- *Documents:* [Response to letter to the editor regarding "Multi-Disciplinary collaborative consensus…](https://doi.org/10.1002/pmrj.12719) (2021)
- <sub>`rehabi-136`, checked by an AI acting as a specialist</sub>

**Which help first for brain fog that keeps a person with long COVID off work?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat sleep, mood and drug causes / Cognitive rehab with pacing / Off-label drug or trial referral / Brain imaging or neurology referral
- *It depends on:* sleep and mood, sedating or anticholinergic drugs, crash after mental effort, thinking test result, stroke or seizure signs, job demands
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAPM&amp;R: long COVID cognitive symptoms
- <sub>`rehabi-137`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Low back pain</b> (10)</summary>

**Order an MRI for a young athlete whose back hurts on arching backward?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI now and stop sport meanwhile / X-ray first / Rest from sport and therapy without imaging / Limited CT if MRI is unclear
- *It depends on:* weeks of pain, sport and training load, night pain or fever, leg weakness, exam on one-leg arching, X-ray result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: back pain in children imaging appropriateness
- <sub>`rehabi-138`, checked by an AI acting as a specialist</sub>

**Order an emergency MRI for back pain with new leg weakness or bladder trouble?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Emergency MRI and surgical call / Urgent MRI within days / Bladder scan now then decide on MRI tonight
- *It depends on:* leg strength, saddle numbness, bladder residual volume, bowel control, cancer or infection risk, recent spine procedure on blood thinner
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: low back pain imaging appropriateness; NASS: lumbar disc herniation with radiculopathy
- *Documents:* [ACR Appropriateness Criteria® Low Back Pain: 2021 Update](https://doi.org/10.1016/j.jacr.2021.08.002) (2021)
- <sub>`rehabi-021`, checked by an AI acting as a specialist</sub>

**Treat back or pelvic pain in pregnancy as joint strain, or look for another cause first?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Exercise therapy with a pelvic belt / Same-day obstetric check for labor or bleeding / Urine test and kidney check / Emergency MRI without contrast
- *It depends on:* weeks of pregnancy, pain that comes in waves, bleeding, fever or urine symptoms, leg weakness or numb saddle area, pain on standing on one leg
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APTA: pelvic girdle pain in pregnancy; ACR: low back pain imaging appropriateness
- <sub>`rehabi-139`, checked by an AI acting as a specialist</sub>

**Send a person with back pain and a high risk questionnaire score to psychology-informed therapy?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Usual exercise therapy / Psychology-informed physical therapy / Cognitive behavioral therapy referral / Self-care and rescore in weeks
- *It depends on:* risk score, fear of movement, low mood, weeks off work, warning signs excluded, therapy access
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* VA/DoD: low back pain
- *Documents:* [Diagnosis and Treatment of Low Back Pain: Synopsis of the 2021 US Department of Veterans…](https://doi.org/10.1097/phm.0000000000002356) (2024)
- <sub>`rehabi-140`, checked by an AI acting as a specialist</sub>

**Go to radiofrequency nerve ablation after one test block, or require two?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Second confirming block / Ablation after one positive block / Stop blocks and return to exercise care
- *It depends on:* pain relief percent and duration after block, pain on extension, imaging, prior fusion, anticoagulant use, mood and opioid use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASRA: lumbar facet joint pain interventions
- <sub>`rehabi-062`, checked by an AI acting as a specialist</sub>

**Offer an epidural steroid injection for leg pain from a pinched lumbar nerve?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Exercise and time / Epidural steroid injection / Surgical referral
- *It depends on:* symptom duration, weakness, MRI match, anticoagulant use, diabetes, infection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NASS: lumbar disc herniation with radiculopathy; FDA: epidural corticosteroid injection warning
- *Documents:* [The American Society of Pain and Neuroscience (ASPN) Evidence-Based Clinical Guideline of…](https://doi.org/10.2147/jpr.s386879) (2022)
- <sub>`rehabi-022`, checked by an AI acting as a specialist</sub>

**Refer for an implanted stimulator of the deep back muscles in chronic back pain?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Supervised muscle retraining / Implanted muscle stimulator / Nerve ablation assessment / Team pain program
- *It depends on:* deep muscle weakness on testing or MRI, failed therapy and drugs, no surgical cause, past spine surgery, infection risk, future MRI needs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: ReActiv8 implant approval
- <sub>`rehabi-141`, checked by an AI acting as a specialist</sub>

**Refer to an intensive team pain program instead of one more injection or drug?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue single treatments / Team program with exercise and behavioral care / Step-down program by telehealth / Surgical opinion first
- *It depends on:* months of pain, work loss, mood and sleep, opioid use, treatments already failed, a surgical cause ruled out
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: low back pain
- *Documents:* [Diagnosis and Treatment of Low Back Pain: Synopsis of the 2021 US Department of Veterans…](https://doi.org/10.1097/phm.0000000000002356) (2024)
- <sub>`rehabi-142`, checked by an AI acting as a specialist</sub>

**Which drug, if any, for chronic back pain when anti-inflammatory tablets fail or are unsafe?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No drug and more active therapy / Duloxetine / Short muscle relaxant course for a flare / Time-limited opioid trial with agreed review
- *It depends on:* liver and kidney function, mood, other sedatives or opioids, falls and age, drugs tried, nerve-type leg pain
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: low back pain; ACP: noninvasive treatment of low back pain
- *Documents:* [Noninvasive Treatments for Acute, Subacute, and Chronic Low Back Pain: A Clinical Practice…](https://doi.org/10.7326/m16-2367) (2017); [Diagnosis and Treatment of Low Back Pain: Synopsis of the 2021 US Department of Veterans…](https://doi.org/10.1097/phm.0000000000002356) (2024)
- <sub>`rehabi-143`, checked by an AI acting as a specialist</sub>

**Which first active care for new back pain without warning signs?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stay active with heat and self-care / Exercise therapy / Spinal manipulation or massage / Acupuncture
- *It depends on:* leg pain or weakness, days since onset, fear of movement, job demands, pregnancy, past response to hands-on care
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Academy of Pain Medicine: acute low back pain; ACP: noninvasive treatment of low back pain
- *Documents:* [Assessment and Treatment of Acute Low Back Pain: A Multidisciplinary Clinical Practice…](https://doi.org/10.1093/pm/pnag110) (2026)
- <sub>`rehabi-144`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Mood and thinking after stroke</b> (6)</summary>

**Which way to check for depression when a stroke or brain injury patient cannot answer questions?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Observer-rated scale / Picture or yes-no tool with speech therapist / Mental health assessment now
- *It depends on:* aphasia severity, ability to point or nod, crying or refusal of therapy, sleep and appetite, past depression, family report
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AHA/ASA: adult stroke rehabilitation and recovery; Canadian Stroke Best Practices: mood, cognition and fatigue
- *Documents:* [2026 Guideline for Adult Stroke Rehabilitation and Recovery: A Guideline From the American…](https://doi.org/10.1161/str.0000000000000536) (2026)
- <sub>`rehabi-145`, checked by an AI acting as a specialist</sub>

**Start methylphenidate for slow thinking or poor attention after brain injury?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Strategy training and drug review first / Strategy training plus methylphenidate trial / Amantadine trial / Sleep study first
- *It depends on:* weeks since injury, sleep quality, sedating drugs, blood pressure and heart disease, agitation or psychosis, substance use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAN-TBI: rehabilitation of moderate to severe traumatic brain injury
- <sub>`rehabi-146`, checked by an AI acting as a specialist</sub>

**Treat sudden uncontrolled crying or laughing after stroke or brain injury with a drug?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Explain and watch / Serotonin antidepressant / Dextromethorphan with quinidine
- *It depends on:* mismatch with real mood, frequency and distress, depression, QT interval and heart block, interacting drugs, falls
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ASA: adult stroke rehabilitation and recovery; FDA: dextromethorphan and quinidine label
- *Documents:* [2026 Guideline for Adult Stroke Rehabilitation and Recovery: A Guideline From the American…](https://doi.org/10.1161/str.0000000000000536) (2026)
- <sub>`rehabi-147`, checked by an AI acting as a specialist</sub>

**Try a drug for loss of drive after brain injury or stroke when mood is not low?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Activity plan and removal of dulling drugs / Stimulant trial / Dopamine-type drug trial / Treat hidden depression
- *It depends on:* depression screen, dulling drugs, sleep, thyroid and other hormone levels, seizure and heart history, effect on therapy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAN-TBI: rehabilitation of moderate to severe traumatic brain injury
- *Documents:* [Updated Canadian Clinical Practice Guideline for the Rehabilitation of Adults With Moderate to…](https://doi.org/10.1097/htr.0000000000000973) (2024)
- <sub>`rehabi-148`, checked by an AI acting as a specialist</sub>

**Which treatment for depression after a stroke or brain injury?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Talking therapy and activity plan / Serotonin antidepressant / Antidepressant plus therapy / Urgent psychiatric review for suicide risk
- *It depends on:* severity and suicidal thoughts, seizure history, sodium level, bleeding risk and antithrombotics, language and thinking limits, QT interval
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: adult stroke rehabilitation and recovery; CAN-TBI: rehabilitation of moderate to severe traumatic brain injury
- *Documents:* [2026 Guideline for Adult Stroke Rehabilitation and Recovery: A Guideline From the American…](https://doi.org/10.1161/str.0000000000000536) (2026); [Updated Canadian Clinical Practice Guideline for the Rehabilitation of Adults With Moderate to…](https://doi.org/10.1097/htr.0000000000000961) (2024)
- <sub>`rehabi-149`, checked by an AI acting as a specialist</sub>

**Return to work now, in stages or in a different role after stroke or brain injury?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Graded return with job changes / Vocational rehabilitation first / Different role / Disability benefits for now
- *It depends on:* job demands and safety risk, attention and speed on testing, fatigue, vision and driving, employer flexibility, income and benefits
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ASA: adult stroke rehabilitation and recovery; CAN-TBI: rehabilitation of moderate to severe traumatic brain injury
- *Documents:* [2026 Guideline for Adult Stroke Rehabilitation and Recovery: A Guideline From the American…](https://doi.org/10.1161/str.0000000000000536) (2026)
- <sub>`rehabi-150`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Motor neuron disease</b> (1)</summary>

**Does this needle study support motor neuron disease or a treatable mimic?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Refer to a motor neuron disease clinic / Extend needle study to more regions / Test for conduction block and immune neuropathy / Repeat study in months
- *It depends on:* regions with active and chronic denervation, fasciculations, conduction block, sensory responses, upper motor neuron signs, neck MRI
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AANEM: multifocal motor neuropathy
- <sub>`rehabi-064`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Multiple sclerosis and Parkinson rehab</b> (4)</summary>

**Is sudden leg weakness in multiple sclerosis a new attack or a flare from heat or infection?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Cool, rest and treat infection, then recheck / MRI and neurology call for steroids / Do both when severe or unclear
- *It depends on:* hours or days of symptoms, fever or hot room, urine test, new signs on exam, bladder change, immune-suppressing drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* National MS Society: relapse management
- <sub>`rehabi-152`, checked by an AI acting as a specialist</sub>

**Add a wakefulness drug for fatigue in multiple sclerosis, or treat causes and train first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat sleep, mood and drug causes first / Exercise and energy-saving program / Fatigue-focused talking therapy / Time-limited drug trial added to these
- *It depends on:* sleep apnea or night bladder trips, depression, sedating drugs, thyroid and iron tests, heart disease, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* National MS Society: fatigue
- <sub>`rehabi-153`, checked by an AI acting as a specialist</sub>

**Start dalfampridine for slow walking in multiple sclerosis?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Timed trial and stop if no gain / Gait training and aids without the drug / Treat spasticity or foot drop first / Drug trial plus gait training
- *It depends on:* timed walk, seizure history, eGFR, urine infection, bupropion or other seizure-lowering drugs, spasticity
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: dalfampridine label
- <sub>`rehabi-154`, checked by an AI acting as a specialist</sub>

**Add palliative care to rehab for advanced multiple sclerosis, Parkinson or muscle disease?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Joint rehab and palliative care visits / Goals talk by the rehab team first / Rehab only with agreed triggers for referral / Hospice referral
- *It depends on:* falling weight or swallowing, repeated chest infections, pain and distress, hospital stays in the past year, caregiver strain, stated wishes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`rehabi-256`, draft</sub>

</details>

<details>
<summary><b>Neck, shoulder and tendon pain</b> (6)</summary>

**Hold neck manipulation when neck pain comes with a new headache or dizziness?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Hold and send for emergency neck artery imaging / Gentle exercise with no manipulation / Proceed after a clear nerve and artery screen
- *It depends on:* sudden or unusual pain, double vision or facial numbness, unequal pupils, recent neck injury, stroke risks, reflexes and walking
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: cervical artery dissection
- *Documents:* [Recommendations for Mobilization and Manipulation Treatment and Screening for Vascular…](https://doi.org/10.1093/ptj/pzae179) (2025)
- <sub>`rehabi-155`, checked by an AI acting as a specialist</sub>

**Order a neck MRI now for new arm pain and tingling, or treat first?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Therapy and recheck in weeks / MRI now / Nerve and needle studies / Urgent MRI with surgical call
- *It depends on:* arm weakness, walking or hand clumsiness, fever or cancer history, weeks of pain, injury, neck surgery in the past
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: cervical radiculopathy imaging appropriateness
- <sub>`rehabi-156`, checked by an AI acting as a specialist</sub>

**Inject a tennis elbow that still hurts after weeks of rest?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Loading exercise and time / Steroid injection after warning about relapse / Platelet injection or needle tendon treatment / Surgical referral
- *It depends on:* months of pain, exercise program completed, job or sport load, past steroid injection, tendon tear on ultrasound, neck or nerve cause
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APTA: lateral elbow pain
- <sub>`rehabi-157`, checked by an AI acting as a specialist</sub>

**Which next treatment for outer hip pain that keeps waking an adult at night?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Education and hip-loading exercise / One steroid injection / Shock wave treatment / MRI for tendon tear or hidden fracture
- *It depends on:* weakness lifting the leg sideways, limp, past steroid injections, bone density and femur fracture risk, back pain, menopause
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rehabi-158`, checked by an AI acting as a specialist</sub>

**Inject or needle a tender muscle knot for neck or shoulder pain that lasts?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Exercise and posture work / Dry needling plus exercise / Local anesthetic injection plus exercise / Look for a neck, joint or widespread pain cause
- *It depends on:* weeks of pain, exercise already tried, arm weakness or numbness, blood thinner use, site over the lung, widespread pain
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rehabi-260`, draft</sub>

**Advise early movement or a short time in a collar after whiplash with no fracture?**

- *When:* Dose and deliver · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Early movement and usual activity / Supervised neck exercise program / Collar for a few days with an end date / Recheck for missed ligament injury
- *It depends on:* pain level, nerve signs in the arm, neck rotation, days since crash, distress, past neck surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APTA: neck pain; Ontario Protocol for Traffic Injury Management: neck pain
- *Documents:* [Neck Pain: Revision 2017](https://doi.org/10.2519/jospt.2017.0302) (2017)
- <sub>`rehabi-159`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Nerve entrapment and radiculopathy</b> (4)</summary>

**Treat a wrist drop found on waking as a pressed nerve, or as a stroke?**

- *When:* Triage · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Emergency stroke evaluation / Wrist splint and recheck in weeks / Nerve studies after three weeks / Nerve ultrasound and surgical referral
- *It depends on:* time last known well, face or speech change, finger grip with the wrist supported, elbow straightening, numb back of hand, alcohol or deep sleep, vascular risks
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke
- <sub>`rehabi-160`, checked by an AI acting as a specialist</sub>

**Order nerve conduction tests and needle study for hand numbness that looks typical for carpal tunnel?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Treat without testing / Nerve conduction studies / Nerve conduction plus needle study / Nerve ultrasound
- *It depends on:* symptom pattern, thumb weakness, diabetes, neck pain, prior surgery, plan for surgery
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAOS: carpal tunnel syndrome; AANEM: carpal tunnel electrodiagnosis
- *Documents:* [American Academy of Orthopaedic Surgeons/ASSH Clinical Practice Guideline Summary Management…](https://doi.org/10.5435/jaaos-d-24-01179) (2025); [AAOS Clinical Practice Guidelines for Carpal Tunnel Syndrome: Synopsis and Practice…](https://doi.org/10.1007/s11606-026-10968-5) (2026)
- <sub>`rehabi-023`, checked by an AI acting as a specialist</sub>

**Is a new foot drop coming from the knee, the back or higher up?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Nerve and needle studies / Spine MRI now / Knee ultrasound or MRI for a cyst / Emergency brain or cord imaging
- *It depends on:* foot turning-in strength, back or leg pain, numb area, leg crossing or weight loss, reflexes and tone, bladder change
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AANEM: peroneal neuropathy electrodiagnosis; ACR: low back pain imaging appropriateness
- <sub>`rehabi-161`, checked by an AI acting as a specialist</sub>

**Follow symptoms or the test grade when a mild nerve study does not fit severe hand numbness?**

- *When:* Risk and prognosis · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Refer for release on symptoms / Repeat or widen the nerve study / Steroid injection as a trial / Look for a neck or general nerve cause
- *It depends on:* nerve test grade, thumb muscle wasting, night waking, response to splint or injection, neck pain, diabetes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AANEM: carpal tunnel syndrome severity grading; AAOS: carpal tunnel syndrome
- *Documents:* [AANEM Consensus-Based Guideline for Grading the Severity of Carpal Tunnel Syndrome](https://doi.org/10.1002/mus.70384) (2026)
- <sub>`rehabi-162`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Neurogenic bladder</b> (10)</summary>

**What to change when a catheter user keeps getting true urine infections?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Correct technique, volumes and catheter type / Image kidneys and bladder and repeat pressure test / Bladder washouts with saline or antibiotic / Treat each infection and make no change
- *It depends on:* proof of symptoms with each culture, bladder volumes, technique and catheter type, bladder pressure, stones, kidney swelling
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: adult neurogenic lower urinary tract dysfunction
- *Documents:* [The AUA/SUFU Guideline on Adult Neurogenic Lower Urinary Tract Dysfunction: Diagnosis and…](https://doi.org/10.1097/ju.0000000000002235) (2021); [The AUA/SUFU Guideline on Adult Neurogenic Lower Urinary Tract Dysfunction: Treatment and…](https://doi.org/10.1097/ju.0000000000002239) (2021)
- <sub>`rehabi-163`, checked by an AI acting as a specialist</sub>

**Look inside the bladder for cancer when a long-term catheter user has blood in the urine?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Bladder scope plus kidney imaging now / Treat infection or trauma and recheck soon / Stone imaging first then scope
- *It depends on:* years of catheter use, smoking, visible blood or clots, recent catheter trauma, infection signs, stone history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: microscopic hematuria; AUA: adult neurogenic lower urinary tract dysfunction
- *Documents:* [The AUA/SUFU Guideline on Adult Neurogenic Lower Urinary Tract Dysfunction: Diagnosis and…](https://doi.org/10.1097/ju.0000000000002235) (2021)
- <sub>`rehabi-164`, checked by an AI acting as a specialist</sub>

**Does bacteria in the urine of a catheter user need antibiotics?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* No treatment / Change catheter and culture / Start antibiotics after culture
- *It depends on:* fever, new spasms or dysreflexia, urine change alone, catheter type, pregnancy, planned urologic procedure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: asymptomatic bacteriuria; AUA: adult neurogenic lower urinary tract dysfunction
- *Documents:* [The AUA/SUFU Guideline on Adult Neurogenic Lower Urinary Tract Dysfunction: Diagnosis and…](https://doi.org/10.1097/ju.0000000000002235) (2021); [The AUA/SUFU Guideline on Adult Neurogenic Lower Urinary Tract Dysfunction: Treatment and…](https://doi.org/10.1097/ju.0000000000002239) (2021)
- <sub>`rehabi-024`, checked by an AI acting as a specialist</sub>

**Settle on long-term catheter care, or wait for bladder recovery, in the first year after cord injury?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Intermittent catheters now with planned retesting / Supervised voiding trial with leftover urine checks / Long-term plan now because recovery is unlikely
- *It depends on:* leg muscle scores, injury completeness, feeling around the anus, months since injury, bladder pressure and leftover urine, kidney swelling
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AUA: adult neurogenic lower urinary tract dysfunction
- <sub>`rehabi-253`, draft</sub>

**Choose intermittent catheters or a permanent catheter after spinal cord injury?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Intermittent catheterization / Suprapubic catheter / Urethral catheter / Reflex voiding with external catheter
- *It depends on:* hand function, caregiver help, urethral damage, bladder pressure, fluid intake, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: adult neurogenic lower urinary tract dysfunction; Paralyzed Veterans of America: bladder management
- *Documents:* [The AUA/SUFU Guideline on Adult Neurogenic Lower Urinary Tract Dysfunction: Treatment and…](https://doi.org/10.1097/ju.0000000000002239) (2021)
- <sub>`rehabi-025`, checked by an AI acting as a specialist</sub>

**Go to bladder toxin injections or surgery when pills leave bladder pressure high?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Toxin injection into the bladder / Continuous catheter drainage / Bladder enlargement with or without a belly catheter channel / Sphincter surgery with external catheter
- *It depends on:* repeat pressure test, kidney swelling, hand function, breathing or swallowing weakness, dysreflexia, bowel disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: adult neurogenic lower urinary tract dysfunction; FDA: botulinum toxin labels
- *Documents:* [The AUA/SUFU Guideline on Adult Neurogenic Lower Urinary Tract Dysfunction: Treatment and…](https://doi.org/10.1097/ju.0000000000002239) (2021)
- <sub>`rehabi-165`, checked by an AI acting as a specialist</sub>

**Which drug first for high bladder pressure or leaks in a person who catheterizes?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Beta-3 bladder drug / Anticholinergic pill or patch / Both together / Anticholinergic placed in the bladder
- *It depends on:* age and memory, constipation, blood pressure, dry mouth, other anticholinergic drugs, kidney swelling
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: adult neurogenic lower urinary tract dysfunction
- *Documents:* [The AUA/SUFU Guideline on Adult Neurogenic Lower Urinary Tract Dysfunction: Treatment and…](https://doi.org/10.1097/ju.0000000000002239) (2021)
- <sub>`rehabi-166`, checked by an AI acting as a specialist</sub>

**Repeat bladder pressure tests on a schedule when a paralyzed patient has no new symptoms?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat pressure test at a set interval / Kidney ultrasound and blood tests, pressure test only on change / No routine tests while low risk
- *It depends on:* last bladder pressure and stretch, risk group, kidney swelling, kidney function, emptying method, treatment change since last test
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: adult neurogenic lower urinary tract dysfunction
- *Documents:* [The AUA/SUFU Guideline on Adult Neurogenic Lower Urinary Tract Dysfunction: Diagnosis and…](https://doi.org/10.1097/ju.0000000000002235) (2021)
- <sub>`rehabi-167`, checked by an AI acting as a specialist</sub>

**Take out the bladder catheter on the first day of a rehab stay?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove it today and scan the bladder / Change to intermittent catheters / Keep it with a review date
- *It depends on:* reason it was placed, spinal cord level, awareness of fullness, open groin or tailbone wound, urine output, nurses able to do timed scans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: catheter-associated urinary infection prevention; AUA/SUFU: neurogenic bladder
- <sub>`rehabi-279`, draft</sub>

**How often to scan the bladder and drain it after the catheter comes out?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Scan after each void / Drain on a set clock / Scan only when no urine for hours / Stop scanning after repeated low readings
- *It depends on:* volume passed, volume left behind, hours since last emptied, fluid intake, dysreflexia risk, leaks at night
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/SUFU: neurogenic bladder; WOCN: bladder management
- <sub>`rehabi-280`, draft</sub>

</details>

<details>
<summary><b>Neurogenic bowel</b> (5)</summary>

**Is new liquid stool in a paralyzed patient overflow from blockage or true diarrhea?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Rectal exam and belly x-ray, then clear the bowel / Stool infection test and stop laxatives / Emergency CT and surgical review
- *It depends on:* days since formed stool, rectal exam, belly swelling and vomiting, recent antibiotics, tube feeds and laxatives, fever or dysreflexia
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Paralyzed Veterans of America: neurogenic bowel dysfunction
- <sub>`rehabi-168`, checked by an AI acting as a specialist</sub>

**Build the bowel program on rectal stimulation or on manual emptying?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Suppository or mini-enema with finger stimulation / Manual removal of firm stool / Irrigation from the start / Oral laxatives and timed sitting only
- *It depends on:* anal tone and reflexes, injury level, stool firmness, hand function, dysreflexia with stimulation, toilet or bed care
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Paralyzed Veterans of America: neurogenic bowel dysfunction
- <sub>`rehabi-169`, checked by an AI acting as a specialist</sub>

**Step up the bowel program when accidents or long sessions continue?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Adjust diet, laxatives and timing / Transanal irrigation / Refer for appendix or colon stoma
- *It depends on:* reflexic or flaccid bowel, session length, stool form, hemorrhoids, hand function, dysreflexia with stimulation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Paralyzed Veterans of America: neurogenic bowel dysfunction
- <sub>`rehabi-026`, checked by an AI acting as a specialist</sub>

**Prepare the bowel for colonoscopy at home or in hospital in a person with paralysis?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Longer preparation in hospital / Longer preparation at home with a caregiver / Stool-based test when only screening is due
- *It depends on:* past failed preparation, injury level and dysreflexia, transfers and caregiver help, skin risk, kidney function, reason for the test
- *AI:* ● recommends. Today: early research
- *Guidance to check:* US Multi-Society Task Force: bowel preparation for colonoscopy
- *Documents:* [Optimizing Bowel Preparation Quality for Colonoscopy: Consensus Recommendations by the US…](https://doi.org/10.14309/ajg.0000000000003287) (2025)
- <sub>`rehabi-170`, checked by an AI acting as a specialist</sub>

**Plan the bowel program for the morning or the evening?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Morning after breakfast / Evening / Every other day at a fixed time
- *It depends on:* habit before injury, carer visit times, work or school start, length of each session, meal timing, accidents by day
- *AI:* ■ acts. Today: early research
- *Guidance to check:* PVA Consortium for Spinal Cord Medicine: neurogenic bowel
- <sub>`rehabi-281`, draft</sub>

</details>

<details>
<summary><b>Neuromuscular breathing weakness</b> (6)</summary>

**Give oxygen alone when the oxygen level drops in a patient with neuromuscular weakness?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Clear mucus with cough assist first / Start or increase mask ventilation, adding oxygen only as needed / ICU transfer for possible intubation / Oxygen for comfort only
- *It depends on:* carbon dioxide, mucus and cough strength, alertness, usual ventilator use, chest x-ray, comfort or full care plan
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CHEST: respiratory management of neuromuscular weakness
- *Documents:* [Respiratory Management of Patients With Neuromuscular Weakness: An American College of Chest…](https://doi.org/10.1016/j.chest.2023.03.011) (2023)
- <sub>`rehabi-171`, checked by an AI acting as a specialist</sub>

**Move a patient with rising neck weakness and shallow breathing to the ICU before gases worsen?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ICU transfer now / Step-down unit with hourly breathing tests / Noninvasive ventilation with close monitoring
- *It depends on:* forced vital capacity trend, cough strength, breathing rate, swallowing, carbon dioxide, level of injury or diagnosis
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Paralyzed Veterans of America: respiratory management
- <sub>`rehabi-027`, checked by an AI acting as a specialist</sub>

**Which breathing tests when a weak patient cannot seal the mouthpiece or sleeps poorly?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Nose sniff or mask-based strength test / Overnight oxygen and carbon dioxide recording / Lab sleep study / Repeat standard lung tests on schedule
- *It depends on:* sitting and lying lung capacity, lip strength, morning headache, daytime carbon dioxide, disease type and pace, access to a lab
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CHEST: respiratory management of neuromuscular weakness
- *Documents:* [Respiratory Management of Patients With Neuromuscular Weakness: An American College of Chest…](https://doi.org/10.1016/j.chest.2023.03.011) (2023)
- <sub>`rehabi-172`, checked by an AI acting as a specialist</sub>

**Go ahead with planned surgery when lung strength is low in a neuromuscular disease?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Train on mask ventilation and cough assist, then operate / Go ahead with planned ICU mask support / Use regional anesthesia or a smaller operation / Do not operate
- *It depends on:* lung capacity and cough flow, carbon dioxide, heart pumping function, disease type and unsafe anesthesia drugs, swallowing, benefit of surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CHEST: anesthesia or sedation in Duchenne muscular dystrophy
- *Documents:* [Diagnosis and management of Duchenne muscular dystrophy, part 2: respiratory, cardiac, bone…](https://doi.org/10.1016/s1474-4422%2818%2930025-5) (2018)
- <sub>`rehabi-173`, checked by an AI acting as a specialist</sub>

**Start cough assist or night ventilation in a child with neuromuscular weakness?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Monitor with repeat lung tests / Breath stacking with manual assisted cough / Cough assist device / Night noninvasive ventilation plus cough assist
- *It depends on:* vital capacity, peak cough flow, sleep study carbon dioxide, chest infections, swallowing, scoliosis
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CHEST: respiratory management of neuromuscular weakness
- *Documents:* [Respiratory Management of Patients With Neuromuscular Weakness: An American College of Chest…](https://doi.org/10.1016/j.chest.2023.03.011) (2023)
- <sub>`rehabi-065`, checked by an AI acting as a specialist</sub>

**Clear a ventilator or cough assist user with weak breathing muscles for air travel?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Fly with own ventilator and spare battery / Low-oxygen test before deciding / Fly with ventilator plus oxygen / Delay or travel by land
- *It depends on:* resting oxygen and carbon dioxide, lung capacity, hours of ventilation, flight length, battery and airline approval, recent chest infection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rehabi-174`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Outpatient and home therapy</b> (5)</summary>

**Give follow-up therapy by video, in the clinic or at home?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Video / Clinic / Home visit / Mix of video and clinic
- *It depends on:* falls risk when alone, need for hands-on treatment, helper present, internet and camera, travel distance, state license rules
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APTA: telehealth; AHA/ASA: stroke rehabilitation
- <sub>`rehabi-289`, draft</sub>

**Clear this patient for pool therapy this week?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Go in with a waterproof cover / Go in with one-to-one support / Wait until the problem settles / Use land-based therapy
- *It depends on:* open wound or tube, bowel or bladder accidents, seizure control, lung capacity, tracheostomy, ability to hold head up
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: pool health and safety; APTA: aquatic therapy
- <sub>`rehabi-290`, draft</sub>

**Use electrical stimulation or ultrasound heat on this area today?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Use it with skin checks / Use another site or method / Ask the device clinic or doctor first / Leave it out
- *It depends on:* pacemaker or stimulator, cancer nearby, clot in the limb, skin feeling, pregnancy, metal implant or growth plate
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APTA: electrophysical agents; FDA: powered muscle stimulators
- <sub>`rehabi-291`, draft</sub>

**What to do when a therapy patient misses two visits in a row?**

- *When:* Monitor · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Call and rebook / Offer video or a different time / Tell the referring doctor / Close the case with a way back
- *It depends on:* reason for missing, recent surgery or stiffness risk, transport or cost trouble, past attendance, referrer aware, waiting list
- *AI:* ■ acts. Today: early research
- *Guidance to check:* APTA: physical therapy documentation; Local policy
- <sub>`rehabi-288`, draft</sub>

**Move from home therapy visits to clinic therapy?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stay with home visits / Move to clinic / Video sessions with some clinic visits / Finish with a home program
- *It depends on:* effort needed to leave home, transport, goals needing equipment, falls outside, payer homebound rule, caregiver time
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: home health homebound rule; APTA: home health physical therapy
- <sub>`rehabi-287`, draft</sub>

</details>

<details>
<summary><b>Pain during rehab</b> (1)</summary>

**Time the pain drug before therapy, give it only on request, or try other relief first?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Give a planned dose before therapy / Give only on request / Use heat, ice or nerve stimulation first / Move the session to suit the present dose
- *It depends on:* pain at rest and on moving, drowsiness after the last dose, falls risk, time the drug takes to work, sessions cut short by pain, heat or ice helpful
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: pain and opioid prescribing; Local policy
- <sub>`rehabi-273`, draft</sub>

</details>

<details>
<summary><b>Peripheral nerve injury</b> (1)</summary>

**Refer a nerve injury for surgery when the needle study shows no recovery at three months?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat exam and study in weeks / Refer now for nerve repair or transfer / Refer for tendon transfer
- *It depends on:* months since injury, voluntary motor units, nerve response size, open or closed injury, distance to target muscle, exam change
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rehabi-066`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Post-intensive-care weakness</b> (2)</summary>

**Add bed cycling or muscle stimulation for an ICU patient too weak or drowsy to stand?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Passive movement and positioning / In-bed cycling / Electrical muscle stimulation / Lighten sedation then sit up
- *It depends on:* alertness, blood pressure drug doses, oxygen need, leg clot or fracture, pacemaker, skin and swelling
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: immobility in adult ICU patients
- *Documents:* [A Focused Update to the Clinical Practice Guidelines for the Prevention and Management of…](https://doi.org/10.1097/ccm.0000000000006574) (2025)
- <sub>`rehabi-175`, checked by an AI acting as a specialist</sub>

**Which next setting for an ICU survivor who is weak and still needs breathing support?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Long-term acute care hospital / Inpatient rehab hospital / Nursing facility with ventilator care / Home with equipment and nursing
- *It depends on:* hours off the ventilator, therapy tolerated each day, thinking, dialysis or wounds, family help, insurance rules
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CMS: inpatient rehabilitation facility coverage
- <sub>`rehabi-176`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Poststroke dysphagia</b> (9)</summary>

**Order an instrumental swallow study after a failed or unclear bedside swallow test?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Video x-ray swallow study / Scope swallow study / Bedside therapist assessment and repeat
- *It depends on:* voice quality, cough strength, stroke site, chest infection, alertness, tracheostomy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ASA: adult stroke rehabilitation and recovery; ASHA: adult dysphagia
- *Documents:* [Canadian Stroke Best Practice Recommendations Rehabilitation, Recovery, and Community…](https://doi.org/10.1097/phm.0000000000002821) (2026)
- <sub>`rehabi-028`, checked by an AI acting as a specialist</sub>

**Add electrical stimulation to swallowing exercises when recovery stalls after stroke?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Exercises alone / Skin-surface stimulation plus exercises / Throat catheter stimulation plus exercises
- *It depends on:* weeks since stroke, swallow study pattern, tracheostomy, pacemaker or other implant, ability to exercise, device access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ASA: adult stroke rehabilitation and recovery; ASHA: adult dysphagia
- *Documents:* [2026 Guideline for Adult Stroke Rehabilitation and Recovery: A Guideline From the American…](https://doi.org/10.1161/str.0000000000000536) (2026)
- <sub>`rehabi-177`, checked by an AI acting as a specialist</sub>

**Allow plain water between meals, or thickened liquids only, after stroke?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Thickened liquids only / Plain water between meals with strict mouth care / Thin liquids with swallow technique / Tube fluids for now
- *It depends on:* swallow study findings, mouth hygiene, chest disease and past pneumonia, alertness and mobility, fluid intake and sodium, dislike of thickener
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASHA: adult dysphagia; Canadian Stroke Best Practices: stroke rehabilitation
- *Documents:* [Canadian Stroke Best Practice Recommendations Rehabilitation, Recovery, and Community…](https://doi.org/10.1097/phm.0000000000002821) (2026)
- <sub>`rehabi-178`, checked by an AI acting as a specialist</sub>

**Place a stomach feeding tube, or keep the nasal tube, when swallowing has not recovered after stroke?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep nasal tube and retest / Stomach tube / Careful hand feeding by choice
- *It depends on:* days since stroke, swallow study trend, tube dislodgement, expected recovery, blood thinners, patient wishes
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AHA/ASA: adult stroke rehabilitation and recovery; AHA/ASA: early management of acute ischemic stroke
- *Documents:* [2026 Guideline for Adult Stroke Rehabilitation and Recovery: A Guideline From the American…](https://doi.org/10.1161/str.0000000000000536) (2026)
- <sub>`rehabi-029`, checked by an AI acting as a specialist</sub>

**Support eating by mouth when a patient accepts the risk of food entering the lungs?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Careful eating with agreed limits / Modified diet plus therapy / Time-limited tube feeding, then review / Comfort-focused care
- *It depends on:* decision capacity, stated values, expected swallowing recovery, past pneumonia, distress with tube feeding, life expectancy
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASHA: adult dysphagia; AHA/ASA: palliative and end-of-life care in stroke
- *Documents:* [Palliative and End-of-Life Care in Stroke: A Scientific Statement From the American Heart…](https://doi.org/10.1161/str.0000000000000479) (2025)
- <sub>`rehabi-179`, checked by an AI acting as a specialist</sub>

**Who needs a staff member beside them for the whole meal?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* One-to-one help / Supervised dining table / Set up and check back / Eat alone
- *It depends on:* pocketing food, impulsive eating, arm weakness, past choking, diet level, trained family present
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASHA: adult dysphagia; Local policy
- <sub>`rehabi-304`, draft</sub>

**Take out a tracheostomy tube when swallowing is still unsafe after stroke or brain injury?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Cuff-down and speaking valve trials first / Capping trial, then removal / Keep the tube and retest / Smaller uncuffed tube
- *It depends on:* saliva pooling on scope exam, cough strength, suction need, alertness, capping trial result, upper airway narrowing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASHA: tracheostomy and ventilator dependence; AAO-HNS: tracheostomy care
- *Documents:* [Clinical consensus statement: tracheostomy care](https://doi.org/10.1177/0194599812460376) (2013)
- <sub>`rehabi-180`, checked by an AI acting as a specialist</sub>

**Move a patient up to firmer food or thinner drinks today?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Move up one step with a watched meal / Keep the present level / Repeat an instrumental study first
- *It depends on:* cough or wet voice at meals, chest signs or fever, alertness, chewing, last swallow study, intake on the present diet
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASHA: adult dysphagia; AHA/ASA: stroke rehabilitation
- <sub>`rehabi-303`, draft</sub>

**Take out the stomach tube once a stroke patient is eating again?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove the tube / Keep it unused for some weeks as backup / Keep it for fluids and drugs only
- *It depends on:* share of calories by mouth, weight trend, fluid intake, time since tube placed, chest infections, repeat swallow study
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Canadian Stroke Best Practices: stroke rehabilitation; ASHA: adult dysphagia
- *Documents:* [Canadian Stroke Best Practice Recommendations Rehabilitation, Recovery, and Community…](https://doi.org/10.1097/phm.0000000000002821) (2026)
- <sub>`rehabi-181`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pregnancy with spinal cord injury</b> (5)</summary>

**Bring in a pregnant woman who may not feel contractions when she has new spasms or leaking?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Labor unit monitoring now / Same-day cervix and urine check / Admit until birth / Teach womb checks and review in days
- *It depends on:* injury level, weeks of pregnancy, blood pressure swings, cervix length or dilation, distance from hospital, past fast labor
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: obstetric management of patients with spinal cord injuries
- *Documents:* [Guideline for the management of pre-, intra-, and postpartum care of women with a spinal cord…](https://doi.org/10.1038/s41393-019-0389-7) (2020)
- <sub>`rehabi-182`, checked by an AI acting as a specialist</sub>

**Is high blood pressure with headache near birth dysreflexia or preeclampsia?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Remove triggers and give epidural pain relief / Magnesium and preeclampsia care / Treat for both while tests are sent
- *It depends on:* injury level, pressure rise with contractions, usual blood pressure, urine protein and platelets, bladder or bowel trigger, weeks of pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: obstetric management of patients with spinal cord injuries
- *Documents:* [Guideline for the management of pre-, intra-, and postpartum care of women with a spinal cord…](https://doi.org/10.1038/s41393-019-0389-7) (2020)
- <sub>`rehabi-183`, checked by an AI acting as a specialist</sub>

**Plan delivery at a high-risk center for a pregnant woman with a high spinal cord injury?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* High-risk center with early anesthesia visit / Shared care with local hospital / Early admission near term
- *It depends on:* injury level, dysreflexia history, lung function, ability to feel labor, skin condition, anesthesia access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: obstetric management of patients with spinal cord injuries
- *Documents:* [Guideline for the management of pre-, intra-, and postpartum care of women with a spinal cord…](https://doi.org/10.1038/s41393-019-0389-7) (2020)
- <sub>`rehabi-030`, checked by an AI acting as a specialist</sub>

**Plan vaginal birth with early epidural or a planned cesarean after spinal cord injury?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaginal birth with early epidural / Assisted vaginal birth with short pushing / Planned cesarean
- *It depends on:* injury level and dysreflexia, pelvis and hip range, past cesarean, spine hardware, breathing reserve, patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: obstetric management of patients with spinal cord injuries
- *Documents:* [Guideline for the management of pre-, intra-, and postpartum care of women with a spinal cord…](https://doi.org/10.1038/s41393-019-0389-7) (2020)
- <sub>`rehabi-184`, checked by an AI acting as a specialist</sub>

**Continue baclofen and other spasm or nerve pain drugs in pregnancy and breastfeeding?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue lowest helpful dose with newborn watch / Taper slowly before or early in pregnancy / Change to a safer drug or injection / Consider spinal pump delivery
- *It depends on:* drug and dose, harm from stopping suddenly, weeks of pregnancy, spasm effect on transfers, breathing, newborn unit plan
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: baclofen label; ACOG: obstetric management of patients with spinal cord injuries
- *Documents:* [Guideline for the management of pre-, intra-, and postpartum care of women with a spinal cord…](https://doi.org/10.1038/s41393-019-0389-7) (2020)
- <sub>`rehabi-185`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pressure injury</b> (5)</summary>

**Change the cushion, the wheelchair or the sitting time when red skin appears over a sitting bone?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bed rest off the area until skin recovers / Pressure mapping and new cushion / Refit wheelchair with tilt / Shorter sitting time with checks
- *It depends on:* blanching, hours seated, sensation, cushion age, posture and pelvic tilt, prior skin breakdown or flap
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Paralyzed Veterans of America: pressure injury prevention and treatment; NPIAP: pressure injury prevention
- *Documents:* [Prevention and Treatment of Pressure Ulcers/Injuries: The International Guideline, Fourth…](https://www.guidelinecentral.com/insights/june-2025-npiap-pressureulcersinjuries-guideline-timeline/) (2025)
- <sub>`rehabi-031`, checked by an AI acting as a specialist</sub>

**Turn a newly paralyzed patient more often, or lengthen the interval on a better mattress?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Frequent turns on a foam mattress / Longer interval on a pressure-relieving mattress with skin checks / Powered air mattress plus turns / Small tilts with heels floated when turns are not tolerated
- *It depends on:* skin response after each turn, mattress type, spine stability, breathing when flat, moisture, sleep loss
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NPIAP: pressure injury prevention; Paralyzed Veterans of America: pressure injury prevention and treatment
- *Documents:* [Prevention and Treatment of Pressure Ulcers/Injuries: The International Guideline, Fourth…](https://www.guidelinecentral.com/insights/june-2025-npiap-pressureulcersinjuries-guideline-timeline/) (2025)
- <sub>`rehabi-186`, checked by an AI acting as a specialist</sub>

**Send a paralyzed patient with a deep pressure wound and fever to hospital tonight?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency transfer for sepsis care and imaging / Same-day tests on site for other sources / Urgent surgical drainage or debridement
- *It depends on:* blood pressure and alertness, spreading redness, gas or foul drainage, urine and chest findings, dysreflexia or new spasms, care available on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: sepsis and septic shock
- *Documents:* [Surviving Sepsis Campaign: International Guidelines for Management of Sepsis and Septic Shock…](https://doi.org/10.1097/ccm.0000000000007075) (2026)
- <sub>`rehabi-187`, checked by an AI acting as a specialist</sub>

**Is pressure wound risk high enough to order a special bed and cushion on day one of spinal cord rehab?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Foam mattress and standard cushion with daily skin checks / Pressure-relieving mattress and fitted cushion now / Same plus tilt schedule and limited sitting
- *It depends on:* help needed for bed to chair transfer, friction and moisture, injury level and completeness, past skin breakdown, nutrition, hours sitting
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Paralyzed Veterans of America: pressure injury prevention and treatment; NPIAP: pressure injury prevention
- *Documents:* [Determining Pressure Injury Risk on Admission to Inpatient Spinal Cord Injury Rehabilitation:…](https://doi.org/10.1016/j.apmr.2019.04.004) (2019)
- <sub>`rehabi-252`, draft</sub>

**When to let a patient sit again after a sitting-bone wound has healed without surgery?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Short sitting periods built up on a schedule / Extend bed rest and recheck / Fit new seating first, then start sitting
- *It depends on:* weeks since closure, scar strength and drainage, past breakdown at the site, spasms and hip range, cushion pressure map, caregiver help
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Paralyzed Veterans of America: pressure injury prevention and treatment
- *Also faced in:* [Plastic surgery and burns](plastic-surgery-and-burns.md)
- <sub>`rehabi-188`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Refused therapy</b> (1)</summary>

**Is a patient who refuses therapy in pain, low in mood, confused or just worn out?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat pain and return later / Screen for depression / Check for delirium or illness / Agree a shorter session
- *It depends on:* pain score, sleep last night, mood screen, new confusion, time of day, recent bad news
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APTA: acute care physical therapy; Local policy
- <sub>`rehabi-274`, draft</sub>

</details>

<details>
<summary><b>Rehab admission and beds</b> (1)</summary>

**Which referred patient gets the next free rehab hospital bed?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Offer it to the longest-waiting ready patient / Offer it to the patient most likely to lose ground by waiting / Hold it for a specialty unit match / Refer one patient to another facility
- *It depends on:* days ready and waiting, medical stability, therapy tolerance, home to return to, special needs such as dialysis or isolation, insurer approval in hand
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: inpatient rehabilitation coverage; Local policy
- <sub>`rehabi-267`, draft</sub>

</details>

<details>
<summary><b>Rehab after fracture or illness</b> (7)</summary>

**Which walking aid: cane, standard walker, wheeled walker or none?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cane / Two-wheel walker / Four-wheel walker with seat / Gait training without an aid
- *It depends on:* weight-bearing limits, balance, grip and arm strength, memory, walking speed, home layout
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: mobility assistive equipment coverage
- <sub>`rehabi-189`, checked by an AI acting as a specialist</sub>

**Send to clinic therapy or teach a home program after knee replacement?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home program with checks / Outpatient clinic therapy / Therapist home visits / Video therapy
- *It depends on:* knee bend and straightening, quadriceps strength, pain control, travel and home help, internet access, other joint disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APTA: total knee arthroplasty
- <sub>`rehabi-190`, checked by an AI acting as a specialist</sub>

**Keep strict arm limits after open heart surgery, or allow pain-free movement close to the body?**

- *When:* Dose and deliver · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Strict lifting and reaching limits for a set time / Pain-free movement with arms close to the body / Hold arm loading and call the surgeon
- *It depends on:* breastbone stability or clicking, wound drainage, weeks since surgery, diabetes and obesity, walker or transfer needs, pain
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rehabi-262`, draft</sub>

**Ring the surgeon about unclear weight-bearing orders, or start with the strictest limit?**

- *When:* Dose and deliver · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Ring before any standing / Start with no weight on the limb and ring today / Follow the surgeon's standing protocol
- *It depends on:* order missing or conflicting, type of repair, bone quality, patient able to follow limits, hours until the surgeon replies, harm from another day in bed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APTA: hip fracture physical therapy; Local policy
- <sub>`rehabi-278`, draft</sub>

**Stop therapy when progress stalls, or keep going?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Look for a treatable reason and reset goals / Change to a home program with a recheck / Continue skilled therapy to hold function
- *It depends on:* change on a repeated test, new illness, low mood or pain, risk of decline if stopped, patient goals, skilled need
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CMS: skilled maintenance therapy coverage
- <sub>`rehabi-191`, checked by an AI acting as a specialist</sub>

**Discharge a patient who insists on going home when the team thinks it is unsafe?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Discharge home with the fullest support plan / Trial home visit first / Formal capacity assessment / Short nursing facility stay by agreement
- *It depends on:* decision capacity, falls risk, night-time help, home hazards, ability to call for help, choices already offered
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`rehabi-192`, checked by an AI acting as a specialist</sub>

**Extend strength training after usual therapy ends following a hip fracture?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop with a home exercise plan / Supervised strength and balance program / Home visits by a therapist / Fall clinic referral
- *It depends on:* walking speed, chair rise ability, heart disease, fracture healing, memory problems, home exercise follow-through
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APTA: hip fracture in older adults
- *Documents:* [Physical Therapy Management of Older Adults With Hip Fracture](https://doi.org/10.2519/jospt.2021.0301) (2021)
- <sub>`rehabi-193`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Rehab inpatient complications</b> (12)</summary>

**Start a clot prevention drug in a rehab patient who cannot walk after a brain bleed?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Leg compression pumps only / Low-dose blood thinner injection once the bleed is stable / Screening leg ultrasound, then decide
- *It depends on:* days since bleed, stable repeat head scan, cause of bleed, leg movement, platelet count and kidney function, planned surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: spontaneous intracerebral hemorrhage
- *Documents:* [2026 Guideline for the Management of Spontaneous Intracerebral Hemorrhage: A Guideline From…](https://doi.org/10.1161/str.0000000000000541) (2026)
- <sub>`rehabi-194`, checked by an AI acting as a specialist</sub>

**Work up a new fever on the rehab unit, or send the patient back to acute care?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* On-site tests and treatment with a recheck time / Transfer now / Stop a suspect drug and test for a clot
- *It depends on:* blood pressure and breathing rate, new confusion, catheter or surgical wound, leg swelling, new drugs, on-site tests at night
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rehabi-195`, checked by an AI acting as a specialist</sub>

**Image the belly before giving more laxatives or enemas to a bloated rehab patient?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Rectal exam then bowel program / Belly X-ray first / Emergency CT and surgical call / Stop slowing drugs and correct potassium
- *It depends on:* days since stool, vomiting, belly tenderness, opioid or anticholinergic use, stool on rectal exam, spinal cord injury or past belly surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rehabi-196`, checked by an AI acting as a specialist</sub>

**Accept this patient to the rehab hospital today, or hold when a bounce back to acute care is likely?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Accept today / Accept with a medical plan and a check within hours / Keep in acute care and review again tomorrow / Choose a setting with more medical cover
- *It depends on:* self-care and transfer ability, vital signs and blood tests in the last day, delirium, dialysis, surgical wound problems, unfinished tests or procedures
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CMS: inpatient rehabilitation facility coverage
- *Documents:* [Predicting unplanned acute care transfer from an inpatient rehabilitation facility across…](https://doi.org/10.1097/MRR.0000000000000722) (2026); [Functional Status Predicts Acute Care Readmissions from Inpatient Rehabilitation in the Stroke…](https://doi.org/10.1371/journal.pone.0142180) (2015)
- <sub>`rehabi-249`, draft</sub>

**Let a rehab inpatient walk alone in the room, or require staff help?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Walks alone in the room / Walks with staff only / Alone by day and staff help at night / Staff help plus timed toilet visits and alarm
- *It depends on:* transfer and step performance, impulsivity and memory, communication problems, past falls, night toilet trips, sedating or seizure drugs
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Local policy
- *Documents:* [Casa Colina Fall Risk Assessment Scale-Revised: Predicting Falls in Inpatient Rehabilitation…](https://doi.org/10.1016/j.arrct.2022.100233) (2022); [Clinical Characteristics and Outcomes of Inpatient Falls During Inpatient Rehabilitation: A…](https://doi.org/10.1097/PHM.0000000000002262) (2023)
- <sub>`rehabi-251`, draft</sub>

**Let a patient carrying C. difficile or a resistant germ use the shared therapy gym?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Therapy in own room / Last gym slot with gown, gloves and cleaning / Shared gym once diarrhea or drainage is contained
- *It depends on:* diarrhea or draining wound, ability to wash hands, germ and isolation type, equipment cleaning, therapy goals, vulnerable patients nearby
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: isolation precautions
- <sub>`rehabi-197`, checked by an AI acting as a specialist</sub>

**Start, delay or cancel exercise when glucose is low or very high before therapy?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Give carbohydrate and recheck first / Go ahead with a check midway / Cancel and call the doctor
- *It depends on:* glucose now and trend, insulin or sulfonylurea timing, last meal, ketones or feeling ill, past lows with exercise, length of session
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: physical activity and diabetes
- <sub>`rehabi-276`, draft</sub>

**Walk a patient with a new leg clot today, or wait for the blood thinner to work?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Walk today once treatment has started / Wait for the drug's effect and then walk / Stop and check for a lung clot first
- *It depends on:* time of first dose, clot site, breathlessness or fast pulse, filter in place, bleeding risk, leg pain and swelling
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APTA: venous thromboembolism
- *Documents:* [Role of Physical Therapists in the Management of Individuals at Risk for or Diagnosed With…](https://doi.org/10.1093/ptj/pzac057) (2022)
- <sub>`rehabi-277`, draft</sub>

**Hold therapy today for abnormal vital signs or blood results?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue with monitoring / Modify intensity / Hold and assess for clot, bleed or infection
- *It depends on:* resting heart rate, blood pressure, oxygen level, hemoglobin, platelets, new symptoms
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APTA: laboratory values in acute care
- <sub>`rehabi-032`, checked by an AI acting as a specialist</sub>

**Stop an antidepressant or seizure drug when sodium drops during rehab?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Switch the suspect drug and recheck / Keep the drug and restrict fluids / Test for salt loss after brain injury / Transfer for urgent correction
- *It depends on:* sodium level and speed of fall, confusion or seizure, seizure history, fluid status, recent brain injury, other suspect drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: sertraline label; FDA: carbamazepine label
- <sub>`rehabi-198`, checked by an AI acting as a specialist</sub>

**Which way to get a patient upright when blood pressure drops on sitting up?**

- *When:* Monitor · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Lie down and call the nurse / Use leg wraps and a belly binder and retry / Use a tilt table / Review tablets before the next session
- *It depends on:* size of the drop, dizziness or faint, spinal cord level, fluid state, blood pressure drugs due, days in bed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* PVA Consortium for Spinal Cord Medicine: early acute management; Local policy
- <sub>`rehabi-275`, draft</sub>

**Challenge an insurer's refusal of inpatient rehab, or accept another setting?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Doctor-to-doctor call and expedited appeal / Nursing facility with a review date / Home with intensive therapy
- *It depends on:* need for daily doctor review, therapies tolerated, expected gain, home support, plan rules and deadline, quality of the other setting
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* CMS: inpatient rehabilitation facility coverage
- <sub>`rehabi-199`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Rehab leave and discharge planning</b> (5)</summary>

**Is a hospital patient likely to need a facility rather than home after this stay?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Plan for home now / Start facility referrals early / Recheck the score after more therapy
- *It depends on:* mobility score, daily activity score, age, home support, thinking, living alone before admission
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* APTA: acute care physical therapy
- *Documents:* [AM-PAC "6-Clicks" functional assessment scores predict acute care hospital discharge…](https://doi.org/10.2522/ptj.20130359) (2014)
- <sub>`rehabi-284`, draft</sub>

**Allow a day or overnight home pass before discharge?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Day pass only / Overnight pass / Practice stay in the unit's training flat / No pass and train family here
- *It depends on:* safe transfers by family, tablets and injections to give, steps and bathroom at home, confusion or wandering, insurer rule on leave, distance from hospital
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: leave of absence rules; Local policy
- <sub>`rehabi-282`, draft</sub>

**Keep, bring forward or push back the discharge date at the weekly team meeting?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Keep the date / Go home sooner with home therapy / Extend with named goals / Change the destination
- *It depends on:* gains this week, goals left, equipment arrival, family training done, insurer end date, medical problems
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: inpatient rehabilitation team conference
- <sub>`rehabi-283`, draft</sub>

**Check the home by a visit, a video tour or family photos before discharge?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Therapist visit / Live video tour / Photos and door widths from family / Home check by home care in the first days
- *It depends on:* stairs and bathroom layout, wheelchair use, distance, family able to film, falls before admission, days left
- *AI:* ■ acts. Today: early research
- *Guidance to check:* AOTA: home modifications; Local policy
- <sub>`rehabi-285`, draft</sub>

**Who makes sure outpatient therapy really starts after discharge?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Ward clerk books before discharge / Case manager calls within a week / Clinic calls and refers back if no reply / Switch to home therapy
- *It depends on:* first visit booked, days since discharge, transport, insurer approval, phone working, risk of losing function
- *AI:* ■ acts. Today: early research
- *Guidance to check:* CMS: discharge planning; AHA/ASA: stroke rehabilitation
- <sub>`rehabi-286`, draft</sub>

</details>

<details>
<summary><b>Rehab on-call</b> (1)</summary>

**Manage a night problem on the rehab unit by phone, or send to the emergency department?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Phone orders and recheck within the hour / Doctor comes in / Call an ambulance now
- *It depends on:* vital signs and trend, change in alertness, tests possible on site, blood thinner use, time for a doctor to arrive, treatment limits
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CMS: hospital conditions for rehabilitation units; AHRQ: rapid response systems
- <sub>`rehabi-305`, draft</sub>

</details>

<details>
<summary><b>Return to driving</b> (4)</summary>

**Allow driving with partial visual field loss after stroke?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Stop driving / Formal field test then on-road evaluation / Scanning training, then retest / Apply for a licensing exception
- *It depends on:* formal field size, neglect, legal field limit, months since stroke, scanning skill, commercial license
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Canadian Council of Motor Transport Administrators: medical standards for drivers; NHTSA: driver fitness medical guidelines
- <sub>`rehabi-200`, checked by an AI acting as a specialist</sub>

**Clear a patient to drive after a stroke or brain injury?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Not yet and retest / Formal on-road evaluation / Clear with limits or adapted controls
- *It depends on:* visual fields, attention and speed tests, seizures, arm and leg control, state law, insight
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AHA/ASA: adult stroke rehabilitation and recovery; NHTSA: driver fitness medical guidelines
- *Documents:* [2026 Guideline for Adult Stroke Rehabilitation and Recovery: A Guideline From the American…](https://doi.org/10.1161/str.0000000000000536) (2026)
- <sub>`rehabi-033`, checked by an AI acting as a specialist</sub>

**How long to wait before retesting after a failed road test following brain injury?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Retest after months of recovery / Driver training or adapted controls, then retest / End driving and plan transport
- *It depends on:* type of errors, time since injury, still improving, seizure or drug change, training access, need to drive
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: adult stroke rehabilitation and recovery; NHTSA: driver fitness medical guidelines
- *Documents:* [2026 Guideline for Adult Stroke Rehabilitation and Recovery: A Guideline From the American…](https://doi.org/10.1161/str.0000000000000536) (2026)
- <sub>`rehabi-201`, checked by an AI acting as a specialist</sub>

**Report a patient who keeps driving against advice after a stroke or brain injury?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Report to the licensing authority / Written advice and family plan, with early recheck / Urgent on-road evaluation
- *It depends on:* state or provincial reporting law, seizure or crash, insight, visual field and attention tests, commercial license, family observations
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Canadian Medical Association: driver medical fitness; NHTSA: driver fitness medical guidelines
- <sub>`rehabi-202`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Spasticity</b> (13)</summary>

**Send to emergency care for new swallowing or breathing trouble after botulinum toxin?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency care now / Same-day exam with breathing and swallow tests / Call public health about antitoxin from the emergency department
- *It depends on:* days since injection, total dose and sites, voice change, neck weakness, breathing numbers, muscle or nerve disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: botulinum toxin labels
- <sub>`rehabi-203`, checked by an AI acting as a specialist</sub>

**Which hidden cause to look for first when spasticity suddenly gets worse?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Bladder, bowel, skin and infection check / Emergency pump evaluation / Spine or brain imaging / Review missed or new drugs
- *It depends on:* baclofen pump and refill date, fever, bladder and bowel, skin wounds, fracture or clot signs, new weakness or level
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Canadian Stroke Best Practices: stroke rehabilitation; FDA: intrathecal baclofen label
- <sub>`rehabi-204`, checked by an AI acting as a specialist</sub>

**Book early spasticity checks for a stroke patient likely to develop it, or wait for referral?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Spasticity clinic visit booked within weeks / Tone check added to each therapy visit with a referral trigger / Routine stroke follow-up only
- *It depends on:* severity of arm and leg weakness, early rise in muscle tone, loss of feeling, bleed or large stroke, pain, who will see the patient after discharge
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: early poststroke spasticity
- *Documents:* [Early Recognition and Intervention for Poststroke Spasticity: A Scientific Statement From the…](https://doi.org/10.1161/str.0000000000000515) (2026)
- <sub>`rehabi-254`, draft</sub>

**Inject botulinum toxin in the first weeks after stroke, or wait?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stretch, position and recheck soon / Inject early with therapy / Wait until tone limits care or function
- *It depends on:* time since stroke, tone and early tightening, pain, voluntary movement returning, swallowing problems, therapy access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: early poststroke spasticity
- *Documents:* [Early Recognition and Intervention for Poststroke Spasticity: A Scientific Statement From the…](https://doi.org/10.1161/str.0000000000000515) (2026)
- <sub>`rehabi-205`, checked by an AI acting as a specialist</sub>

**Refer an adult for tendon surgery for a clenched hand or turned-in foot?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgical referral / Diagnostic nerve block first / More injections with casting / Brace and care adaptations
- *It depends on:* fixed contracture or movable, voluntary control, skin or hygiene trouble, months since injury, response to injections, goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: adult stroke rehabilitation and recovery
- *Documents:* [2026 Guideline for Adult Stroke Rehabilitation and Recovery: A Guideline From the American…](https://doi.org/10.1161/str.0000000000000536) (2026)
- <sub>`rehabi-206`, checked by an AI acting as a specialist</sub>

**Refer for a trial of intrathecal baclofen when injections and pills fail?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Intrathecal test dose / Change injection plan / Nerve block with phenol or alcohol / Accept current control
- *It depends on:* severity across limbs, function goals, infection risk, ability to attend refills, seizures, anticoagulant use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: adult stroke rehabilitation and recovery; FDA: intrathecal baclofen label
- *Documents:* [Early Recognition and Intervention for Poststroke Spasticity: A Scientific Statement From the…](https://doi.org/10.1161/str.0000000000000515) (2026)
- <sub>`rehabi-035`, checked by an AI acting as a specialist</sub>

**Treat spasticity with a pill, an injection or not at all?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove triggers and stretch / Botulinum toxin injection / Oral drug / Injection plus casting
- *It depends on:* focal or widespread, effect on function, time since onset, sedation risk, use of tone for standing, liver function, triggers such as infection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ASA: adult stroke rehabilitation and recovery; AHA: early poststroke spasticity
- *Documents:* [Early Recognition and Intervention for Poststroke Spasticity: A Scientific Statement From the…](https://doi.org/10.1161/str.0000000000000515) (2026)
- <sub>`rehabi-034`, checked by an AI acting as a specialist</sub>

**Lower or stop oral baclofen in a patient with new confusion or kidney failure?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Taper with monitoring / Reduce dose and recheck / Urgent hospital care with kidney team
- *It depends on:* eGFR, alertness, breathing rate, duration of use, seizure history, other sedatives
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: baclofen label
- <sub>`rehabi-037`, checked by an AI acting as a specialist</sub>

**Which muscles to inject, and at what total dose, for a clenched hand and bent elbow?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Treat the most limiting muscles first / Treat the full arm pattern / Lower total and stage sessions
- *It depends on:* target muscles, prior response, swallowing or breathing weakness, body weight, ultrasound findings, other toxin use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: botulinum toxin labels; AHA/ASA: adult stroke rehabilitation and recovery
- *Documents:* [2026 Guideline for Adult Stroke Rehabilitation and Recovery: A Guideline From the American…](https://doi.org/10.1161/str.0000000000000536) (2026)
- <sub>`rehabi-036`, checked by an AI acting as a specialist</sub>

**Which patients keep their injection visit when a botulinum toxin clinic day is cut short?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Treat today / Move to the next clinic within two weeks / Offer another injector / Bridge with splint or tablets
- *It depends on:* weeks since last injection, pain or skin damage from tightness, therapy or cast booked to follow, travel distance, drug already released by pharmacy, past deferrals
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAPM&amp;R: spasticity care; Local policy
- <sub>`rehabi-297`, draft</sub>

**Continue tizanidine or dantrolene when liver tests rise?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop now, with a taper for tizanidine / Lower dose and repeat tests soon / Change to baclofen or injections
- *It depends on:* size of rise, jaundice or symptoms, baseline liver disease, interacting drugs, alcohol, benefit from the drug
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: tizanidine label; FDA: dantrolene label
- <sub>`rehabi-207`, checked by an AI acting as a specialist</sub>

**What to change when botulinum toxin stops helping spasticity?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Retarget with ultrasound or stimulation guidance / Raise the dose within label limits / Switch toxin type / Phenol block, pump or surgery
- *It depends on:* first response, dose and muscles, guidance method, injection interval, fixed contracture, forehead or small muscle test
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: botulinum toxin labels; AHA/ASA: adult stroke rehabilitation and recovery
- *Documents:* [2026 Guideline for Adult Stroke Rehabilitation and Recovery: A Guideline From the American…](https://doi.org/10.1161/str.0000000000000536) (2026)
- <sub>`rehabi-208`, checked by an AI acting as a specialist</sub>

**Recast, pause or stop serial casting for a tight ankle or elbow?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Put on the next cast / Take a few days' break / Stop and fit a splint / Refer for injection or surgery
- *It depends on:* motion gained by the last cast, skin redness or blister, swelling or numbness, pain, days since toxin injection, family able to check skin
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AACPDM: spasticity care; AOTA: adult stroke therapy
- <sub>`rehabi-298`, draft</sub>

</details>

<details>
<summary><b>Spina bifida</b> (5)</summary>

**Prescribe high-dose folic acid before pregnancy when either partner has spina bifida?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Prescription high dose before conception / Standard supplement dose / High dose plus genetics referral
- *It depends on:* which partner is affected, past affected pregnancy, seizure drugs, vitamin B12 status, weeks before conception, kidney or gut disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: neural tube defects; CDC: folic acid
- *Documents:* [Guideline No. 410: Prevention, Screening, Diagnosis, and Pregnancy Management for Fetal Neural…](https://doi.org/10.1016/j.jogc.2020.11.003) (2021)
- <sub>`rehabi-209`, checked by an AI acting as a specialist</sub>

**Check the shunt or the spinal cord first when a child with spina bifida loses skills?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Emergency shunt evaluation / Spine MRI for tethered cord / Both brain and spine imaging / Bladder testing first
- *It depends on:* headache, vomiting, new leg weakness, bladder change, scoliosis speed, breathing or swallowing change
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Spina Bifida Association: care of people with spina bifida
- <sub>`rehabi-038`, checked by an AI acting as a specialist</sub>

**Keep working on walking, or move to a wheelchair, in a child with spina bifida?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Braces and walker as main mobility / Wheelchair as main mobility / Both, by setting and distance / Check for tethered cord before changing aids
- *It depends on:* level of muscle strength, energy cost, skin wounds, hip and knee contracture, weight, school and play goals
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Spina Bifida Association: care of people with spina bifida
- *Documents:* [Mobility guidelines for the care of people with spina bifida](https://doi.org/10.3233/prm-200744) (2020)
- <sub>`rehabi-210`, checked by an AI acting as a specialist</sub>

**Operate on a hip out of joint in a child with spina bifida?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Leave the hip and support function / Release tight muscles only / Surgical hip reduction
- *It depends on:* muscle level, walking ability, one hip or both, pain, pelvic tilt and seating, spine curve
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Spina Bifida Association: care of people with spina bifida
- *Documents:* [Orthopedic guidelines for the care of people with spina bifida](https://doi.org/10.3233/prm-200750) (2020)
- <sub>`rehabi-211`, checked by an AI acting as a specialist</sub>

**Move a young adult with spina bifida to adult care now or later?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Transfer now with a named adult team and summary / Overlap visits in both clinics / Delay with a skills plan and date
- *It depends on:* self-care skills, thinking and planning, shunt and kidney status, adult clinic available, insurance, guardian or decision support
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Spina Bifida Association: care of people with spina bifida
- *Documents:* [2023 updates to the spina bifida transition to adult care guidelines](https://doi.org/10.3233/prm-230052) (2023)
- <sub>`rehabi-212`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Spinal cord injury</b> (20)</summary>

**Stop blood clot prevention drugs some weeks after a new spinal cord injury?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop at the planned end date / Extend while risk factors persist / Switch to compression devices if bleeding
- *It depends on:* weeks since injury, motor completeness, leg fracture, prior clot or cancer, bleeding risk, daily mobility
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Paralyzed Veterans of America: venous thromboembolism prevention
- *Documents:* [Prevention of Venous Thromboembolism in Individuals with Spinal Cord Injury: Clinical Practice…](https://doi.org/10.1310/sci2203-209) (2016)
- <sub>`rehabi-039`, checked by an AI acting as a specialist</sub>

**Use paralysis-specific heart and sugar risk tests, or the general schedule, after spinal cord injury?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Fasting lipids, glucose and A1c with paralysis weight limits / Add a glucose tolerance test / Body composition scan first / General population schedule
- *It depends on:* years since injury, waist and body fat, A1c with anemia or transfusion, lipids, blood pressure pattern, family history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Paralyzed Veterans of America: cardiometabolic risk
- <sub>`rehabi-213`, checked by an AI acting as a specialist</sub>

**Transfer for belly imaging when a person with tetraplegia feels vaguely unwell?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency abdominal CT and surgical review / Same-day exam, blood tests and belly x-ray / Treat a bladder or bowel cause under close watch
- *It depends on:* level of injury, appetite and distension, shoulder pain, new spasms, blood pressure swings, fever
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rehabi-040`, checked by an AI acting as a specialist</sub>

**Order a sleep study in tetraplegia even without snoring or sleepiness?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Lab sleep study with carbon dioxide / Home sleep test / Overnight oxygen and carbon dioxide recording / Symptom review and retest later
- *It depends on:* injury level, months since injury, morning headache, daytime carbon dioxide, sedating and spasm drugs, ability to use a home test
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Paralyzed Veterans of America: respiratory management
- <sub>`rehabi-214`, checked by an AI acting as a specialist</sub>

**Order a spine MRI when strength or feeling worsens years after a spinal cord injury?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Emergency MRI when loss is fast or fever is present / Planned MRI of whole spine / Treat reversible causes then re-examine / Nerve testing for limb entrapment
- *It depends on:* new sensory level, pain with coughing, change in spasticity, hours or months of change, fever or spinal hardware, urinary infection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: myelopathy imaging appropriateness
- *Documents:* [ACR Appropriateness Criteria® Myelopathy: 2026 Update](https://doi.org/10.1016/j.jacr.2026.06.003) (2026)
- <sub>`rehabi-041`, checked by an AI acting as a specialist</sub>

**Treat fever in new tetraplegia as infection, or as clot, drug reaction or lost heat control?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Cultures and antibiotics now if unstable while searching / Infection and clot tests before any antibiotic / Cool room and patient and recheck soon / Stop a suspect drug and image belly or spine
- *It depends on:* temperature against room heat, blood pressure and alertness, chest and urine findings, leg swelling, new drugs, wound or spine hardware
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Paralyzed Veterans of America: autonomic dysreflexia and other autonomic dysfunction
- <sub>`rehabi-215`, checked by an AI acting as a specialist</sub>

**Tell a patient whether walking is likely after the first full exam of a spinal cord injury?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Share a likely range now / Wait and repeat the exam / Refer to peer and psychology support first
- *It depends on:* motor and sensory grade, pinprick in sacral area, age, time since injury, sedation, patient readiness
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* Paralyzed Veterans of America: outcomes after traumatic spinal cord injury; ASIA: neurological classification
- *Documents:* [Outcomes Following Traumatic Spinal Cord Injury, 2nd edition](https://pva.org/wp-content/uploads/2021/09/CPG_Outcomes_07.20.pdf) (2026)
- <sub>`rehabi-042`, checked by an AI acting as a specialist</sub>

**Add skin-surface spinal stimulation to hand therapy after incomplete tetraplegia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Task practice alone / Clinic stimulation with task practice / Clinic then home stimulation
- *It depends on:* completeness, level of injury, time since injury, implanted devices, dysreflexia history, ability to use it at home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: ARC-EX System clearance
- <sub>`rehabi-044`, checked by an AI acting as a specialist</sub>

**How to respond when a person with high tetraplegia asks to stop the ventilator?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Time-limited trial with peer support and review date / Ethics and palliative care review, then plan withdrawal / Treat mood, pain and communication barriers first
- *It depends on:* decision capacity, treatable depression or pain, weeks since injury, knowledge of life at home on a ventilator, family and faith, repeated wish
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`rehabi-216`, checked by an AI acting as a specialist</sub>

**Offer nerve or tendon transfer surgery to improve hand function in tetraplegia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer now for nerve transfer / Refer for tendon transfer / Combine nerve and tendon transfers / Splints, task practice or stimulation without surgery
- *It depends on:* months since injury, motor level, which muscles have live nerves, contracture, goals, time off arm use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rehabi-043`, checked by an AI acting as a specialist</sub>

**Refer for diaphragm pacing when a ventilator is still needed after high spinal cord injury?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer for diaphragm pacing now / Continue structured weaning with ventilator-free time / Long-term tracheostomy ventilation / Mask and mouthpiece ventilation instead of tracheostomy
- *It depends on:* phrenic nerve and diaphragm response, months since injury, lung disease and secretions, failed weaning attempts, patient goals, caregiver support
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Paralyzed Veterans of America: respiratory management; FDA: NeuRx diaphragm pacing system approval
- <sub>`rehabi-217`, checked by an AI acting as a specialist</sub>

**Start a drug for low blood pressure that stops a patient sitting up after spinal cord injury?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Binder, stockings and slow tilt / Midodrine / Fludrocortisone / Droxidopa
- *It depends on:* sitting pressure drop, symptoms, lying pressure, dysreflexia history, other drugs, urine retention
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Paralyzed Veterans of America: autonomic dysreflexia and other autonomic dysfunction; FDA: midodrine label
- <sub>`rehabi-045`, checked by an AI acting as a specialist</sub>

**Treat low mood after spinal cord injury with talking therapy, a drug or both?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Urgent safety plan and psychiatric review / Talking therapy / Antidepressant / Both together
- *It depends on:* suicidal thoughts, severity and duration, past depression, pain and sleep, alcohol or opioid use, drug effects on spasms, bladder and blood pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Paralyzed Veterans of America: mental health and substance use disorders
- <sub>`rehabi-218`, checked by an AI acting as a specialist</sub>

**Treat low sodium in new tetraplegia by limiting water or by giving salt?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Limit water / Salt tablets or saline with blood pressure support / Concentrated saline in a monitored unit / Stop the culprit drug and recheck
- *It depends on:* sodium level and speed of fall, confusion or seizure, fluid volume and blood pressure, urine sodium and concentration, water intake, drugs that lower sodium
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rehabi-219`, checked by an AI acting as a specialist</sub>

**Which route to pregnancy for a man with spinal cord injury who cannot ejaculate?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vibration at home with insemination once shown safe in clinic / Vibration or electrical ejaculation in clinic with blood pressure checks / Surgical sperm retrieval with in vitro fertilization / Donor sperm or adoption advice
- *It depends on:* injury level, dysreflexia history, semen quality, partner age and fertility, hand function, cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Paralyzed Veterans of America: sexuality and reproductive health
- <sub>`rehabi-220`, checked by an AI acting as a specialist</sub>

**Which treatment for shoulder pain in a wheelchair user who cannot rest the arm?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Change transfers and chair set-up plus exercise / Add a guided injection / Rest with a power chair and transfer help / Refer for tendon surgery with a care plan
- *It depends on:* tendon tear on ultrasound or MRI, transfer technique, chair fit and weight, neck or syrinx signs, months of pain, help at home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Paralyzed Veterans of America: upper limb preservation
- <sub>`rehabi-221`, checked by an AI acting as a specialist</sub>

**Refer a person with long-standing paralysis to an implanted spinal stimulator trial?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Registered trial of an implanted stimulator / Skin-surface stimulation with therapy / Continue current rehab without stimulation / Advise against paid unapproved treatment
- *It depends on:* injury level and completeness, years since injury, infection and skin wounds, dysreflexia, bone density, hopes and travel burden
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rehabi-257`, draft</sub>

**Take out the tracheostomy tube in a person with tetraplegia who is off daytime ventilation?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Capping trial then removal / Remove and move to mask ventilation with cough assist / Smaller or cuffless tube and retry / Keep the tube long term
- *It depends on:* assisted cough strength, secretion load, swallowing, night carbon dioxide, airway narrowing on scope, planned surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Paralyzed Veterans of America: respiratory management
- <sub>`rehabi-222`, checked by an AI acting as a specialist</sub>

**Operate on a growing fluid cavity in the cord years after injury, or keep watching?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat exam and MRI at a set interval / Surgery to free the cord and restore fluid flow / Shunt for the cavity / Pain and function care without surgery
- *It depends on:* new weakness or rising numb level, pain on coughing, cavity growth on MRI, tethered cord, spine alignment, arm function at stake
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rehabi-263`, draft</sub>

**Recall a person with long-standing paralysis for a yearly full review, or see only for problems?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Yearly full review at a cord injury center / Shared yearly review with the family doctor and video support / Review for new problems only
- *It depends on:* years since injury, kidney and bladder results, skin history, shoulder pain and function change, access to a cord injury clinic, family doctor experience
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: spinal cord injury system of care
- <sub>`rehabi-264`, draft</sub>

</details>

<details>
<summary><b>Stroke rehabilitation</b> (19)</summary>

**Add bone density testing to fall prevention for a stroke survivor going home?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Balance program and home changes alone / Same plus bone density scan / Same plus bone treatment now for a past fragility fracture
- *It depends on:* falls since stroke, walking ability, earlier fragility fracture, age and menopause, vitamin D level, steroid or seizure drug use
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AHA/ASA: adult stroke rehabilitation and recovery
- *Documents:* [2026 Guideline for Adult Stroke Rehabilitation and Recovery: A Guideline From the American…](https://doi.org/10.1161/str.0000000000000536) (2026)
- <sub>`rehabi-223`, checked by an AI acting as a specialist</sub>

**Send a rehab inpatient with a new neurologic change back to acute care?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Activate stroke team and transfer now / Urgent scan on site / Treat infection or low glucose and watch closely
- *It depends on:* onset time, new deficit versus old, glucose, blood pressure, anticoagulant use, seizure or infection signs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke; AHA/ASA: adult stroke rehabilitation and recovery
- *Documents:* [2026 Guideline for Adult Stroke Rehabilitation and Recovery: A Guideline From the American…](https://doi.org/10.1161/str.0000000000000536) (2026)
- <sub>`rehabi-046`, checked by an AI acting as a specialist</sub>

**Aim for recovery of a weak arm, or teach one-handed ways, in the first weeks after stroke?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Intensive practice aimed at recovery / Practice plus one-handed methods / Protect the arm and teach one-handed methods
- *It depends on:* shoulder and finger movement in first days, stroke severity, age, response to magnetic brain stimulation, sensation, patient goals
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AHA/ASA: adult stroke rehabilitation and recovery; Canadian Stroke Best Practices: stroke rehabilitation
- *Documents:* [2026 Guideline for Adult Stroke Rehabilitation and Recovery: A Guideline From the American…](https://doi.org/10.1161/str.0000000000000536) (2026)
- <sub>`rehabi-224`, checked by an AI acting as a specialist</sub>

**Offer a rehab hospital stay to a stroke patient with earlier dementia or frailty?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Time-limited rehab hospital stay / Slower program in a nursing facility / Home with therapy and caregiver training / Comfort-focused care
- *It depends on:* function before stroke, ability to follow and carry over steps, delirium, caregiver at home, life expectancy, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Canadian Stroke Best Practices: stroke rehabilitation; CMS: inpatient rehabilitation facility coverage
- *Documents:* [Canadian Stroke Best Practice Recommendations: Rehabilitation, Recovery and Community…](https://doi.org/10.1097/phm.0000000000002802) (2026)
- <sub>`rehabi-225`, checked by an AI acting as a specialist</sub>

**Send a stroke patient to a rehab hospital or a skilled nursing facility?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Rehab hospital / Skilled nursing facility / Home with outpatient or telehealth therapy
- *It depends on:* therapy tolerance, medical complexity, prior function, home support, thinking and memory, number of therapies needed
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AHA/ASA: adult stroke rehabilitation and recovery; CMS: inpatient rehabilitation facility coverage
- *Documents:* [2026 Guideline for Adult Stroke Rehabilitation and Recovery: A Guideline From the American…](https://doi.org/10.1161/str.0000000000000536) (2026); [Canadian Stroke Best Practice Recommendations: Rehabilitation, Recovery and Community…](https://doi.org/10.1097/phm.0000000000002802) (2026)
- <sub>`rehabi-047`, checked by an AI acting as a specialist</sub>

**Plan for independent walking, or a wheelchair-ready home, when a patient can't walk a week after stroke?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Full walking program with a set recheck / Walking program plus wheelchair and home set-up now / Transfer and wheelchair training first with a later walking recheck
- *It depends on:* age, knee straightening strength, sitting and standing balance, walking before stroke, neglect or confusion, home access and helpers
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AHA/ASA: adult stroke rehabilitation and recovery; Canadian Stroke Best Practices: stroke rehabilitation
- *Documents:* [Temporal External Validation of the TWIST Prediction Tool for Time to Independent Walking…](https://doi.org/10.1177/15459683261417638) (2026); [External Validation of the Walking Independence Prognostic Model TWIST Score After Stroke: A…](https://doi.org/10.1177/15459683261418670) (2026)
- <sub>`rehabi-248`, draft</sub>

**Offer another course of therapy to someone long after a stroke, or stop?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Time-limited course with measured goals / Home or community exercise program / Treat the new limit first, then retry / Adapt the home and stop therapy
- *It depends on:* recent gain or decline, specific goal, reversible limits such as spasticity or pain, past therapy dose, depression, ability to practice at home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Canadian Stroke Best Practices: stroke rehabilitation
- *Documents:* [Canadian Stroke Best Practice Recommendations: Rehabilitation, Recovery and Community…](https://doi.org/10.1097/phm.0000000000002802) (2026)
- <sub>`rehabi-226`, checked by an AI acting as a specialist</sub>

**Refer for an implanted vagus nerve stimulator for a weak arm long after stroke?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat course of intensive task practice / Implanted stimulator with paired therapy / Electrical muscle stimulation
- *It depends on:* time since stroke, ischemic type, remaining hand movement, therapy already done, surgical risk, swallowing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: Vivistim paired vagus nerve stimulation approval; AHA/ASA: adult stroke rehabilitation and recovery
- *Documents:* [2026 Guideline for Adult Stroke Rehabilitation and Recovery: A Guideline From the American…](https://doi.org/10.1161/str.0000000000000536) (2026)
- <sub>`rehabi-049`, checked by an AI acting as a specialist</sub>

**Use an antidepressant after stroke to help movement when there is no depression?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No drug, continue therapy and screen mood again / Taper off one already started / Keep it because mood now needs it
- *It depends on:* mood and anxiety screen, fracture and fall risk, seizure history, sodium level, bleeding risk, drug already started elsewhere
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ASA: adult stroke rehabilitation and recovery
- *Documents:* [2026 Guideline for Adult Stroke Rehabilitation and Recovery: A Guideline From the American…](https://doi.org/10.1161/str.0000000000000536) (2026)
- <sub>`rehabi-227`, checked by an AI acting as a specialist</sub>

**Which add-on to task practice for a weak arm in the first months after stroke?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Constraint of the good arm / Electrical muscle stimulation / Mirror or imagery practice / Robot-assisted practice
- *It depends on:* active wrist and finger extension, shoulder pain, neglect, sensation, spasticity, implanted devices
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Canadian Stroke Best Practices: stroke rehabilitation; AHA/ASA: adult stroke rehabilitation and recovery
- *Documents:* [Canadian Stroke Best Practice Recommendations Rehabilitation, Recovery, and Community…](https://doi.org/10.1097/phm.0000000000002821) (2026)
- <sub>`rehabi-228`, checked by an AI acting as a specialist</sub>

**Which device for foot drop after stroke, a brace or electrical stimulation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ankle-foot brace / Electrical stimulation device / Brace plus spasticity treatment
- *It depends on:* ankle movement, spasticity, knee control, skin and sensation, swelling, implanted devices
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ASA: adult stroke rehabilitation and recovery; APTA: ankle-foot orthoses and stimulation after stroke
- *Documents:* [2026 Guideline for Adult Stroke Rehabilitation and Recovery: A Guideline From the American…](https://doi.org/10.1161/str.0000000000000536) (2026)
- <sub>`rehabi-050`, checked by an AI acting as a specialist</sub>

**Which treatment for a patient who ignores the left side after stroke?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Visual scanning training / Scanning plus use of the weak limb / Prism glasses sessions / Mirror therapy
- *It depends on:* severity on bedside tests, awareness of the problem, visual field loss, arm movement, attention span, falls or collisions
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Canadian Stroke Best Practices: stroke rehabilitation; AHA/ASA: adult stroke rehabilitation and recovery
- *Documents:* [Canadian Stroke Best Practice Recommendations Rehabilitation, Recovery, and Community…](https://doi.org/10.1097/phm.0000000000002821) (2026)
- <sub>`rehabi-229`, checked by an AI acting as a specialist</sub>

**Which walking program for a stroke patient who can already walk with help?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Task practice over ground / Treadmill training with or without body support / High-intensity step training / Therapy paired with a tongue stimulation device
- *It depends on:* walking speed, balance, endurance, heart disease, months since stroke, therapy access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ASA: adult stroke rehabilitation and recovery; FDA: PoNS device clearance
- *Documents:* [Canadian Stroke Best Practice Recommendations Rehabilitation, Recovery, and Community…](https://doi.org/10.1097/phm.0000000000002821) (2026); [2026 Guideline for Adult Stroke Rehabilitation and Recovery: A Guideline From the American…](https://doi.org/10.1161/str.0000000000000536) (2026)
- <sub>`rehabi-048`, checked by an AI acting as a specialist</sub>

**Which first help for fatigue that lasts after a stroke or brain injury?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat sleep, mood, drug or blood causes / Energy planning with graded activity / Fatigue-focused talking therapy / Time-limited wakefulness drug trial
- *It depends on:* sleep and breathing pauses, depression, sedating drugs, thyroid and blood count, pain, daily activity pattern
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Canadian Stroke Best Practices: mood, cognition and fatigue; CAN-TBI: rehabilitation of moderate to severe traumatic brain injury
- <sub>`rehabi-259`, draft</sub>

**Get a stroke patient out of bed on the first day, or wait?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Short, gentle sessions once a day has passed / Brief sitting on day one if stable / Bed-level exercise until stable
- *It depends on:* hours since onset, stroke severity, bleed or infarct, recent clot removal or thrombolysis, blood pressure on sitting, alertness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ASA: adult stroke rehabilitation and recovery; Canadian Stroke Best Practices: stroke rehabilitation
- *Documents:* [2026 Guideline for Adult Stroke Rehabilitation and Recovery: A Guideline From the American…](https://doi.org/10.1161/str.0000000000000536) (2026); [Canadian Stroke Best Practice Recommendations: Rehabilitation, Recovery and Community…](https://doi.org/10.1097/phm.0000000000002802) (2026)
- <sub>`rehabi-230`, checked by an AI acting as a specialist</sub>

**Order a custom ankle brace now, or walk with a loan brace first?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Use a loan or ready-made brace and recheck / Order a custom brace now / Walk without a brace with a therapist
- *It depends on:* weeks since stroke, ankle control changing, swelling, knee buckling, skin feeling, discharge date
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ASA: stroke rehabilitation; AOPA: ankle-foot orthoses
- <sub>`rehabi-299`, draft</sub>

**Stop a night hand splint after stroke?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop it and stretch by day / Cut down the hours / Refit it / Continue with skin checks
- *It depends on:* finger and wrist tightness, skin marks, pain or poor sleep, active hand movement, splint worn in practice, toxin planned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ASA: stroke rehabilitation
- *Documents:* [2026 Guideline for Adult Stroke Rehabilitation and Recovery: A Guideline From the American…](https://doi.org/10.1161/str.0000000000000536) (2026)
- <sub>`rehabi-300`, draft</sub>

**Send a stroke patient home when the caregiver still struggles with safe transfers?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* More training with a trial visit home / Home with paid help and equipment / Short stay in a nursing facility / Long-term care
- *It depends on:* falls in training, caregiver health and strain, home layout, equipment in place, paid help available, patient and family wishes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Canadian Stroke Best Practices: stroke rehabilitation; AHA/ASA: adult stroke rehabilitation and recovery
- *Documents:* [2026 Guideline for Adult Stroke Rehabilitation and Recovery: A Guideline From the American…](https://doi.org/10.1161/str.0000000000000536) (2026); [Canadian Stroke Best Practice Recommendations: Rehabilitation, Recovery and Community…](https://doi.org/10.1097/phm.0000000000002802) (2026)
- <sub>`rehabi-231`, checked by an AI acting as a specialist</sub>

**Send a patient with a mild or moderate stroke home early with a home rehab team?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home now with a stroke rehab team / Finish the inpatient program first / Home with outpatient therapy
- *It depends on:* transfers with one helper, medical stability, swallowing and continence, helper at home, distance from the team, thinking and safety
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Canadian Stroke Best Practices: stroke rehabilitation; AHA/ASA: adult stroke rehabilitation and recovery
- <sub>`rehabi-265`, draft</sub>

</details>

<details>
<summary><b>Swollen leg in paralysis</b> (3)</summary>

**Repeat the leg scan after a negative clot test when a paralyzed leg stays swollen?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat vein ultrasound within days / Pelvic vein CT or MRI / X-ray, bone scan or MRI for new bone or fracture / Treat as clot while waiting
- *It depends on:* quality of first scan, days since scan, clot risk and missed prevention doses, hip motion, blood count drop, fever
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: suspected lower extremity deep vein thrombosis imaging
- *Documents:* [American Society of Hematology 2018 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2018024828) (2018)
- <sub>`rehabi-232`, checked by an AI acting as a specialist</sub>

**Which test comes first for a hot swollen thigh in a patient with paralysis?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Leg vein ultrasound / Plain x-ray / Ultrasound plus x-ray / Triple-phase bone scan
- *It depends on:* time since injury, range of hip motion, fever, recent fall or transfer, clot prevention, alkaline phosphatase
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Paralyzed Veterans of America: venous thromboembolism prevention; ACR: suspected lower extremity deep vein thrombosis imaging
- *Documents:* [Prevention of Venous Thromboembolism in Individuals with Spinal Cord Injury: Clinical Practice…](https://doi.org/10.1310/sci2203-209) (2016)
- <sub>`rehabi-051`, checked by an AI acting as a specialist</sub>

**Stop or extend the blood thinner after a leg clot in the first year of paralysis?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop at the planned end date / Extend at full dose / Extend at reduced dose / Stop and repeat ultrasound if swelling returns
- *It depends on:* clot site and size, months treated, months since injury and activity, bleeding risk, cancer or past clot, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CHEST: antithrombotic therapy for venous thromboembolism; ASH: treatment of venous thromboembolism
- *Documents:* [American Society of Hematology 2020 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2020001830) (2020)
- <sub>`rehabi-234`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Therapy scheduling</b> (5)</summary>

**Which hospital ward patients does the therapist see first when there are more referrals than hours?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* See today / See tomorrow / Nurse or aide walks the patient instead / Return the referral with advice
- *It depends on:* going home today, mobility before illness, new stroke or surgery, days in bed, fall this stay, nurse able to mobilize
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APTA: acute care physical therapy; Local policy
- <sub>`rehabi-269`, draft</sub>

**Change to a lighter or split therapy schedule when a patient can't manage three hours a day?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Split into shorter sessions through the day / Spread the hours over seven days / Treat the cause and hold the schedule / Plan a slower-paced facility
- *It depends on:* minutes tolerated this week, reason for fatigue, blood count and oxygen, days of the week used so far, expected recovery, insurer rule
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: inpatient rehabilitation coverage
- <sub>`rehabi-268`, draft</sub>

**Which rehab inpatients get the few weekend therapy slots?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Give a full session / Give a short or group session / Nurse-led practice only / Rest day
- *It depends on:* going home Monday, hours short this week, new admission still to be assessed, risk of stiffness or lung trouble, family training booked
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: inpatient rehabilitation coverage; Local policy
- <sub>`rehabi-270`, draft</sub>

**Treat this patient alone, with a partner or in a group today?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* One-to-one / Two patients together / Small group / Mix through the week
- *It depends on:* help needed to move, attention and behavior, infection precautions, goal shared with others, payer limits on group time, therapist numbers
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: inpatient rehabilitation coverage; APTA: group and concurrent therapy
- <sub>`rehabi-271`, draft</sub>

**Put therapy before, after or on a different day from dialysis or radiation?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Before treatment / After a rest / Lighter work that day and more on other days / Therapy at the chairside
- *It depends on:* dizziness or cramps after treatment, treatment time of day, transport time, blood pressure trend, hours still needed this week, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rehabi-272`, draft</sub>

</details>

<details>
<summary><b>Traumatic brain injury</b> (10)</summary>

**Order x-rays when a confused brain injury patient guards or won't use a limb?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* X-ray of the painful part now / Repeat whole-body bone and nerve exam first / Ultrasound for clot / Nerve studies or spine MRI
- *It depends on:* injury mechanism, earlier body scans, swelling or deformity, new spasticity, reflexes and strength, days since injury
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rehabi-235`, checked by an AI acting as a specialist</sub>

**Repeat the head CT when a brain injury patient stops progressing in rehab?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat head CT / Review drugs and sleep first / Brain wave test for silent seizures / CT plus brain wave test
- *It depends on:* weeks since injury, gait change, new incontinence, skull defect, sedating drugs, prior ventricle size
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: head trauma imaging appropriateness
- *Documents:* [ACR Appropriateness Criteria® Head Trauma: 2021 Update](https://doi.org/10.1016/j.jacr.2021.01.006) (2021)
- <sub>`rehabi-052`, checked by an AI acting as a specialist</sub>

**Test pituitary hormones in a patient with fatigue months after brain injury?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Morning cortisol and thyroid tests now / Full pituitary panel / Treat sleep and mood first, then retest / Urgent steroid cover if adrenal crisis suspected
- *It depends on:* injury severity and skull base fracture, low blood pressure or sodium, periods or libido change, weight change, steroid use, mood and sleep
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Endocrine Society: hypopituitarism in adults
- <sub>`rehabi-236`, checked by an AI acting as a specialist</sub>

**Is fever with fast pulse and sweating after brain injury sympathetic storming or infection?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Infection workup first / Infection workup plus storming drugs / Treat as storming and start drug plan / Scan for clot or new brain lesion
- *It depends on:* temperature pattern, posturing with episodes, triggers such as turning or suction, cultures and white count, clot signs, new drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rehabi-067`, checked by an AI acting as a specialist</sub>

**Give a drug for agitation during recovery from brain injury?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Change environment and treat triggers only / Beta blocker / Mood-stabilizing seizure drug / Short atypical antipsychotic trial
- *It depends on:* danger to self or others, pain, infection, withdrawal, sleep, seizure risk, heart rate and blood pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CAN-TBI: rehabilitation of moderate to severe traumatic brain injury
- *Documents:* [Updated Canadian Clinical Practice Guideline for the Rehabilitation of Adults With Moderate to…](https://doi.org/10.1097/htr.0000000000000973) (2024)
- <sub>`rehabi-053`, checked by an AI acting as a specialist</sub>

**Refer for a shunt when ventricles look large months after brain injury?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Neurosurgery referral now / Spinal tap test first / Repeat scan and exam in weeks / Replace the skull bone first, then reassess
- *It depends on:* recent decline or plateau, gait and bladder change, brain shrinkage on scan, spinal fluid leakage into tissue, missing skull bone, tap test response
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rehabi-237`, checked by an AI acting as a specialist</sub>

**Which drug to prevent repeated sympathetic storming after brain injury?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Nonselective beta blocker / Gabapentin / Clonidine or dexmedetomidine / Combination of two
- *It depends on:* heart rate and blood pressure between spells, trigger, kidney function, sedation effect on recovery, feeding route, infection and clot excluded
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rehabi-239`, checked by an AI acting as a specialist</sub>

**Which help for a broken sleep pattern during brain injury rehab?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Daylight, daytime activity and quiet nights / Melatonin added to these / Short trazodone trial / Sleep study for suspected apnea
- *It depends on:* hours slept by day and night, noise and night care, pain, snoring or breathing pauses, daytime sedating or stimulant drugs, confusion and agitation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAN-TBI: rehabilitation of moderate to severe traumatic brain injury
- <sub>`rehabi-258`, draft</sub>

**Which way to keep a confused, climbing brain injury patient safe?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Quiet room with one-to-one staff / Low bed with alarms / Enclosed bed / Short, reviewed physical restraint
- *It depends on:* injury risk to self and others, pain or full bladder, tubes and lines, awareness of danger, staffing, effect of past restraint
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CMS: patient rights on restraint and seclusion; CAN-TBI: rehabilitation of moderate to severe traumatic brain injury
- *Documents:* [Updated Canadian Clinical Practice Guideline for the Rehabilitation of Adults With Moderate to…](https://doi.org/10.1097/htr.0000000000000973) (2024)
- <sub>`rehabi-240`, checked by an AI acting as a specialist</sub>

**Send a brain injury patient home with round-the-clock supervision, part-time checks or neither?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with constant supervision / Home with scheduled checks / Residential brain injury program / Home without supervision
- *It depends on:* judgment and impulsivity, memory for safety steps, weapons and alcohol at home, falls or seizures, caregiver hours
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CAN-TBI: rehabilitation of moderate to severe traumatic brain injury
- <sub>`rehabi-241`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Wheelchair and mobility equipment</b> (10)</summary>

**Offer powered mobility to a toddler who cannot walk?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Trial of a powered ride-on toy or loan chair / Prescribe a power wheelchair now / Manual chair or walker first / Wait and reassess in months
- *It depends on:* cause and expected progress, cause-and-effect understanding, trunk control, vision, home and car access, family views
- *AI:* ● recommends. Today: early research
- *Guidance to check:* RESNA: power wheelchairs for pediatric users
- <sub>`rehabi-242`, checked by an AI acting as a specialist</sub>

**Prescribe a manual, power-assist or power wheelchair?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Manual chair / Power-assist wheels / Power chair / Power chair with tilt
- *It depends on:* arm strength and pain, sitting balance, home access, transport, thinking and vision, disease progression
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Paralyzed Veterans of America: upper limb preservation; CMS: mobility assistive equipment coverage
- <sub>`rehabi-054`, checked by an AI acting as a specialist</sub>

**Prescribe a personal powered exoskeleton for walking after spinal cord injury?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Wheelchair and standing program only / Clinic exoskeleton training first / Personal exoskeleton for home and community
- *It depends on:* injury level, arm and hand strength, bone density and past leg fracture, joint contracture and spasticity, height and weight, trained companion
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: ReWalk personal exoskeleton clearance; CMS: brace benefit for powered exoskeletons
- <sub>`rehabi-243`, checked by an AI acting as a specialist</sub>

**Prescribe a scooter or a power wheelchair for someone who cannot walk far at home?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Scooter / Power wheelchair / Manual chair with a helper / Walker with seat and therapy
- *It depends on:* sitting balance, transfer ability, hand control, home doorways and turning space, disease that will progress, thinking and vision
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: power mobility devices coverage
- <sub>`rehabi-244`, checked by an AI acting as a specialist</sub>

**Which powered seat function to add: tilt, recline or seat lift?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Tilt / Tilt plus recline / Seat lift for transfers and reach / Manual tilt with a helper
- *It depends on:* ability to shift weight, pressure sores, low blood pressure on sitting, spasms, transfer height and reach, progressive disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: power seat elevation coverage; CMS: wheelchair options and accessories coverage
- *Documents:* [Durable Medical Equipment (DME) Center: Power Seat Elevation Equipment on Power Wheelchairs](https://www.cms.gov/center/dme.asp) (2023)
- <sub>`rehabi-245`, checked by an AI acting as a specialist</sub>

**Does the record support insurer payment for this wheelchair or brace?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Send the order now / Get the missing note first / Order a simpler item that qualifies / Appeal or find charity funding
- *It depends on:* visit note date, function inside the home, trial of simpler aids, diagnosis, therapist evaluation signed, home measured
- *AI:* ■ acts. Today: early research
- *Guidance to check:* CMS: durable medical equipment coverage
- <sub>`rehabi-292`, draft</sub>

**Move a dependent person at home with a lift, a sliding board or by hand?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Floor or ceiling lift / Sliding board with one helper / Sit-to-stand lift / Two trained helpers with a belt
- *It depends on:* body weight and help needed, caregiver back pain, sitting balance, skin sores, room layout, number of helpers
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIOSH: safe patient handling
- <sub>`rehabi-246`, checked by an AI acting as a specialist</sub>

**Let a person with failing vision or thinking keep driving a power wheelchair?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Retraining with speed limits / Supervised areas only / Attendant controls / Stop driving and change the chair
- *It depends on:* recent crashes, visual fields, attention and judgment, setting and supervision, seizure history, effect of losing independence
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rehabi-247`, checked by an AI acting as a specialist</sub>

**What to do when a dependent person's power wheelchair breaks down at home?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Urgent home repair / Loan chair delivered today / Use the backup chair with skin checks / Bring to hospital or respite if unsafe
- *It depends on:* able to transfer without it, ventilator or tilt needed, helper at home, battery or frame fault, days to a repair visit, old manual chair at home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* RESNA: wheelchair service provision; FDA: power wheelchair safety
- <sub>`rehabi-294`, draft</sub>

**Send home with a rental chair now, or wait for the custom wheelchair?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Go home in a fitted rental / Go home with a clinic loan chair / Stay until the custom chair is fitted
- *It depends on:* weeks until delivery, skin history, trunk control, rental cushion available, hospital days left, carer skills
- *AI:* ● recommends. Today: early research
- *Guidance to check:* RESNA: wheelchair service provision; CMS: durable medical equipment coverage
- <sub>`rehabi-293`, draft</sub>

</details>

## Documents behind this page

152 of 304 decisions name a document. When one of these changes, the decisions that use it need another look.

<details>
<summary>See all 87 documents</summary>

| Document | From | Decisions | How far AI read it |
| :--- | :--- | ---: | :--- |
| [2026 Guideline for Adult Stroke Rehabilitation and Recovery: A Guideline From the American Heart Association and American Stroke Association](https://doi.org/10.1161/str.0000000000000536) (2026) | AHA/ASA | 26 | AI read the summary |
| [Clinician's Guide to the 2024 VA/DoD Clinical Practice Guideline for the Rehabilitation of Individuals With Lower Limb Amputation](https://doi.org/10.1097/phm.0000000000002995) (2026) | VA/DoD | 9 | AI read the summary |
| [Canadian Stroke Best Practice Recommendations Rehabilitation, Recovery, and Community Participation Following Stroke, Part Two: Delivery of Stroke Rehabilitation to Optimize Functional Recovery, 7th Edition Update 2025](https://doi.org/10.1097/phm.0000000000002821) (2026) | Heart and Stroke Foundation of Canada | 7 | AI read the summary |
| [Practice guideline update recommendations summary: Disorders of consciousness: Report of the Guideline Development, Dissemination, and Implementation Subcommittee of the American Academy of Neurology; the American Congress of Rehabilitation Medicine; and the National Institute on Disability, Independent Living, and Rehabilitation Research](https://doi.org/10.1212/wnl.0000000000005926) (2018) | AAN/ACRM/NIDILRR | 6 | AI read the summary |
| [The AUA/SUFU Guideline on Adult Neurogenic Lower Urinary Tract Dysfunction: Treatment and Follow-up](https://doi.org/10.1097/ju.0000000000002239) (2021) | AUA/SUFU | 6 | AI read the summary |
| [Canadian Stroke Best Practice Recommendations: Rehabilitation, Recovery and Community Participation Following Stroke. Part One: Stroke Rehabilitation Planning for Optimal Care Delivery, 7th Edition Update 2025](https://doi.org/10.1097/phm.0000000000002802) (2026) | Heart and Stroke Foundation of Canada | 5 | AI opened the full text |
| [Guideline for the management of pre-, intra-, and postpartum care of women with a spinal cord injury](https://doi.org/10.1038/s41393-019-0389-7) (2020) | DMGP (Germany) | 5 | AI read the summary |
| [Care Pathways (index of current pathways)](https://www.aacpdm.org/publications/care-pathways) | AACPDM | 4 | AI saw it only in search results |
| [Early Recognition and Intervention for Poststroke Spasticity: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/str.0000000000000515) (2026) | AHA | 4 | AI opened the full text |
| [The AUA/SUFU Guideline on Adult Neurogenic Lower Urinary Tract Dysfunction: Diagnosis and Evaluation](https://doi.org/10.1097/ju.0000000000002235) (2021) | AUA/SUFU | 4 | AI read the summary |
| [ACR Appropriateness Criteria® Myelopathy: 2026 Update](https://doi.org/10.1016/j.jacr.2026.06.003) (2026) | ACR | 3 | AI read the summary |
| [Clinical Practice Guidelines (publications list)](https://pva.org/publications/clinical-practice-guidelines) | PVA Consortium for Spinal Cord Medicine | 3 | AI saw it only in search results |
| [Diagnosis and Treatment of Low Back Pain: Synopsis of the 2021 US Department of Veterans Affairs and US Department of Defense Clinical Practice Guideline](https://doi.org/10.1097/phm.0000000000002356) (2024) | VA/DoD | 3 | AI read the summary |
| [Respiratory Management of Patients With Neuromuscular Weakness: An American College of Chest Physicians Clinical Practice Guideline and Expert Panel Report](https://doi.org/10.1016/j.chest.2023.03.011) (2023) | CHEST | 3 | AI read the summary |
| [Updated Canadian Clinical Practice Guideline for the Rehabilitation of Adults With Moderate to Severe Traumatic Brain Injury: Behavioral Recommendations](https://doi.org/10.1097/htr.0000000000000973) (2024) | CAN-TBI expert panel | 3 | AI read the summary |
| [ACR Appropriateness Criteria® Head Trauma: 2021 Update](https://doi.org/10.1016/j.jacr.2021.01.006) (2021) | ACR | 2 | AI read the summary |
| [Care for children and youth with cerebral palsy (GMFCS levels III to V)](https://cps.ca/en/documents/position/care-for-children-and-youth-with-cerebral-palsy) (2023) | CPS | 2 | AI saw it only in search results |
| [Centers for Disease Control and Prevention Guideline on the Diagnosis and Management of Mild Traumatic Brain Injury Among Children](https://doi.org/10.1001/jamapediatrics.2018.2853) (2018) | CDC | 2 | AI saw it only in search results |
| [Diagnosis and management of Duchenne muscular dystrophy, part 2: respiratory, cardiac, bone health, and orthopaedic management](https://doi.org/10.1016/s1474-4422%2818%2930025-5) (2018) | DMD Care Considerations Working Group | 2 | AI read the summary |
| [Prevention and Treatment of Pressure Ulcers/Injuries: The International Guideline, Fourth Edition](https://www.guidelinecentral.com/insights/june-2025-npiap-pressureulcersinjuries-guideline-timeline/) (2025) | NPIAP/EPUAP/PPPIA | 2 | AI saw it only in search results |
| [Prevention of Venous Thromboembolism in Individuals with Spinal Cord Injury: Clinical Practice Guidelines for Health Care Providers, 3rd ed.: Consortium for Spinal Cord Medicine](https://doi.org/10.1310/sci2203-209) (2016) | PVA Consortium for Spinal Cord Medicine | 2 | AI saw it only in search results |
| [Providing a Primary Care Medical Home for Children and Youth With Cerebral Palsy](https://doi.org/10.1542/peds.2022-060055) (2022) | AAP | 2 | AI read the summary |
| [Recurrence of neurogenic heterotopic ossification after surgical excision and preventive strategies: A systematic review and meta-analysis](https://doi.org/10.1080/10790268.2025.2571821) (2026) | J Spinal Cord Med authors | 2 | AI read the summary |
| [2017 Infectious Diseases Society of America's Clinical Practice Guidelines for Healthcare-Associated Ventriculitis and Meningitis](https://doi.org/10.1093/cid/ciw861) (2017) | IDSA | 1 | AI read the summary |
| [2019 American College of Rheumatology/Arthritis Foundation Guideline for the Management of Osteoarthritis of the Hand, Hip, and Knee](https://doi.org/10.1002/art.41142) (2020) | ACR/Arthritis Foundation | 1 | AI read the summary |
| [2023 updates to the spina bifida transition to adult care guidelines](https://doi.org/10.3233/prm-230052) (2023) | Spina Bifida Association | 1 | AI read the summary |
| [2026 Guideline for the Management of Spontaneous Intracerebral Hemorrhage: A Guideline From the American Heart Association/American Stroke Association](https://doi.org/10.1161/str.0000000000000541) (2026) | AHA/ASA | 1 | AI read the summary |
| [A Clinical Practice Guideline for the Management of Patients With Degenerative Cervical Myelopathy](https://journals.sagepub.com/doi/10.1177/2192568217701914) (2017) | AOSpine North America and CSRS | 1 | AI saw it only in search results |
| [A Focused Update to the Clinical Practice Guidelines for the Prevention and Management of Pain, Anxiety, Agitation/Sedation, Delirium, Immobility, and Sleep Disruption in Adult Patients in the ICU](https://doi.org/10.1097/ccm.0000000000006574) (2025) | SCCM | 1 | AI read the summary |
| [AANEM Consensus-Based Guideline for Grading the Severity of Carpal Tunnel Syndrome](https://doi.org/10.1002/mus.70384) (2026) | AANEM | 1 | AI read the summary |
| [AAOS Clinical Practice Guideline Summary: Management of Osteoarthritis of the Knee (Nonarthroplasty), Third Edition](https://doi.org/10.5435/jaaos-d-21-01233) (2022) | AAOS | 1 | AI read the summary |
| [AAOS Clinical Practice Guidelines for Carpal Tunnel Syndrome: Synopsis and Practice Implications](https://doi.org/10.1007/s11606-026-10968-5) (2026) | AAOS (synopsis) | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Low Back Pain: 2021 Update](https://doi.org/10.1016/j.jacr.2021.08.002) (2021) | ACR | 1 | AI read the summary |
| [AM-PAC "6-Clicks" functional assessment scores predict acute care hospital discharge destination](https://doi.org/10.2522/ptj.20130359) (2014) | Cleveland Clinic cohort | 1 | AI read the summary |
| [Acute Lower Extremity Fracture Management in Chronic Spinal Cord Injury: 2022 Delphi Consensus Recommendations](https://doi.org/10.2106/jbjs.oa.21.00152) (2022) | Delphi panel, JB JS Open Access | 1 | AI read the summary |
| [American Academy of Orthopaedic Surgeons/ASSH Clinical Practice Guideline Summary Management of Carpal Tunnel Syndrome](https://doi.org/10.5435/jaaos-d-24-01179) (2025) | AAOS/ASSH | 1 | AI opened the full text |
| [American Cancer Society Head and Neck Cancer Survivorship Care Guideline](https://acsjournals.onlinelibrary.wiley.com/doi/full/10.3322/caac.21343) (2016) | American Cancer Society | 1 | AI saw it only in search results |
| [American Society of Hematology 2018 guidelines for management of venous thromboembolism: diagnosis of venous thromboembolism](https://doi.org/10.1182/bloodadvances.2018024828) (2018) | ASH | 1 | AI read the summary |
| [American Society of Hematology 2020 guidelines for management of venous thromboembolism: treatment of deep vein thrombosis and pulmonary embolism](https://doi.org/10.1182/bloodadvances.2020001830) (2020) | ASH | 1 | AI read the summary |
| [Assessment and Treatment of Acute Low Back Pain: A Multidisciplinary Clinical Practice Guideline](https://doi.org/10.1093/pm/pnag110) (2026) | AAPM | 1 | AI read the summary |
| [Casa Colina Fall Risk Assessment Scale-Revised: Predicting Falls in Inpatient Rehabilitation Facilities.](https://doi.org/10.1016/j.arrct.2022.100233) (2022) | Casa Colina fall scale authors | 1 | AI read the summary |
| [Clinical Characteristics and Outcomes of Inpatient Falls During Inpatient Rehabilitation: A Case-Control Study.](https://doi.org/10.1097/PHM.0000000000002262) (2023) | Inpatient rehabilitation falls study authors | 1 | AI read the summary |
| [Clinical Policy: Critical Issues in the Management of Adult Patients Presenting to the Emergency Department With Mild Traumatic Brain Injury: Approved by ACEP Board of Directors, February 1, 2023 Clinical Policy Endorsed by the Emergency Nurses Association (April 5, 2023)](https://doi.org/10.1016/j.annemergmed.2023.01.014) (2023) | ACEP | 1 | AI read the summary |
| [Clinical Practice Guideline: Early Mobilization and Rehabilitation of Critically Ill Burn Patients](https://doi.org/10.1093/jbcr/irac008) (2023) | American Burn Association authors | 1 | AI read the summary |
| [Clinical consensus statement: tracheostomy care](https://doi.org/10.1177/0194599812460376) (2013) | American Academy of Otolaryngology-Head and Neck Surgery | 1 | AI read the summary |
| [Clinical practice recommendations for positioning of the burn patient](https://doi.org/10.1016/j.burns.2015.10.007) (2016) | Burn rehabilitation specialists | 1 | AI read the summary |
| [Consensus Statement on Traumatic Brain Injury in First Responders: The 1st International Conference on TBI in First Responders](https://doi.org/10.1097/htr.0000000000001221) (2026) | First responder TBI consensus group | 1 | AI read the summary |
| [Determining Pressure Injury Risk on Admission to Inpatient Spinal Cord Injury Rehabilitation: A Comparison of the FIM, Spinal Cord Injury Pressure Ulcer Scale, and Braden Scale.](https://doi.org/10.1016/j.apmr.2019.04.004) (2019) | Spinal cord injury rehabilitation study authors | 1 | AI read the summary |
| [Diagnosis and management of Duchenne muscular dystrophy, part 1: diagnosis, and neuromuscular, rehabilitation, endocrine, and gastrointestinal and nutritional management](https://doi.org/10.1016/s1474-4422%2818%2930024-3) (2018) | DMD Care Considerations Working Group | 1 | AI read the summary |
| [Durable Medical Equipment (DME) Center: Power Seat Elevation Equipment on Power Wheelchairs](https://www.cms.gov/center/dme.asp) (2023) | CMS | 1 | AI saw it only in search results |
| [Effectiveness of Prophylactic Interventions in Neurogenic Heterotopic Ossification (NHO): A Systematic Review](https://doi.org/10.7759/cureus.27683) (2022) | Cureus authors | 1 | AI read the summary |
| [European Stroke Organisation (ESO) guideline on aphasia rehabilitation](https://doi.org/10.1177/23969873241311025) (2025) | European Stroke Organisation | 1 | AI read the summary |
| [Evaluation and Management of Pain After Spinal Cord Injury](https://pva.org/wp-content/uploads/2021/09/CPG_Pain_digital_FINAL.pdf) | PVA Consortium for Spinal Cord Medicine | 1 | AI saw it only in search results |
| [Exercise, Diet, and Weight Management During Cancer Treatment: ASCO Guideline](https://doi.org/10.1200/jco.22.00687) (2022) | ASCO | 1 | AI read the summary |
| [External Validation of the Walking Independence Prognostic Model TWIST Score After Stroke: A Multicenter, Prospective Cohort Study.](https://doi.org/10.1177/15459683261418670) (2026) | TWIST validation authors (Japan) | 1 | AI read the summary |
| [Functional Status Predicts Acute Care Readmissions from Inpatient Rehabilitation in the Stroke Population.](https://doi.org/10.1371/journal.pone.0142180) (2015) | Uniform Data System study authors | 1 | AI read the summary |
| [Guideline No. 410: Prevention, Screening, Diagnosis, and Pregnancy Management for Fetal Neural Tube Defects](https://doi.org/10.1016/j.jogc.2020.11.003) (2021) | SOGC | 1 | AI read the summary |
| [Lower Limb Prostheses LCD (L33787), final](https://www.cgsmedicare.com/jc/pubs/news/2024/07/cope159483b.html) (2024) | CMS (DME MACs) | 1 | AI saw it only in search results |
| [Management of Fatigue in Adult Survivors of Cancer: ASCO-Society for Integrative Oncology Guideline Update](https://doi.org/10.1200/jco.24.00541) (2024) | ASCO/SIO | 1 | AI read the summary |
| [Management of Upper Limb Amputation Rehabilitation: Synopsis of the 2022 US Department of Veterans Affairs and US Department of Defense Clinical Practice Guideline for Acquired Amputation](https://doi.org/10.1097/phm.0000000000002164) (2023) | VA/DoD | 1 | AI read the summary |
| [Medtronic SynchroMed II pump recall detail, reference 32182](https://www.medsafe.govt.nz/hot/Recalls/RecallDetail.asp?ID=32182) | Medsafe (New Zealand) | 1 | AI saw it only in search results |
| [Mobility guidelines for the care of people with spina bifida](https://doi.org/10.3233/prm-200744) (2020) | Spina Bifida Association | 1 | AI read the summary |
| [Neck Pain: Revision 2017](https://doi.org/10.2519/jospt.2017.0302) (2017) | APTA | 1 | AI read the summary |
| [Noninvasive Treatments for Acute, Subacute, and Chronic Low Back Pain: A Clinical Practice Guideline From the American College of Physicians](https://doi.org/10.7326/m16-2367) (2017) | ACP | 1 | AI read the summary |
| [Optimizing Bowel Preparation Quality for Colonoscopy: Consensus Recommendations by the US Multi-Society Task Force on Colorectal Cancer](https://doi.org/10.14309/ajg.0000000000003287) (2025) | US Multi-Society Task Force | 1 | AI read the summary |
| [Orthopedic guidelines for the care of people with spina bifida](https://doi.org/10.3233/prm-200750) (2020) | Spina Bifida Association | 1 | AI read the summary |
| [Outcomes Following Traumatic Spinal Cord Injury, 2nd edition](https://pva.org/wp-content/uploads/2021/09/CPG_Outcomes_07.20.pdf) (2026) | PVA Consortium for Spinal Cord Medicine | 1 | AI saw it only in search results |
| [Palliative and End-of-Life Care in Stroke: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/str.0000000000000479) (2025) | AHA | 1 | AI read the summary |
| [Pharmacological and neurosurgical management of cerebral palsy and dystonia: Clinical practice guideline update](https://doi.org/10.1111/dmcn.15921) (2024) | International expert panel | 1 | AI opened the full text |
| [Physical Therapy Management of Congenital Muscular Torticollis: A 2024 Evidence-Based Clinical Practice Guideline From the American Physical Therapy Association Academy of Pediatric Physical Therapy](https://doi.org/10.1097/pep.0000000000001114) (2024) | APTA | 1 | AI read the summary |
| [Physical Therapy Management of Older Adults With Hip Fracture](https://doi.org/10.2519/jospt.2021.0301) (2021) | APTA | 1 | AI read the summary |
| [Predicting Outcome in Guillain-Barré Syndrome: International Validation of the Modified Erasmus GBS Outcome Score.](https://doi.org/10.1212/WNL.0000000000013139) (2022) | International GBS Outcome Study | 1 | AI read the summary |
| [Predicting unplanned acute care transfer from an inpatient rehabilitation facility across rehabilitation populations.](https://doi.org/10.1097/MRR.0000000000000722) (2026) | Rural academic rehab facility authors | 1 | AI read the summary |
| [Prevention and Management of Chemotherapy-Induced Peripheral Neuropathy in Survivors of Adult Cancers: ASCO Guideline Update](https://doi.org/10.1200/jco.20.01399) (2020) | ASCO | 1 | AI read the summary |
| [Recommendations for Mobilization and Manipulation Treatment and Screening for Vascular Complications in Clinical Practice Guidelines for Neck Pain: A Systematic Review](https://doi.org/10.1093/ptj/pzae179) (2025) | Systematic review, not a guideline | 1 | AI read the summary |
| [Response to letter to the editor regarding "Multi-Disciplinary collaborative consensus guidance statement on the assessment and treatment of fatigue in patients with Post-Acute sequelae of SARS-CoV-2 infection (PASC)"](https://doi.org/10.1002/pmrj.12719) (2021) | AAPM&amp;R | 1 | AI saw it only in search results |
| [Risk factors and clinical correlations of heterotopic ossification following spinal cord injury: a systematic review and meta-analysis](https://doi.org/10.1186/s13018-026-06947-5) (2026) | J Orthop Surg Res authors | 1 | AI read the summary |
| [Role of Physical Therapists in the Management of Individuals at Risk for or Diagnosed With Venous Thromboembolism: Evidence-Based Clinical Practice Guideline 2022](https://doi.org/10.1093/ptj/pzac057) (2022) | APTA | 1 | AI read the summary |
| [Surviving Sepsis Campaign: International Guidelines for Management of Sepsis and Septic Shock 2026](https://doi.org/10.1097/ccm.0000000000007075) (2026) | SCCM/ESICM | 1 | AI saw it only in search results |
| [Temporal External Validation of the TWIST Prediction Tool for Time to Independent Walking after Stroke.](https://doi.org/10.1177/15459683261417638) (2026) | TWIST tool authors (single hospital) | 1 | AI read the summary |
| [The American Society of Pain and Neuroscience (ASPN) Evidence-Based Clinical Guideline of Interventional Treatments for Low Back Pain](https://doi.org/10.2147/jpr.s386879) (2022) | ASPN | 1 | AI read the summary |
| [The CanPain SCI clinical practice guidelines for rehabilitation management of neuropathic pain after spinal cord injury: 2021 update](https://doi.org/10.1038/s41393-021-00744-z) (2022) | CanPain SCI | 1 | AI read the summary |
| [The role of Bisphosphonates in the prevention and treatment of Heterotopic Ossification following Spinal Cord Injury: A systematic review](https://doi.org/10.1016/j.injury.2025.112357) (2025) | Injury authors | 1 | AI read the summary |
| [The utility of genetic testing in neuromuscular disease: A consensus statement from the AANEM on the clinical utility of genetic testing in diagnosis of neuromuscular disease](https://doi.org/10.1002/mus.25387) (2016) | AANEM | 1 | AI read the summary |
| [Three-Dimensional Instrumented Gait Analysis for Children With Cerebral Palsy: An Evidence-Based Clinical Practice Guideline](https://doi.org/10.1097/pep.0000000000001101) (2024) | APTA Pediatrics | 1 | AI read the summary |
| [Updated Canadian Clinical Practice Guideline for the Rehabilitation of Adults With Moderate to Severe Traumatic Brain Injury: Mental Health Recommendations](https://doi.org/10.1097/htr.0000000000000961) (2024) | CAN-TBI expert panel | 1 | AI read the summary |
| [Utility and practice of electrodiagnostic testing in the pediatric population: An AANEM consensus statement](https://doi.org/10.1002/mus.26752) (2020) | AANEM | 1 | AI read the summary |

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Stop a blood thinner before a spine injection or stimulator trial? ([Anesthesia and pain](anesthesia-and-pain.md))
- Treat a swollen, painful limb after injury as complex regional pain syndrome? ([Anesthesia and pain](anesthesia-and-pain.md))
- Refer to center-based or home-based cardiac rehabilitation after a heart attack or stent? ([Cardiology](cardiology.md))
- Order a scope or X-ray swallow test before eating after long intubation? ([Critical care](critical-care.md))
- Book early concussion clinic for a child when lasting symptoms look likely? ([Emergency medicine](emergency-medicine.md))
- Give antibiotics for bone infection under a pressure ulcer when no flap surgery is planned? ([Infectious disease](infectious-disease.md))
- Offer gene therapy to a boy with Duchenne muscular dystrophy? ([Neurology and stroke](neurology-and-stroke.md))
- Plan a feeding tube before breathing weakness makes the procedure unsafe? ([Neurology and stroke](neurology-and-stroke.md))
- Which step for freezing of gait and falls in Parkinson disease? ([Neurology and stroke](neurology-and-stroke.md))
- Operate for lumbar stenosis without a slip that limits walking, or keep to exercise therapy? ([Neurosurgery and spine](neurosurgery-and-spine.md))
- Stop the preventive antiseizure drug early after brain injury or craniotomy with no seizures? ([Neurosurgery and spine](neurosurgery-and-spine.md))
- Inject, stretch the joint or release a frozen shoulder, or stay with exercise? ([Orthopedics and sports medicine](orthopedics-and-sports-medicine.md))
- Offer surgery now, or a splint or steroid injection first, for carpal tunnel syndrome? ([Orthopedics and sports medicine](orthopedics-and-sports-medicine.md))
- Repair a full-thickness rotator cuff tear early, or try exercise therapy first? ([Orthopedics and sports medicine](orthopedics-and-sports-medicine.md))
- Start a brace for a growing child with a moderate spinal curve? ([Orthopedics and sports medicine](orthopedics-and-sports-medicine.md))
- Stop all weight-bearing and get an MRI now for groin pain in a runner? ([Orthopedics and sports medicine](orthopedics-and-sports-medicine.md))
- Tell parents their high-risk infant likely has cerebral palsy now, or wait for clearer signs? ([Pediatrics and newborn care](pediatrics-and-newborn-care.md))
- Offer flap surgery for a deep pelvic pressure wound, or keep to dressings? ([Plastic surgery and burns](plastic-surgery-and-burns.md))
- Release a tight burn scar now or wait for it to soften? ([Plastic surgery and burns](plastic-surgery-and-burns.md))
- Move from mask to tracheostomy ventilation when support is needed most of the day? ([Pulmonology and sleep](pulmonology-and-sleep.md))
- Order bladder pressure testing for a patient with spinal cord injury or spina bifida? ([Urology](urology.md))
- Start catheters and a bladder drug soon after birth in spina bifida, or watch closely? ([Urology](urology.md))
