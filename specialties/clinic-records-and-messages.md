# Clinic, records and messages

[← Infection prevention](infection-prevention.md) · [All specialties](README.md) · [Primary care and prevention →](primary-care-and-prevention.md)

[Existing tools and studies](https://abrahamnash.github.io/ai-cdss-toolkit/matches/)

**120 decisions across 46 clinical problems.** Open a problem to see its decisions, in order of care.

■ AI acts, a clinician checks samples: 7 · ● AI recommends, the clinician decides: 70 · ▲ AI informs, the clinician decides: 43

AI might help with 87 of these. The other 33 rest on human judgment.

> **Research only. No clinician has reviewed it. Never use it for patient care.** AI wrote it. Each decision says how far it has been checked.

<details>
<summary><b>Abusive behavior</b> (1)</summary>

**Continue, restrict or end care after threats or abuse toward clinic staff?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue with a behavior agreement / Restrict to certain sites or remote visits / End with notice and bridging care / Call security or police now
- *It depends on:* seriousness and pattern, illness or confusion behind it, present treatment need, earlier warnings, other care nearby, legal notice rules
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AMA: patient-physician relationship; OSHA: workplace violence
- <sub>`clinic-120`, draft</sub>

</details>

<details>
<summary><b>Appointment booking</b> (6)</summary>

**Book this follow-up in person, by video, by phone or with a nurse?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* In-person visit with the clinician / Video visit / Phone visit / Nurse or pharmacist visit
- *It depends on:* need for an examination or test, stability of the condition, video access and skill, travel and work burden, language or hearing needs, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AMA: telehealth visit selection; AAFP: telehealth
- <sub>`clinic-001`, draft</sub>

**How long a slot does this clinic visit need?**

- *When:* Triage · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Short slot / Standard slot / Long slot / Split over two visits
- *It depends on:* number of problems to cover, new or known patient, interpreter or mobility needs, procedure planned, length of past visits, memory or mental health needs
- *AI:* ■ acts. Today: early research
- *Guidance to check:* AMA: practice scheduling; Local policy
- <sub>`clinic-002`, draft</sub>

**Who should be offered a clinic slot that opens at short notice?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Most urgent waiting patient / Longest waiting patient / Patient able to arrive in time / Hold the slot for same-day calls
- *It depends on:* urgency of the reason, days already waited, distance and ability to come today, preparation needed, earlier cancellation by the clinic
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AMA: practice scheduling; Local policy
- <sub>`clinic-003`, draft</sub>

**Which patients to rebook first when a clinician is suddenly away?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Move to a colleague today / Change to a phone or video visit today / First new slot this week / Next routine slot
- *It depends on:* reason for visit, pending abnormal result, drugs running out, days already waited, colleague able to cover, times already moved
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`clinic-004`, draft</sub>

**See a patient who arrives late, fit them in later today, or rebook?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* See now for a shorter visit / Nurse check then fit in later / Change to phone or video today / Rebook after a brief safety check
- *It depends on:* minutes late, reason for visit, unwell on arrival, travel difficulty, space left in the session, others waiting
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`clinic-005`, draft</sub>

**How long until the next visit for a patient with stable long-term illness?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Weeks / A few months / Six to twelve months / Return only if problems arise
- *It depends on:* disease control, recent drug change, tests due, self-management skill, recent emergency visits, visits to other clinics
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAFP: chronic care management
- <sub>`clinic-006`, draft</sub>

</details>

<details>
<summary><b>Chart reminders</b> (1)</summary>

**Turn off, narrow or keep a chart reminder that staff nearly always dismiss?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Keep / Narrow to patients who benefit / Move to another step or person / Retire with monitoring
- *It depends on:* share dismissed, harm it prevents, accuracy, wrong staff or moment, recent events, legal requirement
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ONC: decision support safety guide; AHRQ: alert fatigue
- <sub>`clinic-117`, draft</sub>

</details>

<details>
<summary><b>Chart summary</b> (1)</summary>

**Rely on an AI chart summary for this decision, or open the original notes?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Use summary for orientation only / Check the key facts at source / Read the full record / Ask the patient to confirm
- *It depends on:* stakes of the decision, links to sources, length and age of record, missing outside records, conflicts shown, tool's checked error rate
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Joint Commission: responsible use of AI; AMA: augmented intelligence
- <sub>`clinic-069`, draft</sub>

</details>

<details>
<summary><b>Child forms</b> (1)</summary>

**Clear a child for school sport or camp from the last check-up, or examine again?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Sign from the recent exam / Update by phone then sign / New examination first / Hold clearance for specialist review
- *It depends on:* date of last exam, new illness or injury, faint or chest symptoms, family heart history, form's rules, asthma or allergy plan
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: preparticipation physical evaluation
- <sub>`clinic-090`, draft</sub>

</details>

<details>
<summary><b>Child records</b> (2)</summary>

**Release a child's record to one parent when the parents are in dispute?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Release after checking authority / Release part / Ask for court papers / Hold for legal advice
- *It depends on:* custody order, state law, safety concern, teenager's confidential care, content asked for, request in writing
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* HHS: HIPAA and personal representatives; AAP: custody and consent
- <sub>`clinic-097`, draft</sub>

**Which contact route for a teenager's confidential visit: own phone, shared account or none?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Teenager's own phone / Private teen portal / Agree a call time / No written contact, results in person
- *It depends on:* teenager's stated safe contact, parent access to account, bill or insurer notice, state law, urgency of results, safety at home
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: adolescent confidentiality
- *Documents:* [Confidentiality in the Care of Adolescents: Policy Statement](https://doi.org/10.1542/peds.2024-066326) (2024)
- <sub>`clinic-098`, draft</sub>

</details>

<details>
<summary><b>Clinician leave cover</b> (1)</summary>

**Which open items must be handed over before a clinician goes on leave?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Hand over by voice and in writing / Send to cover's inbox / Settle before leaving / Set for return date
- *It depends on:* results pending, unstable patients, refills due, referrals not booked, promised calls, cover's access rights
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ONC: clinician communication safety guide; AMA: inbox management
- <sub>`clinic-119`, draft</sub>

</details>

<details>
<summary><b>Conflicting notes</b> (1)</summary>

**Which entry to trust when two notes disagree about the history?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Use the first-hand source / Ask the patient or family / Call the author or outside clinic / Record as unsettled and act safely
- *It depends on:* who wrote each and when, first-hand or copied text, source document found, patient's account, test or surgery report, effect on today's choice
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACP: clinical documentation; AHIMA: copy and paste
- <sub>`clinic-068`, draft</sub>

</details>

<details>
<summary><b>Denied claims</b> (1)</summary>

**Correct, appeal or write off a claim the insurer has denied?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Correct and resend / Appeal with records / Bill another insurer or the patient where rules allow / Write off without charging the patient
- *It depends on:* reason code, missing data, amount, appeal deadline, strength of the notes, patient's share, signed notice of cost on file
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: claims appeals
- <sub>`clinic-079`, draft</sub>

</details>

<details>
<summary><b>Duplicate charts</b> (2)</summary>

**Merge two charts that may belong to the same person?**

- *When:* Prevent and screen · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Merge now / Ask the patient to confirm / Link for review without merging / Keep separate
- *It depends on:* name and birth date match, address and phone history, identity number match, twins or shared names, conflicting blood type or allergies, photo or document check
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AHIMA: patient matching; ONC: patient identification safety guide
- <sub>`clinic-064`, draft</sub>

**Which possible duplicate charts should be sorted out first?**

- *When:* Prevent and screen · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Fix today / Fix before the next visit / Routine work list / Leave as low likelihood
- *It depends on:* visit or surgery coming soon, allergies or drugs split between charts, number of recent entries, match strength, open orders, results waiting
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHIMA: patient matching; ONC: patient identification safety guide
- <sub>`clinic-065`, draft</sub>

</details>

<details>
<summary><b>Faxes and scanned papers</b> (1)</summary>

**Which incoming faxes and scanned papers need a clinician's eyes today?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Clinician today / Nurse today / Clinician this week / File without review
- *It depends on:* document type, abnormal finding or request, date of the event, known patient, sender asking for action, drug change inside
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AMA: inbox management; AHRQ: ambulatory safety
- <sub>`clinic-074`, draft</sub>

</details>

<details>
<summary><b>Forms and letters</b> (5)</summary>

**Which waiting forms and letters should be finished first?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Finish today / Finish by the deadline / Book a visit to complete / Return for missing details
- *It depends on:* legal or benefit deadline, income or housing at stake, treatment depending on it, days waiting, visit needed, missing facts
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`clinic-085`, draft</sub>

**Fill in this form from the chart, or see the patient first?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Complete from the chart / Phone to confirm details / Book a visit / Pass to the clinician who treats the condition
- *It depends on:* date of last visit, facts asked for, function measured recently, clinician knows the patient, change since last seen, signature rules
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AMA: physician certification; Local policy
- <sub>`clinic-086`, draft</sub>

**Extend, ease or end work limits when the present note runs out?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Extend the same limits / Ease in steps / Return to full work / Send for work ability testing
- *It depends on:* recovery so far, job tasks, employer's lighter duties, treatment still due, patient's view, risk to self or others
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOEM: return to work
- <sub>`clinic-087`, draft</sub>

**How much medical detail to put in a note for an employer or school?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Limits and dates only / Add diagnosis with consent / Give the note to the patient / Decline the excess questions
- *It depends on:* what the form asks, patient's consent, legal limit on questions, safety duty, stigma of diagnosis, accommodation requested
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* EEOC: disability-related inquiries; HHS: HIPAA and employers
- <sub>`clinic-088`, draft</sub>

**Certify an absence for an illness the clinic did not see?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* State only what was reported and when / Certify from outside records / Decline with reasons / Book a visit if still unwell
- *It depends on:* contact during the illness, records from elsewhere, plausible course, policy of employer, pattern of requests, consequence for the patient
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AMA: physician certification; Local policy
- <sub>`clinic-089`, draft</sub>

</details>

<details>
<summary><b>Frequent messages</b> (1)</summary>

**How to respond when one patient sends many messages every week?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Book regular planned visits / Name one contact nurse / Agree message limits together / Assess for an unmet health need
- *It depends on:* new or repeated concerns, anxiety or memory problem, unmet need or poor control, family support, past visit pattern, effect on other care
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAFP: difficult clinical encounters; AMA: inbox management
- <sub>`clinic-023`, draft</sub>

</details>

<details>
<summary><b>Home readings by message</b> (1)</summary>

**Are the home blood pressure readings a patient sent good enough to act on?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Use the readings now / Ask for a fresh set with instructions / Check the device or test in clinic / Contact the patient now about dangerous readings or symptoms
- *It depends on:* device type and cuff size, timing and number of readings, technique, match with clinic values, symptoms, missing days, how extreme the readings are
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: self-measured blood pressure; AMA: self-measured blood pressure
- <sub>`clinic-024`, draft</sub>

</details>

<details>
<summary><b>Incoming referrals</b> (3)</summary>

**Accept a referral that lacks key information, or send it back?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Accept and gather the rest / Call the referrer / Return with a clear list / Book urgently while information is sought
- *It depends on:* what is missing, possible urgent disease, tests in shared record, referrer easy to reach, delay caused by return, repeated problem
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IHI: closing the loop on referrals; ACP: high value referrals
- <sub>`clinic-036`, draft</sub>

**Which waiting referrals should move up when the backlog grows?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Move to an urgent slot / Keep the place in line / Offer written advice / Ask the referrer for an update
- *It depends on:* stated urgency, warning signs in the letter, new test results, days waited, repeat letter or call, age and function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IHI: closing the loop on referrals; Local policy
- <sub>`clinic-037`, draft</sub>

**Which clinic should see a referral that fits more than one specialty?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Send to the best-fitting clinic / Joint clinic / General clinic first / Electronic advice to choose
- *It depends on:* main symptom, tests done so far, likely procedure, earlier specialist, waiting time in each clinic, patient's travel
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACP: high value referrals; Local policy
- <sub>`clinic-038`, draft</sub>

</details>

<details>
<summary><b>Interpreters and translation</b> (3)</summary>

**Who on next week's list needs an interpreter or hearing support arranged?**

- *When:* Prevent and screen · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Book interpreter now / Call to ask the patient / Add longer slot and hearing aids / No extra support
- *It depends on:* language recorded, past use of interpreter, messages in another language, relative speaking for the patient, hearing loss, visit type
- *AI:* ■ acts. Today: early research
- *Guidance to check:* HHS: language access; AHRQ: limited English proficiency
- <sub>`clinic-106`, draft</sub>

**Which interpreter for this visit: in person, video, phone or qualified bilingual staff?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* In person / Video / Phone / Qualified bilingual clinician
- *It depends on:* language or sign language, topic and length, hearing or vision, emotional content, notice given, patient's preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HHS: language access; Joint Commission: patient communication
- <sub>`clinic-105`, draft</sub>

**Is machine translation safe enough for this written message or instruction?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Send after qualified human check / Use a professional translation / Explain through an interpreter / Use an approved ready-made sheet
- *It depends on:* drug or warning content, language and tool quality, qualified reviewer, reading level, urgency, chance to confirm by phone
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HHS: language access; AHRQ: limited English proficiency
- <sub>`clinic-107`, draft</sub>

</details>

<details>
<summary><b>Leave and benefit papers</b> (3)</summary>

**Which family or medical leave pattern does this illness support?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Continuous leave / Leave in separate blocks / Reduced hours / Does not meet the rules
- *It depends on:* expected length, flare pattern, treatment visits, job tasks, family member's care need, hours worked
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* DOL: Family and Medical Leave Act
- <sub>`clinic-091`, draft</sub>

**Support a disabled parking permit, and for how long?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Permanent permit / Temporary permit / Assess walking first / Decline and offer other help
- *It depends on:* walking distance, breathlessness or pain, aid used, expected recovery, state's rules, recent examination
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`clinic-092`, draft</sub>

**Write a letter for an assistance animal or a housing change?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Write the letter / Assess at a visit first / Ask the treating specialist to write / Decline and offer other support
- *It depends on:* disability present, link between need and request, length of treatment relationship, risk to others, type of housing, legal wording
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* HUD: assistance animals; APA: emotional support animals
- <sub>`clinic-093`, draft</sub>

</details>

<details>
<summary><b>Medicine list clean-up</b> (2)</summary>

**Take an unused medicine off the list, or ask about restarting it?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove and record why / Mark as not taken and ask the prescriber / Discuss restarting / Keep while facts are checked
- *It depends on:* reason for stopping, condition it treats, who prescribed it, recent pharmacy fills, symptoms since stopping, short or long-term drug
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Joint Commission: medication reconciliation; ISMP: medication list accuracy
- <sub>`clinic-058`, draft</sub>

**Which clinic patients should get a pharmacist's full medicine review?**

- *When:* Monitor · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Pharmacist visit soon / Pharmacist chart review / Nurse list check at next visit / Usual care
- *It depends on:* number of medicines, recent hospital stay, high-risk drugs, kidney function, falls or confusion, poor control despite treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: medication therapy management; ACCP: comprehensive medication management
- <sub>`clinic-059`, draft</sub>

</details>

<details>
<summary><b>Missed appointments</b> (4)</summary>

**Is this patient likely enough to miss the visit to need a phone call, not only a text?**

- *When:* Triage · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Standard text reminder / Personal phone call / Navigator call with transport help / Offer another time or a video visit
- *It depends on:* past missed visits, days since booking, transport and work barriers, language, working phone number, type of visit
- *AI:* ■ acts. Today: validated tools
- *Guidance to check:* AMA: practice scheduling
- *Documents:* [Predictive model-based interventions to reduce outpatient no-shows: a rapid systematic review](https://doi.org/10.1093/jamia/ocac242) (2023)
- <sub>`clinic-009`, draft</sub>

**Which clinic sessions should be overbooked, and by how much?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* No overbooking / Add one short visit / Add video or phone visits / Fill from a standby list
- *It depends on:* predicted missed visits, session length, harm from long waits, staff cover, mix of complex patients, fairness to groups with barriers
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AMA: practice scheduling
- *Documents:* [Predictive model-based interventions to reduce outpatient no-shows: a rapid systematic review](https://doi.org/10.1093/jamia/ocac242) (2023)
- <sub>`clinic-010`, draft</sub>

**What to do after a missed visit: call today, rebook by message, or close?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Call the patient today / Send a rebooking message / Ask the clinician to decide / Return to the referrer with a note
- *It depends on:* reason for the visit, known risk or frailty, open results, drugs needing checks, past missed visits, reason given
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHRQ: ambulatory safety; Local policy
- <sub>`clinic-011`, draft</sub>

**Keep booking a patient who repeatedly misses visits, or change the arrangement?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Keep booking with added support / Same-day or walk-in access only / Video, phone or home visits / Close the referral with written notice
- *It depends on:* number and pattern missed, medical risk, barriers such as transport or memory, earlier offers of help, other sources of care
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AMA: patient-physician relationship; Local policy
- <sub>`clinic-012`, draft</sub>

</details>

<details>
<summary><b>Online visit billing</b> (1)</summary>

**Does this message exchange qualify to be billed as an online visit?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Bill as an online visit / Do not bill / Offer a visit instead / Ask the coder to review
- *It depends on:* who started it, clinician time used, recent related visit, new decision made, patient consent on file, insurer's rules
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: online digital evaluation services; AMA: CPT coding
- <sub>`clinic-022`, draft</sub>

</details>

<details>
<summary><b>Outgoing referrals</b> (4)</summary>

**Mark this new referral urgent, soon or routine?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Same-day call to the specialist / Urgent referral / Routine referral / Electronic advice first
- *It depends on:* possible cancer or organ threat, pace of change, abnormal tests, function lost, effect of waiting, treatment started meanwhile
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACP: high value referrals; IHI: closing the loop on referrals
- <sub>`clinic-039`, draft</sub>

**When to re-check a patient still waiting months for a specialist?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Scheduled check within weeks / Scheduled check within months / Patient to report change / Seek another specialist now
- *It depends on:* reason for referral, symptom change, risk of silent worsening, treatment in use, expected wait, patient's ability to report change
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IHI: closing the loop on referrals; Local policy
- <sub>`clinic-042`, draft</sub>

**Who carries out the tests and drug changes a specialist suggests in a report?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Primary clinic acts / Specialist acts / Call to agree who acts / Ask the patient to book a joint plan visit
- *It depends on:* wording of the report, who can order and interpret, urgency, next specialist visit, monitoring needed, patient's understanding
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACP: patient-centered medical home neighbor; IHI: closing the loop on referrals
- <sub>`clinic-040`, draft</sub>

**Close a referral the patient declined or never booked?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Keep open and call again / Offer help with booking / Ask the referring clinician to discuss it / Close with a documented choice
- *It depends on:* reason for referral, danger of missed disease, contact attempts, patient's stated reason, barriers, other ways to get an answer
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IHI: closing the loop on referrals
- <sub>`clinic-041`, draft</sub>

</details>

<details>
<summary><b>Pharmacy calls</b> (1)</summary>

**Agree when a pharmacy asks to change the product, or keep the original?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Agree to the change / Agree with a follow-up check / Keep the original from another pharmacy / Choose a different drug
- *It depends on:* reason for request, equal strength and release type, narrow-range drug, past bad reaction, patient's view, supply elsewhere
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: therapeutic equivalence; ISMP: safe substitution
- <sub>`clinic-057`, draft</sub>

</details>

<details>
<summary><b>Phone callers</b> (1)</summary>

**Give health details to a caller who says they are family?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Speak to the patient first / Share with documented permission / Listen without sharing / Share limited facts in an emergency
- *It depends on:* identity checks passed, permission on file, patient able to speak, legal authority, urgency, sensitive content
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* HHS: HIPAA and family communication
- <sub>`clinic-031`, draft</sub>

</details>

<details>
<summary><b>Phone triage</b> (6)</summary>

**Finish this nurse call with home advice, or pass it to a clinician?**

- *When:* Triage · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Home advice with warning signs / Clinician call back now / Same-day visit / Emergency services
- *It depends on:* symptom and duration, warning signs, age and pregnancy, long-term illness, second call for the same problem, caller's worry
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAACN: telehealth nursing practice
- <sub>`clinic-025`, draft</sub>

**Which caller to ring back first when the nurse line has a queue?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Call back at once / Call within minutes / Call in turn / Redirect to emergency services
- *It depends on:* first stated symptom, age, time waiting, repeat call, recent surgery or chemotherapy, trouble speaking
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAACN: telehealth nursing practice
- <sub>`clinic-026`, draft</sub>

**Override the phone protocol's advice for this caller, up or down?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Follow the protocol / Move to more urgent care / Ask a clinician before going less urgent / Add an early call back
- *It depends on:* protocol outcome, nurse concern, illnesses the protocol ignores, distance from care, ability to watch at home, caller reliability
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAACN: telehealth nursing practice
- <sub>`clinic-027`, draft</sub>

**What next when a caller refuses the emergency care advised on the phone?**

- *When:* Triage · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Explain the risk and ask again / Put a clinician on the line / Arrange the next fastest care / Call emergency services if capacity is in doubt
- *It depends on:* danger of the symptom, capacity on the phone, reason for refusal, someone with them, transport or cost barrier, other care available
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAACN: telehealth nursing practice; ACEP: refusal of care
- <sub>`clinic-028`, draft</sub>

**What to do when an urgent caller cannot be reached on the call back?**

- *When:* Triage · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Keep trying at short intervals / Call the emergency contact / Ask for a welfare check / Send emergency services
- *It depends on:* symptom on the first call, number of tries, other numbers on file, address known, living alone, suicide or violence concern
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAACN: telehealth nursing practice; Local policy
- <sub>`clinic-030`, draft</sub>

**How soon to call back a patient who was given home advice?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Within hours / Next morning / In a few days / Only if the patient calls
- *It depends on:* symptom and expected course, age and frailty, living alone, caller's confidence, time of day, clinic opening hours
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAACN: telehealth nursing practice
- <sub>`clinic-029`, draft</sub>

</details>

<details>
<summary><b>Portal messages</b> (6)</summary>

**Which unread patient messages should be opened first?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Open now / Open within hours / Open today / Routine pile
- *It depends on:* symptom words, recent surgery or hospital stay, high-risk drugs, hours since sent, age and frailty, earlier unanswered message
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AMA: inbox management; AHRQ: patient portals
- <sub>`clinic-016`, draft</sub>

**Who should answer this message: clerk, nurse, pharmacist or clinician?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Clerk / Nurse / Pharmacist / Clinician
- *It depends on:* content of the request, new symptoms, drug question, decision needed, protocol available, staff on duty
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AMA: inbox management
- <sub>`clinic-017`, draft</sub>

**Answer by message, or turn this thread into a visit?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reply by message / Phone the patient / Book a video or office visit / Send for urgent assessment
- *It depends on:* new or changing symptom, number of exchanges, need for examination, change of treatment, patient understanding, cost to the patient
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AMA: inbox management; AAFP: patient portals
- <sub>`clinic-018`, draft</sub>

**Pass an after-hours message to the on-call clinician, or leave it until morning?**

- *When:* Triage · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call on-call clinician now / Phone the patient to clarify / Leave at the top of the morning list
- *It depends on:* symptom described, time sent, recent procedure, high-risk drugs, chance of harm overnight, whether the patient was told to call
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AMA: inbox management; Local policy
- <sub>`clinic-019`, draft</sub>

**Answer a message that seems to be written by someone other than the patient?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Reply after confirming with the patient / Reply to the approved proxy / Give general advice only / Phone the patient now if urgent
- *It depends on:* writer named or not, proxy access on file, patient's capacity, sensitive content, urgency, patient's stated wishes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* HHS: HIPAA and personal representatives
- <sub>`clinic-021`, draft</sub>

**What next when a patient has not opened an important portal message?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Phone the patient / Send a letter / Contact a permitted relative / Resend with an alert
- *It depends on:* importance of the content, days unopened, time limit for action, other contact details, past portal use, permitted contacts
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ONC: clinician communication safety guide; AHRQ: ambulatory safety
- <sub>`clinic-020`, draft</sub>

</details>

<details>
<summary><b>Prior authorization</b> (5)</summary>

**Does this request meet the insurer's rules before it is sent?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Send now / Add missing proof first / Choose a covered option / Ask for an exception
- *It depends on:* diagnosis wording, treatments tried and dates, required tests, age or dose limits, prescriber type, form version
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: interoperability and prior authorization; AMA: prior authorization
- <sub>`clinic-080`, draft</sub>

**Ask the insurer for an urgent review, or file as standard?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Urgent request with clinician statement / Standard request / Standard request with bridge supply / Emergency care without waiting
- *It depends on:* harm from waiting, treatment already running, appointment date, supply left, insurer's definition of urgent, hospital or clinic setting
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: interoperability and prior authorization; AMA: prior authorization
- <sub>`clinic-081`, draft</sub>

**Which step comes first after a denial: clinician call, written appeal or outside review?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Clinician-to-clinician call / Resubmit with missing facts / Written appeal / Independent outside review
- *It depends on:* denial reason, deadline, new evidence available, reviewer's specialty, urgency, patient's plan type
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: coverage appeals; AMA: prior authorization
- <sub>`clinic-082`, draft</sub>

**Go ahead with a booked test or treatment while approval is still pending?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Go ahead as urgent / Ask the insurer today and hold the slot / Go ahead with signed cost notice / Rebook
- *It depends on:* harm of delay, chance of approval, cost to the patient, patient's choice after hearing cost, retroactive approval rules, next free date
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AMA: prior authorization; CMS: advance beneficiary notice
- <sub>`clinic-084`, draft</sub>

**When to start renewing an approval that will run out during treatment?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start now / Start at the next visit / Get updated tests first / Arrange a bridge supply
- *It depends on:* expiry date, usual insurer delay, proof of benefit needed, supply left, harm of a gap, insurance change ahead
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AMA: prior authorization; CMS: interoperability and prior authorization
- <sub>`clinic-083`, draft</sub>

</details>

<details>
<summary><b>Privacy breach</b> (1)</summary>

**Report a letter, message or record sent to the wrong person as a privacy breach?**

- *When:* Hand over and follow up · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Tell the privacy office now / Ask for return or deletion and record it / Notify the patient / Notify the regulator when rules are met
- *It depends on:* what was sent, who received it, opened or returned, chance of harm, number of people, state deadline
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* HHS: HIPAA breach notification
- <sub>`clinic-104`, draft</sub>

</details>

<details>
<summary><b>Problem list clean-up</b> (2)</summary>

**Add a diagnosis that the chart suggests but nobody has listed?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Add it now / Suggest it to the clinician / Order the confirming test / Leave it off with a note
- *It depends on:* test results over time, drugs being taken, specialist letters, diagnosis rules met, earlier exclusion, effect on the patient
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHIMA: problem list guidance; ACP: clinical documentation
- <sub>`clinic-060`, draft</sub>

**Mark an old problem as resolved, or keep it active?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Keep active / Move to past history / Mark resolved / Ask the specialist
- *It depends on:* time since last activity, lasting risk from it, current treatment, surveillance still due, who added it, effect on insurance or safety alerts
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHIMA: problem list guidance
- <sub>`clinic-061`, draft</sub>

</details>

<details>
<summary><b>Proxy access</b> (3)</summary>

**Give a relative access to an adult patient's online record?**

- *When:* Prevent and screen · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Full access / Limited access / Messages and bookings only / Decline until authority is shown
- *It depends on:* patient's capacity, written consent, legal authority, parts to be shared, signs of pressure, expected length of need
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* HHS: HIPAA and personal representatives; ONC: patient access
- <sub>`clinic-094`, draft</sub>

**When to narrow a parent's online access as a child becomes a teenager?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Narrow at the set age / Keep fuller access with teen's agreement / Separate teen account now / Individual review for disability
- *It depends on:* age and state law, teenager's maturity, disability or complex illness, confidential care received, parent's care role, system's settings
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: adolescent confidentiality
- *Documents:* [Confidentiality in the Care of Adolescents: Policy Statement](https://doi.org/10.1542/peds.2024-066326) (2024)
- <sub>`clinic-095`, draft</sub>

**End or limit a relative's access after a breakup, dispute or safety worry?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Keep access / Limit to bookings / Suspend now and review / End and set new passwords
- *It depends on:* patient's present wish, capacity, legal papers, suspected abuse or money misuse, who manages care, upcoming visits
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* HHS: HIPAA and personal representatives
- <sub>`clinic-096`, draft</sub>

</details>

<details>
<summary><b>Quality gap lists</b> (2)</summary>

**Deal with a quality-list prompt at today's visit, or leave it?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Do it now / Hand to a nurse today / Book a later visit / Dismiss with a reason
- *It depends on:* reason for visit, truth of the gap, benefit to this patient, time left, patient's readiness, staff able to do it
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCQA: HEDIS measures; AAFP: quality measures
- <sub>`clinic-115`, draft</sub>

**Does this patient meet the rules to be left out of a quality measure?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Exclude with proof / Keep in the measure / Look for missing records / Ask the clinician to document
- *It depends on:* exclusion diagnosis, hospice or frailty, documented refusal, test done elsewhere, dates in the year, proof in chart
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCQA: HEDIS exclusions; CMS: quality measures
- <sub>`clinic-116`, draft</sub>

</details>

<details>
<summary><b>Record corrections</b> (2)</summary>

**Change the record when a patient says a diagnosis or note is wrong?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Correct with an addendum / Ask the author to review / Add the patient's statement / Decline in writing with reasons
- *It depends on:* what is disputed, supporting evidence, who wrote it, effect on care or insurance, legal deadline, original author available
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* HHS: HIPAA right to amend; AHIMA: record amendments
- <sub>`clinic-062`, draft</sub>

**How to fix an error found in a note that is already signed?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Addendum by the author / Formal correction with the original kept / Move a wrong-patient entry and alert the team / Report as a safety event
- *It depends on:* type of error, harm possible, others already acted on it, author available, note already released, legal hold
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* AHIMA: record amendments
- <sub>`clinic-063`, draft</sub>

</details>

<details>
<summary><b>Record system outage</b> (1)</summary>

**Which visits go ahead on paper when the record system is down?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Go ahead on paper / Go ahead for urgent needs only / Delay within the day / Rebook
- *It depends on:* reason for visit, need for allergies or past results, backup copy available, drug or procedure planned, expected length of outage, travel done
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ONC: contingency planning safety guide
- <sub>`clinic-118`, draft</sub>

</details>

<details>
<summary><b>Refill requests</b> (6)</summary>

**Approve this refill under the staff protocol, or send it to the prescriber?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Approve under protocol / Short supply and book a check / Send to pharmacist / Send to prescriber
- *It depends on:* drug class, last visit, monitoring tests, dose match, new illness or interaction, controlled drug or not
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AMA: prescription renewal; AAFP: refill protocols
- <sub>`clinic-051`, draft</sub>

**How long a supply to authorize for a long-term medicine?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Short bridge until a visit / One to three months / Up to a year / Partial fills with checks
- *It depends on:* stability, monitoring needed, risk of overdose or misuse, cost and travel, next visit date, insurer limits
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AMA: prescription renewal
- <sub>`clinic-052`, draft</sub>

**Approve an early refill of an ordinary medicine?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Approve early / Call to ask why first / Book a review of control / Decline until due while supply remains
- *It depends on:* days early, travel or lost supply, dose change, extra use for worse symptoms, prior early requests, harm of a gap
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AMA: prescription renewal; Local policy
- <sub>`clinic-053`, draft</sub>

**Take over refills of a medicine that another specialist started?**

- *When:* Dose and deliver · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Take over with an agreed plan / Bridge until the specialist replies / Send back to the specialist / Book a visit to review the need
- *It depends on:* who monitors it, familiarity with the drug, last specialist visit, tests due, written shared plan, days of supply left
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* ACP: patient-centered medical home neighbor
- <sub>`clinic-054`, draft</sub>

**Which refill requests must be handled today?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Handle now / Handle today / Handle within days / Ask pharmacy for an emergency supply
- *It depends on:* days of supply left, harm from missed doses, weekend or holiday ahead, mail-order delay, withdrawal risk, request already repeated
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AMA: prescription renewal; ISMP: medication access and omitted doses
- <sub>`clinic-055`, draft</sub>

**Restart a medicine the patient asks to refill after months without it?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Refill at the old dose / Restart with a stepwise increase / See or test first / Leave off and review the need
- *It depends on:* reason for stopping, time off it, present symptoms or readings, need to build up the dose, new drugs or illness, tests needed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AMA: prescription renewal; Local policy
- <sub>`clinic-056`, draft</sub>

</details>

<details>
<summary><b>Release of records</b> (5)</summary>

**Release records to a lawyer, insurer or police officer who asks?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Release what is authorized / Ask for valid authority / Send to legal or privacy office / Decline in writing
- *It depends on:* valid signed consent, court order or subpoena type, patient alive or not, sensitive content, emergency or legal duty, state law
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* HHS: HIPAA disclosures; AHIMA: release of information
- <sub>`clinic-099`, draft</sub>

**Send the whole chart, or only the part needed?**

- *When:* Hand over and follow up · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Whole chart / Selected dates or reports / Summary letter / Ask the requester to narrow it
- *It depends on:* purpose, treatment or other use, wording of consent, sensitive sections, time period, receiver's need
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HHS: HIPAA minimum necessary; AHIMA: release of information
- <sub>`clinic-100`, draft</sub>

**Hold back part of a record the patient asks to see because it may cause harm?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Release all / Release with support or a talk / Withhold the part with written reasons / Ask another clinician to review
- *It depends on:* type of harm feared, danger to life, information about another person, therapy notes, patient's reason, right to appeal
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* HHS: HIPAA right of access; ONC: information blocking exceptions
- <sub>`clinic-101`, draft</sub>

**Share addiction treatment records with another clinic without asking again?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Share under existing consent / Get new consent / Share in an emergency and record it / Send without the protected part
- *It depends on:* type of treatment program, existing consent wording, medical emergency, purpose, patient's wish, risk of legal use
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* SAMHSA: substance use record confidentiality
- <sub>`clinic-102`, draft</sub>

**Which record requests should be handled first?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Same day for active care / By legal deadline / In order received / Return for missing consent
- *It depends on:* treatment soon, legal deadline, days since request, patient's own request, size of chart, missing consent
- *AI:* ■ acts. Today: early research
- *Guidance to check:* HHS: HIPAA right of access; AHIMA: release of information
- <sub>`clinic-103`, draft</sub>

</details>

<details>
<summary><b>Result inbox</b> (6)</summary>

**Which unread test results should the clinician open first?**

- *When:* Diagnose · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Open now / Open today / Open this week / Send to covering clinician
- *It depends on:* flag and size of change, reason for test, earlier values, test type, hours since release, patient already told
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ONC: test results safety guide; AHRQ: laboratory testing process
- <sub>`clinic-043`, draft</sub>

**File this normal-looking result with a standard note, or send it to the clinician first?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Standard note and file / Nurse review / Clinician review / Call the patient
- *It depends on:* all values in range, trend from earlier results, reason for test, symptoms, drugs being checked, clinic rule for that test
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ONC: test results safety guide; AHRQ: laboratory testing process
- <sub>`clinic-045`, draft</sub>

**Who acts on a result when the clinician who ordered it is away or has left?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Covering clinician / Patient's primary clinician / Medical director or on-call clinician / Ordering clinician by phone
- *It depends on:* urgency, named cover, patient's primary clinician, clinic or hospital test, cover rules, patient contact details
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ONC: test results safety guide; Joint Commission: critical results
- <sub>`clinic-044`, draft</sub>

**Tell the patient about this abnormal result by call, message, letter or visit?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Phone call / Portal message with plain explanation / Letter / Visit in person or by video
- *It depends on:* seriousness, action needed and how soon, patient's stated preference, portal use, language and reading level, earlier bad news
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHRQ: laboratory testing process; ONC: test results safety guide
- <sub>`clinic-046`, draft</sub>

**Act on a copied result for a test somebody else ordered?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Act and tell the orderer / Confirm the orderer has it / Call the patient if nobody has acted / File with a note
- *It depends on:* urgency, whether the orderer has seen it, prior agreement, own patient or not, drugs affected, time since release
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ONC: test results safety guide; AHRQ: ambulatory safety
- <sub>`clinic-047`, draft</sub>

**What to do when a patient with an urgent result does not answer the phone?**

- *When:* Hand over and follow up · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Repeat calls at short intervals / Call the emergency contact / Ask police for a welfare check / Leave a call-back message and retry soon
- *It depends on:* danger of the result, time passed, other contacts, address, living alone, portal activity
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Joint Commission: critical results; Local policy
- <sub>`clinic-048`, draft</sub>

</details>

<details>
<summary><b>Risk and panel lists</b> (3)</summary>

**Who on the high-risk list should the care team contact first this week?**

- *When:* Risk and prognosis · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Call today / Call this week / Discuss at team meeting / Keep on watch
- *It depends on:* recent hospital stay, risk score and recent change, missed visits or refills, living alone, problem the team can change, last contact
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: chronic care management; AHRQ: risk stratification
- <sub>`clinic-112`, draft</sub>

**Take a patient off the clinic's list after a long absence?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Keep and invite / Confirm by call or letter / Mark inactive / Transfer records to the new clinic
- *It depends on:* date of last contact, records from another clinic, active refills, serious illness, contact attempts, insurer's assignment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAFP: panel management; AHRQ: empanelment
- <sub>`clinic-113`, draft</sub>

**Which clinician should take each patient when a colleague leaves?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* New clinician with space / Clinician who knows the patient / Team-based cover for now / Help finding another clinic
- *It depends on:* complexity, controlled drugs, patient's choice, language, clinician's space and skills, visit due soon
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHRQ: empanelment; AMA: patient-physician relationship
- <sub>`clinic-114`, draft</sub>

</details>

<details>
<summary><b>Same-day access</b> (1)</summary>

**How many slots to hold back for same-day requests this week?**

- *When:* Triage · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Hold more same-day slots / Keep the present split / Open unused slots to routine booking / Add a nurse-led session
- *It depends on:* day of week, season and local outbreaks, past same-day demand, staff on duty, routine waiting time, unused slots last week
- *AI:* ■ acts. Today: early research
- *Guidance to check:* AHRQ: open access scheduling; AMA: practice scheduling
- <sub>`clinic-008`, draft</sub>

</details>

<details>
<summary><b>Screening recall</b> (4)</summary>

**Who to call first from the overdue screening list when staff time is short?**

- *When:* Prevent and screen · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Call now / Mail a kit or letter / Text reminder / Raise at the next visit
- *It depends on:* time overdue, earlier abnormal result, age and family risk, never screened, access barriers, health limits that lower benefit
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: screening reminders and outreach; AHRQ: patient reminders
- <sub>`clinic-108`, draft</sub>

**When to stop sending reminders to someone who never responds?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Try another route / Ask in person at next visit / Pause and retry later / Stop and record the choice
- *It depends on:* number and type of contacts, correct contact details, clear refusal, risk level, new test option, language used
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* CDC: screening reminders and outreach
- <sub>`clinic-109`, draft</sub>

**Take a person off a recall list because of a reported test elsewhere or a past operation?**

- *When:* Prevent and screen · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Remove with proof / Get the report first / Keep on the list / Change the recall date
- *It depends on:* report seen or only patient's word, date and result, operation details, organ still present, age limits, earlier abnormal result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCQA: HEDIS exclusions; CDC: screening reminders and outreach
- <sub>`clinic-110`, draft</sub>

**Which recall date to set when the report's advice and the usual interval differ?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Use the report's date / Use the usual interval / Ask the specialist / Repeat sooner for poor test quality
- *It depends on:* finding in the report, quality of the test, who advised it, family or personal risk, guideline interval, patient's health
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: follow-up recommendations; Local policy
- <sub>`clinic-111`, draft</sub>

</details>

<details>
<summary><b>Tests with no result</b> (1)</summary>

**Which ordered tests with no result back should be chased first?**

- *When:* Monitor · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Call the laboratory or imaging site / Call the patient today / Send a reminder / Cancel if no longer needed
- *It depends on:* reason for test, days overdue, suspected cancer or urgent disease, sample collected or not, patient's barriers, duplicate test done
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ONC: test results safety guide; AHRQ: laboratory testing process
- <sub>`clinic-049`, draft</sub>

</details>

<details>
<summary><b>Unexpected mild abnormality</b> (1)</summary>

**Repeat, look further or ignore a slightly abnormal result nobody expected?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat after an interval / Order a follow-on test now / Treat as normal for this person / See the patient first
- *It depends on:* size of change, earlier values, symptoms, drugs and recent illness, sample problems, harm if missed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAFP: abnormal test follow-up; AHRQ: laboratory testing process
- <sub>`clinic-050`, draft</sub>

</details>

<details>
<summary><b>Video visits</b> (4)</summary>

**Go ahead with a video visit when the patient is in another state today?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Go ahead under a valid license or exception / Rebook when the patient is home / Refer to a local clinic / Handle only the emergency
- *It depends on:* patient's location now, clinician's licenses, compact or exception rules, urgency, existing relationship, prescription likely
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* FSMB: telemedicine licensure
- <sub>`clinic-033`, draft</sub>

**Stop this video visit and switch to in-person or emergency care?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue by video / Same-day in-person visit / Send to the emergency department / Call an ambulance and stay connected
- *It depends on:* breathing or alertness on screen, need for hands-on examination, vital signs at home, picture quality, patient's location, someone with them
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACP: telemedicine; AMA: telehealth
- <sub>`clinic-032`, draft</sub>

**Switch to phone, get technical help or rebook when the video fails?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue by phone / Staff help to reconnect / Move to in person today / Rebook
- *It depends on:* purpose of visit, need to see the patient, time left, phone access, patient distress, insurer's rules
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AMA: telehealth; Local policy
- <sub>`clinic-034`, draft</sub>

**Continue a video visit when the patient is driving or not in private?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Pause until parked or private / Use yes or no questions or chat / Limit to safe topics / Rebook or bring in
- *It depends on:* moving vehicle, others within hearing, sensitive topic, safety at home, ability to move or use headphones, urgency
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* HHS: telehealth privacy; AMA: telehealth
- <sub>`clinic-035`, draft</sub>

</details>

<details>
<summary><b>Visit coding</b> (4)</summary>

**Which visit level does this note support?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep the chosen level / Lower the level / Raise the level / Ask the clinician to clarify
- *It depends on:* problems addressed, data reviewed, risk of treatment, time recorded, new or known patient, insurer's rules
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: evaluation and management services; AMA: CPT coding
- <sub>`clinic-075`, draft</sub>

**Ask the clinician, or code from the note as written, when wording is unclear?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Code only what is written / Send a neutral query / Hold the claim / Ask a senior coder
- *It depends on:* conflict within the note, diagnosis implied by treatment, effect on severity, coding rules, time to claim deadline, earlier answer on file
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHIMA: compliant query practice; CMS: coding guidelines
- <sub>`clinic-076`, draft</sub>

**Does the chart support this long-term diagnosis on this year's claim?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Submit the diagnosis / Leave it off / Ask the clinician to assess at a visit / Correct an earlier claim
- *It depends on:* face-to-face visit this year, evidence and plan in the note, active or past condition, source of the code, test support, earlier audit finding
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: risk adjustment data validation
- <sub>`clinic-077`, draft</sub>

**Bill a separate visit for a problem handled during a preventive check-up?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Bill both / Bill the check-up only / Book the problem for another visit / Ask the coder
- *It depends on:* extra work beyond the check-up, separate notes, change of treatment, insurer's rule, cost to the patient, patient told beforehand
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AMA: CPT coding; CMS: preventive visit billing
- <sub>`clinic-078`, draft</sub>

</details>

<details>
<summary><b>Visit notes</b> (4)</summary>

**Turn on an AI note-taking tool for this visit?**

- *When:* Diagnose · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Use with consent / Use but pause for sensitive parts / Use a human scribe / Type or dictate afterward
- *It depends on:* patient's consent, others in the room, sensitive topic, state recording law, interpreter present, where the recording is kept
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AMA: augmented intelligence; HHS: HIPAA and recordings
- <sub>`clinic-071`, draft</sub>

**Sign an AI-drafted visit note as it is, edit it, or write it again?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Sign after a full read / Edit then sign / Rewrite from memory and recording / Ask the patient about doubtful facts
- *It depends on:* made-up or missing facts, drug and dose details, sensitive content, visit length, patient's accent or interpreter, time since visit
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AMA: augmented intelligence; ACP: clinical documentation
- <sub>`clinic-070`, draft</sub>

**Copy text from an earlier note into today's note?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Carry forward and edit / Link to the earlier note / Write fresh / Carry forward only stable history
- *It depends on:* still true today, checked by the author, examination or plan section, source shown, length of note, billing use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHIMA: copy and paste; ACP: clinical documentation
- *Documents:* [Clinical documentation in the 21st century: executive summary of a policy position paper from…](https://doi.org/10.7326/M14-2128) (2015)
- <sub>`clinic-072`, draft</sub>

**Put a sensitive detail in the shared note, a restricted note, or leave it out?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Shared note in neutral words / Restricted note / Record only what care needs / Ask the patient first
- *It depends on:* who can open the note, need for safe care, patient's wish, risk of harm if seen, legal limits on hiding, duty to record
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* HHS: HIPAA; ONC: information blocking exceptions
- <sub>`clinic-073`, draft</sub>

</details>

<details>
<summary><b>Visit preparation</b> (3)</summary>

**Order tests before this booked visit, or decide once the patient is seen?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Order tests before the visit / Test on the day before being seen / Decide at the visit / Get outside results instead
- *It depends on:* reason for visit, tests due for known illness, recent results elsewhere, chance the result changes the plan, extra trip and cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AMA: pre-visit laboratory testing
- <sub>`clinic-013`, draft</sub>

**Which of tomorrow's patients need preparation before they arrive?**

- *When:* Choose tests · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Full chart review by a nurse / Chase missing records or tests / Brief mention at team huddle / No extra preparation
- *It depends on:* new patient, recent hospital stay, missing results, overdue care, equipment or procedure planned, interpreter needed
- *AI:* ■ acts. Today: early research
- *Guidance to check:* AHRQ: team huddles; AMA: pre-visit planning
- <sub>`clinic-014`, draft</sub>

**Which outside records to fetch before a new patient's first visit?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Search the health information exchange / Request selected reports / Request the whole chart / Ask the patient to bring what they have
- *It depends on:* reason for visit, recent surgery or hospital stay, past imaging, high-risk drugs, records already in an exchange, days until the visit
- *AI:* ■ acts. Today: early research
- *Guidance to check:* ONC: health information exchange
- <sub>`clinic-015`, draft</sub>

</details>

<details>
<summary><b>Walk-ins and waiting room</b> (1)</summary>

**Who is seen first when several walk-in patients are waiting?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Clinician to see at once / Nurse assessment next / Wait in arrival order with re-checks / Call an ambulance
- *It depends on:* main complaint, vital signs, look of the patient, age and frailty, pregnancy, time already waited
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAFP: office emergencies; AAACN: ambulatory care nursing
- <sub>`clinic-007`, draft</sub>

</details>

<details>
<summary><b>Wrong-patient entries</b> (2)</summary>

**Go ahead with this visit when the patient's details do not match the chart?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Confirm with two identifiers then go on / Pause until records staff check / Give urgent care on a new temporary chart / Update the details
- *It depends on:* which details differ, recent name or address change, photo or card, similar names today, treatment planned, urgency
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Joint Commission: patient identification; ONC: patient identification safety guide
- <sub>`clinic-067`, draft</sub>

**What first when a note, order or result is found in the wrong chart?**

- *When:* Hand over and follow up · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Stop active orders and call the team / Contact affected patients / Move the entry through records staff / Report a safety or privacy event
- *It depends on:* order already carried out, drug or allergy affected, both patients identified, already released to the portal, time since entry, who else has read it
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ONC: patient identification safety guide; Joint Commission: patient identification
- <sub>`clinic-066`, draft</sub>

</details>

## Documents behind this page

5 of 120 decisions name a document. When one of these changes, the decisions that use it need another look.

<details>
<summary>See all 3 documents</summary>

| Document | From | Decisions | How far AI read it |
| :--- | :--- | ---: | :--- |
| [Confidentiality in the Care of Adolescents: Policy Statement](https://doi.org/10.1542/peds.2024-066326) (2024) | AAP | 2 | AI read the summary |
| [Predictive model-based interventions to reduce outpatient no-shows: a rapid systematic review](https://doi.org/10.1093/jamia/ocac242) (2023) | Oikonomidi and others, JAMIA | 2 | AI read the summary |
| [Clinical documentation in the 21st century: executive summary of a policy position paper from the American College of Physicians](https://doi.org/10.7326/M14-2128) (2015) | ACP | 1 | AI read the summary |

</details>
