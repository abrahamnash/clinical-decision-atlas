# Hospital flow and scheduling

[← Nutrition and obesity medicine](nutrition-and-obesity-medicine.md) · [All specialties](README.md) · [Nursing and bedside care →](nursing-and-bedside-care.md)

[Existing tools and studies](https://abrahamnash.github.io/ai-cdss-toolkit/matches/)

**117 decisions across 56 clinical problems.** Open a problem to see its decisions, in order of care.

■ AI acts, a clinician checks samples: 10 · ● AI recommends, the clinician decides: 60 · ▲ AI informs, the clinician decides: 47

AI might help with 110 of these. The other 7 rest on human judgment.

> **Research only. No clinician has reviewed it. Never use it for patient care.** AI wrote it. Each decision says how far it has been checked.

<details>
<summary><b>Admitting team</b> (2)</summary>

**Which service should admit a patient whom two teams could take?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Medicine with surgery advising / Surgery with medicine advising / Shared care
- *It depends on:* main active problem, procedure likely in the first day, other illnesses, each team's census, standing admission agreement
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SHM: comanagement
- <sub>`hospit-023`, draft</sub>

**Which doctor takes the next new admission tonight?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Shortest list / Doctor based on that ward / Doctor who knows the patient
- *It depends on:* patients already on each list, sickness of those patients, same-ward location, trainee work limits, doctor who knows the patient
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SHM: hospitalist workload; ACGME: resident workload limits
- <sub>`hospit-024`, draft</sub>

</details>

<details>
<summary><b>After a death on the ward</b> (1)</summary>

**Give a family more time in the room after a death when the bed is needed?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Keep the room for a set time / Move to a viewing room / Move the waiting patient elsewhere
- *It depends on:* relatives still traveling, faith or cultural needs, viewing room free, coroner case, patient waiting for the bed
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`hospit-115`, draft</sub>

</details>

<details>
<summary><b>Anesthesia staffing</b> (1)</summary>

**Which rooms can share one supervising anesthesiologist today?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* One doctor per high-risk room / Pair low-risk rooms / Stagger the start times
- *It depends on:* patient sickness, overlapping starts, child or airway risk, experience of the person in the room, distance between rooms
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: anesthesia care team; CMS: medical direction rules
- <sub>`hospit-056`, draft</sub>

</details>

<details>
<summary><b>Bed assignment</b> (4)</summary>

**Who gets the next clean ward bed: an emergency, recovery room, ICU or transfer patient?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Emergency patient / Recovery room patient / ICU patient / Transfer patient
- *It depends on:* sickness and current warning score, hours already waited, unit blocked by the wait, nurse skill on the ward, isolation needs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Joint Commission: patient flow standards; ACEP: crowding and boarding
- <sub>`hospit-001`, draft</sub>

**Wait for a bed on the right specialty ward, or use a free bed on another ward?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Wait for the specialty ward / Use the free bed with a named team / Use the free bed and move later
- *It depends on:* special nursing skills needed, expected wait, chance of getting worse, equipment on the other ward, distance from the treating team
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`hospit-002`, draft</sub>

**Is it safe to put these two patients in one shared room?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Pair them / Pair with a different patient / Keep the second bed empty
- *It depends on:* infection status of each, immune state, gender and privacy needs, delirium or aggression, oxygen and equipment space
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: isolation precautions
- <sub>`hospit-003`, draft</sub>

**Hold a reserved bed for an expected patient, or give it away now?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Hold it until a set time / Give it away and find another / Give it away and delay the arrival
- *It depends on:* arrival time confirmed, need for that exact unit, patients waiting now, next bed expected free, harm if none is free on arrival
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`hospit-004`, draft</sub>

</details>

<details>
<summary><b>Bed cleaning</b> (1)</summary>

**Which empty room should housekeeping clean first?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Room with the sickest patient waiting / Critical care or isolation room / Quickest room to turn round
- *It depends on:* patient already assigned to it, unit under most pressure, type of clean needed, cleaners on shift, other rooms close to ready
- *AI:* ■ acts. Today: early research
- *Guidance to check:* AHE: patient room cleaning; Joint Commission: patient flow standards
- <sub>`hospit-005`, draft</sub>

</details>

<details>
<summary><b>Blocked discharge</b> (1)</summary>

**Who should take on a discharge stuck for weeks over guardianship, cover or housing?**

- *When:* Hand over and follow up · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Case manager keeps it / Complex discharge team / Hospital lawyer or ethics team / Medical director
- *It depends on:* barrier type, days since medically ready, decision-making ability, family available, legal steps started
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* CMS: discharge planning rules
- <sub>`hospit-047`, draft</sub>

</details>

<details>
<summary><b>Blood draw and line rounds</b> (1)</summary>

**Which blood draw or line request should the next free technician or nurse do first?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Urgent or timed request / Treatment waiting for access / Group by location
- *It depends on:* timed or urgent test, treatment waiting for a line, failed attempts, discharge waiting on the result, closeness of other jobs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* INS: vascular access; CLSI: blood collection
- <sub>`hospit-088`, draft</sub>

</details>

<details>
<summary><b>Boarding in the emergency department</b> (5)</summary>

**Which boarded patient can safely wait in a ward hallway instead of the emergency department?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Move to a ward hallway / Stay in the emergency department / Move a near-discharge patient out of the room instead
- *It depends on:* oxygen and monitor needs, confusion or fall risk, isolation needs, toilet access, ward nurse workload
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACEP: crowding and boarding; ENA: crowding and boarding
- <sub>`hospit-012`, draft</sub>

**Which team writes orders for an admitted patient still in the emergency department?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Inpatient team takes over now / Emergency team holds until the move / Dedicated boarding team
- *It depends on:* hours since admission, inpatient team on site, how unstable, number of boarders, who last examined the patient
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACEP: boarding of admitted patients; Joint Commission: patient flow standards
- <sub>`hospit-013`, draft</sub>

**Who gets the few real hospital beds among patients waiting on emergency stretchers?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Patient at highest skin risk / Patient with delirium or frailty / Patient with the longest wait ahead
- *It depends on:* pressure injury risk, age and frailty, delirium, hours on the stretcher, expected wait for a ward
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ENA: crowding and boarding; NPIAP: pressure injury prevention
- <sub>`hospit-014`, draft</sub>

**Send a stable boarded child to another hospital, or wait here for a children's bed?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Wait here with pediatric support / Transfer to a children's hospital / Use an adult ward bed approved for older teens
- *It depends on:* expected wait, pediatric nurses on site, child's chance of worsening, distance for the family, special care needed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACEP: boarding of pediatric patients; AAP: boarding of pediatric patients
- <sub>`hospit-015`, draft</sub>

**Who makes sure a boarded patient gets home medicines, meals and ward checks on time?**

- *When:* Monitor · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Emergency nurse from a boarder checklist / Assigned inpatient nurse / Pharmacist-led medicine check
- *It depends on:* inpatient orders active, time-critical home medicines, patients per nurse, pharmacist available, hours already boarded
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ENA: crowding and boarding; ISMP: time-critical medicines
- <sub>`hospit-016`, draft</sub>

</details>

<details>
<summary><b>Computer system failure</b> (2)</summary>

**Keep accepting ambulances and planned surgery while computers are down?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Continue with limits / Pause planned work only / Divert selected ambulances
- *It depends on:* imaging and laboratory working, blood bank safe to issue, paper staff ready, nearby hospitals open, expected length of failure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ONC: SAFER guides contingency planning; HHS ASPR: cyber incident response
- <sub>`hospit-104`, draft</sub>

**Switch to paper charts now, or wait for the computer system to return?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Switch now / Use the read-only copy for a set time / Paper in high-risk areas only
- *It depends on:* expected length of failure, drugs due soon, read-only records available, admissions arriving, laboratory link down
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ONC: SAFER guides contingency planning; Joint Commission: emergency management
- <sub>`hospit-103`, draft</sub>

</details>

<details>
<summary><b>Direct admission</b> (1)</summary>

**Send a clinic patient straight to a ward bed, or through the emergency department?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Straight to the ward / Emergency department first / Wait at home for a booked bed
- *It depends on:* vital signs, diagnosis already clear, tests or drugs needed in the first hour, bed ready now, time since last exam
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`hospit-022`, draft</sub>

</details>

<details>
<summary><b>Disaster surge</b> (4)</summary>

**Declare a hospital disaster alert for this event, or handle it with the normal team?**

- *When:* Triage · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Full alert / Partial alert / Standby / Normal working
- *It depends on:* casualties expected, type of injury or exposure, minutes until arrival, free operating and trauma rooms, time of day
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HHS ASPR: hospital surge; ACS: disaster management
- <sub>`hospit-098`, draft</sub>

**Which space opens next when every ward is full: recovery, day unit, procedure rooms or hallway?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Recovery room / Day-surgery unit / Procedure rooms / Discharge lounge for the walking
- *It depends on:* oxygen and suction points, nurse skills, infection type, call bells and toilets, work that stops there
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HHS ASPR: hospital surge; SCCM: critical care surge
- <sub>`hospit-101`, draft</sub>

**Which planned services restart first after a surge?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Time-critical cancer and heart care / Day cases needing no bed / Clinics and screening
- *It depends on:* harm from further delay, staff and beds each needs, supplies and blood, backlog size, staff exhaustion
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACS: resuming elective surgery; CMS: resuming elective care
- <sub>`hospit-102`, draft</sub>

**Which inpatients can leave early to make room in a disaster?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Home now with contact plan / Move to another facility / Keep in hospital
- *It depends on:* treatment that can't stop, harm expected in days ahead, home or shelter safe, follow-up possible, transport
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HHS ASPR: hospital surge; CHEST: care in disasters
- <sub>`hospit-099`, draft</sub>

</details>

<details>
<summary><b>Discharge lounge</b> (1)</summary>

**Is this patient suitable for the discharge lounge, or should they wait in bed?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Use the lounge / Stay in the room / Go straight to the car
- *It depends on:* able to sit for hours, oxygen or drips, confusion or infection risk, medicines and papers ready, pickup time
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`hospit-048`, draft</sub>

</details>

<details>
<summary><b>Discharge planning</b> (5)</summary>

**How likely is this patient to leave by noon tomorrow?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Plan the bed for noon / Plan for late afternoon / Do not count on the bed
- *It depends on:* vital signs and oxygen need, treatments still by vein, tests pending, walking and self-care, ride and home help
- *AI:* ■ acts. Today: early research
- *Guidance to check:* AHRQ: patient flow
- <sub>`hospit-042`, draft</sub>

**Which likely discharge should the team clear first today?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* One task from leaving / Fixed transport time / Bed most needed
- *It depends on:* medically ready, single task left, ride arranged, beds needed on that ward, late booking at a facility
- *AI:* ■ acts. Today: early research
- *Guidance to check:* AHRQ: patient flow
- <sub>`hospit-043`, draft</sub>

**Start nursing facility applications at admission, or wait to see recovery?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start now in parallel / Wait for a therapist review / Plan for home with services
- *It depends on:* function before illness, expected stay, help at home, insurer approval time, patient's wishes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: discharge planning rules
- <sub>`hospit-044`, draft</sub>

**Wait for the family's chosen nursing facility, or take the first safe offer?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Wait a set time for first choice / Move to an offered facility and stay on the list / Go home with services
- *It depends on:* days already waiting, quality and distance, patient's wishes, insurer limits, risk of a longer stay
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CMS: patient choice in discharge planning
- <sub>`hospit-045`, draft</sub>

**Send home this weekend, or keep until weekday services start?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Go home with a weekend bridge / Return to hospital for the gap treatment / Stay until services start
- *It depends on:* home nursing start date, equipment delivered, pharmacy open, relative at home, consequence of a missed dose or dressing
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: discharge planning rules
- <sub>`hospit-046`, draft</sub>

</details>

<details>
<summary><b>Doctor workload</b> (1)</summary>

**Call in the backup doctor tonight, or manage with those on duty?**

- *When:* Dose and deliver · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call in the backup / Borrow help from another team / Carry on and review at a set hour
- *It depends on:* admissions waiting, unstable patients at once, hours left in the shift, travel time of the backup, nearby team able to help
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`hospit-025`, draft</sub>

</details>

<details>
<summary><b>Emergency department crowding</b> (2)</summary>

**Ask ambulances to go elsewhere for now, or keep taking them?**

- *When:* Triage · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Keep taking all / Turn away selected types for a set time / Turn away all but the critical
- *It depends on:* patients per nurse now, resuscitation rooms free, nearby hospitals also full, added drive time, special services only this site has
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACEP: ambulance diversion; NAEMSP: ambulance diversion
- <sub>`hospit-010`, draft</sub>

**Start the hospital full-capacity plan now, or wait for the next discharges?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start the plan now / Start one part of it / Wait and review at a set time
- *It depends on:* admitted patients waiting in emergency, waiting room size, confirmed discharges in hours ahead, staffed beds closed, planned admissions due
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACEP: crowding and boarding; Joint Commission: patient flow standards
- <sub>`hospit-011`, draft</sub>

</details>

<details>
<summary><b>Equipment allocation</b> (2)</summary>

**Who gets the last special pressure-relief bed or mattress?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Patient with a deep wound / Patient at highest risk / Rent another / Turning plan on a standard mattress
- *It depends on:* skin break already present, can turn alone, blood flow and nutrition, weight, days expected in bed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* WOCN: support surface selection; NPIAP: support surfaces
- <sub>`hospit-107`, draft</sub>

**Which infusions keep a smart pump when pumps run short?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Keep for high-risk drugs / Use gravity with a counted rate / Change to mouth or injection / Recall idle pumps
- *It depends on:* drug harm if the rate drifts, child or adult, rate very low or very high, same drug can go by mouth, pump idle elsewhere
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISMP: smart infusion pumps; INS: infusion therapy standards
- <sub>`hospit-108`, draft</sub>

</details>

<details>
<summary><b>Flow bottleneck</b> (1)</summary>

**Is today's blockage caused by beds, staff, cleaning, transport or late decisions?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Call staffing / Send more cleaners or porters / Ask teams for discharge decisions / Open more space
- *It depends on:* beds empty but unstaffed, rooms waiting for cleaning, discharges written but not gone, tests overdue, emergency arrivals against usual
- *AI:* ■ acts. Today: early research
- *Guidance to check:* AHRQ: patient flow; Joint Commission: patient flow standards
- <sub>`hospit-117`, draft</sub>

</details>

<details>
<summary><b>Flow huddle</b> (1)</summary>

**Which patient should the daily huddle chase because nothing has moved today?**

- *When:* Monitor · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Chase the blocked test / Chase the consult / Ask the team for a plan / Move to discharge
- *It depends on:* test or consult ordered but not done, hours past target, no plan note, medically ready, team responsible
- *AI:* ■ acts. Today: early research
- *Guidance to check:* AHRQ: patient flow; Joint Commission: patient flow standards
- <sub>`hospit-116`, draft</sub>

</details>

<details>
<summary><b>Full waiting room</b> (4)</summary>

**Which waiting patient goes to the next free emergency room?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Highest triage level / Longest wait at the same level / Patient who has worsened
- *It depends on:* triage level, vital sign changes since triage, time waited, age or frailty, infection risk to others
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ENA: Emergency Severity Index; ACEP: triage scale
- <sub>`hospit-006`, draft</sub>

**Which waiting patients need their vital signs taken again now?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Recheck now / Recheck at the routine interval / Bring straight to a room
- *It depends on:* time since last set, first abnormal values, main complaint, age, new symptoms reported
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ENA: triage and reassessment
- <sub>`hospit-007`, draft</sub>

**Is this patient safe to treat in a hallway space, or should they wait for a room?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Use the hallway space / Hold for a room / Swap with a roomed patient who is stable
- *It depends on:* need for a heart monitor or oxygen, private exam needed, infection risk, fall or wandering risk, staff in sight
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACEP: crowding and boarding; ENA: crowding and boarding
- <sub>`hospit-008`, draft</sub>

**Start tests from the waiting room, or wait for the doctor to see the patient?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start the nurse protocol tests / Have a doctor do a quick look / Wait for the full visit
- *It depends on:* main complaint, triage level, expected wait, standing order exists, chance the test is not needed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACEP: standing orders in triage
- <sub>`hospit-009`, draft</sub>

</details>

<details>
<summary><b>Heart procedure list</b> (2)</summary>

**Which patient goes next in the catheter lab when an emergency interrupts the list?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Emergency at once / Finish the current case then emergency / Open a second room / Move planned cases to tomorrow
- *It depends on:* ongoing chest pain or ECG change, blood pressure, access already in place, second team available, hours already fasted
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCAI: catheterization laboratory standards
- <sub>`hospit-066`, draft</sub>

**Do a stable inpatient's heart catheter test on Saturday, or hold until Monday?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Do it at the weekend / Hold with monitoring / Transfer to a center open at weekends
- *It depends on:* risk score and symptoms, troponin trend, weekend team called in, beds needed, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC: acute coronary syndrome; SCAI: catheterization laboratory standards
- <sub>`hospit-067`, draft</sub>

</details>

<details>
<summary><b>Hospital at home</b> (3)</summary>

**Is this home safe enough for hospital-level care?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Accept at home / Fix a problem first / Stay on the ward
- *It depends on:* power, heat and phone signal, distance from the hospital, adult helper, smoking with oxygen, weapons or violence at home
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CMS: Acute Hospital Care at Home
- <sub>`hospit-109`, draft</sub>

**Which home hospital patient should the nurse or medic visit first today?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Worst readings first / Timed drug first / Shortest route among the stable
- *It depends on:* overnight readings, drug due at a fixed time, new admission, travel route, caregiver concern
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: Acute Hospital Care at Home
- <sub>`hospit-110`, draft</sub>

**Who on the ward today could finish the hospital stay at home?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Move home with the program / Stay on the ward / Ordinary discharge
- *It depends on:* treatment left, last day of stable signs, distance and home set-up, insurer cover, patient wish
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: Acute Hospital Care at Home
- <sub>`hospit-111`, draft</sub>

</details>

<details>
<summary><b>Hospital evacuation</b> (1)</summary>

**Who moves out first when a floor or building must be emptied?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Nearest the danger / Walking patients / Most dependent with a full team
- *It depends on:* minutes available, closeness to the hazard, can walk, ventilator or pump battery time, staff per patient
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHRQ: hospital evacuation; HHS ASPR: health care facility evacuation
- <sub>`hospit-100`, draft</sub>

</details>

<details>
<summary><b>ICU bed shortage</b> (3)</summary>

**Which of several patients referred to ICU gets the only open bed tonight?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Patient needing organ support now / Patient declining fastest / Open another bed by moving someone out / ICU team treats the others where they are or transfers one
- *It depends on:* organ support needed now, chance that ICU care helps, speed of decline, safety of the present location, patient's goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: ICU admission, discharge and triage
- *Documents:* [ICU Admission, Discharge, and Triage Guidelines: A Framework to Enhance Clinical Operations,…](https://doi.org/10.1097/CCM.0000000000001856) (2016)
- <sub>`hospit-017`, draft</sub>

**Bring ICU care to the ward, board in recovery or transfer out when the ICU is full?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ICU team treats on the ward / Use recovery as an ICU space / Transfer to another ICU
- *It depends on:* support needed in the next hours, ICU nurse free to go, time to the next bed, equipment in the other space, transfer distance
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: ICU admission, discharge and triage
- *Documents:* [ICU Admission, Discharge, and Triage Guidelines: A Framework to Enhance Clinical Operations,…](https://doi.org/10.1097/CCM.0000000000001856) (2016)
- <sub>`hospit-018`, draft</sub>

**Go ahead with a planned high-risk operation when only one ICU bed is left?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Go ahead and hold the bed / Go ahead with recovery overnight cover / Postpone to a firm date
- *It depends on:* chance the patient needs ICU, harm from delaying the operation, emergencies waiting, ICU patients ready to leave, recovery room overnight cover
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: ICU admission, discharge and triage
- <sub>`hospit-019`, draft</sub>

</details>

<details>
<summary><b>Incoming transfers</b> (4)</summary>

**Accept this transfer now, or support the sending hospital to treat there?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Accept now / Accept and place on a dated waiting list / Give advice by video / Help find another hospital
- *It depends on:* service missing at the sending hospital, stability for travel, bed here, duty under emergency law, family wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CMS: EMTALA; ACS: interfacility transfer
- <sub>`hospit-032`, draft</sub>

**Which patient waiting to transfer in gets the one open bed?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Most time-critical / Least safe where they are / Longest wait among equals
- *It depends on:* time-critical treatment, sickness now, care possible where they are, days waited, distance and transport ready
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: interfacility transfer; SCCM: ICU admission, discharge and triage
- <sub>`hospit-033`, draft</sub>

**Where should a transfer arrive: emergency department, ward, ICU or procedure room?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency department / Ward / ICU / Straight to the procedure room
- *It depends on:* vital signs at departure, hours since last exam, procedure planned on arrival, drips running, diagnosis certain
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: interfacility and intrahospital transport
- <sub>`hospit-034`, draft</sub>

**Upgrade, keep or cancel a transfer that has waited days for a bed?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Upgrade to urgent / Keep with a daily call / Cancel with specialist advice / Send to another center
- *It depends on:* change in condition, treatment already completed there, reason for transfer still valid, expected wait, patient's wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`hospit-035`, draft</sub>

</details>

<details>
<summary><b>Infusion clinic</b> (3)</summary>

**Book this infusion early, midday or late in the day?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Early chair / Midday chair / Late chair / Split over two days
- *It depends on:* length of infusion, blood test wait, reaction risk and doctor cover, drug stability once mixed, patient's travel
- *AI:* ■ acts. Today: early research
- *Guidance to check:* Local policy
- <sub>`hospit-076`, draft</sub>

**Mix the chemotherapy before the patient is cleared today, or after?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Mix after clearance / Mix early when results are already good / Mix early only low-cost stable drugs
- *It depends on:* drug cost and shelf life, blood test results back, chance of a hold, past reliability, pharmacy workload
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`hospit-077`, draft</sub>

**Which infusion patients keep today's chair when the clinic is over capacity?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Treat today / Move to another site today / Delay within the safe window
- *It depends on:* cure or control aim, days the dose can slip, drug interval, symptoms today, long travel
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`hospit-078`, draft</sub>

</details>

<details>
<summary><b>Inpatient consults</b> (3)</summary>

**Which new consult request should the specialist see first?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* See now / See today / Answer by phone or chart review today
- *It depends on:* threat to life or organ, question asked, discharge waiting on the answer, time since the request, treatment already started
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`hospit-029`, draft</sub>

**Go above the specialist on call when they do not answer or will not come?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call again by another route / Call the specialist's chief or senior on duty / Start a transfer
- *It depends on:* minutes since the first call, patient getting worse, other specialist able to help, policy time limit, transfer possible
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CMS: EMTALA on-call duties; Joint Commission: communication
- <sub>`hospit-030`, draft</sub>

**End the specialist team's daily visits, or keep them going?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Sign off with written advice / Visit less often / Keep daily visits
- *It depends on:* question answered, drug levels or cultures still pending, chance of relapse, main team comfortable, follow-up booked
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`hospit-031`, draft</sub>

</details>

<details>
<summary><b>Inpatient dialysis list</b> (2)</summary>

**Who is dialyzed first when more inpatients need it than nurses can treat?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Dangerous potassium or lung fluid first / Patient due for surgery / Stable patient later today
- *It depends on:* potassium and ECG, fluid in the lungs, days since last session, procedure or discharge due, can go to the unit
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`hospit-073`, draft</sub>

**Dialyze this inpatient at the bedside, or take them to the dialysis unit?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bedside / Dialysis unit / Continuous treatment in ICU
- *It depends on:* blood pressure stability, isolation needs, ventilator or drips, nurse numbers, risk of moving
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`hospit-074`, draft</sub>

</details>

<details>
<summary><b>Inpatient endoscopy list</b> (1)</summary>

**Which inpatient gets the last endoscopy slot of the day?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Active bleeding or infection first / Blocked swallow first / Prepared patient ready to leave
- *It depends on:* bleeding rate and blood count trend, infected bile duct, food stuck, prepared and fasted, discharge waiting on the test
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASGE: endoscopy unit and timing of endoscopy; ACG: gastrointestinal bleeding
- <sub>`hospit-064`, draft</sub>

</details>

<details>
<summary><b>Inpatient or observation status</b> (2)</summary>

**Is a stay over two midnights likely enough to order inpatient status?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Order inpatient / Order observation / Ask the physician advisor
- *It depends on:* illness severity, treatment planned, time already spent in hospital, risk of a bad event, insurer type
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: two-midnight rule
- <sub>`hospit-112`, draft</sub>

**Change an inpatient stay to observation before the patient leaves?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Keep inpatient / Change to observation with notice / Ask the physician advisor
- *It depends on:* criteria met on admission, treating doctor agrees, committee review done, patient notice given, effect on nursing facility cover
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: Condition Code 44 and utilization review
- <sub>`hospit-113`, draft</sub>

</details>

<details>
<summary><b>Inpatient scan list</b> (2)</summary>

**Which inpatient goes into the scanner first?**

- *When:* Choose tests · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Life or limb question / Patient whose discharge depends on it / Longest wait
- *It depends on:* how much the result changes care now, sickness, hours waited, discharge waiting on it, ready with line and screening form
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`hospit-068`, draft</sub>

**Scan before discharge, or book the scan as an outpatient?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Scan before leaving / Book a dated outpatient scan / Cancel the scan
- *It depends on:* result changes today's plan, chance of missed follow-up, days until an outpatient slot, insurer approval, bed held only for this scan
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`hospit-069`, draft</sub>

</details>

<details>
<summary><b>Interpreter booking</b> (2)</summary>

**Which visits get the in-person interpreter when only one is on site?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* In-person interpreter / Video interpreter / Phone interpreter / Move the visit time
- *It depends on:* consent or bad news talk, sign language or rare language, hearing or memory problem, phone or video workable, length of visit
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HHS OCR: language access under Section 1557; Joint Commission: patient-centered communication
- <sub>`hospit-105`, draft</sub>

**Which help for a deaf patient: live signer, video signer or captions?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Live sign interpreter / Video interpreter / Live captions or writing
- *It depends on:* patient's own choice, signs or reads English, able to see and hold a screen, complexity of the talk, video quality on the ward
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* DOJ: ADA effective communication; HHS OCR: language access under Section 1557
- <sub>`hospit-106`, draft</sub>

</details>

<details>
<summary><b>Labor unit flow</b> (1)</summary>

**Which planned induction starts first, and which waits, when the labor unit is full?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Start the most medically urgent / Start cervix softening at home if suitable / Delay a nonmedical induction
- *It depends on:* reason and weeks of pregnancy, blood pressure and baby checks, waters broken, nurses per laboring patient, distance from home
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: induction of labor; AWHONN: perinatal nurse staffing
- <sub>`hospit-114`, draft</sub>

</details>

<details>
<summary><b>Morning rounds</b> (1)</summary>

**See the sickest, the newest or the ready-to-leave patients first on rounds?**

- *When:* Monitor · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Sickest first / New patients first / Ready-to-leave first after a quick safety check
- *It depends on:* overnight events, warning scores, new patients not yet examined, discharges waiting only for a doctor, beds needed today
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHRQ: patient flow
- <sub>`hospit-026`, draft</sub>

</details>

<details>
<summary><b>Moving patients inside hospital</b> (5)</summary>

**Who should go with this inpatient to a test: porter, nurse or critical care team?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Porter alone / Ward nurse with a monitor / Critical care team
- *It depends on:* oxygen or ventilator, drips running, recent instability, confusion, length of the trip
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: interfacility and intrahospital transport
- <sub>`hospit-037`, draft</sub>

**Which transport job should the next free porter take?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Urgent patient / Patient holding up a room / Nearest job / Patient stranded after a test
- *It depends on:* urgency of the test or operation, room standing idle, patient waiting in a corridor, distance from the porter, equipment to fetch
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`hospit-038`, draft</sub>

**Send for the next patient now, or wait until the room is nearly ready?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Send now / Send at a set trigger / Hold on the ward
- *It depends on:* finish time of the current case, travel time, holding space and staff, preparation still needed, patient comfort on a stretcher
- *AI:* ■ acts. Today: early research
- *Guidance to check:* Local policy
- <sub>`hospit-039`, draft</sub>

**Turn back, go on or call for help when a patient worsens in the corridor?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call the emergency team where you are / Go to the nearest critical care area / Return to the unit
- *It depends on:* breathing and pulse now, distance to each end, staff and oxygen with the patient, need for the test, nearest critical care area
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: interfacility and intrahospital transport
- <sub>`hospit-041`, draft</sub>

**Send the patient up at nursing shift change, or hold for the handover?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Send now with bedside handover / Hold for a set short time / Send with the sending nurse staying on
- *It depends on:* sickness, ward nurse free to receive, how crowded the sending unit is, drips or transfusion running, minutes until shift change
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Joint Commission: handoff communication
- <sub>`hospit-040`, draft</sub>

</details>

<details>
<summary><b>Night handover</b> (1)</summary>

**Which patients should the day team flag for the night team to check?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* See in person at a set time / Check one result only / No planned check
- *It depends on:* trend in vital signs, tests still due tonight, recent procedure or ICU stay, goals of care, nurse concern
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Joint Commission: handoff communication; AHRQ: I-PASS handoff
- <sub>`hospit-027`, draft</sub>

</details>

<details>
<summary><b>Night work</b> (1)</summary>

**Do this bedside procedure tonight, or leave it for the day team?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Do it now / Call in an expert tonight / Use a safe stopgap until morning
- *It depends on:* harm of waiting, operator skill on site, help available at night, bleeding risk, patient awake and consenting
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`hospit-028`, draft</sub>

</details>

<details>
<summary><b>Nurse staffing</b> (5)</summary>

**How many nurses does this ward need for the next shift?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Keep the planned number / Add a nurse / Release a nurse / Add an aide
- *It depends on:* patients expected, care needs of each, admissions and discharges due, skill mix, legal or contract ratio
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ANA: nurse staffing; AONL: nurse staffing
- <sub>`hospit-089`, draft</sub>

**Which ward gets the one float nurse?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Ward with the widest gap / Ward where the nurse is trained / Split the shift between two
- *It depends on:* patients per nurse now, sickest patients, float nurse's training, new or temporary staff on shift, admissions due
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ANA: nurse staffing; AONL: nurse staffing
- <sub>`hospit-090`, draft</sub>

**Which patients should each nurse take this shift?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Balance by workload / Keep the same nurse / Group by room / Match by special skill
- *It depends on:* care needs of each patient, nurse's skills, same nurse yesterday, rooms close together, infection or pregnancy limits
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ANA: nurse staffing
- <sub>`hospit-091`, draft</sub>

**Is this patient a safe assignment for a newly qualified or float nurse?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Assign / Assign with a named support nurse / Swap patients
- *It depends on:* device or drug skills needed, stability, nurse's signed-off skills, experienced nurse nearby, rest of the assignment
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ANA: nurse staffing; Joint Commission: staff competence
- <sub>`hospit-092`, draft</sub>

**Give this ICU patient their own nurse, or pair them with another patient?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* One nurse for one patient / Pair with a stable patient / Two nurses for one patient
- *It depends on:* devices and drips, frequency of changes, agitation, trips off the unit, second patient's needs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AACN: appropriate staffing
- <sub>`hospit-093`, draft</sub>

</details>

<details>
<summary><b>Nurse staffing gap</b> (3)</summary>

**Close beds, or keep them open with more patients per nurse, when staff call out?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Close beds / Stay open with helpers and aides / Move patients to another ward
- *It depends on:* patients per nurse that results, sickness of patients, legal ratio, patients waiting in emergency, staff on the way
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ANA: nurse staffing; AONL: nurse staffing
- <sub>`hospit-094`, draft</sub>

**Fill a shift gap with overtime, a float, an agency nurse or a manager?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Voluntary overtime / Float pool or agency nurse / Nurse manager takes patients / Spread patients or close beds until staffed
- *It depends on:* hours already worked, special skills needed, notice given, union or state overtime rules, length of the gap
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ANA: nurse fatigue and staffing
- <sub>`hospit-095`, draft</sub>

**Send a nurse home when the ward is quiet, or keep them?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Keep on the ward / Float to another ward / Send home on call
- *It depends on:* admissions expected, sickness of present patients, other wards short, contract rules, time needed to call back
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AONL: nurse staffing; ANA: nurse staffing
- <sub>`hospit-096`, draft</sub>

</details>

<details>
<summary><b>Operating room readiness</b> (3)</summary>

**Bring the patient in when an implant, blood or a key person is still missing?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Go ahead because the item is optional or replaceable / Hold in the preparation area / Swap with the next case / Postpone when an essential item has no confirmed time
- *It depends on:* item essential or optional, confirmed arrival time, patient already sedated, harm from delay, substitute available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Joint Commission: Universal Protocol; AORN: team communication
- <sub>`hospit-053`, draft</sub>

**Swap the order when the first patient of the day is not ready?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Wait a set time / Swap with the next case / Move the first case to another room
- *It depends on:* time needed to fix the delay, next patient fasted and seen, diabetes or child on the list, kit ready, same surgeon
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`hospit-054`, draft</sub>

**Place a patient with a resistant or airborne germ last, or keep their place on the list?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Keep the place with full cleaning / Move to the end / Use a special air room
- *It depends on:* spread route, urgency, special air room available, cleaning time between cases, staff masks and gowns
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AORN: transmission-based precautions; CDC: isolation precautions
- <sub>`hospit-055`, draft</sub>

</details>

<details>
<summary><b>Operating room time</b> (3)</summary>

**Release a surgeon's unused operating time to others now, or hold it?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Release now / Hold until a set day / Release half the block
- *It depends on:* days until the date, usual late bookings for that service, cases waiting elsewhere, staff already rostered, urgent cancer work
- *AI:* ■ acts. Today: early research
- *Guidance to check:* Local policy
- <sub>`hospit-050`, draft</sub>

**Which waiting patient fills an operating slot canceled at short notice?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Inpatient already ready / Urgent outpatient / Short case on standby
- *It depends on:* urgency, case length against the gap, pre-surgery checks complete, able to come and be fasted, kit and bed available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`hospit-051`, draft</sub>

**Begin the last planned case when it will run past staffed hours?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Start now / Move to an emergency room slot tonight / Rebook first for tomorrow
- *It depends on:* harm from delay, expected case length, evening team for recovery, fatigue of the team, times canceled before
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`hospit-052`, draft</sub>

</details>

<details>
<summary><b>Outpatient dialysis chairs</b> (1)</summary>

**Who gets the vacant dialysis chair at the preferred time?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Hospital patient waiting to leave / Patient keeping a job or caring for children / Patient with transport limits
- *It depends on:* hospital patient waiting only for a chair, job or school hours, transport times, hepatitis B status, nurse skill for the access
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`hospit-075`, draft</sub>

</details>

<details>
<summary><b>Outpatient endoscopy list</b> (1)</summary>

**Which outpatient fills an open endoscopy slot: alarm symptoms, positive stool test or routine check?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Alarm symptom referral / Positive stool test / Overdue polyp check
- *It depends on:* alarm symptoms, positive stool test date, past polyp findings, time overdue, ready with bowel cleansing
- *AI:* ● recommends. Today: early research
- *Guidance to check:* US Multi-Society Task Force: colorectal cancer screening; ASGE: open-access endoscopy
- <sub>`hospit-065`, draft</sub>

</details>

<details>
<summary><b>Pharmacy work list</b> (1)</summary>

**Which order should the pharmacist check first?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* First urgent dose / High-risk drug / Discharge prescription / Routine order
- *It depends on:* urgent or first dose, high-risk drug, kidney function, child or pregnancy, patient leaving soon
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASHP: pharmacist order review; ISMP: high-alert medicines
- <sub>`hospit-087`, draft</sub>

</details>

<details>
<summary><b>Pre-surgery clinic</b> (1)</summary>

**Who needs an in-person pre-surgery visit rather than a phone call?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* In-person visit / Phone or video visit / Online form with nurse review
- *It depends on:* operation size, heart and lung disease, blood thinners or diabetes drugs, walking ability, airway or past anesthetic problem
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASA: preanesthesia evaluation
- <sub>`hospit-057`, draft</sub>

</details>

<details>
<summary><b>Rapid response team</b> (1)</summary>

**Which call should the rapid response team go to first when two come at once?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Go to the sicker patient / Split the team / Send ICU or emergency staff to the second
- *It depends on:* airway or breathing threat, blood pressure, staff already there, distance, limits on treatment
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: recognizing and responding to ward deterioration; AHA: in-hospital resuscitation
- <sub>`hospit-084`, draft</sub>

</details>

<details>
<summary><b>Recovery room flow</b> (2)</summary>

**Hold the next operation, or go ahead, when the recovery room has no space?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Start since space will open in time / Hold the case / Recover in the operating room with anesthesia staff
- *It depends on:* next recovery space due, case length, urgency, nurse able to recover a patient in the operating room, ICU beds
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPAN: staffing and safe environment; ASA: postanesthetic care
- <sub>`hospit-063`, draft</sub>

**Which patient leaves first when the recovery room is full?**

- *When:* Monitor · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Most recovered to the ward / Day patient to the chair area / ICU patient when their bed opens
- *It depends on:* recovery score, bed or ride ready, monitoring still needed, next operating cases due, nurse needed for an escort
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPAN: phases of recovery care; ASA: postanesthetic care
- <sub>`hospit-062`, draft</sub>

</details>

<details>
<summary><b>Ride home</b> (1)</summary>

**Which ride home: family car, taxi, wheelchair van or stretcher ambulance?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Family car or taxi / Wheelchair van / Stretcher ambulance
- *It depends on:* can sit and transfer, oxygen or monitoring needed, steps at home, confusion or need for an escort, insurer rules
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: ambulance medical necessity
- <sub>`hospit-049`, draft</sub>

</details>

<details>
<summary><b>Scan appointments</b> (2)</summary>

**How long a slot should this MRI patient be given?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Standard slot / Long slot / Fast-protocol slot
- *It depends on:* body areas and contrast, sedation or fear, implants to check, can lie still, needs lifting or an interpreter
- *AI:* ■ acts. Today: early research
- *Guidance to check:* Local policy
- <sub>`hospit-070`, draft</sub>

**Which booked outpatients go ahead when a scanner breaks down?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Move to another machine today / Send to a partner site / Rebook with a dated slot
- *It depends on:* urgency of the question, treatment visit tied to the scan, travel already made, suitable on another machine, drug or tracer already given
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`hospit-071`, draft</sub>

</details>

<details>
<summary><b>Scan shortages</b> (1)</summary>

**Which scans still get contrast during a contrast shortage?**

- *When:* Choose treatment · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Give contrast / Scan without contrast / Use ultrasound or MRI / Delay
- *It depends on:* question needs contrast, other test possible, urgency, kidney function, smaller vial or weight-based use possible
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: contrast shortage
- <sub>`hospit-072`, draft</sub>

</details>

<details>
<summary><b>Surgery cancellations</b> (3)</summary>

**Is a last-minute cancellation likely enough to phone this patient again this week?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Nurse call now / Text reminder only / Bring in for an early check
- *It depends on:* missed past visits, tests not done, medicine stops needed, ride or language barriers, recent illness
- *AI:* ■ acts. Today: early research
- *Guidance to check:* Local policy
- <sub>`hospit-058`, draft</sub>

**Tell the patient now that today's operation may be canceled, or wait until it is certain?**

- *When:* Dose and deliver · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Tell now and give a decision time / Wait for one set update / Cancel now with a firm date
- *It depends on:* chance it still happens, hours fasted, time already waited, family travel, next date available
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`hospit-060`, draft</sub>

**Who makes sure a canceled procedure is booked again in time?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Scheduler with a dated worklist / Surgeon's office nurse / Referring team until rebooked
- *It depends on:* urgency, reason for cancellation, drugs stopped for the procedure, clinic or ward patient, date limit for harm
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`hospit-061`, draft</sub>

</details>

<details>
<summary><b>Surgery waiting list</b> (1)</summary>

**Take a patient off the surgery waiting list after no reply?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Keep and try another route / Ask the referring doctor / Remove with a letter and easy return
- *It depends on:* contact routes tried, urgency of the condition, language or housing barriers, treated elsewhere, referring doctor told
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`hospit-059`, draft</sub>

</details>

<details>
<summary><b>Therapist work list</b> (2)</summary>

**Which inpatients should the physical therapist see first today?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Discharge depends on it / Early rehabilitation benefit / Nurse-led walking instead
- *It depends on:* discharge waiting on the review, recent surgery or stroke, loss of walking in hospital, pain control ready, nurse-led walking possible
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`hospit-085`, draft</sub>

**Which breathing treatments can nurses or patients take over when respiratory therapists are short?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Therapist keeps it / Nurse gives it / Patient self-administers / Ask the prescriber to stop it
- *It depends on:* ventilator or new airway, treatment really needed, patient able to use an inhaler, oxygen trend, nurse training
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AARC: respiratory therapist workload and protocols
- <sub>`hospit-086`, draft</sub>

</details>

<details>
<summary><b>Tired clinician</b> (1)</summary>

**Let a doctor or nurse who worked through the night take the next case?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Hand over to a rested colleague / Delay the case / Go ahead with a second clinician / Rest then review
- *It depends on:* hours awake, risk and length of the case, replacement available, errors or sleepiness seen, legal hour limits
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: surgeon fatigue; Joint Commission: health care worker fatigue
- <sub>`hospit-097`, draft</sub>

</details>

<details>
<summary><b>Transfer back to the local hospital</b> (1)</summary>

**Is this patient ready to go back to the hospital that sent them?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Send back now / Keep until stable longer / Discharge from here instead
- *It depends on:* special treatment finished, care the local hospital can give, travel risk, family and patient wishes, bed and doctor accepted there
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`hospit-036`, draft</sub>

</details>

<details>
<summary><b>Tumor board list</b> (5)</summary>

**Does this new cancer need full tumor board talk, or does a standard pathway fit?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Full discussion / Standard pathway with a list check / Small specialist group
- *It depends on:* stage and rarity, several treatment types possible, unusual scan or pathology, patient frailty, trial open
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACS Commission on Cancer: multidisciplinary case conference
- <sub>`hospit-079`, draft</sub>

**Discuss at this week's tumor board, or wait for a missing scan or pathology result?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Discuss now with a provisional plan / Wait one meeting / Get a call between specialists
- *It depends on:* would the result change the plan, date expected, speed of the cancer, patient able to start meanwhile, days until the next meeting
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACS Commission on Cancer: multidisciplinary case conference
- <sub>`hospit-080`, draft</sub>

**Start cancer treatment before the tumor board meets, or wait?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start urgent treatment now / Call key specialists today / Wait for the meeting
- *It depends on:* airway, spinal cord or organ threat, tissue already obtained, days to the meeting, treatment hard to undo, patient's wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS Commission on Cancer: multidisciplinary case conference; ASCO: oncologic emergencies
- <sub>`hospit-081`, draft</sub>

**Who tells the patient and carries out each tumor board decision?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Presenting doctor / Cancer nurse navigator / Treating specialist named at the meeting
- *It depends on:* named doctor recorded, patient's next visit, referral needed, action overdue, patient still in hospital
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACS Commission on Cancer: multidisciplinary case conference
- <sub>`hospit-082`, draft</sub>

**Bring a case back to the tumor board when the agreed plan cannot be followed?**

- *When:* Hand over and follow up · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Bring back to the next meeting / Decide with one specialist and record it / Call an urgent group
- *It depends on:* reason for the change, size of the change, new results, patient refusal, time until treatment is due
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACS Commission on Cancer: multidisciplinary case conference
- <sub>`hospit-083`, draft</sub>

</details>

<details>
<summary><b>Ward heart monitoring</b> (2)</summary>

**Does this ward admission need continuous heart monitoring?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Monitor with a stop date / No monitor with routine checks / Move to a higher-care unit
- *It depends on:* reason for admission, rhythm or conduction problem, drugs that lengthen the QT interval, potassium and magnesium, stroke or faint of unclear cause
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AHA: hospital ECG monitoring
- *Documents:* [Update to Practice Standards for Electrocardiographic Monitoring in Hospital Settings: A…](https://doi.org/10.1161/cir.0000000000000527) (2017)
- <sub>`hospit-020`, draft</sub>

**Who gives up a heart monitor when every monitor is in use and a new patient needs one?**

- *When:* Monitor · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Remove from the lowest-risk patient / Place the new patient in step-down / Borrow or rent a monitor
- *It depends on:* original reason still present, hours without an event, risk of the new patient, step-down beds free, monitor needed for a drug
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: hospital ECG monitoring
- *Documents:* [Update to Practice Standards for Electrocardiographic Monitoring in Hospital Settings: A…](https://doi.org/10.1161/cir.0000000000000527) (2017)
- <sub>`hospit-021`, draft</sub>

</details>

## Documents behind this page

4 of 117 decisions name a document. When one of these changes, the decisions that use it need another look.

<details>
<summary>See all 2 documents</summary>

| Document | From | Decisions | How far AI read it |
| :--- | :--- | ---: | :--- |
| [ICU Admission, Discharge, and Triage Guidelines: A Framework to Enhance Clinical Operations, Development of Institutional Policies, and Further Research](https://doi.org/10.1097/CCM.0000000000001856) (2016) | SCCM | 2 | AI read the summary |
| [Update to Practice Standards for Electrocardiographic Monitoring in Hospital Settings: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000000527) (2017) | AHA | 2 | AI read the summary |

</details>
