# Infection prevention

[← Ambulance and prehospital care](ambulance-and-prehospital-care.md) · [All specialties](README.md) · [Clinic, records and messages →](clinic-records-and-messages.md)

[Existing tools and studies](https://abrahamnash.github.io/ai-cdss-toolkit/matches/)

**108 decisions across 31 clinical problems.** Open a problem to see its decisions, in order of care.

■ AI acts, a clinician checks samples: 4 · ● AI recommends, the clinician decides: 82 · ▲ AI informs, the clinician decides: 22

AI might help with 98 of these. The other 10 rest on human judgment.

> **Research only. No clinician has reviewed it. Never use it for patient care.** AI wrote it. Each decision says how far it has been checked.

<details>
<summary><b>Airborne infection rooms</b> (4)</summary>

**Who gets the only negative-pressure room when two patients may need it?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Room for the likelier spreader / Closed room with a portable filter and a mask for the other / Speed up tests to free the room / Transfer one patient to a hospital with a room
- *It depends on:* likelihood of tuberculosis or measles, cough strength, infection proven or suspected, treatment days so far, immune status of neighbors, test turnaround
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Tuberculosis infection control
- <sub>`infect-333`, draft</sub>

**Where to hold a patient who needs airborne isolation when no such room is free?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Masked in a closed room with a portable filter / Another unit with a suitable room / Transfer to another hospital
- *It depends on:* suspected disease, can the patient wear a mask, oxygen need, portable filter available, stability for transfer, nearby high-risk patients
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Environmental infection control; ASHRAE: Ventilation of health care facilities
- <sub>`infect-334`, draft</sub>

**Keep a patient in an airborne room when the pressure alarm keeps sounding?**

- *When:* Monitor · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Keep the door shut and have engineering check now / Move to another airborne room / Add a portable filter until repaired
- *It depends on:* true pressure reading, door or window open, repair time, suspected disease, spare room, portable filter
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASHRAE: Ventilation of health care facilities; CDC: Environmental infection control
- <sub>`infect-335`, draft</sub>

**How long to keep a room empty after a patient with an airborne infection leaves?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Wait the time set by air changes / Shorten the wait with a portable filter / Wait the longest time when airflow is unknown
- *It depends on:* air changes per hour, which infection, room size, portable filter in use, length of stay in the room, demand for the room
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Environmental infection control
- <sub>`infect-336`, draft</sub>

</details>

<details>
<summary><b>Antibiotic review rounds</b> (2)</summary>

**Release a restricted antibiotic overnight without expert approval?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Release a first dose and review by morning / Call the expert now / Offer another suitable drug
- *It depends on:* how sick the patient is, past resistant organism, other suitable drug, allergy, expert on call, culture results
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: Stewardship; CDC: Antibiotic stewardship
- <sub>`infect-422`, draft</sub>

**Which patients on antibiotics to review first on today's stewardship round?**

- *When:* Monitor · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Mismatch and bloodstream infections first / Broad drugs at day two or three first / Long courses first
- *It depends on:* drug and culture mismatch, days on treatment, broad or toxic drug, kidney function, diagnosis given, positive blood culture
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Antibiotic stewardship; IDSA: Stewardship
- <sub>`infect-421`, draft</sub>

</details>

<details>
<summary><b>Antiseptic baths</b> (1)</summary>

**Stop daily antiseptic baths when the skin becomes red or sore?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and use plain washing / Switch to another antiseptic / Keep going but skip sore areas
- *It depends on:* severity and spread, past allergy, central line in place, unit infection rate, other skin products, carrier of a resistant organism
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SHEA: Central line infection prevention; FDA: Chlorhexidine allergy warning
- <sub>`infect-380`, draft</sub>

</details>

<details>
<summary><b>C. difficile prevention</b> (1)</summary>

**Is this inpatient's risk of C. difficile high enough to change drugs now?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Stop or narrow the antibiotic / Stop an acid blocker with no clear reason / Keep treatment and watch for diarrhea
- *It depends on:* age, recent and current antibiotics, past C. difficile, acid-blocking drug, length of stay, cases on the unit
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* SHEA: C. difficile prevention; IDSA: C. difficile infection
- *Documents:* [Strategies to prevent Clostridioides difficile infections in acute-care hospitals: 2022 Update](https://doi.org/10.1017/ice.2023.18) (2023)
- <sub>`infect-432`, draft</sub>

</details>

<details>
<summary><b>Central line infection prevention</b> (6)</summary>

**Draw blood cultures from the line, an arm vein or both?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Arm vein only / Line and arm vein together / Two arm vein sites
- *It depends on:* line infection suspected, line type and age, difficult veins, clotting risk, past contaminated cultures, child or adult
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: Catheter-related infection; CLSI: Blood cultures
- <sub>`infect-379`, draft</sub>

**Stop a central line insertion when someone sees the sterile steps broken?**

- *When:* Dose and deliver · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Stop and restart with new sterile kit / Replace the touched item and go on / Finish because of danger and plan early replacement
- *It depends on:* what was touched, needle or wire already in, urgency, spare kit, patient stability, who noticed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SHEA: Central line infection prevention
- *Documents:* [Strategies to prevent central line-associated bloodstream infections in acute-care hospitals:…](https://doi.org/10.1017/ice.2022.87) (2022)
- <sub>`infect-374`, draft</sub>

**Let ward staff use a dialysis catheter for blood tests or drugs?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Use another vein / Call the dialysis nurse to access it / Use it in an emergency only
- *It depends on:* emergency, other vein access, trained dialysis nurse nearby, catheter type, clotting lock in the line, infection history
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: Dialysis safety; NKF: Vascular access
- <sub>`infect-378`, draft</sub>

**Replace a central line that was placed in an emergency without full sterile steps?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Replace at a new site soon / Remove and use an arm vein / Keep while unstable and review daily
- *It depends on:* time since insertion, which steps were missed, still needed, bleeding risk, other vein options, signs of infection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Vascular catheter infections
- <sub>`infect-375`, draft</sub>

**Change this line dressing now, or leave it until the due date?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Change now / Leave until the due date and check each shift / Change to a different dressing type
- *It depends on:* edges lifting, damp or bloody, dressing type, skin soreness, days since last change, infant or fragile skin
- *AI:* ● recommends. Today: early research
- *Guidance to check:* INS: Infusion therapy; SHEA: Central line infection prevention
- *Documents:* [Strategies to prevent central line-associated bloodstream infections in acute-care hospitals:…](https://doi.org/10.1017/ice.2022.87) (2022)
- <sub>`infect-376`, draft</sub>

**Change the infusion tubing today, or leave it running?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Change now / Leave to the set interval / Change only the add-on parts
- *It depends on:* type of fluid such as blood or fat, hours in use, disconnections, contamination seen, continuous or on and off, line type
- *AI:* ● recommends. Today: early research
- *Guidance to check:* INS: Infusion therapy; CDC: Vascular catheter infections
- <sub>`infect-377`, draft</sub>

</details>

<details>
<summary><b>Cleaning patient rooms</b> (3)</summary>

**Let a child in isolation use the hospital playroom?**

- *When:* Monitor · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Bring toys to the room / Private session, then clean / Join others once cleared
- *It depends on:* how the infection spreads, symptoms, can the child keep a mask on, others booked, toy cleaning, days in isolation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Isolation precautions; AAP: Infection prevention in pediatrics
- <sub>`infect-404`, draft</sub>

**Switch the ward to a spore-killing cleaner for all rooms, or only some?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* All rooms for now / Only rooms of patients with C. difficile / Keep the product and fix cleaning technique
- *It depends on:* C. difficile rate, current outbreak, cleaning audit results, damage to surfaces, staff breathing symptoms, room turnover
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SHEA: C. difficile prevention; CDC: Environmental infection control
- *Documents:* [Strategies to prevent Clostridioides difficile infections in acute-care hospitals: 2022 Update](https://doi.org/10.1017/ice.2023.18) (2023)
- <sub>`infect-402`, draft</sub>

**Add ultraviolet light or vapor treatment after cleaning this room?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Standard cleaning only / Add the machine step / Clean again by hand and check
- *It depends on:* organism of last patient, next patient's risk, outbreak, time available, machine free, manual cleaning checked
- *AI:* ■ acts. Today: early research
- *Guidance to check:* CDC: Environmental infection control
- <sub>`infect-403`, draft</sub>

</details>

<details>
<summary><b>Clinic infection control</b> (5)</summary>

**Where to see a caller who has fever, rash and a recent measles contact?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Assess in the car or by a side door / Last visit of the day in a closed room / Hospital warned ahead / Video visit first
- *It depends on:* how sick, rash timing, airborne room in the clinic, weak-immunity patients on site, home test possible, transport
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Measles infection control; AAP: Office infection prevention
- <sub>`infect-423`, draft</sub>

**Move a coughing patient straight to a room, or wait masked in the waiting room?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Room at once / Mask and a seat apart / Wait outside and call in
- *It depends on:* rooms free, can wear a mask, fever or rash, weak-immunity patients waiting, local virus levels, breathing trouble
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Outpatient infection control
- <sub>`infect-424`, draft</sub>

**Where to dialyze a clinic patient who has flu or COVID-19?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Corner or separate station, masked / Last shift with others infected / Hospital dialysis
- *It depends on:* symptoms and oxygen, isolation station free, other infected patients, staff cover, transport, potassium and fluid state
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Dialysis infection control; CMS: Dialysis facility rules
- <sub>`infect-425`, draft</sub>

**Keep treating dental patients after the office sterilizer fails its weekly spore test?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Stop that sterilizer and use a spare / Use single-use kit and outside sterilizing / Cancel visits until it passes
- *It depends on:* repeat test result, cause found, spare sterilizer, instruments used since last pass, single-use stock, mechanical readings
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Dental infection control; ADA: Sterilizer monitoring
- <sub>`infect-426`, draft</sub>

**See a home patient with a resistant organism last on today's visits?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Last visit / Clinical order with gown and clean bag steps / Separate nurse
- *It depends on:* urgency of care, timed drugs, wound drainage, next patient's immunity, travel distance, equipment left in the home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Home care infection control
- <sub>`infect-427`, draft</sub>

</details>

<details>
<summary><b>Cohorting and roommates</b> (4)</summary>

**Move a patient whose roommate has just tested positive for flu or COVID-19?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Move to a private room, test and watch / Stay put alone once the roommate moves, and test / Consider preventive antiviral medicine for high risk / Share only with others equally exposed
- *It depends on:* time shared, symptoms now, vaccine and immune status, distance and airflow, private rooms free, due for discharge
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Respiratory virus infection control
- <sub>`infect-339`, draft</sub>

**Put two patients with the same organism in one room?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Share a room with separate equipment / Keep private rooms / Share only after lab results match
- *It depends on:* same organism and resistance type, other infections, draining wounds or diarrhea, immune status, lines and devices, private rooms free
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Isolation precautions
- <sub>`infect-338`, draft</sub>

**Place babies with bronchiolitis together before all the virus tests are back?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Private rooms until tested / Group by symptoms with separate equipment / Group only after matching results
- *It depends on:* test results known, age and prematurity, immune problems, bed pressure, space between cots, staffing
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Isolation precautions; AAP: Bronchiolitis
- <sub>`infect-340`, draft</sub>

**Let one nurse care for both an isolated patient and one with very weak immunity?**

- *When:* Choose treatment · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Separate nurses / One nurse with the weak-immunity patient seen first / Swap one patient with another unit
- *It depends on:* how the infection spreads, depth of immune suppression, staff on shift, immunity of the nurse, closeness of rooms, care load
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Isolation precautions
- <sub>`infect-341`, draft</sub>

</details>

<details>
<summary><b>Exposed patients</b> (6)</summary>

**Test the milk donor and baby after a baby is fed another mother's milk?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Check the donor's records and reassure / Test the donor with consent / Test donor and baby after expert advice
- *It depends on:* donor's recent blood tests, medicines and substances, amount taken, mothers' wishes, baby's age and health, time since the feed
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CDC: Breast milk mix-up; AAP: Breastfeeding
- <sub>`infect-362`, draft</sub>

**Count this roommate as a true contact after tuberculosis is found on the ward?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Test now and again later / Test only if weak immunity or long contact / No testing, record the decision
- *It depends on:* hours shared, how infectious the patient was, room airflow, masks worn, immune status, past tuberculosis test
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Tuberculosis contact investigation
- <sub>`infect-358`, draft</sub>

**Which exposed patients to call first when preventive treatment has a short window?**

- *When:* Monitor · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Call those at highest risk and nearest the deadline first / Call everyone at once with extra staff / Message all, then phone the high-risk group
- *It depends on:* hours since exposure, immunity on record, pregnancy, immune suppression, infant age, closeness of contact
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Measles exposure; CDC: Chickenpox exposure
- <sub>`infect-357`, draft</sub>

**When to isolate an inpatient without immunity who was exposed to chickenpox or measles?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Isolate for the full risk window / Discharge before the window opens / Test immunity first within the safe days
- *It depends on:* day of first exposure, blood immunity test, immune globulin given, which disease, discharge date, airborne room free
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Chickenpox exposure; CDC: Measles exposure
- <sub>`infect-360`, draft</sub>

**Who tells patients who went home before the infection exposure was found?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Hospital team phones each patient / Primary care told with a clear deadline / Health department traces those not reached
- *It depends on:* contact details, treatment window, risk level, language, primary care known, health department role
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* CDC: Outbreak response; Local policy
- <sub>`infect-359`, draft</sub>

**Who tells the next facility when a resistant organism result arrives after transfer?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Infection prevention phones the facility / The ordering team calls and sends the result / Automatic alert with a call to confirm
- *It depends on:* organism, time since transfer, facility type, ambulance exposed, who ordered the test, health department reporting
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Transfer between facilities
- <sub>`infect-361`, draft</sub>

</details>

<details>
<summary><b>Hand hygiene</b> (1)</summary>

**Soap and water, or alcohol rub, for staff leaving this patient's room?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Alcohol rub / Soap and water / Soap and water, then alcohol rub
- *It depends on:* visible soil, C. difficile or norovirus, outbreak, sink nearby, cracked hands, gloves worn
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Hand hygiene; SHEA: C. difficile prevention
- *Documents:* [Strategies to prevent Clostridioides difficile infections in acute-care hospitals: 2022 Update](https://doi.org/10.1017/ice.2023.18) (2023)
- <sub>`infect-420`, draft</sub>

</details>

<details>
<summary><b>Hospital outbreak</b> (6)</summary>

**What to do when bed bugs are found on a patient in emergency or on a ward?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bag belongings and change clothes / Move to a private room and call pest control / Treat as isolated and search nearby beds
- *It depends on:* live bugs or only bites, belongings, wheelchair or bedding affected, stay expected, shared room, housing
- *AI:* ● recommends. Today: early research
- *Guidance to check:* EPA: Bed bugs; CDC: Bed bugs
- <sub>`infect-419`, draft</sub>

**Send isolates for genome sequencing to show whether patients infected each other?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Send all isolates / Send only the suspicious ones / Act now without sequencing
- *It depends on:* number of cases, shared ward or staff, common local strain, samples saved, turnaround, would it change action
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Healthcare outbreak investigation
- <sub>`infect-414`, draft</sub>

**What first when three ICU patients grow the same unusual germ in a week?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Isolate patients and review care practices / Pull a suspect product or device / Swab the unit and surroundings / Check for a lab error
- *It depends on:* organism, shared equipment or procedures, shared staff, water or drug link, sterile site or carriage, lab contamination
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Healthcare outbreak investigation
- <sub>`infect-415`, draft</sub>

**Open the hospital incident command for this infection cluster?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Open it now / Small outbreak team with daily review / Unit-level action only
- *It depends on:* number and speed of new cases, severity, units affected, staff ill, supply needs, media or public interest
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SHEA: Outbreak response; CDC: Healthcare outbreak investigation
- <sub>`infect-416`, draft</sub>

**Keep the same staff on the outbreak unit only, or let them float?**

- *When:* Monitor · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Fixed staff for the unit / Float after a break and change of clothes / Float only to other affected units
- *It depends on:* staff numbers, how the infection spreads, staff immunity, days since last case, fatigue, needs elsewhere
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Norovirus in health care
- <sub>`infect-417`, draft</sub>

**Reopen beds on a ward that was closed for a stomach bug?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Reopen all / Reopen clean bays only / Stay closed and review tomorrow
- *It depends on:* hours since last vomiting or diarrhea, deep clean done, staff well, patients still ill, bed pressure, room layout
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Norovirus in health care
- <sub>`infect-418`, draft</sub>

</details>

<details>
<summary><b>Infection surveillance</b> (4)</summary>

**Which new lab alerts should the infection preventionist act on first today?**

- *When:* Monitor · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Patients not yet isolated first / Possible clusters first / Reportable diseases with a deadline first
- *It depends on:* organism, current isolation status, roommates, ward type, links to other cases, legal reporting deadline
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APIC: Surveillance
- <sub>`infect-412`, draft</sub>

**Does this positive blood culture count as a reportable central line infection?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Count it / Assign it to another source / Send for second review
- *It depends on:* line days, date of culture, organism, another infection site, symptoms, national definition
- *AI:* ■ acts. Today: early research
- *Guidance to check:* CDC: NHSN definitions; CMS: Hospital infection reporting
- <sub>`infect-410`, draft</sub>

**Which surgery patients' charts to check first for a wound infection after discharge?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Charts with several warning signs first / Every chart for high-risk operations / Random sample plus flagged charts
- *It depends on:* readmission, new antibiotics, wound culture, emergency visit, imaging or drain, operation type
- *AI:* ■ acts. Today: validated tools
- *Guidance to check:* CDC: NHSN surgical site infection
- <sub>`infect-411`, draft</sub>

**Phone in this suspected disease tonight, or send the report tomorrow?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Phone now / Report online next working day / Confirm by test, then report
- *It depends on:* disease on the immediate list, strength of suspicion, food handler or school contact, others exposed, treatment window, state rule
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Notifiable diseases
- <sub>`infect-413`, draft</sub>

</details>

<details>
<summary><b>Injection safety</b> (1)</summary>

**Split one vial between several patients during a drug shortage?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Pharmacy repacks under sterile rules / Use another drug / Keep one vial per patient and ration
- *It depends on:* vial labeled single or multiple use, pharmacy clean room available, stock left, other drugs, storage time, preservative
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: Injection safety; ISMP: Vial sharing
- <sub>`infect-401`, draft</sub>

</details>

<details>
<summary><b>Isolation precautions</b> (5)</summary>

**Which isolation type for a new patient with cough and fever but no diagnosis yet?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Droplet and contact precautions / Airborne isolation with respirators / Mask the patient with standard precautions until seen
- *It depends on:* symptoms, rash, travel and sick contacts, immune status, local virus activity, planned airway procedures
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Isolation precautions
- <sub>`infect-327`, draft</sub>

**Put an adult with cough and a lung shadow in airborne isolation for possible tuberculosis?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Airborne isolation now / Mask and side room while a senior reviews / Standard room with no tuberculosis work-up
- *It depends on:* chest X-ray pattern, birthplace or travel, past tuberculosis or exposure, HIV or immune suppression, weight loss and night sweats, another clear cause
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* CDC: Tuberculosis infection control
- <sub>`infect-328`, draft</sub>

**Move a patient with new diarrhea to a private toilet before the stool test returns?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Private room and contact precautions now / Own commode and contact precautions in the shared room / Usual care while laxatives are stopped
- *It depends on:* number of loose stools, recent antibiotics, laxative use, continence, past C. difficile, others ill on the unit
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SHEA: C. difficile prevention; CDC: Isolation precautions
- *Documents:* [Strategies to prevent Clostridioides difficile infections in acute-care hospitals: 2022 Update](https://doi.org/10.1017/ice.2023.18) (2023)
- <sub>`infect-330`, draft</sub>

**Use airborne isolation, or cover the rash, for an inpatient with shingles?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Airborne and contact isolation / Cover the rash with standard precautions / Airborne isolation until spread is ruled out
- *It depends on:* rash in one area or spread widely, immune suppression, can the rash be covered, lung symptoms, immunity of roommates and staff
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Shingles infection control
- <sub>`infect-331`, draft</sub>

**End airborne isolation for suspected tuberculosis once the first sputum tests are negative?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* End isolation / Keep isolated and send more samples / Keep isolated and arrange an airway scope sample
- *It depends on:* number and quality of samples, gene test result, chest imaging, another proven diagnosis, remaining suspicion, immune status
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Tuberculosis infection control; ATS: Tuberculosis diagnosis
- <sub>`infect-329`, draft</sub>

</details>

<details>
<summary><b>Life in isolation</b> (3)</summary>

**Let an isolated patient go off the unit for a scan or surgery today?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Go now with precautions and a warning call / Do it at the bedside / Book the last slot of the day / Wait until isolation ends
- *It depends on:* urgency, how the infection spreads, can the patient wear a mask, can it be done at the bedside, receiving area ready, days left in isolation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Isolation precautions; AORN: Transmission-based precautions
- <sub>`infect-337`, draft</sub>

**Ease the rules for a patient who is low or confused from being isolated?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Keep the rules and add visits, calls and walks / Ease some rules after infection control review / Move to a more visible isolation room
- *It depends on:* mood and confusion, infection and days left, falls risk, family able to visit, risk to others, private space for walks
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CDC: Isolation precautions
- <sub>`infect-348`, draft</sub>

**What to do when an isolated patient keeps leaving the room without a mask?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Talk, explain and meet the unmet need / Agree supervised trips outside / Involve ethics, security or the health department
- *It depends on:* how the infection spreads, ability to understand, reasons such as smoking or hunger, people at risk nearby, legal powers, days left
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CDC: Isolation precautions; Local policy
- <sub>`infect-349`, draft</sub>

</details>

<details>
<summary><b>Masks, gowns and respirators</b> (3)</summary>

**Let a worker who failed the respirator fit test enter an airborne room?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Test another model now / Use a powered hood / Send another fitted worker
- *It depends on:* other models to try, beard or face shape, powered hood available, other fitted staff, urgency of care, suspected disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* OSHA: Respiratory protection
- <sub>`infect-350`, draft</sub>

**Wear a respirator for suction or intubation when the patient's infection status is unknown?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Respirator and eye cover / Surgical mask and eye cover / Rapid test first if it can wait
- *It depends on:* symptoms, local virus levels, type of procedure, room airflow, test available in time, emergency or planned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Respiratory virus infection control; SHEA: Anesthesia work area
- <sub>`infect-351`, draft</sub>

**Which way to stretch respirator stock during a shortage?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Move to reusable respirators / Extend wear between patients / Limit use to the riskiest tasks
- *It depends on:* days of stock left, expected cases, reusable masks on hand, procedures planned, official shortage guidance, staff fit tests
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: Respirator supply; OSHA: Respiratory protection
- <sub>`infect-352`, draft</sub>

</details>

<details>
<summary><b>Nursing home infection control</b> (4)</summary>

**Pause group meals after two residents start vomiting on the same day?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Pause on the affected unit / Pause everywhere / Keep meals and watch closely
- *It depends on:* same unit or meal, staff ill, timing, food link, test results, residents' eating and mood
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Norovirus in health care
- <sub>`infect-431`, draft</sub>

**Does this resident need gowns and gloves for close care, even without infection?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Gown and gloves for close care / Standard precautions / Full contact isolation
- *It depends on:* wound, catheter or feeding tube, known resistant organism, type of care, local spread, resident's home-like life
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Enhanced barrier precautions; CMS: Nursing home rules
- <sub>`infect-429`, draft</sub>

**Let an isolated nursing home resident join meals or activities?**

- *When:* Monitor · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Join with hands cleaned and wounds covered / Small separate group / Stay in the room with one-to-one visits
- *It depends on:* how the infection spreads, wound covered, continence, can clean hands, mood and loneliness, outbreak under way
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Nursing home infection control
- <sub>`infect-430`, draft</sub>

**Accept a new nursing home resident who carries a resistant organism?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Accept with the right precautions / Accept once a suitable room is free / Ask the hospital and health department for help first
- *It depends on:* organism, private room free, wounds or diarrhea, staff training, roommate risk, current outbreak
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Nursing home infection control; CMS: Nursing home rules
- <sub>`infect-428`, draft</sub>

</details>

<details>
<summary><b>Operating room air and setup</b> (1)</summary>

**Go ahead with surgery when the room's humidity, temperature or airflow is out of range?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Move to another room / Go ahead after a risk review / Postpone until fixed
- *It depends on:* how far and how long out of range, implant or open surgery, sterile packs affected, repair time, other rooms free, urgency
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AORN: Surgical environment; ASHRAE: Ventilation of health care facilities
- <sub>`infect-390`, draft</sub>

</details>

<details>
<summary><b>Pandemic and dangerous infections</b> (2)</summary>

**Transfer a patient with suspected Ebola to a special center, or stay for testing?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stay isolated for testing / Transfer to an assessment hospital / Transfer to a treatment center
- *It depends on:* stability, chance of disease, test turnaround, trained staff on site, transport team, health department advice
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CDC: Viral hemorrhagic fever hospitals; ASPR: Special pathogens
- <sub>`infect-433`, draft</sub>

**Keep a newborn in the room when the mother has flu or COVID-19?**

- *When:* Dose and deliver · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Room together with a mask and clean hands / Room together with distance and a helper / Separate for a short time
- *It depends on:* how sick the mother is, baby's age and health, mother's wishes, mask and distance possible, feeding plan, helper well
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: Newborns and respiratory viruses; CDC: Flu around birth
- <sub>`infect-434`, draft</sub>

</details>

<details>
<summary><b>Private room shortage</b> (1)</summary>

**Who gets the last private room when several patients need isolation?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Give it to the patient most likely to spread infection / Group patients with the same organism to free a room / Move a low-risk patient out of a private room
- *It depends on:* organism and how it spreads, diarrhea or draining wounds, can the patient follow hygiene steps, roommate risk, expected length of stay, other needs such as dying
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Isolation precautions
- <sub>`infect-332`, draft</sub>

</details>

<details>
<summary><b>Resistant organism flags</b> (6)</summary>

**Isolate on arrival a patient whose record shows an old resistant organism?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Isolate now / Swab and isolate until results return / Standard precautions only
- *It depends on:* which organism, time since last positive, antibiotics since then, wounds or devices, past negative swabs, unit type
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SHEA: Contact precautions; CDC: Resistant organism control
- <sub>`infect-342`, draft</sub>

**Isolate a patient transferred from a hospital abroad while the swabs are pending?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Isolate until swabs return / Swab without isolation / Isolate only if wounds, devices or diarrhea
- *It depends on:* country and ward of past stay, length of stay there, procedures or dialysis, wounds and devices, known outbreak, private rooms free
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Resistant organism containment
- <sub>`infect-345`, draft</sub>

**Remove an old resistant-organism flag from the record?**

- *When:* Monitor · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Remove the flag / Swab again first / Keep the flag and review later
- *It depends on:* organism, time since last positive, number of negative swabs, recent antibiotics, open wounds or devices, readmission pattern
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SHEA: Contact precautions
- *Documents:* [Duration of Contact Precautions for Acute-Care Settings](https://doi.org/10.1017/ice.2017.245) (2018)
- <sub>`infect-343`, draft</sub>

**Stop gown and glove rules for all stable MRSA carriers, or keep them?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Keep them for every carrier / Keep them only for high-risk units or wounds / Stop them and track infections
- *It depends on:* hospital infection rate, outbreak under way, hand hygiene level, antiseptic bathing in use, unit type, draining wounds
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SHEA: MRSA prevention
- *Documents:* [SHEA/IDSA/APIC Practice Recommendation: Strategies to prevent methicillin-resistant…](https://doi.org/10.1017/ice.2023.102) (2023)
- <sub>`infect-344`, draft</sub>

**Stop weekly unit-wide swabs after a cluster of resistant organisms?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop now / Do another round or two / Swab only new admissions and contacts
- *It depends on:* rounds with no new case, positive patients still on the unit, hand hygiene and cleaning audits, lab load, organism
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Resistant organism containment
- *Documents:* [Interim Guidance for a Public Health Response to Contain Novel or Targeted Multidrug-resistant…](https://www.cdc.gov/hai/containment/guidelines.html) (2022)
- <sub>`infect-347`, draft</sub>

**Call the health department about a single rare resistant organism result?**

- *When:* Hand over and follow up · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call today / Report by the routine route / Confirm the result first, with isolation in place
- *It depends on:* organism and resistance gene, already known locally, state reporting rule, recent transfers, roommates exposed, lab confirmation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Resistant organism containment
- *Documents:* [Interim Guidance for a Public Health Response to Contain Novel or Targeted Multidrug-resistant…](https://www.cdc.gov/hai/containment/guidelines.html) (2022)
- <sub>`infect-346`, draft</sub>

</details>

<details>
<summary><b>Scope cleaning</b> (4)</summary>

**Use a flexible scope that has been stored past the unit's time limit?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Reprocess first / Use another scope / Use after a documented risk review if policy allows
- *It depends on:* days stored, drying and cabinet type, scope type, packaging intact, records, another scope ready
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Multisociety: Endoscope reprocessing; AORN: Flexible endoscopes
- *Documents:* [Multisociety guideline on reprocessing flexible GI endoscopes and accessories](https://doi.org/10.1016/j.gie.2020.09.048) (2021)
- <sub>`infect-397`, draft</sub>

**What first when a used scope sat for hours before cleaning began?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Extended soak then full cleaning / Full cleaning as usual / Pull from use and call the maker
- *It depends on:* hours since use, pre-cleaned at the bedside, scope type, maker's instructions, visible dried soil, next case time
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Multisociety: Endoscope reprocessing; AORN: Flexible endoscopes
- *Documents:* [Multisociety guideline on reprocessing flexible GI endoscopes and accessories](https://doi.org/10.1016/j.gie.2020.09.048) (2021)
- <sub>`infect-398`, draft</sub>

**Which level of disinfection for an ultrasound probe after this exam?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Wipe with low-level disinfectant / High-level disinfection / Sterilize, or use a sterile cover after high-level disinfection
- *It depends on:* skin, mucosa or sterile tissue touched, cover used or torn, blood present, probe maker's advice, infection of the patient
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AIUM: Ultrasound probe cleaning; CDC: Disinfection and sterilization
- <sub>`infect-400`, draft</sub>

**Clean again, culture or send for repair when a scope fails its inspection?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Clean and test again / Hold back and culture / Send for repair
- *It depends on:* type of failure, damage seen inside, repeat result, scope type, links to patient infections, spare scopes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Multisociety: Endoscope reprocessing; FDA: Duodenoscope safety
- *Documents:* [Multisociety guideline on reprocessing flexible GI endoscopes and accessories](https://doi.org/10.1016/j.gie.2020.09.048) (2021)
- <sub>`infect-399`, draft</sub>

</details>

<details>
<summary><b>Staff blood exposure</b> (4)</summary>

**Recheck or revaccinate a worker whose hepatitis B antibody level is low?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* One extra dose, then retest / Full second vaccine series / Test for past infection first
- *It depends on:* past vaccine doses, time since last dose, job exposure, earlier antibody level, immune status, recent exposure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Hepatitis B in health workers
- <sub>`infect-366`, draft</sub>

**Does this splash or scratch count as a blood exposure that needs follow-up?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Full exposure work-up / Wash and record only / Call the expert exposure line
- *It depends on:* which fluid, visible blood, broken skin or eye contact, depth of injury, device used, known source infection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Blood exposure in health workers; OSHA: Bloodborne pathogens
- <sub>`infect-363`, draft</sub>

**Send a worker with a needlestick at 3 a.m. to emergency, or call a hotline first?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency department now / On-call clinician with starter drugs on site / Occupational health if open now
- *It depends on:* time since injury, source HIV risk, occupational health open, starter drugs on the unit, pregnancy, distance to care
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: Blood exposure in health workers; OSHA: Bloodborne pathogens
- <sub>`infect-364`, draft</sub>

**What next when an exposed worker misses the follow-up blood tests?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Send another private reminder / Phone and offer a test on shift / Close after documented tries if the source was negative
- *It depends on:* source results, days overdue, test due, symptoms, worker's reasons, agency or student status
- *AI:* ■ acts. Today: early research
- *Guidance to check:* CDC: Blood exposure in health workers
- <sub>`infect-365`, draft</sub>

</details>

<details>
<summary><b>Staff illness and return</b> (5)</summary>

**Send home a nurse who vomits once in the middle of a shift?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Send home now / Move to work without patients while cover comes / Stay after review when a harmless cause is clear
- *It depends on:* likely cause such as pregnancy, others ill on the unit, diarrhea or fever, food handling, cover available, patient group
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Norovirus in health care
- <sub>`infect-368`, draft</sub>

**Let a worker with a draining finger sore or hand rash care for patients?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Work with it covered / Work away from patients / Off work until healed or cleared
- *It depends on:* can it be fully covered, hand washing possible, job such as surgery, culture result, links to patient infections, treatment started
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Infection control in health workers
- <sub>`infect-369`, draft</sub>

**Move a worker with shingles or a cold sore away from certain patients?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Work with the rash covered / Swap to lower-risk patients / Off work until crusted
- *It depends on:* rash site and cover, newborn or weak-immunity patients, blister stage, mask use, spread beyond one area, staff cover
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Infection control in health workers
- <sub>`infect-370`, draft</sub>

**Bring infected staff back early when a unit cannot be safely staffed?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Close beds or move patients first / Return masked to infected patients only / Use agency or shared staff
- *It depends on:* staffing gap, symptoms, days since onset, patient risk, other options tried, crisis rules in force
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CDC: Staffing shortages; State crisis standards
- <sub>`infect-371`, draft</sub>

**When can a nurse with flu or COVID-19 return to patient care?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Return once time and symptom rules are met / Return to lower-risk work, masked / Stay off longer
- *It depends on:* days since onset, fever free without drugs, symptom trend, test results, weak-immunity patients on the unit, mask use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Infection control in health workers
- <sub>`infect-367`, draft</sub>

</details>

<details>
<summary><b>Staff vaccines and tuberculosis tests</b> (2)</summary>

**Grant a worker's request to skip a required flu vaccine?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Grant with other protection / Refer for allergy review / Decline with an appeal route
- *It depends on:* reason given, past severe reaction, state law, patient group served, other protection available, deadline
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CDC: Flu vaccination of health workers; EEOC: Workplace accommodation
- <sub>`infect-372`, draft</sub>

**Repeat a positive tuberculosis blood test in a low-risk new worker?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat the test first / Chest X-ray and treatment referral now / Accept as positive with no repeat
- *It depends on:* risk factors, symptoms, how strongly positive, past tests, chest X-ray, test type
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Tuberculosis screening of health workers
- *Documents:* [Tuberculosis Screening, Testing, and Treatment of U.S. Health Care Personnel: Recommendations…](https://doi.org/10.15585/mmwr.mm6819a3) (2019)
- <sub>`infect-373`, draft</sub>

</details>

<details>
<summary><b>Sterile instruments</b> (6)</summary>

**Quick-sterilize a dropped instrument, or open another set?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Open another sterile set / Clean and quick-sterilize that one item / Borrow or use another suitable instrument
- *It depends on:* another sterile one in stock, needed right now, implant or not, maker's instructions, time under anesthesia, cleaning possible
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AORN: Sterilization; AAMI: Steam sterilization
- <sub>`infect-391`, draft</sub>

**Release an implant before the sterilizer's biological test has finished?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Wait for the result / Use another released implant / Release for a documented emergency and track the result
- *It depends on:* true emergency, other implant in stock, chemical test result, rapid test time left, load records, surgeon informed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AORN: Sterilization; AAMI: Steam sterilization
- <sub>`infect-392`, draft</sub>

**Use a borrowed instrument set that arrived only hours before surgery?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Process it fully and start later / Use the hospital's own set / Postpone the case
- *It depends on:* time needed to clean and sterilize, maker's instructions on hand, set weight and count, urgency, hospital's own set, staff trained
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAMI: Steam sterilization; AORN: Instrument care
- <sub>`infect-394`, draft</sub>

**Destroy, hold or reprocess instruments used on a patient who may have prion disease?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hold apart until the diagnosis is clear / Special prion processing / Destroy them
- *It depends on:* chance of prion disease, tissue touched, can they withstand special processing, test results due, single-use option, tracking records
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: Prion disease infection control
- *Documents:* [Infection Control for CJD](https://www.cdc.gov/creutzfeldt-jakob/hcp/infection-control/index.html)
- <sub>`infect-395`, draft</sub>

**Recall one load, or every load since the last good test, after a sterilizer test fails?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Recall all loads since the last pass / Recall only the failed load / Stop the machine and repeat the test, holding all trays
- *It depends on:* type of test failed, operator or machine fault, repeat test result, implants in the loads, trays already used, time since last pass
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAMI: Steam sterilization; CDC: Disinfection and sterilization
- <sub>`infect-393`, draft</sub>

**Tell past patients after scopes or instruments were not properly disinfected?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Tell all and offer tests / Risk review first with a set deadline / Tell only those with a real risk
- *It depends on:* which step failed, number treated, real chance of infection, time since, tests and treatment available, health department advice
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CDC: Patient notification; Joint Commission: Disclosure
- <sub>`infect-396`, draft</sub>

</details>

<details>
<summary><b>Surgical wound infection prevention</b> (4)</summary>

**Which surgery patients to swab and clear of nasal staph before the operation?**

- *When:* Prevent and screen · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Swab and treat carriers / Treat everyone in this surgery group / No swab for low-risk surgery
- *It depends on:* type of surgery, implant planned, days until surgery, past MRSA, hospital infection rate, can the patient do home washes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SHEA: Surgical site infection prevention; ASHP: Surgical antibiotics
- *Documents:* [Strategies to prevent surgical site infections in acute-care hospitals: 2022 Update](https://doi.org/10.1017/ice.2023.67) (2023)
- <sub>`infect-386`, draft</sub>

**Go ahead with a planned implant operation when the patient has an infection elsewhere?**

- *When:* Risk and prognosis · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Go ahead / Treat and rebook / Delay for a specialist opinion
- *It depends on:* site and severity, treated and for how long, implant type, harm from waiting, skin at the surgical site, fever or blood tests
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOS: Joint infection prevention; CDC: Surgical site infection prevention
- <sub>`infect-387`, draft</sub>

**Hold the first cut until the preventive antibiotic has gone in?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Hold the cut until it is in / Cut now and give it at once / Switch to a faster suitable drug
- *It depends on:* emergency or planned, which drug and its infusion time, allergy under review, tourniquet, bleeding or fetal danger, vein access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASHP: Surgical antibiotics; SHEA: Surgical site infection prevention
- *Documents:* [Strategies to prevent surgical site infections in acute-care hospitals: 2022 Update](https://doi.org/10.1017/ice.2023.67) (2023)
- <sub>`infect-388`, draft</sub>

**Put a patient with an infected wound or resistant organism last on the surgery list?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Operate in clinical order with extra cleaning / Put last on the list / Use a separate room
- *It depends on:* urgency, how the organism spreads, sepsis risk from waiting, second room free, cleaning time, next patient's risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AORN: Transmission-based precautions
- <sub>`infect-389`, draft</sub>

</details>

<details>
<summary><b>Urinary catheter infection prevention</b> (3)</summary>

**Send a urine culture from a hospital patient with a catheter and a new fever?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Send from a fresh catheter / Look for other sources first / Do not send and recheck
- *It depends on:* other fever source, flank pain or chills, days in place, recent urology procedure, low white cells, spinal cord injury
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: Urine culture and bacteriuria; SHEA: Urinary catheter infection prevention
- *Documents:* [Strategies to prevent catheter-associated urinary tract infections in acute-care hospitals:…](https://doi.org/10.1017/ice.2023.137) (2023)
- <sub>`infect-382`, draft</sub>

**Place a bladder catheter, or try an external device or scanner first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* External device or pads / Bladder scan and single emptying / Indwelling catheter with a removal date
- *It depends on:* bladder scan volume, need for exact hourly output, skin wounds, mobility, surgery type, comfort goals
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SHEA: Urinary catheter infection prevention
- *Documents:* [Strategies to prevent catheter-associated urinary tract infections in acute-care hospitals:…](https://doi.org/10.1017/ice.2023.137) (2023)
- <sub>`infect-381`, draft</sub>

**Replace the whole catheter set when the closed drainage has come apart?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Replace catheter and bag / Replace the bag with clean technique / Remove it for good
- *It depends on:* time open, leak or blockage, recent difficult insertion, still needed, signs of infection, recent bladder surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Urinary catheter infections
- *Documents:* [Strategies to prevent catheter-associated urinary tract infections in acute-care hospitals:…](https://doi.org/10.1017/ice.2023.137) (2023)
- <sub>`infect-383`, draft</sub>

</details>

<details>
<summary><b>Ventilator infection prevention</b> (2)</summary>

**Use a breathing tube with suction above the cuff for this patient?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Suction-port tube from the start / Standard tube / Standard tube, no swap once in place
- *It depends on:* expected days on the ventilator, emergency or planned, tube size and airway, stock on the unit, child or adult, aspiration risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SHEA: Ventilator pneumonia prevention
- *Documents:* [Strategies to prevent ventilator-associated pneumonia, ventilator-associated events, and…](https://doi.org/10.1017/ice.2022.88) (2022)
- <sub>`infect-384`, draft</sub>

**Change the ventilator tubing on a schedule, or only when dirty or faulty?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Change only when dirty or faulty / Change now with a clean spare ready / Change on the maker's schedule
- *It depends on:* visible soiling, leak or fault, days in use, humidifier type, oxygen need during a break, airborne infection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SHEA: Ventilator pneumonia prevention; AARC: Ventilator circuit care
- *Documents:* [Strategies to prevent ventilator-associated pneumonia, ventilator-associated events, and…](https://doi.org/10.1017/ice.2022.88) (2022)
- <sub>`infect-385`, draft</sub>

</details>

<details>
<summary><b>Visitors and animals</b> (4)</summary>

**Let a visitor with a cough or fever in to see a dying relative?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Visit masked by a direct route / Short visit after a rapid test / Video visit and another relative in person
- *It depends on:* time left, symptoms and test result, mask tolerance, private room, others at risk, video call possible
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CDC: Respiratory virus infection control; Local policy
- <sub>`infect-353`, draft</sub>

**Let a service dog or therapy animal visit this patient?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Allow with hand cleaning / Allow outside high-risk areas only / Decline the pet visit and offer another time
- *It depends on:* trained service dog or visiting pet, isolation status, open wounds, allergy, immune status, unit type
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SHEA: Animals in healthcare; ADA.gov: Service animals
- *Documents:* [Animals in healthcare facilities: recommendations to minimize potential risks](https://doi.org/10.1017/ice.2015.15) (2015)
- <sub>`infect-356`, draft</sub>

**Ask family visiting an isolated patient to wear a gown and gloves?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Gown and gloves / Hand cleaning only / Gown and gloves for hands-on care only
- *It depends on:* organism, helping with care or only sitting, visiting other patients, already exposed at home, parent of a child, outbreak under way
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SHEA: Visitors and isolation
- *Documents:* [Isolation precautions for visitors](https://doi.org/10.1017/ice.2015.67) (2015)
- <sub>`infect-354`, draft</sub>

**Limit visitors to one unit during an outbreak?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Keep visiting with masks and hand cleaning / Limit numbers with exceptions / Pause visits except for birth, children and end of life
- *It depends on:* number of cases, how it spreads, patient group, visitors linked to cases, harm from separation, days since last case
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: Outbreak response; CMS: Visiting rights
- <sub>`infect-355`, draft</sub>

</details>

<details>
<summary><b>Water and building risks</b> (5)</summary>

**Which barriers are needed before this repair or building work starts?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Simple dust control / Sealed barriers with filtered air / Move patients or reschedule the work
- *It depends on:* amount of dust, patient risk group nearby, length of work, airflow direction, route for debris, can it wait
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASHE: Construction risk assessment; CDC: Environmental infection control
- <sub>`infect-408`, draft</sub>

**Keep running surgery and dialysis when a boil-water notice is issued?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Run urgent work on backup water / Postpone planned work / Move dialysis patients elsewhere
- *It depends on:* backup sterile water, dialysis water system type, instrument cleaning affected, length of outage, urgency of cases, other sites
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: Water supply emergencies; AAMI: Dialysis water
- <sub>`infect-409`, draft</sub>

**Restrict tap water and showers on a unit after a routine water test finds Legionella?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Filters or bottled water for high-risk patients / Flush, treat and retest / Restrict the whole unit
- *It depends on:* level and number of outlets, patient immune status, any pneumonia cases, organism type, recent plumbing work, filters available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: Water management; CDC: Legionella toolkit
- <sub>`infect-405`, draft</sub>

**Close or replace a sink linked with resistant germs on the unit?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Treat the drain and move supplies away / Close the sink / Replace the sink and pipes
- *It depends on:* matching strains, number of cases, splash distance to beds, other hand washing sinks, past drain treatment, unit type
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Sink drains and resistant organisms
- <sub>`infect-406`, draft</sub>

**Dry out or tear out a wall or ceiling after a water leak near patients?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Dry fully within the time limit / Seal off and remove wet material / Move patients, then repair
- *It depends on:* hours wet, clean or dirty water, material type, visible mold, patients with weak immunity nearby, can the area be sealed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Environmental infection control
- <sub>`infect-407`, draft</sub>

</details>

## Documents behind this page

24 of 108 decisions name a document. When one of these changes, the decisions that use it need another look.

<details>
<summary>See all 13 documents</summary>

| Document | From | Decisions | How far AI read it |
| :--- | :--- | ---: | :--- |
| [Strategies to prevent Clostridioides difficile infections in acute-care hospitals: 2022 Update](https://doi.org/10.1017/ice.2023.18) (2023) | SHEA/IDSA/APIC | 4 |  |
| [Multisociety guideline on reprocessing flexible GI endoscopes and accessories](https://doi.org/10.1016/j.gie.2020.09.048) (2021) | Multisociety (ASGE and others) | 3 |  |
| [Strategies to prevent catheter-associated urinary tract infections in acute-care hospitals: 2022 Update](https://doi.org/10.1017/ice.2023.137) (2023) | SHEA/IDSA/APIC | 3 | AI read the summary |
| [Interim Guidance for a Public Health Response to Contain Novel or Targeted Multidrug-resistant Organisms (MDROs)](https://www.cdc.gov/hai/containment/guidelines.html) (2022) | CDC | 2 | AI saw it only in search results |
| [Strategies to prevent central line-associated bloodstream infections in acute-care hospitals: 2022 Update](https://doi.org/10.1017/ice.2022.87) (2022) | SHEA/IDSA/APIC | 2 |  |
| [Strategies to prevent surgical site infections in acute-care hospitals: 2022 Update](https://doi.org/10.1017/ice.2023.67) (2023) | SHEA/IDSA/APIC | 2 |  |
| [Strategies to prevent ventilator-associated pneumonia, ventilator-associated events, and nonventilator hospital-acquired pneumonia in acute-care hospitals: 2022 Update](https://doi.org/10.1017/ice.2022.88) (2022) | SHEA/IDSA/APIC | 2 |  |
| [Animals in healthcare facilities: recommendations to minimize potential risks](https://doi.org/10.1017/ice.2015.15) (2015) | SHEA | 1 |  |
| [Duration of Contact Precautions for Acute-Care Settings](https://doi.org/10.1017/ice.2017.245) (2018) | SHEA | 1 |  |
| [Infection Control for CJD](https://www.cdc.gov/creutzfeldt-jakob/hcp/infection-control/index.html) | CDC | 1 | AI saw it only in search results |
| [Isolation precautions for visitors](https://doi.org/10.1017/ice.2015.67) (2015) | SHEA | 1 |  |
| [SHEA/IDSA/APIC Practice Recommendation: Strategies to prevent methicillin-resistant Staphylococcus aureus transmission and infection in acute-care hospitals: 2022 Update](https://doi.org/10.1017/ice.2023.102) (2023) | SHEA/IDSA/APIC | 1 |  |
| [Tuberculosis Screening, Testing, and Treatment of U.S. Health Care Personnel: Recommendations from the National Tuberculosis Controllers Association and CDC, 2019](https://doi.org/10.15585/mmwr.mm6819a3) (2019) | CDC/NTCA | 1 |  |

</details>
