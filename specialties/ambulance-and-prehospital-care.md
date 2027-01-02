# Ambulance and prehospital care

[← Nursing and bedside care](nursing-and-bedside-care.md) · [All specialties](README.md) · [Infection prevention →](infection-prevention.md)

[Existing tools and studies](https://abrahamnash.github.io/ai-cdss-toolkit/matches/)

**120 decisions across 33 clinical problems.** Open a problem to see its decisions, in order of care.

■ AI acts, a clinician checks samples: 2 · ● AI recommends, the clinician decides: 26 · ▲ AI informs, the clinician decides: 92

AI might help with 105 of these. The other 15 rest on human judgment.

> **Research only. No clinician has reviewed it. Never use it for patient care.** AI wrote it. Each decision says how far it has been checked.

<details>
<summary><b>911 call handling</b> (3)</summary>

**Start phone CPR coaching when the caller is unsure whether the person is breathing normally?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Coach compressions now / Ask one more breathing check, then decide / Keep the caller watching and reassess
- *It depends on:* caller's description of breathing, response to voice or touch, age, known seizure, caller able to get beside the person
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: telecommunicator CPR
- <sub>`ambula-003`, draft</sub>

**Send help at once, or call back first, when a 911 call goes silent or drops?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Send police and ambulance to the location / Call or text back first / Close after safe contact is confirmed
- *It depends on:* background sounds, location accuracy, past calls from the address, answer to callback or text, type of phone
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NENA: abandoned and silent 911 calls
- <sub>`ambula-006`, draft</sub>

**Bring in a phone interpreter, or go on in simple words, when a 911 caller speaks little English?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Connect an interpreter while sending help / Go on in simple words while sending help / Use a bilingual bystander until the interpreter joins
- *It depends on:* caller's language, words understood so far, interpreter wait, breathing problem suspected, bilingual bystander present
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NENA: language access for 911 callers
- <sub>`ambula-007`, draft</sub>

</details>

<details>
<summary><b>After the pulse returns</b> (2)</summary>

**Steady the patient on scene, or move at once, after the pulse returns?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Steady for some minutes first / Move now and treat on the way / Wait for a critical care crew
- *It depends on:* blood pressure and rhythm, airway secure, ECG of a blocked artery, risk of another arrest, drive time, stairs to the exit
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: post-cardiac arrest care
- <sub>`ambula-038`, draft</sub>

**Drive past the nearest hospital to a cardiac arrest center once the pulse is back?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Nearest hospital / Cardiac arrest center / Nearest first, with transfer arranged
- *It depends on:* extra drive time, blood pressure, airway secure, ECG finding, first rhythm, nearest hospital's abilities
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: systems of care for cardiac arrest
- <sub>`ambula-039`, draft</sub>

</details>

<details>
<summary><b>Agitated patients</b> (3)</summary>

**Take a suicidal person to hospital against their will?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Transport under a legal hold / Keep talking until they agree / Hand over to a mobile crisis team
- *It depends on:* plan and means, alertness, alcohol or drugs, state hold rules, family who can stay, crisis team reachable
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* NAEMSP: behavioral emergencies; Local policy
- <sub>`ambula-077`, draft</sub>

**Which way to hold a struggling patient safely for the ride?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Talk down and a seat belt only / Soft limb straps face up / Straps plus a calming drug
- *It depends on:* danger to self or crew, breathing and position, medical cause likely, police cuffs on, number of helpers, drive time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NAEMSP: restraint and agitation
- <sub>`ambula-076`, draft</sub>

**How closely to watch a patient given a calming drug in the ambulance?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Constant watch with carbon dioxide trace / Frequent checks with oxygen sensor / Add a second crew member in the back
- *It depends on:* drug and route, alertness, carbon dioxide trace, alcohol or other drugs, held by restraints, body position
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACEP: severe agitation; NAEMSP: restraint and agitation
- <sub>`ambula-075`, draft</sub>

</details>

<details>
<summary><b>Airway on scene</b> (4)</summary>

**Pull, reposition or keep a breathing tube when the carbon dioxide trace goes flat after a move?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Remove it and ventilate by mask / Recheck depth and sensor at once / Look again with a laryngoscope
- *It depends on:* trace before the move, pulse present, chest rise, tube depth mark, tubing or sensor fault, oxygen level
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NAEMSP: airway management; ACEP: confirming tube position
- <sub>`ambula-026`, draft</sub>

**Use a mask, a supraglottic airway or a breathing tube for a cardiac arrest at home?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Mask breathing / Supraglottic airway / Breathing tube
- *It depends on:* chest rise with the mask, vomit in the airway, crew skill and number, arrest cause, time to hospital
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NAEMSP: airway management; AHA: adult advanced life support
- *Documents:* [Evidence-Based Guideline for Prehospital Airway Management](https://doi.org/10.1080/10903127.2023.2281363) (2024); [Part 9: Adult Advanced Life Support: 2025 American Heart Association Guidelines for…](https://doi.org/10.1161/cir.0000000000001376) (2025)
- <sub>`ambula-027`, draft</sub>

**Keep mask breathing, or place an airway device, for a child who needs breaths on the way to hospital?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep mask breathing / Supraglottic airway / Breathing tube
- *It depends on:* chest rise and oxygen level, child's age, drive time, crew experience with children, vomit or swelling
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NAEMSP: airway management; AHA: pediatric advanced life support
- *Documents:* [Evidence-Based Guideline for Prehospital Airway Management](https://doi.org/10.1080/10903127.2023.2281363) (2024)
- <sub>`ambula-028`, draft</sub>

**Give sedating and paralyzing drugs to place a breathing tube on scene, or support breathing and go?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Drug-assisted tube on scene / Mask or supraglottic airway and go / Meet a critical care crew
- *It depends on:* oxygen level with mask, head injury, blood pressure, predicted difficulty, second trained person, drive time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NAEMSP: airway management; ACEP: drug-assisted airway management
- *Documents:* [Evidence-Based Guideline for Prehospital Airway Management](https://doi.org/10.1080/10903127.2023.2281363) (2024)
- <sub>`ambula-029`, draft</sub>

</details>

<details>
<summary><b>Ambulance cover and fleet</b> (4)</summary>

**Which standby post should an idle ambulance move to?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Move to the uncovered area / Stay at station / Split the gap with a neighboring unit
- *It depends on:* forecast calls by area, units left uncovered, road and weather conditions, crew hours and breaks, time of day
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NAEMSP: ambulance system design; Local policy
- <sub>`ambula-009`, draft</sub>

**Is a surge in calls likely enough to add an ambulance crew for this shift?**

- *When:* Prevent and screen · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Add a crew / Put a crew on call / Keep the planned roster
- *It depends on:* same-day call history, heat, cold or storm forecast, local events, flu activity, staff already booked
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`ambula-011`, draft</sub>

**Send the closest ambulance, or a slightly farther one that keeps an area covered?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Send the closest unit / Send the farther unit / Send the closest and move another to cover
- *It depends on:* call urgency, extra minutes for the farther unit, other units in the area, expected calls this hour, crew level
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NAEMSP: ambulance system design; Local policy
- <sub>`ambula-008`, draft</sub>

**Switch to surge dispatch rules when calls start to outrun crews?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Keep normal rules / Hold or redirect low-urgency calls / Ask neighboring services for units
- *It depends on:* calls on hold, units free, units stuck at hospitals, neighboring services able to help, expected duration
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NASEMSO: crisis standards for EMS; ASPR: medical surge
- <sub>`ambula-010`, draft</sub>

</details>

<details>
<summary><b>Ambulance stroke alert</b> (3)</summary>

**Send the mobile stroke unit with its scanner, or a regular ambulance?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Send the stroke unit / Send a regular ambulance / Send both and meet on the road
- *It depends on:* stroke signs on the call, time since last well, unit's distance, blood thinner use, drive time to a stroke hospital, unit free
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: stroke systems of care
- <sub>`ambula-049`, draft</sub>

**Call a stroke alert when a seizure or low sugar could explain the weakness?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Call the stroke alert / Treat the sugar, recheck, then decide / Report it without an alert
- *It depends on:* glucose reading, weakness after glucose corrected, seizure seen, past stroke, face or speech signs, last seen well
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AHA/ASA: early management of stroke
- <sub>`ambula-047`, draft</sub>

**Which time to report as last known well when nobody saw the stroke start?**

- *When:* Diagnose · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Report the last confirmed contact / Phone another witness on the way / Report time found and mark onset unknown
- *It depends on:* last contact with family, bedtime, phone or messages sent, symptoms on waking, witness phone number
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: early management of stroke
- <sub>`ambula-048`, draft</sub>

</details>

<details>
<summary><b>Birth and newborn calls</b> (2)</summary>

**Stop and deliver on scene, or drive on, when birth seems close?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stay and deliver / Drive now and be ready to pull over / Call a second crew and a midwife or doctor
- *It depends on:* urge to push, baby's head seen, earlier births, weeks of pregnancy, drive time, bleeding or breech
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: out-of-hospital birth; NASEMSO: national model EMS guidelines
- <sub>`ambula-100`, draft</sub>

**Move a mother and newborn in one ambulance, or call a second?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* One ambulance together / Second ambulance for one of them / Wait for a newborn team
- *It depends on:* baby breathing well, mother's bleeding, baby warm enough, safe infant seat, crew number, second unit's wait
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: neonatal transport; NASEMSO: safe transport of children by EMS
- <sub>`ambula-101`, draft</sub>

</details>

<details>
<summary><b>Breathing support on the way</b> (3)</summary>

**Start mask pressure support in the ambulance, or stay with oxygen alone, for severe breathlessness?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start mask pressure support / Oxygen and inhaled drugs, then recheck / Assist breaths by bag and mask
- *It depends on:* likely cause, alert enough to cooperate, blood pressure, vomiting, collapsed lung suspected, oxygen supply on board
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NAEMSP: prehospital noninvasive ventilation
- <sub>`ambula-030`, draft</sub>

**Squeeze the bag by hand, or use the transport ventilator, for a patient with a breathing tube?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transport ventilator / Bag by hand / Bag first, ventilator once steady
- *It depends on:* drive time, crew number, lung disease or injury, carbon dioxide reading, ventilator training, oxygen left
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NAEMSP: prehospital mechanical ventilation
- *Documents:* [Prehospital Mechanical Ventilation: An NAEMSP Position Statement and Resource Document](https://doi.org/10.1080/10903127.2021.1994676) (2022)
- <sub>`ambula-031`, draft</sub>

**Turn off oxygen that first responders started?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Turn it off and watch / Lower the flow / Keep it on
- *It depends on:* reading off oxygen, breathing effort, chest pain or stroke signs, smoke exposure, lung disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NASEMSO: national model EMS guidelines; AHA: oxygen in heart attack and stroke
- <sub>`ambula-032`, draft</sub>

</details>

<details>
<summary><b>Call-ahead alerts</b> (1)</summary>

**Give a full alert by radio, or a routine report, before reaching the hospital?**

- *When:* Hand over and follow up · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Full team alert / Warn the charge nurse only / Routine report
- *It depends on:* vital signs, suspected stroke, heart attack or sepsis, injury type, age, minutes to arrival
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NAEMSP: patient handoff; ACEP: EMS transfer of care
- <sub>`ambula-050`, draft</sub>

</details>

<details>
<summary><b>Cardiac arrest outside hospital</b> (6)</summary>

**Alert nearby volunteers by phone app to a suspected cardiac arrest?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Alert volunteers for CPR and defibrillator / Alert only for public places / Send professional crews only
- *It depends on:* confidence it is an arrest, public place or home, distance of volunteers and nearest defibrillator, scene danger, crew arrival time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: systems of care for cardiac arrest
- <sub>`ambula-035`, draft</sub>

**Start CPR, or hold back, for a person found pulseless after an unknown time?**

- *When:* Risk and prognosis · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Start CPR / Hold back and confirm death / Start, and call the base doctor
- *It depends on:* stiffness or pooling of blood, body temperature, last seen alive, cold surroundings or drug use, witnessed collapse, rhythm
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: ethics of resuscitation; NASEMSO: national model EMS guidelines
- *Documents:* [Part 3: Ethics: 2025 American Heart Association Guidelines for Cardiopulmonary Resuscitation…](https://doi.org/10.1161/cir.0000000000001371) (2025)
- <sub>`ambula-033`, draft</sub>

**Follow a family's spoken no-CPR wish when no form can be found at the home?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Withhold CPR with base doctor approval / Start CPR while the form or registry is checked / Give full resuscitation
- *It depends on:* who is speaking, known terminal illness or hospice, family agreement, state registry result, how long in arrest, state rules
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AHA: ethics of resuscitation; National POLST: out-of-hospital orders
- *Documents:* [Part 3: Ethics: 2025 American Heart Association Guidelines for Cardiopulmonary Resuscitation…](https://doi.org/10.1161/cir.0000000000001371) (2025)
- <sub>`ambula-034`, draft</sub>

**Put on a mechanical compression device, or keep compressions by hand?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep manual compressions / Fit the device with the shortest pause / Fit it only for transport
- *It depends on:* crew number, transport with CPR planned, body size, stairs or small spaces, minutes already in arrest
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: adult advanced life support
- <sub>`ambula-036`, draft</sub>

**Leave early for a heart-lung bypass (ECMO) hospital when shocks keep failing on scene?**

- *When:* Hand over and follow up · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Leave now with compressions / Stay for more shocks, then decide / Continue full care on scene
- *It depends on:* age, collapse witnessed, minutes to first CPR, shocks given, drive time to an ECMO center, pulse signs during CPR
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: systems of care for cardiac arrest
- *Documents:* [Part 4: Systems of Care: 2025 American Heart Association Guidelines for Cardiopulmonary…](https://doi.org/10.1161/cir.0000000000001378) (2025)
- <sub>`ambula-037`, draft</sub>

**Who stays with the family and body after a death is declared at home?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Crew waits for police or coroner / Hand over to hospice or funeral home / Supervisor or chaplain relieves the crew
- *It depends on:* expected or sudden death, doctor willing to certify, police or coroner needed, family alone, calls waiting, hospice involved
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* NAEMSP: death notification by EMS; Local policy
- <sub>`ambula-040`, draft</sub>

</details>

<details>
<summary><b>Chemical and infection hazards</b> (2)</summary>

**Decontaminate first, or treat life threats first, after a chemical exposure?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Strip and rinse, then treat / Treat airway and bleeding while stripping / Hold outside until a hazmat team arrives
- *It depends on:* agent known or suspected, skin or clothes wet, breathing trouble, protective gear at hand, number exposed, water supply
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATSDR: medical management of chemical exposures; ASPR: patient decontamination
- <sub>`ambula-018`, draft</sub>

**Which protective gear for a crew meeting a patient with fever, cough or rash?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Gloves and surgical mask / Add respirator and eye cover / Full high-risk pathogen gear and special unit
- *It depends on:* recent travel, outbreak news, rash or vomiting, planned airway procedure, patient can wear a mask, gear on board
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: infection control in EMS; NIOSH: respirators
- <sub>`ambula-019`, draft</sub>

</details>

<details>
<summary><b>Children in the ambulance</b> (4)</summary>

**Which restraint for a child riding in the ambulance?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Child restraint on the stretcher / Child's own car seat on the captain's chair / Child seat built into the ambulance
- *It depends on:* weight and length, injuries, needs lying flat, own car seat undamaged, monitoring needed, child seat on board
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NHTSA: safe transport of children in ambulances; NASEMSO: safe transport of children by EMS
- <sub>`ambula-102`, draft</sub>

**Have a second person check this child's drug dose, or give it at once?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Second person checks aloud / Check against a dosing card or app alone / Call the base doctor or pharmacist
- *It depends on:* urgency, high-risk drug, strength differs from usual, weight known or estimated, second trained person, dosing aid
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NAEMSP: pediatric drug dosing safety
- *Documents:* [Medication Dosing Safety for Pediatric Patients: Recognizing Gaps, Safety Threats, and Best…](https://doi.org/10.1080/10903127.2020.1794085) (2021)
- <sub>`ambula-104`, draft</sub>

**Let a parent ride beside the child, ride up front or follow by car?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Beside the child, belted / In the front seat / Follow with another driver
- *It depends on:* child's fear, treatment under way, safe seat with belt, parent calm, suspected harm, siblings
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* AAP: family presence in emergency care; Local policy
- <sub>`ambula-103`, draft</sub>

**Take a child with complex needs to the home children's hospital, or the nearest one?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home children's hospital / Nearest hospital / Nearest first, with transfer arranged
- *It depends on:* how unstable, device that failed, extra drive time, emergency care plan, parent's advice, nearest hospital's abilities
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: emergency plans for children with special needs
- <sub>`ambula-105`, draft</sub>

</details>

<details>
<summary><b>Community paramedic visits</b> (3)</summary>

**Enroll a frequent 911 caller in home visits by a community paramedic?**

- *When:* Prevent and screen · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Enroll / Refer to social or mental health services / Write a shared care plan only
- *It depends on:* calls in recent months, reasons for calling, own doctor, housing and food, mental health or drug use, patient agrees
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NAEMSP: community paramedicine
- <sub>`ambula-108`, draft</sub>

**Which home patients should the community paramedic see first today?**

- *When:* Monitor · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Worsening readings first / Newest discharge first / Group by route if all are stable
- *It depends on:* days since discharge, home readings, missed calls or drugs, wound or oxygen problem, travel route
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NAEMSP: community paramedicine; Local policy
- <sub>`ambula-109`, draft</sub>

**End the community paramedic visits, or extend them?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* End and hand to primary care / Space out the visits / Extend for a set time
- *It depends on:* goals met, calls in the last month, can manage drugs alone, own doctor seen, waiting list
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NAEMSP: community paramedicine; Local policy
- <sub>`ambula-110`, draft</sub>

</details>

<details>
<summary><b>Crew and vehicle readiness</b> (6)</summary>

**Keep an ambulance in service when its monitor or suction fails a check?**

- *When:* Prevent and screen · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Swap and stay in service / Run as a lower-level unit / Take it out of service
- *It depends on:* what failed, spare on hand, minutes to swap, other units free, call on hold
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`ambula-115`, draft</sub>

**Discard ambulance drugs after the cabin got too hot or too cold?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Replace all exposed drugs / Replace the sensitive ones / Hold them and ask the pharmacist
- *It depends on:* temperature record, hours out of range, drug and its limits, expiry date, replacement stock
- *AI:* ● recommends. Today: early research
- *Guidance to check:* USP: drug storage temperature
- <sub>`ambula-117`, draft</sub>

**Give a tired crew one more long trip, or stand them down?**

- *When:* Prevent and screen · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Stand down and rest / Nap first, then go / Swap drivers or send another crew
- *It depends on:* hours on duty, sleep before the shift, trip length and time of night, near misses today, relief crew
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NASEMSO: fatigue risk management in EMS; NHTSA: fatigue in EMS
- <sub>`ambula-119`, draft</sub>

**Wipe down between calls, or take the ambulance off the road for a deep clean?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Standard wipe down / Deep clean now / Swap vehicles and clean later
- *It depends on:* blood or vomit spilled, suspected germ, airway procedure done, calls waiting, disinfectant contact time
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: infection control in EMS; EPA: registered disinfectants
- <sub>`ambula-116`, draft</sub>

**Report a controlled drug count that does not match at shift change?**

- *When:* Hand over and follow up · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Recount with a witness / Tell the supervisor and lock the kit / Report a loss to the regulator
- *It depends on:* amount missing, paper trail for last use, broken seal, past mismatches, staff who had access
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* DEA: theft or loss of controlled drugs
- <sub>`ambula-118`, draft</sub>

**Take a crew off the road after a child's death or violent scene?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Off duty with support / Short break and check-in / Back to work with a call next day
- *It depends on:* crew members' own wishes, shaking or silence, able to drive, calls waiting, peer support on call, earlier bad calls
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* NAEMSP: EMS clinician mental health
- <sub>`ambula-120`, draft</sub>

</details>

<details>
<summary><b>Emergency call triage</b> (4)</summary>

**Which waiting 911 call gets the next free ambulance when several are on hold?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Send to the most urgent call / Send to the longest wait among equal calls / Pull a unit off a less urgent run
- *It depends on:* call category, minutes already waiting, breathing or consciousness reported, age, distance to the free unit, news from a callback
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NAEMSP: emergency medical dispatch; APCO: emergency medical dispatch
- <sub>`ambula-001`, draft</sub>

**Which crew level to send to this 911 call: basic, advanced, or advanced plus extra hands?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Basic crew / Advanced crew / Advanced crew plus fire or second unit
- *It depends on:* caller's main complaint, breathing and alertness, age, nearest crew of each level, likely need for lifting or compressions
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* NAEMSP: emergency medical dispatch; NHTSA: emergency medical dispatch
- <sub>`ambula-002`, draft</sub>

**When to phone back a caller whose ambulance is delayed?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Call back within minutes / Call back at a set interval / Ask the caller to ring if anything changes
- *It depends on:* call category, minutes waited, symptoms that could worsen, person alone or with helper, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NAEMSP: emergency medical dispatch; Local policy
- <sub>`ambula-004`, draft</sub>

**Upgrade, downgrade or keep the response when new facts arrive while the crew is driving?**

- *When:* Triage · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Upgrade and add a crew / Keep the response as sent / Downgrade to normal speed
- *It depends on:* new symptom reported, first responder's findings, original call category, crews free nearby, distance left
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NAEMSP: emergency medical dispatch
- <sub>`ambula-005`, draft</sub>

</details>

<details>
<summary><b>Handover and records</b> (4)</summary>

**Who makes sure the treating team gets the ambulance record when it is not in the chart?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Crew sends it before leaving / Clerk pulls it from the portal / Nurse phones the crew for key facts
- *It depends on:* record finished, drugs given by crew, patient moved or admitted, electronic link working, outside hospital transfer
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NAEMSP: patient handoff; ACEP: EMS transfer of care
- <sub>`ambula-111`, draft</sub>

**Phone the hospital back when the crew later finds a handover mistake?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Call the treating nurse now / Call the charge nurse or doctor / Correct the record and notify by message
- *It depends on:* drug, dose or allergy affected, time since handover, patient still there, could change treatment, who took the report
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NAEMSP: patient handoff; Local policy
- <sub>`ambula-112`, draft</sub>

**Who tells the crew that a patient they carried had a contagious infection?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Hospital calls the service's infection officer / Hospital calls the crew directly / Public health traces the crew
- *It depends on:* germ and how it spreads, protective gear worn, time since the ride, crew names known, treatment window
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: infectious exposure of emergency responders
- <sub>`ambula-113`, draft</sub>

**Which ambulance runs should the medical director review first?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Harm or near harm first / High-risk procedures first / Random sample
- *It depends on:* cardiac arrest or airway placed, drug error flag, refusal then second call, complaint, protocol step missing
- *AI:* ■ acts. Today: early research
- *Guidance to check:* NAEMSP: EMS quality improvement
- <sub>`ambula-114`, draft</sub>

</details>

<details>
<summary><b>Heart problems in the ambulance</b> (6)</summary>

**Do a 12-lead ECG on scene for fainting, weakness or breathlessness without chest pain?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Record before leaving / Record on the way / Use the rhythm monitor only
- *It depends on:* age, diabetes, heart history, pulse and blood pressure, sweating or vomiting, minutes it adds
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: ECG before hospital in suspected heart attack
- <sub>`ambula-041`, draft</sub>

**Repeat a normal ambulance ECG on the way, or leave the next one to the hospital?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat every few minutes / Repeat only if pain changes / Leave it to the hospital
- *It depends on:* pain still present, pain changing, drive time, quality of the first tracing, known heart disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: ECG before hospital in suspected heart attack
- <sub>`ambula-042`, draft</sub>

**Call in the cath lab from the ambulance, or send the ECG to a doctor first?**

- *When:* Diagnose · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call in the lab now / Send for a doctor's reading first / Repeat a clean tracing, then decide
- *It depends on:* machine reading, crew's own reading, tracing quality, symptoms, old ECG, signal to send it
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AHA: ambulance systems for heart attack; ACC: heart attack systems of care
- <sub>`ambula-043`, draft</sub>

**Cardiovert on scene, give a drug, or ride to hospital with a fast heart rhythm?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cardiovert now / Try breathing and straining maneuvers first / Give a rhythm drug / Watch on the monitor and go
- *It depends on:* blood pressure, alertness, chest pain, wide or narrow beats, regular or irregular, drive time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: adult advanced life support
- <sub>`ambula-045`, draft</sub>

**Pace through the skin, give a drug or only watch a very slow pulse on the way?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pace through the skin / Give a drug first / Watch with pads on
- *It depends on:* blood pressure, alertness, type of heart block, drug overdose possible, drive time, pacing pads capture
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: adult bradycardia
- <sub>`ambula-046`, draft</sub>

**Give nitroglycerin in the ambulance when chest pain comes with a lower-wall heart attack?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Give it with close pressure checks / Hold it and give other care / Record right-sided ECG leads first
- *It depends on:* blood pressure, right-sided ECG leads, erection drug use, slow or fast pulse, pain level, vein line in place
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: acute coronary syndrome; NASEMSO: national model EMS guidelines
- <sub>`ambula-044`, draft</sub>

</details>

<details>
<summary><b>Helicopter use</b> (2)</summary>

**Launch the helicopter on the first call, or wait for the ground crew's report?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Launch now, cancel if not needed / Put on standby / Wait for the crew's report
- *It depends on:* injury described, distance to the right hospital, ground crew arrival time, weather, other requests, trapped patient
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NAEMSP: air medical use; Association of Air Medical Services: early activation
- *Documents:* [Appropriate Air Medical Services Utilization and Recommendations for Integration of Air…](https://doi.org/10.1080/10903127.2021.1967534) (2021)
- <sub>`ambula-090`, draft</sub>

**Accept or turn down a flight when the weather is borderline?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Accept / Decline and send a ground team / Wait for a set weather recheck
- *It depends on:* cloud and visibility, night flight, route terrain, crew alertness, another service already declined, ground time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FAA: helicopter air ambulance operations; CAMTS: transport safety standards
- <sub>`ambula-091`, draft</sub>

</details>

<details>
<summary><b>Hospital choice and crowding</b> (5)</summary>

**Which hospital should take the next ambulance when several are crowded?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Nearest suitable hospital / Least crowded suitable hospital / Patient's usual hospital
- *It depends on:* patient's need, drive times, stretchers waiting at each door, special services, patient's usual hospital, diversion status
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NAEMSP: ambulance diversion; ACEP: ambulance diversion
- <sub>`ambula-082`, draft</sub>

**Take a patient to a hospital that says it is on diversion?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Go anyway with a call ahead / Go to the next suitable hospital / Ask the base doctor to decide
- *It depends on:* airway or pulse failing, next hospital's distance, type of diversion, service needed, patient's request, region rules
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACEP: ambulance diversion; CMS: emergency treatment law (EMTALA)
- <sub>`ambula-083`, draft</sub>

**Move an ambulance patient to the waiting room, or keep on the crew stretcher?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Waiting room after nurse triage / Hallway chair or bed with hospital staff / Stay with the crew
- *It depends on:* vital signs, able to sit, fall or wandering risk, drips running, triage nurse has seen them, room free
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CMS: emergency treatment law (EMTALA); NAEMSP: ambulance offload delay
- <sub>`ambula-084`, draft</sub>

**When to call the supervisor about a long stretcher wait at the hospital door?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Call at the set limit / Call at once if the patient worsens / Wait while a bed is being cleaned
- *It depends on:* minutes waited, patient worsening, emergency calls on hold, crews stuck there, charge nurse reply
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NAEMSP: ambulance offload delay; ACEP: ambulance offload delay
- <sub>`ambula-085`, draft</sub>

**Let one crew watch several waiting patients so other ambulances can leave?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* One crew watches stable patients / Each crew stays / Hospital nurse takes them over
- *It depends on:* patients' acuity, number to watch, drips or monitors, 911 calls on hold, hospital agrees, crew level
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NAEMSP: ambulance offload delay; Local policy
- <sub>`ambula-086`, draft</sub>

</details>

<details>
<summary><b>Illness treated on the way</b> (2)</summary>

**Take a weak dialysis patient who missed sessions to the nearest hospital, or one with dialysis?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hospital with dialysis / Nearest hospital / Treat high potassium, then the dialysis hospital
- *It depends on:* ECG changes, breathing trouble, pulse rate, missed sessions, extra drive time, nearest hospital's services
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NASEMSO: national model EMS guidelines; Local policy
- <sub>`ambula-107`, draft</sub>

**Give the first antibiotic on the way for suspected sepsis, or leave it to the hospital?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Give it on the way / Fluid and early warning only / Ask the base doctor
- *It depends on:* blood pressure, alertness, drive time, allergy, blood cultures possible, likely source
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACEP: early care of sepsis; Local policy
- <sub>`ambula-106`, draft</sub>

</details>

<details>
<summary><b>Injury destination</b> (4)</summary>

**Take an injured child to a pediatric trauma center, or to a nearer adult one?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pediatric trauma center / Nearest trauma center / Nearest hospital for the airway, then transfer
- *It depends on:* blood pressure and alertness for age, injury pattern, extra drive time, airway secure, helicopter free
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: field triage of injured patients
- *Documents:* [National guideline for the field triage of injured patients: Recommendations of the National…](https://doi.org/10.1097/TA.0000000000003627) (2022)
- <sub>`ambula-051`, draft</sub>

**Take a burned patient straight to a burn center, or to a trauma center first?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Burn center / Trauma center / Nearest hospital, then transfer
- *It depends on:* burn size and depth, face or airway burn, other injuries, extra drive time, age, pain and fluid control
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* American Burn Association: referral guidelines; ACS: field triage of injured patients
- <sub>`ambula-052`, draft</sub>

**Take an older adult to a trauma center after a low fall?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Trauma center / Nearest hospital / Ask the base doctor by phone
- *It depends on:* blood thinner use, head strike, alertness change from usual, blood pressure and pulse, frailty, extra drive time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: field triage of injured patients; NAEMSP: geriatric trauma
- *Documents:* [National guideline for the field triage of injured patients: Recommendations of the National…](https://doi.org/10.1097/TA.0000000000003627) (2022)
- <sub>`ambula-053`, draft</sub>

**Which hospital for an injured pregnant patient who seems stable?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Trauma center with a birth unit / Nearest trauma center / Nearest hospital with a birth unit
- *It depends on:* weeks of pregnancy, belly pain or bleeding, baby's movement, crash force, extra drive time, birth unit on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NAEMSP: injured pregnant patients; ACOG: trauma in pregnancy
- <sub>`ambula-054`, draft</sub>

</details>

<details>
<summary><b>Lights and siren</b> (2)</summary>

**Drive to this call with lights and siren, or at normal speed?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lights and siren / Normal driving / Start normal and change if updated
- *It depends on:* call category, minutes likely saved, traffic and weather, first responder already there, distance
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NAEMSP: lights and siren use; NHTSA: lights and siren use
- *Documents:* [Joint Statement on Lights &amp; Siren Vehicle Operations on Emergency Medical Services Responses](https://doi.org/10.1080/10903127.2022.2044417) (2022)
- <sub>`ambula-012`, draft</sub>

**Stop to help at a crash met on the way to another call, or drive on?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Stop and ask for a replacement unit / Drive on and report the crash / Stop for first aid until relieved
- *It depends on:* urgency of the assigned call, visible injuries at the crash, other units near, patient already on board, traffic danger
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`ambula-013`, draft</sub>

</details>

<details>
<summary><b>Mass casualty scene</b> (3)</summary>

**Declare a mass casualty incident, or just ask for more ambulances?**

- *When:* Triage · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Declare it now / Ask for set extra units / Size up again in minutes
- *It depends on:* number hurt, how many look critical, crews on scene, hazard continuing, nearby hospitals' space
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FEMA: incident command; NASEMSO: mass casualty triage
- <sub>`ambula-087`, draft</sub>

**Which tagged casualties should be sorted again now?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Re-sort now because of a change / Re-sort at the next set interval / Re-sort just before loading
- *It depends on:* minutes since tagging, colour group, new symptoms, ambulances free, staff at the treatment area
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NASEMSO: mass casualty triage
- <sub>`ambula-088`, draft</sub>

**Which hospital should each casualty go to after a mass casualty event?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Spread across several hospitals / Nearest trauma center for the sickest / Farther hospitals for the walking wounded
- *It depends on:* injury type, hospital beds and theaters free, walk-ins already arriving, distance, children or burns, family kept together
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPR: medical surge and patient distribution; ACS: disaster management
- <sub>`ambula-089`, draft</sub>

</details>

<details>
<summary><b>Overdose on scene</b> (5)</summary>

**Who at the scene gets a naloxone kit to keep?**

- *When:* Prevent and screen · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Give to the patient / Give to family or friends / Give the address of a free supply
- *It depends on:* person at risk, household members, past overdose, willing to take it, kits on board, brief teaching done
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NAEMSP: EMS and opioid use disorder; CDC: overdose prevention
- *Documents:* [The Role of Emergency Medical Services in Addressing Opioid Use Disorder-A Position Statement…](https://doi.org/10.1080/10903127.2026.2668009) (2026)
- <sub>`ambula-074`, draft</sub>

**Give breaths first, or naloxone first, to a person barely breathing after opioids?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Breaths first, then naloxone / Naloxone first while the mask is readied / Both at once
- *It depends on:* pulse present, oxygen level, mask at hand, number of rescuers, other sedatives, vomiting
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: opioid emergencies; NASEMSO: national model EMS guidelines
- <sub>`ambula-070`, draft</sub>

**Offer a first buprenorphine dose in the ambulance after an overdose?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Give it under protocol / Take to a site that can start it / Give a referral and naloxone
- *It depends on:* withdrawal signs, last opioid and type, alertness, methadone use, wants treatment, clinic able to see them
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NAEMSP: EMS and opioid use disorder
- *Documents:* [The Role of Emergency Medical Services in Addressing Opioid Use Disorder-A Position Statement…](https://doi.org/10.1080/10903127.2026.2668009) (2026)
- <sub>`ambula-073`, draft</sub>

**Repeat naloxone, or keep helping with breaths, when the person is still asleep?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Repeat naloxone / Keep giving breaths and watch / Look for another cause
- *It depends on:* breathing rate, oxygen level, carbon dioxide reading, sedatives mixed in, time since last dose, drive time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: opioid emergencies; SAMHSA: overdose response
- <sub>`ambula-071`, draft</sub>

**Leave a person who wakes after naloxone and refuses to go to hospital?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Leave with a companion and naloxone / Wait and recheck on scene / Ask the base doctor to speak with them
- *It depends on:* drug taken and how long it acts, breathing off oxygen, can explain the risk, someone staying, repeat doses needed, self-harm
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NAEMSP: EMS and opioid use disorder
- <sub>`ambula-072`, draft</sub>

</details>

<details>
<summary><b>Refusing the ambulance</b> (4)</summary>

**Can this intoxicated person refuse the ambulance?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Accept the refusal / Wait and test again / Transport in their interest with police or doctor support
- *It depends on:* answers questions clearly, understands the risk, head injury, drug or alcohol signs, glucose reading, sober adult present
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NAEMSP: patient refusal; ACEP: refusal of EMS care
- <sub>`ambula-078`, draft</sub>

**Leave a teenager on scene who wants to go home when no parent answers?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Keep trying the parent / Release to a responsible adult / Call the medical control doctor, and police or child protection if unsafe / Take to hospital when it is an emergency
- *It depends on:* age and state law, injury or illness, alcohol or drugs, another relative present, police or school on scene, legally able to consent alone
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: consent in emergencies for minors; NAEMSP: patient refusal
- <sub>`ambula-079`, draft</sub>

**Call the base doctor before accepting this refusal?**

- *When:* Choose treatment · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call before leaving / Accept under protocol / Send a supervisor to the scene
- *It depends on:* abnormal vital signs, chest pain, head injury or stroke signs, age extremes, understanding, drug given by crew
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NAEMSP: direct medical oversight; NAEMSP: patient refusal
- <sub>`ambula-080`, draft</sub>

**Drive to the farther hospital a patient asks for?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Go to the chosen hospital / Go to the nearest suitable one / Explain and offer a later transfer
- *It depends on:* how stable, service needed, extra minutes, records and doctors there, hospital on diversion, cover left behind
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACEP: EMS destination; Local policy
- <sub>`ambula-081`, draft</sub>

</details>

<details>
<summary><b>Routine patient rides</b> (2)</summary>

**Does this routine ride qualify for an ambulance, or is a wheelchair van enough?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Ambulance / Wheelchair van / Return the form for missing facts
- *It depends on:* can sit safely, needs oxygen or watching, bed-bound, doctor's certificate, insurance rules, destination
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: ambulance medical necessity
- <sub>`ambula-098`, draft</sub>

**Which discharge ride goes first when the transport list is full?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Fixed appointment first / Bed most needed first / Longest wait first
- *It depends on:* dialysis or clinic time, bed needed by another patient, receiving home's closing time, hours waited, patient comfort
- *AI:* ■ acts. Today: early research
- *Guidance to check:* Local policy
- <sub>`ambula-099`, draft</sub>

</details>

<details>
<summary><b>Scene safety</b> (5)</summary>

**Wait nearby until police clear the scene, or go straight in?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Wait at a safe distance / Go in with police / Go in now and reassess
- *It depends on:* weapon or violence reported, suspect still there, address history, how ill the patient sounds, police arrival time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NHTSA: EMS provider safety; NASEMSO: national model EMS guidelines
- <sub>`ambula-014`, draft</sub>

**Leave, or stay and keep treating, when someone on scene turns threatening?**

- *When:* Triage · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Withdraw and call police / Load the patient and drive away / Stay and calm with backup coming
- *It depends on:* weapon seen, exit route, patient can be moved, number of people, police distance, how unstable the patient is
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* NASEMSO: national model EMS guidelines; Local policy
- <sub>`ambula-015`, draft</sub>

**Force the door when nobody answers at a medical call?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Force entry with police or fire / Wait for a keyholder nearby / Recheck the address and caller first
- *It depends on:* caller's words, sounds or sight of a person inside, known illness, keyholder nearby, wrong address possible, police or fire on scene
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`ambula-016`, draft</sub>

**Block the road before treating, or move the patient off the road first?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Wait for a blocking vehicle / Use the ambulance as a shield and treat / Move the patient off the road fast
- *It depends on:* traffic speed, light and weather, blocking vehicle on scene, suspected spine injury, patient stability, fire or fuel risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NHTSA: EMS provider safety; Federal Highway Administration: traffic incident management
- <sub>`ambula-017`, draft</sub>

**Send a hot, tired firefighter back to the fire, keep resting, or take to hospital?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Return to work / Rest and cool longer / Take to hospital
- *It depends on:* pulse after rest, temperature, chest pain or confusion, carbon monoxide reading, time in gear, fluid taken
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NFPA: rehabilitation of firefighters at emergencies
- <sub>`ambula-020`, draft</sub>

</details>

<details>
<summary><b>Shock after injury</b> (2)</summary>

**Decompress the chest on scene, or watch closely, when trapped air is suspected?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Decompress now / Watch closely with the kit ready / Lift a chest wound dressing, then recheck
- *It depends on:* blood pressure, breath sounds on each side, neck veins, mask or tube breathing, oxygen level, chest wound
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NAEMSP: collapsed lung from injury
- *Documents:* [Prehospital Trauma Compendium: Traumatic Pneumothorax Care: Position Statement and Resource…](https://doi.org/10.1080/10903127.2024.2416978) (2024)
- <sub>`ambula-060`, draft</sub>

**Start blood on the way for bleeding shock, or press on to hospital?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start blood now / Ask a unit with blood to meet on the road / Control bleeding and go
- *It depends on:* blood pressure and pulse trend, injury pattern, bleeding controlled, blood on board, drive time, childbearing potential
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NAEMSP: prehospital blood transfusion; ACS: prehospital blood transfusion
- *Documents:* [Prehospital Trauma Compendium: Transfusion of Blood Products in Trauma - A Position Statement…](https://doi.org/10.1080/10903127.2025.2476195) (2025)
- <sub>`ambula-062`, draft</sub>

</details>

<details>
<summary><b>Stay or go</b> (5)</summary>

**Call for lifting help or a bariatric unit before moving this patient?**

- *When:* Triage · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call for hands and wait / Move now with a lift aid / Treat in place while the special unit comes
- *It depends on:* patient weight, stairs and door width, how ill, crew number, minutes until help arrives
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* NIOSH: safe patient handling in EMS; Local policy
- <sub>`ambula-022`, draft</sub>

**Cancel the other crews still on the way once the first crew has seen the patient?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Cancel all others / Keep only the advanced crew / Keep everyone coming
- *It depends on:* number of patients, likely need for lifting or compressions, advanced care needed, distance of the other crews, doubt about the cause
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NAEMSP: emergency medical dispatch; Local policy
- <sub>`ambula-024`, draft</sub>

**Treat on scene first, or leave at once, for a very ill medical patient?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Treat on scene, then leave / Leave now and treat on the way / Meet an advanced crew on the road
- *It depends on:* problem the crew can fix on scene, drive time to hospital, blood pressure and breathing, bleeding suspected, crew level
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NASEMSO: national model EMS guidelines
- <sub>`ambula-021`, draft</sub>

**Walk, chair or carry this patient to the ambulance?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Walk with help / Stair chair / Carry flat on a stretcher or sheet
- *It depends on:* chest pain or breathlessness, steady on feet, injury to legs or spine, stairs, blood pressure, crew number
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* NIOSH: safe patient handling in EMS; Local policy
- <sub>`ambula-023`, draft</sub>

**Place a vein line in the ambulance, or leave it for the hospital?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Place it on the way / Place it before leaving / Leave it for the hospital / Use bone, nasal or muscle route instead
- *It depends on:* drug or fluid needed now, drive time, blood pressure trend, easy or hard veins, stroke or trauma time pressure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NASEMSO: national model EMS guidelines
- <sub>`ambula-025`, draft</sub>

</details>

<details>
<summary><b>Transfers between hospitals</b> (6)</summary>

**Take a transfer patient whose drip is outside the crew's scope?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Bring a hospital nurse / Wait for a critical care team / Ask the doctor to pause or change the drip
- *It depends on:* drug and why it runs, safe to pause, hospital nurse free, critical care team wait, pump type, state rules
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NHTSA: interfacility transfer guide; Local policy
- <sub>`ambula-095`, draft</sub>

**How much spare oxygen and battery to load for this transfer?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Standard load / Add a spare cylinder and battery / Plan a refill stop or second unit
- *It depends on:* flow or ventilator setting, trip time, traffic or weather delay, wait at the far door, pumps and monitor running
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAMTS: transport safety standards; Local policy
- <sub>`ambula-097`, draft</sub>

**Divert to a nearer hospital when the patient worsens during a transfer?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Divert to the nearest / Treat and keep going / Stop and meet a higher-level crew
- *It depends on:* airway or pulse failing, minutes to each hospital, what the crew can fix, nearer hospital's services, doctor's advice
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NHTSA: interfacility transfer guide; Local policy
- <sub>`ambula-096`, draft</sub>

**Which crew for this hospital transfer: basic, advanced, critical care or an added nurse?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Basic crew / Advanced crew / Critical care team / Ambulance crew plus hospital nurse
- *It depends on:* drips running, breathing support, chance of worsening, drive time, state scope rules, crews free
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NHTSA: interfacility transfer guide; CMS: ambulance service levels
- <sub>`ambula-092`, draft</sub>

**Which transfer goes first when only one critical care ambulance is free?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Most time-critical first / Least safe where they are first / Shortest trip first, if delay is harmless
- *It depends on:* time limit of the treatment awaited, patient stability, sending hospital's ability, drive time, bed ready, other transport possible
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NHTSA: interfacility transfer guide; Local policy
- <sub>`ambula-093`, draft</sub>

**Leave now with this transfer patient, or ask for more treatment first?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Leave now / Fix one named problem, then leave / Ask both doctors to talk before leaving
- *It depends on:* airway and oxygen need, blood pressure trend, lines secure, treatment awaited at the other end, blood or drugs ready, drive time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACEP: interfacility transfer; CMS: emergency treatment law (EMTALA)
- <sub>`ambula-094`, draft</sub>

</details>

<details>
<summary><b>Trapped patients</b> (2)</summary>

**Free a trapped driver fast, or slowly with the spine protected?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Fast removal / Slow planned removal / Help the person climb out unaided
- *It depends on:* breathing and blood pressure, fire or fuel risk, leg numbness, time already trapped, rescue tools on scene
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NAEMSP: trapped patients
- <sub>`ambula-056`, draft</sub>

**Call a doctor or surgical team to the scene for a trapped patient?**

- *When:* Choose treatment · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call the team now / Get phone advice first / Go on with the crew alone
- *It depends on:* time to free the person, crushed limb, blood pressure trend, pain control failing, team travel time, air or road access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NAEMSP: trapped patients
- *Documents:* [Prehospital Trauma Compendium: Management of the Entrapped Patient - a Position Statement and…](https://doi.org/10.1080/10903127.2024.2413876) (2024)
- <sub>`ambula-057`, draft</sub>

</details>

<details>
<summary><b>Trauma care on scene</b> (5)</summary>

**How long to search for a missing cut-off limb or finger before leaving?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Leave now and send the part later / Search for a set few minutes / Wait while rescuers free it
- *It depends on:* bleeding control, other injuries, body part lost, helpers able to search, drive time, trapped in a machine
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`ambula-059`, draft</sub>

**Which pain relief in the ambulance for a badly injured limb?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Opioid / Ketamine / Non-opioid plus splint and cold
- *It depends on:* pain score, blood pressure, alertness, allergies, past opioid use, vein line in place
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NAEMSP: prehospital pain relief; NASEMSO: national model EMS guidelines
- <sub>`ambula-063`, draft</sub>

**Take off a neck collar that first responders put on?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Take it off after a clear exam / Keep it on / Swap it for padding and hold still
- *It depends on:* neck pain or midline soreness, alertness, alcohol or drugs, numbness or weakness, other painful injury, neck stiffness from disease
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACS: spinal motion restriction; NAEMSP: spinal motion restriction
- *Documents:* [Spinal Motion Restriction in the Trauma Patient - A Joint Position Statement](https://doi.org/10.1080/10903127.2018.1481476) (2018)
- <sub>`ambula-055`, draft</sub>

**Pad an object stuck in the body and leave it, or remove it to move the patient?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Leave it and pad / Cut it short and leave the rest / Remove it only if it blocks the airway or CPR
- *It depends on:* body part, airway blocked, CPR needed, object too long or fixed, bleeding, cutting tool on hand
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: prehospital trauma care; NASEMSO: national model EMS guidelines
- <sub>`ambula-058`, draft</sub>

**Use a traction splint or a plain splint for a suspected broken thigh bone?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Traction splint / Plain splint / Strap to the other leg and go
- *It depends on:* knee or pelvis injury too, open wound, foot pulse, blood pressure, crew practice, drive time
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NAEMSP: suspected femur fracture
- *Documents:* [Prehospital Trauma Compendium: Management of Suspected Femoral Shaft Fractures - A Position…](https://doi.org/10.1080/10903127.2025.2493846) (2025)
- <sub>`ambula-061`, draft</sub>

</details>

<details>
<summary><b>Treat and leave at home</b> (6)</summary>

**Link this patient to a doctor by video on scene instead of driving to hospital?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Video visit now / Drive to hospital / Arrange a same-day clinic visit
- *It depends on:* normal vital signs, complaint on the approved list, patient agrees, signal strength, follow-up available, tests needed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NAEMSP: telehealth in EMS; CMS: ambulance treatment in place
- <sub>`ambula-067`, draft</sub>

**Take a stable patient to a clinic, sobering center or emergency department?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Clinic or urgent care / Sobering or crisis center / Emergency department
- *It depends on:* vital signs, injury or withdrawal risk, alertness, site open and accepting, insurance cover, patient's wish
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NAEMSP: alternate destinations
- <sub>`ambula-068`, draft</sub>

**Is the chance of serious illness low enough to leave this patient at home after treatment?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Leave with a follow-up booked / Ask a doctor by video / Take to hospital
- *It depends on:* vital signs, main complaint, age, lives alone, recent emergency visits, crew unease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NAEMSP: EMS nontransport and alternate care
- <sub>`ambula-066`, draft</sub>

**Leave a person at home after low blood sugar is corrected, or go to hospital?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Leave at home with follow-up / Stay and recheck / Take to hospital
- *It depends on:* cause found, diabetes drug type, back to normal, able to eat, someone staying, repeat glucose
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: hypoglycemia; NASEMSO: national model EMS guidelines
- <sub>`ambula-064`, draft</sub>

**Take a person with known epilepsy to hospital after a typical short seizure?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stay home with a companion and plan / Watch longer on scene / Take to hospital
- *It depends on:* back to usual self, seizure length and number, injury or fever, missed medicine, pregnancy, someone staying
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NASEMSO: national model EMS guidelines; Epilepsy Foundation: seizure first aid
- <sub>`ambula-065`, draft</sub>

**Who checks on a patient left at home, and how soon?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Phone call next day / Community paramedic visit / Message to the patient's own doctor
- *It depends on:* reason for the call, still has symptoms, lives alone, own doctor reachable, past calls this month
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NAEMSP: community paramedicine; Local policy
- <sub>`ambula-069`, draft</sub>

</details>

## Documents behind this page

19 of 120 decisions name a document. When one of these changes, the decisions that use it need another look.

<details>
<summary>See all 15 documents</summary>

| Document | From | Decisions | How far AI read it |
| :--- | :--- | ---: | :--- |
| [Evidence-Based Guideline for Prehospital Airway Management](https://doi.org/10.1080/10903127.2023.2281363) (2024) | NAEMSP | 3 | AI read the summary |
| [National guideline for the field triage of injured patients: Recommendations of the National Expert Panel on Field Triage, 2021](https://doi.org/10.1097/TA.0000000000003627) (2022) | ACS and partners | 2 | AI read the summary |
| [Part 3: Ethics: 2025 American Heart Association Guidelines for Cardiopulmonary Resuscitation and Emergency Cardiovascular Care](https://doi.org/10.1161/cir.0000000000001371) (2025) | AHA | 2 | AI read the summary |
| [The Role of Emergency Medical Services in Addressing Opioid Use Disorder-A Position Statement and Resource Document of NAEMSP](https://doi.org/10.1080/10903127.2026.2668009) (2026) | NAEMSP | 2 | AI read the summary |
| [Appropriate Air Medical Services Utilization and Recommendations for Integration of Air Medical Services Resources into the EMS System of Care: A Joint Position Statement and Resource Document of NAEMSP, ACEP, and AMPA](https://doi.org/10.1080/10903127.2021.1967534) (2021) | NAEMSP/ACEP/AMPA | 1 | AI read the summary |
| [Joint Statement on Lights &amp; Siren Vehicle Operations on Emergency Medical Services Responses](https://doi.org/10.1080/10903127.2022.2044417) (2022) | NAEMSP and partners | 1 | AI saw it only in search results |
| [Medication Dosing Safety for Pediatric Patients: Recognizing Gaps, Safety Threats, and Best Practices in the Emergency Medical Services Setting. A Position Statement and Resource Document from NAEMSP](https://doi.org/10.1080/10903127.2020.1794085) (2021) | NAEMSP | 1 | AI read the summary |
| [Part 4: Systems of Care: 2025 American Heart Association Guidelines for Cardiopulmonary Resuscitation and Emergency Cardiovascular Care](https://doi.org/10.1161/cir.0000000000001378) (2025) | AHA | 1 | AI read the summary |
| [Part 9: Adult Advanced Life Support: 2025 American Heart Association Guidelines for Cardiopulmonary Resuscitation and Emergency Cardiovascular Care](https://doi.org/10.1161/cir.0000000000001376) (2025) | AHA | 1 | AI read the summary |
| [Prehospital Mechanical Ventilation: An NAEMSP Position Statement and Resource Document](https://doi.org/10.1080/10903127.2021.1994676) (2022) | NAEMSP | 1 | AI read the summary |
| [Prehospital Trauma Compendium: Management of Suspected Femoral Shaft Fractures - A Position Statement and Resource Document of NAEMSP](https://doi.org/10.1080/10903127.2025.2493846) (2025) | NAEMSP | 1 | AI read the summary |
| [Prehospital Trauma Compendium: Management of the Entrapped Patient - a Position Statement and Resource Document of NAEMSP](https://doi.org/10.1080/10903127.2024.2413876) (2024) | NAEMSP | 1 | AI read the summary |
| [Prehospital Trauma Compendium: Transfusion of Blood Products in Trauma - A Position Statement and Resource Document of NAEMSP](https://doi.org/10.1080/10903127.2025.2476195) (2025) | NAEMSP | 1 | AI read the summary |
| [Prehospital Trauma Compendium: Traumatic Pneumothorax Care: Position Statement and Resource Document of NAEMSP](https://doi.org/10.1080/10903127.2024.2416978) (2024) | NAEMSP | 1 | AI read the summary |
| [Spinal Motion Restriction in the Trauma Patient - A Joint Position Statement](https://doi.org/10.1080/10903127.2018.1481476) (2018) | ACS-COT/ACEP/NAEMSP | 1 | AI read the summary |

</details>
