# Nursing and bedside care

[← Hospital flow and scheduling](hospital-flow-and-scheduling.md) · [All specialties](README.md) · [Ambulance and prehospital care →](ambulance-and-prehospital-care.md)

[Existing tools and studies](https://abrahamnash.github.io/ai-cdss-toolkit/matches/)

**113 decisions across 39 clinical problems.** Open a problem to see its decisions, in order of care.

■ AI acts, a clinician checks samples: 3 · ● AI recommends, the clinician decides: 72 · ▲ AI informs, the clinician decides: 38

AI might help with 103 of these. The other 10 rest on human judgment.

> **Research only. No clinician has reviewed it. Never use it for patient care.** AI wrote it. Each decision says how far it has been checked.

<details>
<summary><b>Activity and mobility</b> (4)</summary>

**Use one helper, two helpers or a mechanical lift to move this patient?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stand with one helper and a belt / Two helpers with a stand aid / Full mechanical lift
- *It depends on:* sitting balance, leg strength, weight, follows instructions, pain or lines, staff present
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ANA: safe patient handling and mobility; NIOSH: safe patient handling
- <sub>`nursin-039`, draft</sub>

**Get a patient up today with a chest drain, epidural or several drips attached?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Walk with a planned line check / Sit at the bed edge or chair only / Wait and ask the team for limits
- *It depends on:* drug doses running, leg strength, blood pressure, oxygen need, line security, staff available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`nursin-040`, draft</sub>

**Which patients see the therapist today, and which walk with ward staff instead?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Therapist first for new decline or discharge today / Ward staff walk steady patients / Joint session for heavy or complex patients
- *It depends on:* mobility score, discharge date, new decline, past function, surgery rules, therapist slots
- *AI:* ■ acts. Today: validated tools
- *Guidance to check:* APTA: acute care physical therapy
- <sub>`nursin-041`, draft</sub>

**Stop a first walk after surgery when the patient feels dizzy or looks pale?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Sit down now and recheck before going on / Return to bed and try later / Return to bed and call the doctor
- *It depends on:* blood pressure, pulse, bleeding signs, recent opioid, fluids taken, distance from a chair
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`nursin-042`, draft</sub>

</details>

<details>
<summary><b>Airway and oxygen at the bedside</b> (2)</summary>

**Suction this patient's airway now, or try coughing and position first?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Help to cough and sit up / Suction now with oxygen ready / Suction and call for help if oxygen stays low
- *It depends on:* noisy breathing, oxygen level, cough strength, mucus thickness, tracheostomy or not, bleeding risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AARC: artificial airway suctioning
- <sub>`nursin-087`, draft</sub>

**Which change when a patient keeps pulling off the oxygen mask?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Try nasal prongs or another device / Fix fit, dryness or fear and stay close / Ask for a review of need and target
- *It depends on:* oxygen level without it, confusion or fear, nose or skin sores, oxygen need, dry mouth, eating
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AARC: oxygen in hospital
- <sub>`nursin-088`, draft</sub>

</details>

<details>
<summary><b>Alarms and monitors</b> (5)</summary>

**Is this heart rhythm alarm a real dangerous rhythm, or movement and a loose lead?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Go to the patient and treat as real until checked / Print the strip and get a second reader / Check the patient, then fix the lead
- *It depends on:* patient's response, pulse, other waveforms, tooth brushing or shaking, lead contact, heart history
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: heart monitoring in hospital; AACN: alarm management
- <sub>`nursin-064`, draft</sub>

**Change the limits, the sensor or the delay when a monitor keeps alarming falsely?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Replace or move the sensor / Adjust limits within policy / Ask for an order to change or stop monitoring
- *It depends on:* patient's usual values, skin contact, movement, type of alarm, authority to change limits, recent true alarms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Joint Commission: clinical alarm safety; AACN: alarm management
- <sub>`nursin-063`, draft</sub>

**Let a patient on a heart monitor shower or walk without it?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Allow a timed break / Allow with portable monitoring or staff / Keep the monitor on and wash at the bedside
- *It depends on:* reason for monitoring, last rhythm event, symptoms, drugs started, hours left on order, staff nearby
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: heart monitoring in hospital
- <sub>`nursin-065`, draft</sub>

**Which alarm to answer first when several sound at once?**

- *When:* Monitor · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Go to the life-threatening alarm / Send a colleague to the second / Look at the central screen while walking
- *It depends on:* alarm type, patient risk, past false alarms, nurse nearest, oxygen or rhythm change, others able to respond
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Joint Commission: clinical alarm safety; AACN: alarm management
- <sub>`nursin-062`, draft</sub>

**Is nonstop oxygen monitoring needed here, or are spot checks enough?**

- *When:* Monitor · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Spot checks / Nonstop oxygen monitoring / Add carbon dioxide monitoring for high opioid risk
- *It depends on:* oxygen in use, opioid or sedative doses, sleep apnea, recent surgery, trend, alarm burden
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AACN: alarm management; APSF: opioid breathing monitoring
- <sub>`nursin-066`, draft</sub>

</details>

<details>
<summary><b>Bladder catheter on the ward</b> (4)</summary>

**Scan the bladder now, or wait longer, after surgery or catheter removal with no urine?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Scan now / Help to the toilet and wait a set time / Scan after the next attempt
- *It depends on:* hours since last urine, fluids given, type of anesthesia, belly discomfort, past retention, opioid use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: catheter-associated urinary infection prevention
- <sub>`nursin-017`, draft</sub>

**Is there an accepted reason to place a new bladder catheter in this patient?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Do not place and use another method / Empty the bladder once / Place with a stated reason and review date
- *It depends on:* able to pass urine, need for hourly measurement, wounds near the area, planned surgery, comfort goals, external options
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: catheter-associated urinary infection prevention
- <sub>`nursin-016`, draft</sub>

**Try again, change catheter type or call urology after a failed bladder catheter attempt?**

- *When:* Dose and deliver · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* One more try by a skilled colleague / Use a different tip or size / Stop and call urology
- *It depends on:* blood at the opening, where it stopped, prostate or past surgery, pain and fullness, number of tries, operator skill
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SUNA: urinary catheter insertion
- <sub>`nursin-018`, draft</sub>

**Which step first when a bladder catheter stops draining?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Check tubing and bag position / Scan the bladder / Flush if ordered / Call the surgical team before touching it
- *It depends on:* kinks or loops, clots or grit, belly fullness, urine volume trend, recent bladder or prostate surgery, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SUNA: indwelling catheter care
- <sub>`nursin-019`, draft</sub>

</details>

<details>
<summary><b>Blood transfusion checks</b> (1)</summary>

**Which patients need closer checks than usual during a transfusion?**

- *When:* Monitor · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Usual timed checks / Extra checks and a slower rate if ordered / Move to a monitored bed
- *It depends on:* past reaction, heart or kidney disease, small body size, unable to speak, drip rate, fever before start
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AABB: blood administration
- <sub>`nursin-080`, draft</sub>

</details>

<details>
<summary><b>Bowel care on the ward</b> (1)</summary>

**Step up bowel care or call the doctor when an inpatient has gone days without a bowel movement?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Use the ward bowel plan / Check the rectum for hard stool, then act / Call the doctor before giving anything
- *It depends on:* usual pattern, opioid use, belly pain or swelling, vomiting, diet and fluids, recent bowel surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`nursin-013`, draft</sub>

</details>

<details>
<summary><b>Call buttons and requests</b> (2)</summary>

**Who should answer this call light, and how soon?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Nurse goes at once / Aide goes now / Answer by intercom and give a time
- *It depends on:* words used, symptoms, fall risk, who is free, toilet need, time already waiting
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHRQ: preventing falls in hospitals
- <sub>`nursin-101`, draft</sub>

**Which way to call for help when a patient can't press the button?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Touch pad or breath-activated device / Bed near staff with a bell or camera / Timed visits when no device works
- *It depends on:* hand strength, vision, speech, confusion, breathing tube, family present
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Joint Commission: effective communication
- <sub>`nursin-102`, draft</sub>

</details>

<details>
<summary><b>Care after death on the ward</b> (1)</summary>

**Move a patient who has died now, or wait for family to arrive?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Wait and prepare the room / Move to a viewing room / Move now and arrange a later viewing
- *It depends on:* family travel time, faith and culture, coroner case, shared room, donation plans, family wishes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`nursin-109`, draft</sub>

</details>

<details>
<summary><b>Central line care</b> (4)</summary>

**Take this blood sample from the central line, or from a fresh vein?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fresh vein / Central line after pausing and clearing it / Both when comparing cultures
- *It depends on:* test ordered, drugs running in the line, infection worry, bleeding risk, vein quality, number of draws today
- *AI:* ● recommends. Today: early research
- *Guidance to check:* INS: blood sampling from vascular devices
- *Documents:* [Infusion Therapy Standards of Practice, 9th Edition](https://doi.org/10.1097/NAN.0000000000000532) (2024)
- <sub>`nursin-027`, draft</sub>

**Is a central line truly needed for this drug, or is an arm vein good enough?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Short arm cannula / Midline or longer arm cannula / Central line
- *It depends on:* drug acidity and tissue harm, days of treatment, vein quality, kidney disease, urgency, monitoring on the ward
- *AI:* ● recommends. Today: early research
- *Guidance to check:* INS: vascular access device planning; MAGIC panel: appropriate intravenous catheters
- *Documents:* [Infusion Therapy Standards of Practice, 9th Edition](https://doi.org/10.1097/NAN.0000000000000532) (2024); [The Michigan Appropriateness Guide for Intravenous Catheters (MAGIC): Results From a…](https://doi.org/10.7326/M15-0744) (2015)
- <sub>`nursin-026`, draft</sub>

**Leave the needle in an implanted port between today's and the next treatment?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Take the needle out / Leave it in with a secure dressing and care plan / Leave it for hospital stay only
- *It depends on:* hours until next use, infection risk, home support, skin over the port, patient activity, pain with access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* INS: implanted vascular access ports
- *Documents:* [Infusion Therapy Standards of Practice, 9th Edition](https://doi.org/10.1097/NAN.0000000000000532) (2024)
- <sub>`nursin-028`, draft</sub>

**Flush, reposition, X-ray or unblock with drug first when a central line won't give blood?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Reposition and flush gently / X-ray the tip / Ask for a clot-dissolving drug / Stop use and get a doctor's review
- *It depends on:* able to flush, arm or neck position, clamps and kinks, recent drug mix, arm swelling, time since tip was checked
- *AI:* ● recommends. Today: early research
- *Guidance to check:* INS: central line occlusion
- *Documents:* [Infusion Therapy Standards of Practice, 9th Edition](https://doi.org/10.1097/NAN.0000000000000532) (2024)
- <sub>`nursin-025`, draft</sub>

</details>

<details>
<summary><b>Children's needle fear</b> (1)</summary>

**Which comfort step before a child's needle: numbing cream, distraction, holding or sweet drops?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Numbing cream with time to work / Distraction and upright holding / Sweet drops for a baby / Combine several
- *It depends on:* age, urgency, past distress, skin allergy, number of pokes, parent present
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: pain relief for procedures in children
- <sub>`nursin-108`, draft</sub>

</details>

<details>
<summary><b>Continence on the ward</b> (2)</summary>

**Offer toilet trips on a timed schedule, or only when this inpatient asks?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Timed trips by personal pattern / Trips before sleep and after meals / Respond to requests only
- *It depends on:* confusion, past falls on the way to the toilet, water pill timing, usual habits, able to call, staff available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHRQ: preventing falls in hospitals
- <sub>`nursin-015`, draft</sub>

**Which aid for a patient who can't reach the toilet: bedpan, commode, external catheter or pads?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Commode or bedpan with help / External catheter / Absorbent pads with timed changes
- *It depends on:* leg strength, urgency, anatomy, skin state, need to measure urine, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: catheter-associated urinary infection prevention; WOCN Society: continence care
- <sub>`nursin-014`, draft</sub>

</details>

<details>
<summary><b>Device skin injury</b> (1)</summary>

**Move, pad or swap a mask, tube or brace that is marking the skin?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reposition and pad it / Swap for another type or size / Ask the prescriber whether it can come off
- *It depends on:* how vital the device is, skin color and breaks, swelling, fit, hours in place, other device types to hand
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NPIAP: device-related pressure injury
- <sub>`nursin-011`, draft</sub>

</details>

<details>
<summary><b>Eating and swallowing problems</b> (3)</summary>

**Give food, drink or tablets now, or keep nothing by mouth until a swallow screen is done?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Do the bedside screen now, then feed if passed / Nothing by mouth and call speech therapy / Give vital drugs by another route
- *It depends on:* alertness, recent stroke or breathing tube, wet voice or cough, drooling, drugs that can't wait, past diet
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASHA: adult swallowing problems; AHA/ASA: early stroke care
- <sub>`nursin-036`, draft</sub>

**Which patients get hands-on help first when meal trays arrive?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Help those at choking risk or on insulin first / Keep trays warm and feed in turn / Ask family or trained volunteers to help safe eaters
- *It depends on:* able to feed self, choking risk, insulin timing, recent intake, vision or hand weakness, family present
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`nursin-037`, draft</sub>

**Which change first when an inpatient leaves most meals untouched?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Offer preferred foods and small snacks / Fix mouth, nausea or position first / Ask the dietitian and team to ease diet limits
- *It depends on:* nausea, mouth pain or loose dentures, food likes and culture, diet limits, tray reach, low mood
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: adult malnutrition
- <sub>`nursin-113`, draft</sub>

</details>

<details>
<summary><b>Falls in hospital</b> (5)</summary>

**Stay beside this patient in the bathroom, or wait outside the door?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stay within arm's reach / Wait just outside with the door ajar / Use a bedside commode or urinal with staff near
- *It depends on:* fall risk, dizziness on standing, confusion, wish for privacy, able to use the call cord, time since surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHRQ: preventing falls in hospitals
- <sub>`nursin-004`, draft</sub>

**Lift a patient found on the floor now, or check head, neck and hips first?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Check for injury, then lift with equipment / Keep still and call the rapid response team / Help a patient with no injury signs to rise with staff
- *It depends on:* witnessed or not, head strike, neck or hip pain, alertness, blood thinner use, vital signs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHRQ: preventing falls in hospitals
- <sub>`nursin-002`, draft</sub>

**Which new inpatients need fall precautions beyond the basics?**

- *When:* Risk and prognosis · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Basic precautions only / Extra steps matched to the risks found / Add close supervision
- *It depends on:* recent falls, leg strength and gait, confusion, sedating drugs, urgent toileting, lines attached
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AHRQ: preventing falls in hospitals
- <sub>`nursin-001`, draft</sub>

**Check alertness and vital signs every few minutes, hourly or less often after a ward fall?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Close checks with a set end point / Hourly checks / Usual ward checks
- *It depends on:* head strike, blood thinner use, current alertness, age, time since the fall, scan done or not
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHRQ: preventing falls in hospitals
- <sub>`nursin-003`, draft</sub>

**Turn off the bed alarm and close watch now that a patient is steadier?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop the alarm and keep basic precautions / Stop by day but keep at night / Keep all measures and review next shift
- *It depends on:* recent walking ability, confusion, sedating drugs, use of the call button, falls this stay, distress from the alarm
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHRQ: preventing falls in hospitals
- <sub>`nursin-005`, draft</sub>

</details>

<details>
<summary><b>Family presence</b> (3)</summary>

**Let a relative stay past visiting hours or overnight?**

- *When:* Dose and deliver · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Welcome them to stay / Agree set hours and rest breaks / Offer phone or video contact instead
- *It depends on:* patient's wish, dying or confused patient, room sharing, infection rules, past conflict, staff needs
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CMS: patient visitation rights; AACN: family visitation
- <sub>`nursin-091`, draft</sub>

**Limit a visitor who upsets the patient or threatens staff?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Calm talk and clear limits / Supervised visits only / Call security and pause visits
- *It depends on:* patient's wishes, threat level, legal role, child or frail adult at risk, past warnings, cause of distress
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CMS: patient visitation rights; Joint Commission: workplace violence prevention
- <sub>`nursin-092`, draft</sub>

**Let a relative feed, turn or wash the patient, or keep it to staff?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Relative does it after teaching / Do it together with staff / Staff only
- *It depends on:* patient's wish, choking or fall risk, relative's skill and strength, going home soon, lines, staff support
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* AHRQ: patient and family engagement in hospitals
- <sub>`nursin-093`, draft</sub>

</details>

<details>
<summary><b>Faulty bedside equipment</b> (2)</summary>

**Take a pump, bed or monitor out of use after odd behavior?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Swap now and tag it / Check the patient by hand while a spare is brought / Call the equipment team to the bedside
- *It depends on:* harm risk, fault seen twice, spare available, patient depends on it, drop or spill, error code
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: medical device reporting; Joint Commission: medical equipment
- <sub>`nursin-110`, draft</sub>

**Report this near miss formally, or just fix it with the team?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Take the device out of use, tag and keep it, then report / File and call the safety lead today / File a routine safety report / Fix locally and log it for the team meeting
- *It depends on:* possible harm, seen before, device or drug involved, legal reporting duty, still a danger, patient told
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHRQ: patient safety event reporting; FDA: medical device reporting
- <sub>`nursin-111`, draft</sub>

</details>

<details>
<summary><b>Feeding tube problems</b> (4)</summary>

**Start using a newly placed nose tube, or wait for an X-ray?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Wait for X-ray before any feed or drug / Remove and replace it / Use for drainage only once placement is confirmed
- *It depends on:* ease of passing, cough or oxygen drop, alertness, stomach fluid acidity, use for drainage or feeding, X-ray wait
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPEN: safe practices for tube feeding; AACN: feeding tube placement
- <sub>`nursin-032`, draft</sub>

**Which step first for a clogged feeding tube: warm water, enzyme mix or a new tube?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Warm water with gentle push and pull / Enzyme mix by protocol / Replace the tube
- *It depends on:* time since it clogged, last thing given, tube width, how hard it was to place, drugs due now, kinks
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: safe practices for tube feeding
- <sub>`nursin-034`, draft</sub>

**Is this feeding tube still in place after coughing, vomiting or a tug?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Continue feeds and recheck the mark / Stop feeds and X-ray / Remove the tube and call the doctor
- *It depends on:* mark at the nose, length outside, new cough or breathlessness, fluid drawn back, tape state, last X-ray
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPEN: safe practices for tube feeding; AACN: feeding tube placement
- <sub>`nursin-033`, draft</sub>

**Keep, slow or stop tube feeds when the patient vomits or the belly swells?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Keep the rate and raise the head of the bed / Slow feeds and ask about a gut-moving drug / Stop feeds and call the doctor
- *It depends on:* vomit amount, belly pain or firmness, bowel movements, tube tip site, blood pressure, sedation level
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: safe practices for tube feeding
- <sub>`nursin-035`, draft</sub>

</details>

<details>
<summary><b>Fever and comfort</b> (1)</summary>

**Give a fever drug, cool with light covers or leave a fever alone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ordered fever drug / Light covers and fluids / No treatment and tell the doctor of a new fever
- *It depends on:* discomfort, heart or brain injury, shivering, age, cause being looked for, liver disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`nursin-107`, draft</sub>

</details>

<details>
<summary><b>Fluid balance</b> (2)</summary>

**Is strict measuring of all drinks and urine worth it for this patient?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Strict charting / Daily weight only / Stop charting
- *It depends on:* heart or kidney disease, water pill dose, high losses, catheter in place, able to help record
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`nursin-067`, draft</sub>

**Trust today's large weight change, or weigh again first?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Weigh again on the same scale / Accept and tell the team / Correct the bed scale and chart a note
- *It depends on:* scale used, bedding and clothes, time of day, fluid record, swelling, past weights
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`nursin-068`, draft</sub>

</details>

<details>
<summary><b>Giving medicines on the ward</b> (4)</summary>

**Give or hold this heart or blood pressure drug when the reading is borderline?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Give as ordered / Recheck in a short while, then decide / Hold and call the prescriber
- *It depends on:* current pressure and pulse, usual values, hold limits on the order, dizziness, harm if missed, other drugs due
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISMP: safe medication administration
- <sub>`nursin-073`, draft</sub>

**Give a late dose now, skip it or shift the schedule?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Give now and keep the schedule / Give now and shift later doses / Skip and tell the prescriber
- *It depends on:* hours late, time-critical drug, next dose due, side effects, blood level timing, reason it was late
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISMP: timely administration of scheduled medicines
- <sub>`nursin-074`, draft</sub>

**Which doses to give first when the drug round is running late?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Time-critical doses first / Share the round with a colleague / Ask pharmacy which can safely wait
- *It depends on:* time-critical drugs, patient about to leave the ward, meal timing, pain, infection treatment, helpers available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISMP: timely administration of scheduled medicines
- <sub>`nursin-075`, draft</sub>

**Accept a patient's refusal of a dose, or explore it and offer again?**

- *When:* Dose and deliver · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Respect the refusal and tell the prescriber / Explore the reason and offer again later / Ask for another drug or form
- *It depends on:* reason given, understanding, drug importance, side effects, other forms, capacity concerns
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ANA: code of ethics for nurses
- <sub>`nursin-076`, draft</sub>

</details>

<details>
<summary><b>Glasses, hearing aids and dentures</b> (1)</summary>

**Keep glasses, hearing aids and dentures with the patient, or lock them away?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep on the patient and label them / Store at the bedside when not in use / Send home or lock up with a receipt
- *It depends on:* confusion, loss risk, procedure planned, need to hear and eat, family able to hold them, labelled case
- *AI:* ■ acts. Today: early research
- *Guidance to check:* Local policy
- <sub>`nursin-038`, draft</sub>

</details>

<details>
<summary><b>Glucose checks on the ward</b> (4)</summary>

**Trust this fingerstick glucose, or send a lab sample?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Treat a low value now and repeat / Repeat from a clean finger / Send a lab sample
- *It depends on:* cold or swollen fingers, shock, very high or low blood count, clean hands, fits the symptoms, interfering drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: blood glucose meters in hospital; ADA: diabetes care in the hospital
- <sub>`nursin-071`, draft</sub>

**Which fast sugar first for a low glucose: drink, gel, vein or injection?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Sugar by mouth / Sugar by vein / Glucagon when no vein is ready
- *It depends on:* awake and able to swallow, drip in place, glucose value, seizure or coma, insulin on board, fluid limits
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: diabetes care in the hospital
- <sub>`nursin-069`, draft</sub>

**Dose mealtime insulin on this fingerstick, or repeat it because the meal is late?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Dose now with food in front / Repeat the check first / Hold and call the prescriber
- *It depends on:* minutes since the check, tray arrived, appetite, last insulin dose, falling trend, glucose value
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: diabetes care in the hospital; ISMP: insulin safety
- <sub>`nursin-072`, draft</sub>

**Repeat sugar, feed or only recheck in the minutes after treating a low glucose?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat fast sugar / Give a snack or meal and recheck / Call for a sugar drip and closer checks
- *It depends on:* repeat value, symptoms, long-acting insulin or tablet on board, next meal time, able to eat, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: diabetes care in the hospital
- <sub>`nursin-070`, draft</sub>

</details>

<details>
<summary><b>Infusions at the bedside</b> (3)</summary>

**Which infusion to pause when blood or an urgent drug needs the only line?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Pause the least critical infusion / Place a second line first / Ask the doctor or pharmacist before pausing any
- *It depends on:* drugs running, harm from a pause, mixing safety, urgency of the new item, chance of a second line, blood pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* INS: infusion administration; AABB: blood administration
- <sub>`nursin-029`, draft</sub>

**Change the heparin drip on this clotting result, or redraw the sample first?**

- *When:* Monitor · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Change the rate by protocol / Redraw from the other arm first / Pause and call the doctor
- *It depends on:* where the sample was drawn, jump from the last result, pauses in the drip, bleeding, pump rate check, time since last change
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISMP: high-alert medicines
- <sub>`nursin-030`, draft</sub>

**Who acts when an infusion bag will run out before pharmacy sends the next one?**

- *When:* Monitor · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Ask pharmacy to send it urgently / Borrow from approved ward stock / Ask the prescriber for a bridging plan
- *It depends on:* time left, drug and harm from a gap, pharmacy queue, stock on the ward, dose change due, line status
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISMP: infusion safety
- <sub>`nursin-031`, draft</sub>

</details>

<details>
<summary><b>Loose stool and skin care</b> (1)</summary>

**Which containment for frequent watery stool: absorbent pads, a pouch or a rectal tube system?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Absorbent pads with barrier cream / External stool pouch / Rectal tube system if checks allow
- *It depends on:* stool thickness, skin damage, past rectal surgery or bleeding, blood thinners, mobility, expected duration
- *AI:* ● recommends. Today: early research
- *Guidance to check:* WOCN Society: incontinence-associated dermatitis
- <sub>`nursin-012`, draft</sub>

</details>

<details>
<summary><b>Medicine safety checks</b> (3)</summary>

**Get a second nurse's independent check before giving this drug?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Full independent double check / Barcode and pump check only / Ask pharmacy to verify
- *It depends on:* high-alert drug, pump or hand calculation, child or frail adult, new order, delay caused, staff free
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISMP: independent double checks
- <sub>`nursin-077`, draft</sub>

**Give a drug whose barcode will not scan?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Hold and call pharmacy / Get a new package and scan it / Give after a documented manual two-person check
- *It depends on:* label match by eye, order match, high-alert drug, damaged or new package, urgency, pharmacist available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISMP: barcode medication administration; ASHP: barcode medication administration
- <sub>`nursin-078`, draft</sub>

**Take a drug from the cabinet before a pharmacist has reviewed the order?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Wait for pharmacist review / Call for an urgent review / Override for a true emergency with a second check
- *It depends on:* harm from waiting, allergy, high-alert drug, dose check, time to review, doctor at the bedside
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISMP: automated dispensing cabinets; ASHP: automated dispensing devices
- <sub>`nursin-079`, draft</sub>

</details>

<details>
<summary><b>Morning blood draws</b> (2)</summary>

**Which patients to draw blood from first on the morning round?**

- *When:* Choose tests · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Timed samples first / Discharge and surgery patients next / Group by location to save time
- *It depends on:* timed drug levels, discharge today, surgery list, fasting, hard to draw, results needed for rounds
- *AI:* ■ acts. Today: early research
- *Guidance to check:* CLSI: blood specimen collection
- <sub>`nursin-089`, draft</sub>

**Who chases a blood sample sent hours ago with no result?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Nurse calls the lab now / Draw it again / Clerk checks tracking and reports back
- *It depends on:* time sent, urgency, lab received it or not, sample type, decision waiting, shift change
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Joint Commission: critical results reporting
- <sub>`nursin-090`, draft</sub>

</details>

<details>
<summary><b>Moves off the ward</b> (1)</summary>

**Send this patient for a scan with a porter, a nurse or a monitored team?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Porter only / Nurse goes along / Monitored team goes / Delay until stable
- *It depends on:* oxygen and drips, warning score, heart monitor order, confusion, length of trip, drugs just given
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Joint Commission: communication among caregivers
- <sub>`nursin-061`, draft</sub>

</details>

<details>
<summary><b>Nurse handoff</b> (3)</summary>

**Accept a patient onto the ward now, or ask for more before the transfer?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Accept now / Accept once named gaps are fixed / Ask for a doctor's review of the destination
- *It depends on:* latest vital signs, oxygen and drips, nurse ratio, equipment ready, pending tests, fits the ward's level of care
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Joint Commission: handoff communication
- <sub>`nursin-096`, draft</sub>

**Hand over at the bedside with the patient, or in private first?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Full handoff at the bedside / Private part first, then a bedside check / Private handoff and joint safety check only
- *It depends on:* sensitive news, shared room, patient asleep, confusion, lines to check together, patient's wish
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHRQ: bedside shift report
- <sub>`nursin-094`, draft</sub>

**Which unfinished tasks must be said aloud at shift change, not only written?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Say it and get a repeat-back / Written task list only / Finish it before leaving
- *It depends on:* deadline, harm if missed, results pending, patient unstable, calls awaiting reply, new orders
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Joint Commission: handoff communication; AHRQ: TeamSTEPPS
- <sub>`nursin-095`, draft</sub>

</details>

<details>
<summary><b>Nurse staffing and assignment</b> (4)</summary>

**Who takes the next admission on this shift?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Nurse with the lightest true workload / Nurse with matching skills / Charge nurse admits and hands over later
- *It depends on:* current workload, patient needs, nurse skills, recent admissions, isolation rooms, break times
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ANA: nurse staffing
- <sub>`nursin-097`, draft</sub>

**Which nurse should look after which patients tonight?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Balance by patient needs / Keep the same nurse as yesterday / Pair a new nurse with an experienced one
- *It depends on:* patient needs, nurse experience, continuity, room distance, infection risks, language
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ANA: nurse staffing
- <sub>`nursin-098`, draft</sub>

**Hand this task to a nursing aide, or keep it with the nurse?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Give to the aide and check back / Do it together / Nurse does it
- *It depends on:* patient stability, skill needed, aide's training, state rules, judgment involved, supervision available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCSBN and ANA: nursing delegation
- <sub>`nursin-099`, draft</sub>

**Who gets the bed closest to the nurses' station?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Patient at highest risk of harm / Patient who can't call for help / Keep beds as they are and add checks
- *It depends on:* risk of sudden decline, falls, confusion, self-harm risk, noise and light, can't use the call button
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`nursin-100`, draft</sub>

</details>

<details>
<summary><b>Nurse-led discharge</b> (4)</summary>

**Is this patient ready for the nurse to send home on set criteria without another doctor visit?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Discharge by criteria / Fix one gap and recheck today / Call the doctor for a review
- *It depends on:* criteria signed, vital signs, pain and eating, results back, home support, new symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`nursin-103`, draft</sub>

**Send home with injections, a line or wound care for family to do, or arrange a nurse?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Family does it after showing the skill / Visiting nurse / Clinic visits / Delay discharge for more teaching
- *It depends on:* shown skill, vision and hands, caregiver willing, task difficulty, home nurse available, supplies
- *AI:* ● recommends. Today: early research
- *Guidance to check:* INS: patient education; AHRQ: care transitions
- <sub>`nursin-104`, draft</sub>

**Which topic to teach first when there is little time before discharge?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Danger signs and whom to call / High-risk drug or device skill / Split teaching with a next-day call
- *It depends on:* highest-risk drug, new device, warning signs, reading level and language, caregiver present, tiredness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHRQ: discharge planning and health literacy
- <sub>`nursin-105`, draft</sub>

**Who confirms that dressings, oxygen or feeds reached the home after discharge?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Ward clerk calls the supplier / Home nurse checks at first visit / Patient calls if nothing comes by a set time
- *It depends on:* item, harm if missing, supplier, delivery date, patient able to call, weekend
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHRQ: care transitions
- <sub>`nursin-106`, draft</sub>

</details>

<details>
<summary><b>Pain checks on the ward</b> (5)</summary>

**Which pain scale for a patient who cannot say how much it hurts?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Simple words or faces scale / Behavior scale for dementia / Behavior scale for the critically ill / Add family report
- *It depends on:* dementia, breathing tube, language, hearing or vision loss, able to point, family who know the patient
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASPMN: pain assessment in patients unable to self-report
- <sub>`nursin-052`, draft</sub>

**Which as-needed pain drug to give first when several are ordered?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Non-opioid first / Lowest ordered opioid step / Ask the prescriber to clarify the order
- *It depends on:* pain level and goal, drugs already given today, sleepiness, kidney or liver disease, able to swallow, past response
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPMN: as-needed range opioid orders; ISMP: safe opioid use
- <sub>`nursin-054`, draft</sub>

**Give the next opioid dose to a patient who is sleepy but reports severe pain?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Hold and call the prescriber / Give a smaller ordered dose with close checks / Offer a non-opioid and recheck
- *It depends on:* sedation score, breathing rate and depth, oxygen and carbon dioxide trend, other sedatives, time of last dose, kidney function
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASPMN: opioid sedation monitoring
- <sub>`nursin-055`, draft</sub>

**Recheck pain and alertness within minutes, in an hour or at the next round after this dose?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Early check and a second later / One check at expected peak effect / Next round for a mild pain tablet
- *It depends on:* drug and route, sleepiness, sleep apnea, pain level before, kidney function, first dose or not
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Joint Commission: pain assessment; ASPMN: opioid sedation monitoring
- <sub>`nursin-051`, draft</sub>

**Give the next as-needed dose, or call the doctor because the pain has changed?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Give the dose and recheck soon / Call the doctor now and stay with the patient / Give the ordered dose and call at the same time
- *It depends on:* new site or type, sudden rise, vital signs, recent surgery or cast, dose response, belly or chest signs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Joint Commission: pain assessment
- <sub>`nursin-053`, draft</sub>

</details>

<details>
<summary><b>Patient leaving the ward</b> (2)</summary>

**Call a missing patient alert now, or search the unit first?**

- *When:* Triage · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Alert security and team at once / Quick unit search by several staff, then alert / Phone the patient and family while alerting the team
- *It depends on:* confusion or legal hold, self-harm risk, last seen time, lines in place, weather, belongings gone
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Joint Commission: patient elopement
- <sub>`nursin-047`, draft</sub>

**Let an inpatient go outside to smoke or get fresh air?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Go with a staff member or family / Go alone for an agreed time / Offer nicotine treatment or indoor space instead
- *It depends on:* stability, drips or monitor, fall risk, confusion or legal hold, drugs just given, someone to go along
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`nursin-048`, draft</sub>

</details>

<details>
<summary><b>Pressure injury</b> (5)</summary>

**Do the head-to-toe skin check now, or after other arrival tasks?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Check skin fully now / Check high-risk spots now and the rest within the set window / Delay until stable and name who will do it
- *It depends on:* hours on a stretcher or floor, mobility, blood flow, devices in place, skin tone, urgency of other care
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NPIAP: skin assessment; AHRQ: preventing pressure ulcers in hospitals
- <sub>`nursin-006`, draft</sub>

**Call the wound nurse for this skin change, or manage it on the ward?**

- *When:* Choose tests · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Ward plan and recheck next shift / Ask the wound nurse for a visit or photo review / Call the doctor today for infection signs
- *It depends on:* depth, color that does not fade, size change, signs of infection, darker skin tone, ward staff skill
- *AI:* ● recommends. Today: early research
- *Guidance to check:* WOCN Society: pressure injury care
- <sub>`nursin-010`, draft</sub>

**Record this wound as present on arrival, or as new since admission?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Record as present on arrival with a photo / Record as new and file a report / Ask the wound nurse to decide
- *It depends on:* arrival skin notes, photos, hours since arrival, wound depth and color, transfer records, recent surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: hospital-acquired conditions; NPIAP: pressure injury staging
- <sub>`nursin-009`, draft</sub>

**Put a high-risk patient back to bed now, or let them sit out longer?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Return to bed now / Stay up with timed weight shifts / Stand or reposition, then sit again
- *It depends on:* time in the chair, seat cushion, able to shift weight, skin over the tailbone, benefit of sitting up, comfort
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NPIAP: repositioning
- <sub>`nursin-007`, draft</sub>

**Turn a patient whose blood pressure or oxygen drops with each turn?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Turn slowly in stages and recheck / Use small weight shifts for now / Hold the turn and call the doctor
- *It depends on:* size of the drop, speed of recovery, drugs supporting blood pressure, skin state, time since last turn, spine limits
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NPIAP: repositioning
- <sub>`nursin-008`, draft</sub>

</details>

<details>
<summary><b>Restraints and safe watching</b> (4)</summary>

**Which belongings to remove from a patient who may harm themselves?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Remove high-risk items with the patient present / Keep items but watch constantly / Ask for an urgent risk review before deciding
- *It depends on:* level of risk, item type, legal status, medical devices needed, comfort and dignity, staff watching
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Joint Commission: suicide risk reduction
- <sub>`nursin-046`, draft</sub>

**Is there a lawful and safe reason to tie this ward patient's wrists?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Treat the cause and remove any line no longer needed / Use distraction, a sitter or hidden lines / Use mitts or another least restrictive step under the rules / Seek an order for short restraint with close checks
- *It depends on:* immediate danger, what has been tried, line that could be lost, cause of agitation, known wishes, staff for close checks
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CMS: hospital restraint rules; APNA: seclusion and restraint standards
- <sub>`nursin-043`, draft</sub>

**Who gets the only available sitter tonight?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Give to the patient at risk of self-harm / Seat patients together within one sitter's view if safe / Call in more staff and use cameras for lower risks
- *It depends on:* self-harm risk, pulling at vital tubes, fall risk, wandering, family able to stay, camera watching available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Joint Commission: suicide risk reduction; AHRQ: preventing falls in hospitals
- <sub>`nursin-045`, draft</sub>

**Release the restraint at this check, or keep it until the next one?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Release now and watch / Try a short release with staff present / Keep on and ask for a new review
- *It depends on:* current behavior, skin and pulse, reason still present, time in place, needs for toilet and drink, order expiry
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CMS: hospital restraint rules; Joint Commission: restraint and seclusion
- <sub>`nursin-044`, draft</sub>

</details>

<details>
<summary><b>Sleep and night care</b> (2)</summary>

**Which night checks, drugs and blood draws to move or bundle so this patient can sleep?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Move to evening or morning / Bundle into one visit / Keep all as ordered
- *It depends on:* stability, drug timing limits, lab deadline, warning score, sleep so far, care due at dawn
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`nursin-049`, draft</sub>

**Move the noisy patient, the light sleeper or neither in a shared room tonight?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Move the light sleeper / Move the noisy patient near staff / Keep both and offer earplugs or treat the cause
- *It depends on:* cause of the noise, confusion, infection rules, free beds, fall risk, time of night
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`nursin-050`, draft</sub>

</details>

<details>
<summary><b>Surgical drains</b> (2)</summary>

**Call the surgeon about a sudden change in drain color or amount?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call now and stay with the patient / Check tubing and suction, then call / Recheck within the hour and log it
- *It depends on:* fresh blood or bile, speed of change, pulse and blood pressure, belly or chest pain, suction intact, days since surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`nursin-085`, draft</sub>

**Which check first when a chest drain bubbles, leaks or stops moving?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Assess the patient and call for help if distressed / Trace the tubing from chest to box / Get an urgent X-ray
- *It depends on:* breathing and oxygen, loose connection, tube slipped, kinks, water seal level, recent move
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`nursin-086`, draft</sub>

</details>

<details>
<summary><b>Vein access</b> (6)</summary>

**Keep trying for a vein, or call the vein access team after failed attempts?**

- *When:* Dose and deliver · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* One more try by the same nurse / Hand over to an expert with ultrasound / Ask for another route or line
- *It depends on:* attempts so far, visible or felt veins, past difficult access, urgency of treatment, ultrasound skill, pain and distress
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* INS: vascular access site selection and insertion
- *Documents:* [Infusion Therapy Standards of Practice, 9th Edition](https://doi.org/10.1097/NAN.0000000000000532) (2024)
- <sub>`nursin-021`, draft</sub>

**Use the arm with a dialysis fistula, past breast surgery or weakness for a drip or blood draw?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Use the other arm / Use this arm after checking with the team / Ask the vein access team for another site
- *It depends on:* reason the arm is marked, kidney disease, arm swelling, veins on the other side, urgency, patient wishes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* INS: vascular access site selection
- *Documents:* [Infusion Therapy Standards of Practice, 9th Edition](https://doi.org/10.1097/NAN.0000000000000532) (2024)
- <sub>`nursin-022`, draft</sub>

**Take out a drip cannula that nobody has used since yesterday?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove it today / Keep it for a stated reason / Ask the team whether drugs can go by mouth
- *It depends on:* drugs still due by vein, risk of sudden decline, how hard access was, site condition, discharge timing, patient discomfort
- *AI:* ● recommends. Today: early research
- *Guidance to check:* INS: vascular access device removal
- *Documents:* [Infusion Therapy Standards of Practice, 9th Edition](https://doi.org/10.1097/NAN.0000000000000532) (2024)
- <sub>`nursin-020`, draft</sub>

**Pull out a sore, red drip site now, or slow the drip and watch?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove and place at another site / Slow or dilute if ordered and recheck soon / Remove and call the doctor
- *It depends on:* redness length, hard or cord-like vein, drug running, pus or fever, days in place, other access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* INS: phlebitis management
- *Documents:* [Infusion Therapy Standards of Practice, 9th Edition](https://doi.org/10.1097/NAN.0000000000000532) (2024)
- <sub>`nursin-023`, draft</sub>

**Which step first when the skin swells around a drip during an infusion?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and remove the cannula / Stop, leave it in place and call for the antidote plan / Stop and call a surgeon for a tight, cold or numb limb
- *It depends on:* drug running, its harm to tissue, amount leaked, pain or blisters, pulse and color beyond the site, time since start
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* INS: infiltration and extravasation
- *Documents:* [Infusion Therapy Standards of Practice, 9th Edition](https://doi.org/10.1097/NAN.0000000000000532) (2024)
- <sub>`nursin-024`, draft</sub>

**Look at this drip site every hour, or once or twice a shift?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Hourly or closer looks / Every few hours / Once or twice a shift with patient told what to report
- *It depends on:* drug harmful to tissue, pump or gravity, confusion or sedation, child or frail skin, site over a joint, past leak
- *AI:* ● recommends. Today: early research
- *Guidance to check:* INS: vascular access device assessment; INS: infiltration and extravasation
- *Documents:* [Infusion Therapy Standards of Practice, 9th Edition](https://doi.org/10.1097/NAN.0000000000000532) (2024)
- <sub>`nursin-112`, draft</sub>

</details>

<details>
<summary><b>Ward deterioration</b> (5)</summary>

**Which worrying patient should the charge nurse see first?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* See the fastest-worsening patient first / Send another senior nurse to the second / Call rapid response for one and see the other
- *It depends on:* warning scores and trends, nurse worry, new oxygen need, recent ICU stay, nurse experience, time since last review
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: recognizing deterioration outside ICU
- <sub>`nursin-059`, draft</sub>

**Act on one abnormal vital sign at once, or repeat it by hand first?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Act now and repeat at the same time / Repeat by hand within a minute, then decide / Change the probe or site and recheck
- *It depends on:* how the patient looks, size of the change, cuff or probe fit, movement, last values, other signs off
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: recognizing deterioration outside ICU
- <sub>`nursin-057`, draft</sub>

**Recheck vital signs in minutes, hours or at the next round after this warning score?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Recheck within minutes and stay close / Raise the check rate for the shift / Keep the usual schedule
- *It depends on:* score and trend, which sign is off, treatment just given, nurse worry, diagnosis, monitor in use
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* SCCM: recognizing deterioration outside ICU
- <sub>`nursin-056`, draft</sub>

**Who to call next when the on-call doctor has not answered?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call the rapid response team / Call the senior or attending / Ask the charge nurse to go up the chain
- *It depends on:* how sick the patient is, minutes waited, calls made, rapid response criteria, senior on site, backup list
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHRQ: TeamSTEPPS; Joint Commission: communication among caregivers
- <sub>`nursin-058`, draft</sub>

**Who goes back to check that a worsening patient improved after treatment?**

- *When:* Monitor · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Bedside nurse rechecks at a set time and calls / Doctor returns at an agreed time / Rapid response nurse follows up
- *It depends on:* time of treatment, expected response, warning score, shift change due, doctor's other calls, limits of care
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: recognizing deterioration outside ICU
- <sub>`nursin-060`, draft</sub>

</details>

<details>
<summary><b>Wound care</b> (4)</summary>

**Which type of dressing for how wet, deep and fragile this wound is?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Moisture-holding dressing / Absorbent dressing or filler / Germ-fighting dressing for a limited time / Non-stick contact layer
- *It depends on:* fluid amount, depth, skin around it, infection signs, pain, who will change it at home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* WOCN Society: wound dressing care
- <sub>`nursin-082`, draft</sub>

**Change this dressing now, or leave it in place?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Change now / Leave and mark the edge / Add an outer layer and call the surgical team
- *It depends on:* leak through or lifting, smell, pain with changes, dressing type and wear time, days in place, surgeon's orders
- *AI:* ● recommends. Today: early research
- *Guidance to check:* WOCN Society: wound dressing care
- <sub>`nursin-081`, draft</sub>

**Is this wound healing on track, or stalled enough to change the plan?**

- *When:* Monitor · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Keep the plan and measure weekly / Change the dressing or off-loading / Refer to a wound clinic
- *It depends on:* size trend, tissue color, fluid and smell, pressure and blood flow, nutrition, weeks of treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* WOCN Society: wound assessment
- <sub>`nursin-083`, draft</sub>

**Call the surgeon tonight about a wound that looks or smells different?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call now / Photo, mark the edge and recheck within hours / Show the team on the morning round
- *It depends on:* spreading redness, pain out of proportion, edges opening, fever or fast pulse, sudden fluid gush, days since surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: surgical wound care
- <sub>`nursin-084`, draft</sub>

</details>

## Documents behind this page

10 of 113 decisions name a document. When one of these changes, the decisions that use it need another look.

<details>
<summary>See all 2 documents</summary>

| Document | From | Decisions | How far AI read it |
| :--- | :--- | ---: | :--- |
| [Infusion Therapy Standards of Practice, 9th Edition](https://doi.org/10.1097/NAN.0000000000000532) (2024) | INS | 10 |  |
| [The Michigan Appropriateness Guide for Intravenous Catheters (MAGIC): Results From a Multispecialty Panel Using the RAND/UCLA Appropriateness Method](https://doi.org/10.7326/M15-0744) (2015) | Michigan panel (Ann Intern Med) | 1 | AI read the summary |

</details>
