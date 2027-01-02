# Dental and oral health

[← Ear, nose and throat](ear-nose-and-throat.md) · [All specialties](README.md) · [Rehabilitation medicine →](rehabilitation-medicine.md)

[Studies, code and data for this specialty](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/landscape/specialties/dental-and-oral-health.md)

**312 decisions across 53 clinical problems.** Open a problem to see its decisions, in order of care.

■ AI acts, a clinician checks samples: 8 · ● AI recommends, the clinician decides: 215 · ▲ AI informs, the clinician decides: 89

AI might help with 300 of these. The other 12 rest on human judgment.

> **Research only. No clinician has reviewed it. Never use it for patient care.** AI wrote it. Each decision says how far it has been checked.

<details>
<summary><b>After an extraction</b> (2)</summary>

**Phone this patient the day after an extraction, or wait for them to call?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Call tonight / Call tomorrow / Message with warning signs
- *It depends on:* surgical or simple, blood thinner, lives alone, bleeding when leaving, age, past infection
- *AI:* ■ acts. Today: early research
- *Guidance to check:* AAOMS: care after extraction
- <sub>`dental-308`, draft</sub>

**Prescribe more pain pills by phone after an extraction, or see the patient first?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* See today / Adjust non-opioid plan by phone / Short prescription after the record check
- *It depends on:* days since surgery, pain getting worse, what was taken, prescription monitoring record, fever or swelling
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: opioid prescribing; CDC: opioids for acute pain
- <sub>`dental-309`, draft</sub>

</details>

<details>
<summary><b>Antibiotics before dental work</b> (5)</summary>

**Give an antibiotic before dental work because of a hip or knee replacement?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No antibiotic / Single dose after shared decision / Postpone elective work early after joint surgery / Ask the orthopedic surgeon first
- *It depends on:* time since the joint surgery, immune suppression, procedure that cuts or bleeds, past joint infection, diabetes control, drug allergy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOS: dental procedures after joint replacement; ADA: antibiotic prophylaxis
- *Documents:* [AAOS Clinical Practice Guideline Summary Prevention of Total Hip and Knee Arthroplasty…](https://doi.org/10.5435/jaaos-d-25-00458) (2025); [Antibiotic Prophylaxis Prior to Dental Procedures](https://www.ada.org/resources/ada-library/oral-health-topics/antibiotic-prophylaxis)
- *Also faced in:* [Orthopedics and sports medicine](orthopedics-and-sports-medicine.md)
- <sub>`dental-002`, checked by an AI acting as a specialist</sub>

**Give an antibiotic before dental work for a pacemaker, dialysis access, brain shunt or organ transplant?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No antibiotic / Single dose before the visit / Ask the device, kidney or transplant team first
- *It depends on:* device type, transplanted organ and valve leak, time since placement, neutrophil count, mouth infection now, drug allergy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: prevention of viridans group streptococcal endocarditis; ADA: antibiotic prophylaxis
- *Documents:* [Prevention of Viridans Group Streptococcal Infective Endocarditis: A Scientific Statement From…](https://doi.org/10.1161/cir.0000000000000969) (2021)
- <sub>`dental-076`, checked by an AI acting as a specialist</sub>

**Which preventive antibiotic before dental work for a high-risk heart patient allergic to penicillin?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cephalosporin by mouth / Azithromycin or clarithromycin / Doxycycline / Injected cephalosporin
- *It depends on:* reaction type and timing, cephalosporin taken safely since, long QT or interacting drugs, able to swallow, age, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: prevention of viridans group streptococcal endocarditis; AAPD: antibiotic prophylaxis
- *Documents:* [Prevention of Viridans Group Streptococcal Infective Endocarditis: A Scientific Statement From…](https://doi.org/10.1161/cir.0000000000000969) (2021); [Antibiotic Prophylaxis Prior to Dental Procedures](https://www.ada.org/resources/ada-library/oral-health-topics/antibiotic-prophylaxis); [Best Practices: Antibiotic Prophylaxis](https://www.aapd.org/globalassets/media/policies_guidelines/bp_antibioticprophylaxis.pdf)
- <sub>`dental-077`, checked by an AI acting as a specialist</sub>

**Which preventive antibiotic when a high-risk heart patient is already taking one?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Single dose from a different drug class / Postpone until the course is over / Time the visit to a scheduled injected dose
- *It depends on:* current drug and reason, days left, urgency of dental work, allergy, injected or tablet treatment, blood thinner use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: prevention of viridans group streptococcal endocarditis
- *Documents:* [Prevention of Infective Endocarditis (AHA guideline)](https://www.ahajournals.org/doi/pdf/10.1161/circulationaha.106.183095) (2007); [Prevention of Viridans Group Streptococcal Infective Endocarditis: A Scientific Statement From…](https://doi.org/10.1161/cir.0000000000000969) (2021)
- <sub>`dental-078`, checked by an AI acting as a specialist</sub>

**Go ahead today when a heart patient forgot the preventive antibiotic?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Give it here and wait / Start with work that does not need it / Rebook
- *It depends on:* heart condition, procedure planned, supply in the office, allergy, minutes available, already started
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: infective endocarditis prevention; ADA: antibiotic prophylaxis
- <sub>`dental-292`, draft</sub>

</details>

<details>
<summary><b>Bite and jaw growth</b> (19)</summary>

**Approve braces as medically necessary for a child, or turn down the request?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Approve full treatment / Approve early treatment only / Ask for records or a second review / Decline with reasons and an appeal route
- *It depends on:* bite severity score, cleft or facial syndrome, palate injury from the bite, missing or impacted teeth, chewing or speech problem, age and tooth stage
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CMS: Medicaid dental benefit for children; American Association of Orthodontists: medically necessary orthodontic care
- <sub>`dental-266`, draft</sub>

**Correct a teenager's or adult's jaw mismatch with braces alone or jaw surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* braces alone to mask it / braces plus jaw surgery / growth-guiding appliance while still growing / wait for growth to finish or leave untreated
- *It depends on:* size of jaw mismatch, growth finished, chewing, breathing or speech problem, sleep apnea, jaw joint disease, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOMS: orthognathic surgery criteria; American Association of Orthodontists: orthodontic treatment
- <sub>`dental-004`, checked by an AI acting as a specialist</sub>

**Expand the palate to help a child's sleep apnea?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Send to medical care for tonsils and weight first / Expand because the narrow jaw also needs it / Expand as an add-on when apnea persists after tonsil removal / No expansion when the palate is normal width
- *It depends on:* sleep study result, narrow palate or crossbite, tonsil size and past removal, weight, age, facial syndrome
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Association of Orthodontists: sleep apnea; AAPD: obstructive sleep apnea
- *Documents:* [Sleep-disordered breathing and orthodontics: An American Association of Orthodontists white…](https://doi.org/10.1016/j.ajodo.2026.01.014) (2026)
- <sub>`dental-079`, checked by an AI acting as a specialist</sub>

**Extract premolars to straighten a teenager's crowded teeth or make space another way?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* align without extractions / expand the arch or slim tooth contacts / extract premolars
- *It depends on:* millimeters of crowding, lip and profile fullness, front tooth angle, gum thickness, growth left, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Association of Orthodontists: orthodontic treatment
- <sub>`dental-063`, checked by an AI acting as a specialist</sub>

**Extract the baby canine, uncover the adult canine or watch a child's upper canine that is off course?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* extract the baby canine and recheck / surgical uncovering with orthodontic traction / watch with repeat imaging / remove the impacted canine
- *It depends on:* age, canine position and angle on X-ray, root damage to the neighboring incisor, space in the arch, baby canine root status
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAPD: management of the developing dentition; American Association of Orthodontists: orthodontic treatment
- *Documents:* [Management of the Developing Dentition and Occlusion in Pediatric Dentistry (The Reference…](https://www.aapd.org/globalassets/media/policies_guidelines/bp_developdentition26.pdf) (2026)
- <sub>`dental-064`, checked by an AI acting as a specialist</sub>

**Fit an appliance to stop a child's thumb sucking, or coach and wait?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Coaching and rewards with a recheck / Habit-breaking appliance / Referral for behavioral help
- *It depends on:* age, hours a day, open bite or crossbite, adult front teeth coming in, child wants to stop, family stress
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAPD: management of the developing dentition
- *Documents:* [Management of the Developing Dentition and Occlusion in Pediatric Dentistry (The Reference…](https://www.aapd.org/globalassets/media/policies_guidelines/bp_developdentition26.pdf) (2026)
- <sub>`dental-080`, checked by an AI acting as a specialist</sub>

**Hold the space after a child loses a baby molar early?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* space maintainer / watch with repeat measurements / refer to orthodontics
- *It depends on:* which tooth, age, eruption stage of the adult tooth, crowding, decay risk, missing adult tooth
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAPD: management of the developing dentition
- *Documents:* [Management of the Developing Dentition and Occlusion in Pediatric Dentistry (The Reference…](https://www.aapd.org/globalassets/media/policies_guidelines/bp_developdentition26.pdf) (2026)
- <sub>`dental-003`, checked by an AI acting as a specialist</sub>

**Start a face mask now for a child's underbite, or wait until growth ends?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Simple appliance to move the front teeth only / Face mask with or without expansion now / Bone-anchored plates in later childhood / Wait and plan jaw surgery after growth
- *It depends on:* age and tooth stage, small upper or large lower jaw, front teeth shift on closing, family history of large jaw, cooperation, teasing or distress
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAPD: management of the developing dentition; American Association of Orthodontists: orthodontic treatment
- *Documents:* [Management of the Developing Dentition and Occlusion in Pediatric Dentistry (The Reference…](https://www.aapd.org/globalassets/media/policies_guidelines/bp_developdentition26.pdf) (2026); [Expert consensus on early orthodontic treatment of class III malocclusion](https://doi.org/10.1038/s41368-025-00357-9) (2025)
- <sub>`dental-081`, checked by an AI acting as a specialist</sub>

**Start braces early for a child's protruding front teeth or crossbite, or wait for adult teeth?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* wait and treat once in the early teens / early first-phase treatment now / correct the crossbite only
- *It depends on:* type of bite problem, jaw shift on closing, front tooth injury risk, age and tooth eruption stage, teasing or distress, cooperation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Association of Orthodontists: orthodontic treatment; AAPD: management of the developing dentition
- *Documents:* [Management of the Developing Dentition and Occlusion in Pediatric Dentistry (The Reference…](https://www.aapd.org/globalassets/media/policies_guidelines/bp_developdentition26.pdf) (2026)
- <sub>`dental-062`, checked by an AI acting as a specialist</sub>

**Start braces now in an adult with past gum disease, or wait?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Treat the gums first and recheck / Start light forces with frequent gum care / Advise against moving the teeth
- *It depends on:* pocket depth and bleeding, bone loss pattern, months stable, smoking, diabetes control, cleaning skill
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Association of Orthodontists: orthodontic treatment; AAP (periodontology): periodontitis treatment
- *Documents:* [Expert consensus on orthodontic treatment of patients with periodontal disease](https://doi.org/10.1038/s41368-025-00356-w) (2025)
- <sub>`dental-082`, checked by an AI acting as a specialist</sub>

**Treat this bite with clear aligners or fixed braces?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Clear aligners / Fixed braces / Braces first, then aligners
- *It depends on:* type and size of tooth movement, likely hours of wear, decay and gum risk, tooth stage, tooth shape for attachments, cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Association of Orthodontists: orthodontic treatment
- *Documents:* [Clear aligner orthodontic treatment: An international modified Delphi consensus study](https://doi.org/10.1016/j.ajodo.2025.07.012) (2025)
- <sub>`dental-083`, checked by an AI acting as a specialist</sub>

**Which plan for a baby molar stuck to bone and sinking below the bite?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep and watch / Build up the crown / Extract and hold the space / Extract or remove the crown and close the space
- *It depends on:* adult tooth present below or not, depth of sinking, neighbors tipping, age, root left, crowding
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAPD: management of the developing dentition
- *Documents:* [Management of the Developing Dentition and Occlusion in Pediatric Dentistry (The Reference…](https://www.aapd.org/globalassets/media/policies_guidelines/bp_developdentition26.pdf) (2026)
- <sub>`dental-084`, checked by an AI acting as a specialist</sub>

**Which treatment for a deep bite that wears the teeth or injures the palate?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Braces or aligners that open the bite / Bite plate during growth / Braces plus jaw surgery / Build up worn teeth
- *It depends on:* growth left, jaw pattern, gum show when smiling, palate injury, tooth wear, missing back teeth
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Association of Orthodontists: orthodontic treatment
- <sub>`dental-085`, checked by an AI acting as a specialist</sub>

**Which way to widen a narrow upper jaw: tooth-held expander, bone-held expander or surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Tooth-held expander / Bone-held expander / Surgically assisted expansion / Leave the width and line up the teeth only
- *It depends on:* age and how closed the palate seam is, jaw shift on closing, millimeters of widening needed, gum and bone thickness at the back teeth, tooth anchorage, nasal blockage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAPD: management of the developing dentition; American Association of Orthodontists: orthodontic treatment
- *Documents:* [Management of the Developing Dentition and Occlusion in Pediatric Dentistry (The Reference…](https://www.aapd.org/globalassets/media/policies_guidelines/bp_developdentition26.pdf) (2026)
- <sub>`dental-086`, checked by an AI acting as a specialist</sub>

**Operate on a jaw joint that is still overgrowing, or wait for it to stop?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch with repeat records / Shave the joint head to stop growth / Braces and jaw surgery once growth stops / Joint and jaw surgery together
- *It depends on:* bite and chin shift over months, age, bone scan uptake side to side, tumor signs on CT, pain or poor chewing, facial distress
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOMS: temporomandibular joint surgery
- <sub>`dental-278`, draft</sub>

**Bring an orthodontic patient in early when remote photo scans show aligners not seating?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* continue and rescan / slow the aligner change schedule / in-office visit now
- *It depends on:* aligner gap on scan, weeks at current stage, wear time, broken attachment or bracket, gum inflammation, pain
- *AI:* ● recommends. Today: authorized product, such as DentalMonitoring
- *Guidance to check:* American Association of Orthodontists: teledentistry
- <sub>`dental-065`, checked by an AI acting as a specialist</sub>

**Pause tooth movement when X-rays show roots getting shorter?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Pause for some months and image again / Continue with lighter force and closer X-rays / Stop and accept the result
- *It depends on:* share of root lost, number of teeth, treatment goals still open, force and type of movement, past tooth injury, thyroid or parathyroid disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Association of Orthodontists: orthodontic treatment
- <sub>`dental-087`, checked by an AI acting as a specialist</sub>

**Take braces off early when white spots or decay appear from poor cleaning?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Coaching plus high-fluoride products and close checks / Take wires off for a rest / Remove braces early and hold with retainers
- *It depends on:* number and depth of spots, open cavities, bleeding gums, response to coaching, months left, diet and dry mouth
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Association of Orthodontists: orthodontic treatment
- *Documents:* [White spot lesions in orthodontics: consensus statements for prevention and management](https://doi.org/10.2319/062523-440.1) (2023)
- <sub>`dental-088`, checked by an AI acting as a specialist</sub>

**Which retainer after braces come off, and for how long?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Removable retainer at night, long term / Bonded wire with regular checks / Bonded wire plus night retainer
- *It depends on:* starting crowding, gaps or rotations, past gum disease, cleaning skill, growth left, likely wear, tooth grinding
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Association of Orthodontists: retention
- <sub>`dental-089`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Bleeding risk in dental surgery</b> (7)</summary>

**Send a patient still bleeding hours after extraction to hospital?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* firm pressure and recheck by phone / return to the office for packing and stitches / emergency department now
- *It depends on:* response to firm pressure, blood thinner, dizziness, known bleeding disorder, neck or tongue swelling, travel time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOMS: dentoalveolar surgery; ADA: anticoagulants and dental procedures
- *Documents:* [Oral Anticoagulant and Antiplatelet Medications and Dental Procedures](https://www.ada.org/resources/ada-library/oral-health-topics/oral-anticoagulant-and-antiplatelet-medications-and-dental-procedures)
- <sub>`dental-005`, checked by an AI acting as a specialist</sub>

**Order clotting tests or go straight to extraction in a patient with cirrhosis?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Extract with local measures without routine tests / Check platelets and fibrinogen first / Extract in hospital with the liver team
- *It depends on:* jaundice, ascites or past bleeding, platelet count, kidney function, number of teeth, infection, blood thinner use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASLD: bleeding and clotting in liver disease; AGA: coagulation in cirrhosis
- *Documents:* [Vascular Liver Disorders, Portal Vein Thrombosis, and Procedural Bleeding in Patients With…](https://doi.org/10.1002/hep.31646) (2021)
- <sub>`dental-091`, checked by an AI acting as a specialist</sub>

**Extract a tooth in the office or at a treatment center in hemophilia or von Willebrand disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Office with local measures and an antifibrinolytic / Office after hematology arranges factor or desmopressin / Hospital or hemophilia center
- *It depends on:* type and factor level, inhibitor, current preventive drug, past response to desmopressin, number of teeth, jaw nerve block needed, past dental bleeding
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* National Bleeding Disorders Foundation: dental care
- *Documents:* [Bleeding Disorders Dental Program: Information for the Dentist](https://wv.bleeding.org/file_download/83ba7528-c021-44a3-92e0-6eee8789b238)
- <sub>`dental-090`, checked by an AI acting as a specialist</sub>

**Extract now, give platelets first or wait when platelets are low?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Extract with local bleeding control / Give platelets just before, then extract / Raise the count with treatment first / Wait for recovery and control infection
- *It depends on:* platelet count and trend, cause of the low count, infection or pain, number of teeth, other clotting problem, expected recovery date
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AABB: platelet transfusion; ASCO: platelet transfusion in cancer
- *Documents:* [Platelet Transfusion: 2025 AABB and ICTMG International Clinical Practice Guidelines](https://doi.org/10.1001/jama.2025.7529) (2025)
- <sub>`dental-092`, checked by an AI acting as a specialist</sub>

**Hold a blood thinner or platelet drug before extraction?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* continue with local bleeding control / delay the morning dose / hold after prescriber agrees / postpone elective extraction
- *It depends on:* number of teeth, drug and last dose, clot risk including a recent heart stent, kidney function, INR if on warfarin, bleeding history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: anticoagulants and dental procedures; CHEST: perioperative antithrombotic therapy
- *Documents:* [Oral Anticoagulant and Antiplatelet Medications and Dental Procedures](https://www.ada.org/resources/ada-library/oral-health-topics/oral-anticoagulant-and-antiplatelet-medications-and-dental-procedures)
- <sub>`dental-006`, checked by an AI acting as a specialist</sub>

**Extract today when a warfarin patient's blood test is missing or out of range?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Test now and go ahead if in range / Limit to one tooth with local measures / Call the prescriber and rebook
- *It depends on:* last result and date, number of teeth, swelling or pain, office finger-stick test, new drugs, past bleeding
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: anticoagulants and dental procedures
- <sub>`dental-293`, draft</sub>

**Which next step in the office when a socket keeps bleeding after firm pressure?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove loose clot, pack and stitch / Add gauze soaked in tranexamic acid / Seal bone or tie the vessel / Blood tests and hospital transfer
- *It depends on:* bone or soft tissue source, pulsing blood, blood thinner and last dose, blood pressure, loose clot or torn gum, dizziness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOMS: dentoalveolar surgery; ADA: anticoagulants and dental procedures
- *Documents:* [Oral Anticoagulant and Antiplatelet Medications and Dental Procedures](https://www.ada.org/resources/ada-library/oral-health-topics/oral-anticoagulant-and-antiplatelet-medications-and-dental-procedures)
- <sub>`dental-093`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Braces problems between visits</b> (1)</summary>

**Handle a broken bracket or poking wire at home, or bring the patient in?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Wax and home advice / Short repair visit / Same-day visit / Emergency department
- *It depends on:* pain or cut cheek, loose piece swallowed or breathed in, photo, days to next visit, stage of treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Association of Orthodontists: orthodontic emergencies
- <sub>`dental-311`, draft</sub>

</details>

<details>
<summary><b>Broken and failing dental work</b> (5)</summary>

**Fill, crown, root-treat or extract a cracked back tooth that hurts on biting?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* bonded filling covering the cusps / crown / root canal then crown / extract a split tooth
- *It depends on:* lingering cold pain, crack across the floor, deep narrow pocket, cusp loose, dark area at the root tip, grinding
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAE: cracked teeth and root fracture
- <sub>`dental-094`, checked by an AI acting as a specialist</sub>

**Rebuild badly worn teeth now or control acid, vomiting or grinding first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* treat the cause and monitor / night guard and fluoride / bonded build-ups / full-mouth crowns
- *It depends on:* cause of wear, reflux or eating disorder signs, sleep apnea signs, speed of wear, pain, bite height lost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: dental erosion
- <sub>`dental-095`, checked by an AI acting as a specialist</sub>

**Recement a crown that fell off, remake it or extract the tooth?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* recement now / temporary cement and plan a new crown / root canal or gum trimming then new crown / extract
- *It depends on:* decay under the crown, tooth height left, root crack, crown intact and fitting, pain or infection, risk of swallowing it
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American College of Prosthodontists: fixed restorations
- <sub>`dental-096`, checked by an AI acting as a specialist</sub>

**Remove sound amalgam fillings when a patient fears mercury or metal allergy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* leave in place and explain / patch testing first / replace only the filling touching a sore / replace failed fillings with another material
- *It depends on:* decay or fracture under the filling, sore patch touching the metal, patch test result, pregnancy, kidney disease, tooth loss from removal
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: dental amalgam recommendations
- *Documents:* [Dental Amalgam Fillings Recommendations - Graphics](https://www.fda.gov/medical-devices/dental-amalgam-fillings/dental-amalgam-fillings-recommendations-graphics) (2021)
- <sub>`dental-097`, checked by an AI acting as a specialist</sub>

**Repair, cut or replace a bridge when one supporting tooth fails?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* repair through the bridge / cut off and keep the sound part / new bridge / remove and use an implant or partial denture
- *It depends on:* which support failed, decay or root crack, bone support of other supports, length of the bridge, implant suitability, patient goals
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American College of Prosthodontists: fixed restorations
- <sub>`dental-098`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Child behavior in the chair</b> (2)</summary>

**Stop or finish when a child becomes upset halfway through a filling?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Pause and coach / Place a temporary filling and stop / Finish quickly with parent agreement
- *It depends on:* open tooth or bleeding, numbness, minutes left, age, parent's wishes, danger from movement
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAPD: behavior guidance
- <sub>`dental-299`, draft</sub>

**Treat a child brought by a grandparent or sitter without written consent?**

- *When:* Dose and deliver · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Phone the guardian now / Emergency relief only / Exam and rebook
- *It depends on:* legal guardian reachable, emergency or routine, procedure planned, court orders, past written permission
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAPD: informed consent
- <sub>`dental-300`, draft</sub>

</details>

<details>
<summary><b>Child dental cover</b> (1)</summary>

**Does this child meet the Medicaid rules for dental care under anesthesia?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Submit now / Add missing records / Treat in stages / Appeal a refusal
- *It depends on:* age, number of teeth, failed awake attempts, disability or medical risk, state rules, notes on file
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: Medicaid EPSDT dental benefit; AAPD: medically necessary care
- <sub>`dental-314`, draft</sub>

</details>

<details>
<summary><b>Child dental neglect</b> (1)</summary>

**Report a child's untreated decay or mouth injury to child protection?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* remove barriers and recheck soon / involve social work / report to child protection now
- *It depends on:* pain or infection, missed visits after explanation, access barriers, injury story, other bruises, siblings
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAPD: child abuse and neglect in dental settings; AAP: oral and dental aspects of child abuse
- *Documents:* [Recognizing and Responding to Medical Neglect: Clinical Report](https://doi.org/10.1542/peds.2026-079368) (2026); [The evaluation of suspected child physical abuse](https://doi.org/10.1542/peds.2015-0356) (2015)
- <sub>`dental-007`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Childhood tooth decay</b> (13)</summary>

**Apply fluoride varnish at a young child's medical visit or leave it to the dentist?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* varnish now / varnish now plus dental referral / leave to the dentist when it is already up to date
- *It depends on:* teeth present, date of last varnish, regular dentist or not, decay risk, mouth ulcers or resin allergy, parent wishes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* USPSTF: dental caries in children younger than 5 years; AAPD: fluoride therapy
- *Documents:* [Best Practices: Fluoride Therapy, The Reference Manual of Pediatric Dentistry](https://www.aapd.org/globalassets/media/policies_guidelines/bp_fluoridetherapy26.pdf) (2023)
- <sub>`dental-099`, checked by an AI acting as a specialist</sub>

**Book a baby's first dental visit now or keep dental checks in the medical office?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* dental visit now / medical office checks and varnish until a dentist is available / urgent dental visit for visible decay
- *It depends on:* age and first tooth, visible white or brown spots, decay in parent or siblings, night feeding, dentists who see infants, special health needs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAPD: periodicity of dental examination; AAP: maintaining oral health in young children
- *Documents:* [Recommendations for Pediatric Oral Health Assessment, Preventive Services, and Anticipatory…](https://www.aapd.org/assets/1/7/Periodicity-AAPDSchedule.pdf)
- <sub>`dental-100`, checked by an AI acting as a specialist</sub>

**Prescribe fluoride tablets or drops for a child aged 3 or older?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* varnish and toothpaste only / add tablets or drops / test the home water before deciding
- *It depends on:* decay risk level, fluoride in home water, age, other fluoride sources, toothpaste swallowing, access to varnish
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: ingestible fluoride drug products; ADA: fluoride supplements
- *Documents:* [Ingestible Fluoride Drug Products](https://www.fda.gov/news-events/public-health-focus/ingestible-fluoride-drug-products) (2025); [Best Practices: Fluoride Therapy, The Reference Manual of Pediatric Dentistry](https://www.aapd.org/globalassets/media/policies_guidelines/bp_fluoridetherapy26.pdf) (2023)
- <sub>`dental-008`, checked by an AI acting as a specialist</sub>

**Seal the grooves of a child's permanent molars, and with which material?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* resin sealant / glass ionomer sealant / fluoride varnish and recheck
- *It depends on:* decay risk, depth of grooves, early decay already present, how far the tooth has erupted, ability to keep it dry
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: pit-and-fissure sealants; AAPD: pit-and-fissure sealants
- *Documents:* [Evidence-based clinical practice guideline for the use of pit-and-fissure sealants: A report…](https://doi.org/10.1016/j.adaj.2016.06.001) (2016)
- <sub>`dental-009`, checked by an AI acting as a specialist</sub>

**Take bitewing X-rays at this child's checkup or wait?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* no X-rays while the back surfaces can be seen / bitewings now / wait and repeat by decay risk
- *It depends on:* back teeth touching so surfaces cannot be seen, decay risk, past fillings or decay, time since last images, cooperation, visible cavities
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA/AAOMR: patient selection for dental radiography
- *Documents:* [American Dental Association and American Academy of Oral and Maxillofacial Radiology patient…](https://doi.org/10.1016/j.adaj.2025.10.013) (2026)
- <sub>`dental-102`, checked by an AI acting as a specialist</sub>

**Bring a child back every 3 months instead of every 6 because of high decay risk?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Usual 6-month visits / 3-month visits with varnish / 3-month visits plus silver fluoride and home coaching / Refer to a pediatric dentist
- *It depends on:* new cavities or white spots, sugary drinks and snacks, fluoride in water and toothpaste, decay in parent or siblings, visible plaque, special health needs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAPD: caries risk assessment; AAPD: periodicity of dental examination
- *Documents:* [Recommendations for Pediatric Oral Health Assessment, Preventive Services, and Anticipatory…](https://www.aapd.org/assets/1/7/Periodicity-AAPDSchedule.pdf)
- <sub>`dental-262`, draft</sub>

**Arrest decay in a baby tooth with silver fluoride or restore it now?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* silver fluoride and recheck / filling or crown now / silver fluoride then restore later
- *It depends on:* cavity depth, nerve symptoms, child cooperation, time until the tooth sheds, silver allergy, parent view on black staining
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAPD: silver diamine fluoride; ADA: nonrestorative caries treatment
- *Documents:* [Evidence-based clinical practice guideline on nonrestorative treatments for carious lesions: A…](https://doi.org/10.1016/j.adaj.2018.07.002) (2018)
- <sub>`dental-010`, checked by an AI acting as a specialist</sub>

**Crown, arrest or extract badly decayed baby front teeth?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* tooth-colored crowns / silver fluoride and watch / extract with or without a replacement appliance
- *It depends on:* pain or abscess, tooth structure left, child's age, ability to cooperate, speech and appearance concerns, decay still active
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAPD: pediatric restorative dentistry
- *Documents:* [Best Practices: Restorative Dentistry, The Reference Manual of Pediatric Dentistry](https://www.aapd.org/globalassets/media/policies_guidelines/bp_restorativedent26.pdf) (2026)
- <sub>`dental-103`, checked by an AI acting as a specialist</sub>

**Fit a steel crown without drilling over a decayed baby molar, or drill and fill it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* steel crown without drilling / remove soft decay and fill / drill and fit a crown under local anesthetic / silver fluoride and watch
- *It depends on:* nerve pain or abscess, number of surfaces decayed, clear dentin over the nerve on X-ray, cooperation, time until the tooth sheds, silver look or nickel allergy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAPD: pediatric restorative dentistry
- *Documents:* [Best Practices: Restorative Dentistry, The Reference Manual of Pediatric Dentistry](https://www.aapd.org/globalassets/media/policies_guidelines/bp_restorativedent26.pdf) (2026)
- <sub>`dental-104`, checked by an AI acting as a specialist</sub>

**Give a second general anesthetic when a child's decay comes back soon after the first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* arrest decay and rebuild home care first / treat awake or with light sedation / second general anesthetic with a firm recall plan
- *It depends on:* child's age, pain or infection, number of new cavities, home care and diet since, cooperation now, anesthesia risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAPD: behavior guidance; AAPD: early childhood caries
- <sub>`dental-105`, checked by an AI acting as a specialist</sub>

**Save a baby tooth with decay reaching the nerve or extract it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* cover the deep decay without exposing the nerve / pulpotomy / root canal or antibiotic-paste treatment / extraction with space check
- *It depends on:* spontaneous pain, abscess or root damage on X-ray, bleeding control, time until shedding, restorability, endocarditis risk or antibiotic allergy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAPD: pulp therapy
- *Documents:* [Best Practices: Pulp Therapy, The Reference Manual of Pediatric Dentistry](https://www.aapd.org/globalassets/media/policies_guidelines/bp_pulptherapy-26.pdf) (2026)
- <sub>`dental-011`, checked by an AI acting as a specialist</sub>

**Treat a young child's widespread decay under general anesthesia or awake in stages?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* staged awake care with decay arrest / office sedation / general anesthesia
- *It depends on:* number of teeth, age, pain or infection, cooperation, airway and medical risk, wait for an operating room
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAPD: behavior guidance; AAPD: early childhood caries
- <sub>`dental-012`, checked by an AI acting as a specialist</sub>

**Stop fluoride drops in a child under 3 who already takes them?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop and use a smear of fluoride toothpaste plus varnish / test the water then decide / refer to a pediatric dentist for a high-risk prevention plan
- *It depends on:* child's age, fluoride level in home water, decay seen, toothpaste use, varnish access, parent preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: ingestible fluoride drug products; ADA: fluoride supplements
- *Documents:* [Ingestible Fluoride Drug Products](https://www.fda.gov/news-events/public-health-focus/ingestible-fluoride-drug-products) (2025)
- <sub>`dental-108`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cleft and tongue-tie</b> (6)</summary>

**Bring in a baby who refuses milk or bleeds after a tongue-tie cut?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency care now / Same-day exam with weight and feeding check / Comfort feeding, pain relief and next-day call
- *It depends on:* bleeding that restarts or fills the mouth, wet diapers, weight, fever, vitamin K at birth, days since the cut
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: ankyloglossia and breastfeeding
- *Documents:* [Identification and Management of Ankyloglossia and Its Effect on Breastfeeding in Infants:…](https://doi.org/10.1542/peds.2024-067605) (2024)
- <sub>`dental-109`, checked by an AI acting as a specialist</sub>

**Cut a tongue-tie today when the baby has had no vitamin K injection?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Give vitamin K first and delay the cut / Continue feeding support without cutting / Hematology advice and clotting tests first
- *It depends on:* oral drops or nothing given, age, family bleeding history, bruising, urgency of the feeding problem, parents' reasons
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: vitamin K and the newborn
- <sub>`dental-110`, checked by an AI acting as a specialist</sub>

**Cut a young child's upper lip-tie for feeding trouble or a front gap?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Leave it and support feeding / Wait for adult canines, then reassess / Release together with closing the gap
- *It depends on:* latch assessment, weight gain, age and adult canines in or not, gap size, gum recession or pain, planned braces
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: ankyloglossia; AAPD: frenulum management
- *Documents:* [Clinical Consensus Statement: Ankyloglossia in Children](https://doi.org/10.1177/0194599820915457) (2020); [Policy on Management of the Frenulum in Pediatric Patients](https://www.aapd.org/media/Policies) (2026)
- <sub>`dental-111`, checked by an AI acting as a specialist</sub>

**Graft bone into a child's cleft gum ridge now or wait?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* graft before the canine erupts / expand the arch first then graft / graft earlier for the lateral incisor / wait and re-image
- *It depends on:* canine root development, age, lateral incisor present, arch expansion complete, fistula, hygiene
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACPA: cleft and craniofacial care
- *Documents:* [Parameters of Care For Evaluation and Treatment of Individuals with Cleft Lip/Palate and/or…](https://acpacares.org/wp-content/uploads/2025/02/2024-ACPA_ParametersOfCare_Final.pdf) (2024)
- <sub>`dental-014`, checked by an AI acting as a specialist</sub>

**Release a tongue-tie in an older child with speech trouble, or try speech therapy first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Speech therapy and recheck / Release plus therapy / No treatment when speech errors are unrelated
- *It depends on:* sounds affected, tongue reach, speech therapist's findings, hearing, trouble eating or cleaning teeth, bleeding risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: ankyloglossia; AAPD: frenulum management
- *Documents:* [Clinical Consensus Statement: Ankyloglossia in Children](https://doi.org/10.1177/0194599820915457) (2020); [Policy on Management of the Frenulum in Pediatric Patients](https://www.aapd.org/media/Policies) (2026)
- <sub>`dental-112`, checked by an AI acting as a specialist</sub>

**Repair an infant's cleft lip now or wait?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* repair now / wait and support feeding / mold the gums and lip first
- *It depends on:* weight gain, age, blood count, heart or airway anomaly, cleft width, pre-surgical molding
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACPA: cleft and craniofacial care
- *Documents:* [Parameters of Care For Evaluation and Treatment of Individuals with Cleft Lip/Palate and/or…](https://acpacares.org/wp-content/uploads/2025/02/2024-ACPA_ParametersOfCare_Final.pdf) (2024)
- <sub>`dental-013`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Deep neck infection</b> (9)</summary>

**Secure the airway before CT when floor-of-mouth swelling is spreading?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* awake intubation first / surgical airway first / CT now with an airway team present
- *It depends on:* noisy breathing, ability to lie flat, drooling, voice change, mouth opening, oxygen level
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: difficult airway management; AAOMS: odontogenic infection
- *Documents:* [2022 American Society of Anesthesiologists Practice Guidelines for Management of the Difficult…](https://doi.org/10.1097/aln.0000000000004002) (2022); [Canadian Airway Focus Group updated consensus-based recommendations for management of the…](https://doi.org/10.1007/s12630-021-02008-z) (2021)
- <sub>`dental-017`, checked by an AI acting as a specialist</sub>

**Send a patient with facial swelling from a tooth to the emergency department now?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* call an ambulance / same-day hospital transfer / treat in the office with next-day check
- *It depends on:* trouble breathing or swallowing, raised floor of mouth, limited mouth opening, fever, eye swelling, immune status
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: antibiotics for dental pain and swelling; AAOMS: odontogenic infection
- *Documents:* [Evidence-based clinical practice guideline on antibiotic use for the urgent management of…](https://doi.org/10.1016/j.adaj.2019.08.020) (2019)
- <sub>`dental-016`, checked by an AI acting as a specialist</sub>

**Order CT with contrast for facial swelling from a tooth, or treat after exam and dental X-ray?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Exam and dental X-ray only / Contrast CT of face and neck now / Ultrasound for a shallow swelling
- *It depends on:* mouth opening, swallowing or voice change, raised floor of mouth, swelling below the jaw, eye swelling, kidney function, pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOMS: odontogenic infection
- <sub>`dental-113`, checked by an AI acting as a specialist</sub>

**Send a patient to the ICU, a step-down unit or the ward after drainage of a deep tooth infection?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ward with frequent airway checks / Step-down unit / ICU
- *It depends on:* airway swelling on CT, neck spaces involved, breathing tube kept in, sepsis signs, C-reactive protein, diabetes or weak immunity
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOMS: odontogenic infection
- *Documents:* [Prediction of intensive care unit admission using machine learning in patients with…](https://doi.org/10.5125/jkaoms.2024.50.4.216) (2024)
- <sub>`dental-259`, draft</sub>

**Drain a deep dental space infection tonight or try IV antibiotics first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* operate tonight and remove the source / IV antibiotics with repeat exam in hours / image-guided needle drainage
- *It depends on:* airway threat, abscess on CT, spaces involved, mouth opening, sepsis signs, immune status
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOMS: odontogenic infection
- <sub>`dental-018`, checked by an AI acting as a specialist</sub>

**Add a steroid to antibiotics and drainage for a severe tooth infection with a stiff jaw?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotics and drainage without a steroid / Short steroid course once drainage is arranged / Secure the airway first
- *It depends on:* airway narrowing, diabetes control, immune status, drainage already done or planned tonight, sepsis, swelling around planned airway tube removal
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOMS: odontogenic infection
- <sub>`dental-114`, checked by an AI acting as a specialist</sub>

**Remove the causing tooth during drainage of a deep tooth infection, or later?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove it in the same operation / Remove it once swelling settles / Drain and plan a root canal
- *It depends on:* tooth can be saved or not, access with a stiff jaw, airway plan, immune status, bleeding risk, pus found
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOMS: odontogenic infection
- <sub>`dental-115`, checked by an AI acting as a specialist</sub>

**Remove the breathing tube after deep neck drainage, keep it in, or do a tracheostomy?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove it with an airway team present / Keep it in and recheck in the ICU / Tracheostomy
- *It depends on:* swelling around the voice box, throat-side spaces involved, cuff leak, how hard the first intubation was, repeat drainage planned, sepsis
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: difficult airway management; AAOMS: odontogenic infection
- *Documents:* [2022 American Society of Anesthesiologists Practice Guidelines for Management of the Difficult…](https://doi.org/10.1097/aln.0000000000004002) (2022); [Predictive factors in difficult postoperative airway management of severe odontogenic deep…](https://doi.org/10.1007/s10266-024-01041-w) (2025)
- <sub>`dental-269`, draft</sub>

**Send a patient home on tablets after hospital drainage of a tooth infection?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home on tablets with a check in 2 days / One more day of injected antibiotics / Home without further antibiotics
- *It depends on:* fever-free time, swallowing and mouth opening, drain out, white count trend, causing tooth removed, diabetes, help and transport
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOMS: odontogenic infection
- <sub>`dental-116`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Dental abscess</b> (6)</summary>

**Admit a child whose cheek swelling from a bad tooth is closing the eye?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* admit for IV antibiotics and early extraction / extract today with oral antibiotics and next-day check when well / emergency scan and eye review
- *It depends on:* fever and drinking, eye movement and vision, age, speed of spread, tooth source, response to first doses
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAPD: antibiotic therapy for pediatric dental patients
- <sub>`dental-117`, checked by an AI acting as a specialist</sub>

**Add antibiotics after draining a small abscess beside a tooth?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* drainage and tooth treatment alone / drainage plus a short antibiotic course / hospital care for spreading infection
- *It depends on:* fever or malaise, spread beyond the gum, weak immunity, source treated or not, past C. difficile infection, allergy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: antibiotics for dental pain and swelling
- *Documents:* [Evidence-based clinical practice guideline on antibiotic use for the urgent management of…](https://doi.org/10.1016/j.adaj.2019.08.020) (2019)
- <sub>`dental-118`, checked by an AI acting as a specialist</sub>

**Give antibiotics for toothache when dental treatment is delayed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* pain relief and prompt dental treatment without antibiotics / delayed prescription for a dead tooth / antibiotics now plus urgent dental care / hospital for spreading swelling
- *It depends on:* fever or malaise, swelling and its spread, immune status, nerve alive or dead, days until treatment, allergy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: antibiotics for dental pain and swelling; CDC: antibiotic stewardship in dentistry
- *Documents:* [Evidence-based clinical practice guideline on antibiotic use for the urgent management of…](https://doi.org/10.1016/j.adaj.2019.08.020) (2019)
- <sub>`dental-019`, checked by an AI acting as a specialist</sub>

**Which antibiotic for a dental infection when penicillin allergy is reported?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* penicillin-type drug after allergy review / cephalosporin / azithromycin / clindamycin
- *It depends on:* reaction type and timing, later penicillin use, past C. difficile infection, local resistance, heart rhythm drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: antibiotics for dental pain and swelling; FDA: azithromycin label
- *Documents:* [Evidence-based clinical practice guideline on antibiotic use for the urgent management of…](https://doi.org/10.1016/j.adaj.2019.08.020) (2019)
- <sub>`dental-020`, checked by an AI acting as a specialist</sub>

**Stop dental antibiotics at the three-day check or finish the course?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop now / continue a few more days and recheck / change plan because of no response
- *It depends on:* fever gone, swelling shrinking, source drained or removed, days since symptoms ended, weak immunity, diarrhea
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: antibiotics for dental pain and swelling; CDC: antibiotic stewardship in dentistry
- *Documents:* [Evidence-based clinical practice guideline on antibiotic use for the urgent management of…](https://doi.org/10.1016/j.adaj.2019.08.020) (2019)
- <sub>`dental-119`, checked by an AI acting as a specialist</sub>

**Which next step when a dental abscess worsens after two or three days of amoxicillin?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* drain or remove the source now / drain plus add metronidazole / drain plus switch to amoxicillin-clavulanate / hospital scan and IV antibiotics
- *It depends on:* source drained or not, mouth opening, swallowing or breathing trouble, fever, doses taken, weak immunity
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: antibiotics for dental pain and swelling; AAOMS: odontogenic infection
- *Documents:* [Evidence-based clinical practice guideline on antibiotic use for the urgent management of…](https://doi.org/10.1016/j.adaj.2019.08.020) (2019)
- <sub>`dental-120`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Dental care around cancer treatment</b> (8)</summary>

**Extract teeth before head and neck radiation?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* extract with healing time / keep and restore / start radiation without delay and manage teeth later
- *It depends on:* planned jaw dose, tooth outlook, days until radiation, tumor growth, home care, mouth opening
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO/ISOO-MASCC: osteoradionecrosis prevention and management
- *Documents:* [Prevention and Management of Osteoradionecrosis in Patients With Head and Neck Cancer Treated…](https://doi.org/10.1200/jco.23.02750) (2024)
- <sub>`dental-021`, checked by an AI acting as a specialist</sub>

**Treat new mouth ulcers or white patches during chemotherapy as thrush, herpes or drug damage?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Start antifungal treatment / Swab and start an antiviral / Treat as drug sores with rinses / Swab for fungus and virus, treat both meanwhile
- *It depends on:* patches that wipe off, ulcers on gums or hard palate, neutrophil count, antifungal or antiviral prevention, fever, drug such as an mTOR blocker
- *AI:* ● recommends. Today: early research
- *Guidance to check:* MASCC/ISOO: mucositis; IDSA: candidiasis
- *Documents:* [MASCC/ISOO clinical practice guidelines for the management of mucositis secondary to cancer…](https://doi.org/10.1002/cncr.33100) (2020); [Clinical Practice Guideline for the Management of Candidiasis: 2016 Update by the Infectious…](https://doi.org/10.1093/cid/civ933) (2016)
- <sub>`dental-121`, checked by an AI acting as a specialist</sub>

**Replan radiation to spare the jaw when predicted jaw bone death risk is high, or accept the plan?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Accept the plan with close dental follow-up / Replan to lower the jaw dose / Compare a proton plan
- *It depends on:* dose and volume of jaw treated, tumor distance from the jaw, teeth pulled before radiation, smoking, tumor coverage lost by sparing, start date
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASCO/ISOO-MASCC: osteoradionecrosis prevention and management
- *Documents:* [Prevention and Management of Osteoradionecrosis in Patients With Head and Neck Cancer Treated…](https://doi.org/10.1200/jco.23.02750) (2024); [Multi-institutional Normal Tissue Complication Probability (NTCP) Prediction Model for…](https://doi.org/10.1016/j.ijrobp.2025.12.044) (2026)
- <sub>`dental-257`, draft</sub>

**Set dental checks every 3 or 6 months after head and neck radiation, by jaw bone death risk?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Every 3 months with a cancer dental team / Every 6 months with the local dentist / Cancer dental team this week for pain, a loose tooth or bare bone
- *It depends on:* jaw dose, teeth pulled before radiation, months since radiation, dry mouth and new decay, smoking, new pain or bare bone
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASCO/ISOO-MASCC: osteoradionecrosis prevention and management
- *Documents:* [Externally validated digital decision support tool for time-to-osteoradionecrosis…](https://doi.org/10.1016/j.radonc.2025.110890) (2025)
- <sub>`dental-258`, draft</sub>

**Extract a bad tooth in an irradiated jaw or keep the roots?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Leave a quiet tooth, fluoride and watch / Root canal and crown removal / Extraction with pentoxifylline and vitamin E cover / Extraction with hyperbaric oxygen only for a selected high-dose site
- *It depends on:* radiation dose at the site, upper or lower jaw, years since radiation, infection, restorability, smoking
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO/ISOO-MASCC: osteoradionecrosis prevention and management
- *Documents:* [Prevention and Management of Osteoradionecrosis in Patients With Head and Neck Cancer Treated…](https://doi.org/10.1200/jco.23.02750) (2024)
- <sub>`dental-022`, checked by an AI acting as a specialist</sub>

**Extract an infected tooth now or wait for blood counts to recover during chemotherapy?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Extract now with antibiotics and platelet support / Antibiotics and extract at recovery / Open or drain the tooth, extract later / Hospital care tonight
- *It depends on:* neutrophil and platelet counts, days since the last cycle, fever, infection spread, next cycle date, number of teeth
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: oral complications of cancer treatment
- <sub>`dental-122`, checked by an AI acting as a specialist</sub>

**Which treatment for painful mouth graft-versus-host disease after stem cell transplant?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid rinse / Tacrolimus on the sores / Change whole-body treatment with the transplant team / Biopsy a suspicious patch first
- *It depends on:* ulcers and pain with food, thrush or herpes excluded, disease in other organs, current immune drugs, a patch that looks like cancer
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: chronic graft-versus-host disease consensus
- <sub>`dental-123`, checked by an AI acting as a specialist</sub>

**Which next pain treatment for mouth sores during head and neck radiation?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bland rinses with topical numbing / Morphine mouthwash / Doxepin rinse / Add an opioid by mouth or patch
- *It depends on:* pain score, eating and weight, fungal infection seen, chemotherapy given too, sedation or swallowing risk, opioid use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* MASCC/ISOO: mucositis
- *Documents:* [MASCC/ISOO clinical practice guidelines for the management of mucositis secondary to cancer…](https://doi.org/10.1002/cncr.33100) (2020)
- <sub>`dental-124`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Dental care in frail elders</b> (5)</summary>

**Which daily mouth care plan for a care-home resident who can't brush?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Staff brushing with fluoride paste / Add high-fluoride paste and hygienist visits / Moist swabs and lip care only near the end of life
- *It depends on:* own teeth or dentures, swallowing or feeding tube, resistance to care, decay activity, past pneumonia, staff time and training
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: older adults oral health
- <sub>`dental-125`, checked by an AI acting as a specialist</sub>

**Arrest root decay in a frail older adult or fill it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* high-fluoride toothpaste and varnish / silver fluoride / fillings
- *It depends on:* number and depth of root cavities, pain, ability to brush, dry mouth, ability to sit for treatment, staining concern
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: nonrestorative caries treatment
- *Documents:* [Evidence-based clinical practice guideline on nonrestorative treatments for carious lesions: A…](https://doi.org/10.1016/j.adaj.2018.07.002) (2018)
- <sub>`dental-024`, checked by an AI acting as a specialist</sub>

**Treat an older adult's drug-related dry mouth with a saliva stimulant or change the drugs?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* saliva substitutes and high-fluoride toothpaste / ask the prescriber to change drugs / pilocarpine or cevimeline
- *It depends on:* number of drying drugs, new decay or thrush, swallowing and denture trouble, glaucoma or heart and lung disease, radiation history, who prescribes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: dry mouth; FDA: pilocarpine label
- <sub>`dental-066`, checked by an AI acting as a specialist</sub>

**Treat, extract or leave broken teeth in a frail person with dementia?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Comfort care and prevention / Simple decay arrest / Extraction with local numbing, sedation only if needed / Full restoration
- *It depends on:* pain or infection signs, known wishes and who can consent, ability to cooperate, life expectancy, anesthesia risk, eating
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ADA: older adults oral health
- <sub>`dental-023`, checked by an AI acting as a specialist</sub>

**Stop routine dental recalls for a person with advanced illness?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Keep regular visits / Home or bedside visits / See only for pain or infection
- *It depends on:* life expectancy, mouth pain or infection, stress of travel, decay speed, wishes of person and family, home dental service
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`dental-126`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Dental care with medical illness</b> (9)</summary>

**Extract doubtful teeth before an organ or stem cell transplant, or treat only active infection?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat active infection only / Extract doubtful teeth with healing time / Go to transplant and treat teeth after recovery
- *It depends on:* days until transplant, tooth outlook, active infection, platelets and neutrophils, heart or liver reserve, number of extractions
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: dental care of the organ or stem cell transplant patient
- <sub>`dental-127`, checked by an AI acting as a specialist</sub>

**Go ahead, correct first or postpone when glucose is very high or low before dental surgery?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Treat today / Correct low glucose, recheck, then treat / Postpone elective work and refer / Same-day hospital care
- *It depends on:* glucose now, insulin or sulfonylurea and last meal, vomiting, fast breathing or confusion, spreading infection, recent A1c, sedation planned
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: standards of care; American Dental Association: diabetes
- <sub>`dental-128`, checked by an AI acting as a specialist</sub>

**Treat, postpone or send for care when blood pressure is very high in the dental chair?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Go ahead with monitoring / Do only urgent pain or infection care / Postpone and arrange prompt medical review / Ambulance for symptoms
- *It depends on:* repeat reading after rest, headache, chest pain or vision change, pregnancy, pain or infection, missed tablets, usual home pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: hypertension; AHA/ACC: high blood pressure
- *Documents:* [Hypertension (High Blood Pressure)](https://www.ada.org/resources/ada-library/oral-health-topics/hypertension)
- <sub>`dental-129`, checked by an AI acting as a specialist</sub>

**Order a Medicare-covered dental exam before a transplant, valve surgery, dialysis or cancer treatment?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Order it now, linked to the medical treatment / Urgent hospital dental review / Go ahead without it when a recent exam was clear or treatment cannot wait
- *It depends on:* treatment planned and its date, mouth pain or infection, last dental exam, teeth beyond saving, type of cover, dentist who takes Medicare
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: Medicare dental services
- <sub>`dental-272`, draft</sub>

**Do dental treatment now or wait until after pregnancy?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* treat now with local anesthesia / treat in the second trimester / postpone elective work
- *It depends on:* pain or infection, weeks of pregnancy, procedure type, blood pressure, sedation needed, bleeding risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: oral health care in pregnancy; ADA: pregnancy
- <sub>`dental-025`, checked by an AI acting as a specialist</sub>

**Do or postpone dental surgery soon after a heart attack or stroke?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Emergency care only, with the heart or stroke team / Short monitored visit now / Hospital treatment / Postpone elective work
- *It depends on:* weeks since the event, chest pain or new symptoms, stent and platelet drugs, heart function, infection or pain, planned heart surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ACC: perioperative cardiovascular management for noncardiac surgery
- *Documents:* [2026 AHA/ACC/ACS/ASNC/HRS/SCA/SCCT/SCMR/SVM Guideline for Perioperative Cardiovascular…](https://doi.org/10.1016/j.jacc.2026.06.017) (2026); [Perioperative Neurological Evaluation and Management to Lower the Risk of Acute Stroke in…](https://doi.org/10.1161/cir.0000000000000968) (2021)
- <sub>`dental-131`, checked by an AI acting as a specialist</sub>

**Extract infected teeth before heart valve surgery or operate on the heart first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* extract with antibiotic cover then valve surgery / treat only acute infection first / valve surgery first and dental care after
- *It depends on:* urgency of valve surgery, abscess or symptoms, heart failure severity, number of extractions, blood thinners, active endocarditis
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: valvular heart disease
- <sub>`dental-175`, checked by an AI acting as a specialist</sub>

**Limit or leave out epinephrine in the dental anesthetic for a patient with heart disease?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Usual anesthetic with slow injection and a lower total / Anesthetic without epinephrine / Postpone until the heart is stable
- *It depends on:* angina or recent heart attack, rhythm problem, blood pressure, nonselective beta blocker, stimulant use today, length of procedure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: lidocaine with epinephrine label; AHA/ACC: perioperative cardiovascular management for noncardiac surgery
- <sub>`dental-132`, checked by an AI acting as a specialist</sub>

**Schedule extraction the day after dialysis, on a dialysis day or at once in hospital?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Day after dialysis / Dialysis day after a heparin-free session / Urgent extraction in hospital
- *It depends on:* dialysis days and heparin use, infection spread, potassium and fluid state, blood pressure, platelet drugs, arm access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`dental-133`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Dental emergency</b> (8)</summary>

**Call an ambulance for chest pain in the dental chair, or give nitroglycerin and wait?**

- *When:* Triage · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Ambulance now with aspirin / Nitroglycerin and brief recheck for usual angina / Stop, rest and same-day medical review
- *It depends on:* known angina and usual pattern, minutes of pain, sweating or breathlessness, blood pressure, erection drug use, aspirin allergy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ACC: chest pain; ADA: medical emergencies in the dental office
- *Documents:* [2021 AHA/ACC/ASE/CHEST/SAEM/SCCT/SCMR Guideline for the Evaluation and Diagnosis of Chest…](https://doi.org/10.1161/cir.0000000000001029) (2021)
- <sub>`dental-134`, checked by an AI acting as a specialist</sub>

**Get chest and abdomen X-rays after a dental object drops into the throat and is not found?**

- *When:* Triage · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* emergency department X-rays now / ambulance for airway care / same-day outpatient X-rays
- *It depends on:* cough or choking, wheeze or voice change, object size and sharpness, seen swallowed or not, sedation at the time, oxygen level
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: medical emergencies in the dental office
- <sub>`dental-067`, checked by an AI acting as a specialist</sub>

**See an after-hours dental caller tonight, tomorrow or send to the emergency department?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency department now / Open the office tonight / See next morning with a pain plan / Routine visit
- *It depends on:* swelling and its spread, breathing or swallowing, fever, bleeding, injury or tooth out, pain control, immune status
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: dental emergencies
- <sub>`dental-135`, checked by an AI acting as a specialist</sub>

**Send a young child who swallowed fluoride toothpaste, rinse or tablets to hospital?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* call poison control and follow its advice at home / same-hour emergency department visit / ambulance for weakness, seizure or collapse
- *It depends on:* child's weight, product strength, most that could be missing, time since swallowing, vomiting or belly pain, weakness, twitching or abnormal heartbeat
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAPD: fluoride therapy
- *Documents:* [Best Practices: Fluoride Therapy, The Reference Manual of Pediatric Dentistry](https://www.aapd.org/globalassets/media/policies_guidelines/bp_fluoridetherapy26.pdf) (2023)
- <sub>`dental-101`, checked by an AI acting as a specialist</sub>

**Give epinephrine for collapse after a dental injection?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* lay flat with oxygen and reassess / epinephrine and ambulance / seizure care and lipid emulsion with ambulance
- *It depends on:* hives or swelling, wheeze, blood pressure and pulse, seconds or minutes to onset, seizure, anesthetic amount given
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: medical emergencies in the dental office; AAAAI: anaphylaxis
- *Documents:* [The Third American Society of Regional Anesthesia and Pain Medicine Practice Advisory on Local…](https://doi.org/10.1097/aap.0000000000000720) (2018)
- <sub>`dental-026`, checked by an AI acting as a specialist</sub>

**Take out a dental needle that has broken off in the jaw tissues now, or image and refer?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Grasp the visible end now / CT and same-day transfer to an oral surgeon / Leave it and follow after surgeon review
- *It depends on:* end visible or buried, needle length, swallowing or jaw movement pain, bleeding or swelling, closeness to large vessels, time since breakage
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOMS: dentoalveolar surgery
- <sub>`dental-136`, checked by an AI acting as a specialist</sub>

**Lay flat and wait, or call an ambulance, for a faint in the dental chair?**

- *When:* Dose and deliver · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Lay flat and watch / Check glucose and give oxygen / Call an ambulance now
- *It depends on:* seconds to wake, pulse and breathing, chest pain, drugs just given, diabetes, pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: medical emergencies in the dental office; AHA: first aid
- <sub>`dental-310`, draft</sub>

**Which follow-up when an adult leaves the emergency department with an untreated toothache?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Booked dental visit within days / Hospital dental clinic today / Medical recheck within 2 days plus a booked dental visit / Clinic list and return advice
- *It depends on:* fever or swelling, source drained or not, earlier visits for the same tooth, weak immunity, dental cover and transport, pain control
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: dental emergencies
- <sub>`dental-273`, draft</sub>

</details>

<details>
<summary><b>Dental infection control</b> (3)</summary>

**Treat today or rebook when a patient arrives with a cold sore, cough or fever?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Treat with added precautions / Urgent care only / Rebook
- *It depends on:* sore blistering or crusted, treatment area, urgent pain, fever, masks and separate room, staff at risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: infection control in dental settings; AAPD: infection control
- <sub>`dental-295`, draft</sub>

**Stop using a dental chair when its water test shows too many bacteria?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Take the chair out of use and shock treat / Use separate sterile water / Retest before reopening
- *It depends on:* count against the limit, surgery planned, patients with weak immunity, treatment product used, other chairs free
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: dental unit water quality; OSAP: waterlines
- <sub>`dental-297`, draft</sub>

**Who decides which patients to contact after a failed sterilizer spore test?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Retest and hold packs / Recall packs only / Ask the health department about telling patients
- *It depends on:* number of failed tests, last good test, loads and packs traceable, type of instruments, cause found
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: infection control in dental settings; OSAP: sterilization monitoring
- <sub>`dental-296`, draft</sub>

</details>

<details>
<summary><b>Dental lab work</b> (2)</summary>

**Is this impression or mouth scan good enough to send to the lab?**

- *When:* Dose and deliver · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Send / Rescan the faulty area / Retake after gum control / Ask the lab to check first
- *It depends on:* edge of the preparation visible, bubbles or gaps, bleeding gums, bite record, number of teeth
- *AI:* ■ acts. Today: early research
- *Guidance to check:* American College of Prosthodontists: digital impressions
- <sub>`dental-304`, draft</sub>

**Recement, remake or finish early when a temporary crown keeps coming off?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Recement and adjust the bite / Make a stronger temporary / Bring the final crown forward
- *It depends on:* days until the final crown, tooth height, bite force, pain or decay, looks
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American College of Prosthodontists: provisional restorations
- <sub>`dental-305`, draft</sub>

</details>

<details>
<summary><b>Dental pain control</b> (8)</summary>

**Treat worsening pain days after extraction as dry socket or as infection?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* rinse and dress the socket / image and explore for bone or root fragments / drain and give antibiotics
- *It depends on:* day pain began, empty socket, pus or fever, swelling, smoking, jaw bone drug history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOMS: dentoalveolar surgery
- <sub>`dental-027`, checked by an AI acting as a specialist</sub>

**Add an opioid when anti-inflammatory drugs fail after tooth extraction?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* maximize scheduled non-opioids / block with long-acting local anesthetic / add suzetrigine / short opioid supply
- *It depends on:* pain after full non-opioid doses, dry socket or infection, substance use history, sleep apnea or sedating drugs, liver or severe kidney disease, interacting drugs or hormonal contraceptive, pregnancy, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: acute dental pain management; FDA: suzetrigine label
- *Documents:* [Evidence-based clinical practice guideline for the pharmacologic management of acute dental…](https://doi.org/10.1016/j.adaj.2023.10.009) (2024); [JOURNAVX (suzetrigine) tablets prescribing information, revised July 2026](https://www.drugs.com/pro/journavx.html) (2026); [Suzetrigine (JOURNAVX) Criteria for Use](https://www.va.gov/formularyadvisor/DOC_PDF/CFU_Suzetrigine_JOURNAVX_Criteria_June_2026.pdf) (2026)
- <sub>`dental-028`, checked by an AI acting as a specialist</sub>

**Inject a long-acting numbing drug before an adult goes home after surgical extraction?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No extra injection / Long-acting anesthetic block at the end of surgery / Liposomal bupivacaine into the wound after extensive surgery
- *It depends on:* expected pain, heart rhythm disease, total anesthetic already given, both sides numbed, risk of biting while numb, opioid avoidance
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: acute dental pain management
- *Documents:* [Evidence-based clinical practice guideline for the pharmacologic management of acute dental…](https://doi.org/10.1016/j.adaj.2023.10.009) (2024)
- <sub>`dental-137`, checked by an AI acting as a specialist</sub>

**Which next step when a lower molar still hurts after a jaw nerve block?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat the block / Add cheek-side articaine / Inject into bone or ligament / Stop and rebook with sedation
- *It depends on:* lip numb or not, inflamed nerve, anesthetic total so far, heart disease, infection at the site, anxiety
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAE: anesthesia for painful teeth
- <sub>`dental-138`, checked by an AI acting as a specialist</sub>

**Which pain plan after extraction for a person taking buprenorphine or methadone?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep the medicine and give non-opioids with long-acting numbing / Split the usual daily dose for pain / Add a few supervised opioid doses
- *It depends on:* drug and daily dose, last dose, extent of surgery, kidney or stomach disease, sedatives, patient's fear of relapse
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASAM: opioid use disorder; ADA: acute dental pain management
- *Documents:* [Evidence-based clinical practice guideline for the pharmacologic management of acute dental…](https://doi.org/10.1016/j.adaj.2023.10.009) (2024)
- <sub>`dental-139`, checked by an AI acting as a specialist</sub>

**Which pain plan to send home after tooth extraction?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Anti-inflammatory drug alone / Anti-inflammatory drug plus acetaminophen / Acetaminophen alone when anti-inflammatory drugs are unsafe
- *It depends on:* simple or surgical removal, ulcer or kidney disease, blood thinner, aspirin-sensitive asthma, liver disease, daily acetaminophen from other products
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: acute dental pain management
- *Documents:* [Evidence-based clinical practice guideline for the pharmacologic management of acute dental…](https://doi.org/10.1016/j.adaj.2023.10.009) (2024)
- <sub>`dental-140`, checked by an AI acting as a specialist</sub>

**Which pain relief for a child under 12 after extraction or with toothache?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ibuprofen or naproxen / Add acetaminophen / Acetaminophen alone
- *It depends on:* weight, dehydration or kidney disease, asthma triggered by such drugs, bleeding disorder, doses already given, time to dental treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: acute dental pain in children; FDA: codeine and tramadol in children
- *Documents:* [Evidence-based clinical practice guideline for the pharmacologic management of acute dental…](https://doi.org/10.1016/j.adaj.2023.06.014) (2023)
- <sub>`dental-141`, checked by an AI acting as a specialist</sub>

**Which pain relief for severe toothache in pregnancy until the tooth is treated?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Acetaminophen with same-week treatment / Brief anti-inflammatory use before 20 weeks after obstetric advice / Nerve block today / Few opioid doses
- *It depends on:* weeks of pregnancy, high blood pressure or kidney disease, liver disease, infection signs, days until treatment, opioid use history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: oral health care in pregnancy; FDA: anti-inflammatory drugs in pregnancy
- <sub>`dental-142`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Dental sedation</b> (9)</summary>

**Let the dentist sedate a child in the office, or bring in a separate anesthesia provider?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Nitrous oxide only / Moderate sedation by the dentist with a trained monitor / Separate anesthesia provider in the office / Hospital anesthesia
- *It depends on:* age and weight, sedation depth needed, large tonsils or sleep apnea, medical illness, staff trained in rescue, number of teeth
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAPD/AAP: monitoring of children during sedation; AAPD: anesthesia providers in the dental office
- *Documents:* [Guidelines for Monitoring and Management of Pediatric Patients Before, During, and After…](https://doi.org/10.1542/peds.2019-1000) (2019); [Oral Health Policies and Recommendations: table of contents](https://www.aapd.org/research/oral-health-policies--recommendations/table-of-contents/)
- <sub>`dental-143`, checked by an AI acting as a specialist</sub>

**Sedate this dental patient in the office or refer to a hospital?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* local anesthesia or nitrous oxide only / office sedation by the dentist / office sedation with a separate anesthesia provider / hospital anesthesia
- *It depends on:* physical status class, sleep apnea, body mass index, airway exam, age, depth of sedation needed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: sedation and general anesthesia by dentists; ASA: preoperative evaluation
- <sub>`dental-029`, checked by an AI acting as a specialist</sub>

**Use practice visits, protective support or anesthesia for a child who cannot accept dental care?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* short practice visits with sensory changes / nitrous oxide or sedation / brief protective support with consent / general anesthesia
- *It depends on:* disability and communication, pain or infection, amount of treatment, past dental trauma, airway and medical risk, parent and child wishes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAPD: patients with special health care needs; AAPD: behavior guidance
- *Documents:* [Oral Health Policies and Recommendations: table of contents](https://www.aapd.org/research/oral-health-policies--recommendations/table-of-contents/)
- <sub>`dental-107`, checked by an AI acting as a specialist</sub>

**Which way to treat an adult with dementia or disability who cannot sit for dental care?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Short visits with a carer and calming methods / Light sedation in the office / Hospital anesthesia with all care in one session / Comfort care only
- *It depends on:* pain or infection, consent and who gives it, heart and lung risk, past sedation, number of teeth, what calms the person
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ADA: sedation and general anesthesia by dentists
- <sub>`dental-144`, checked by an AI acting as a specialist</sub>

**Limit how many areas to numb in a small child at one visit?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* treat one area per visit / treat all areas within the calculated maximum / switch to a lower concentration
- *It depends on:* weight, drug and concentration, earlier doses that day, sedative use, liver or heart disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAPD: local anesthesia; FDA: local anesthetic labels
- <sub>`dental-030`, checked by an AI acting as a specialist</sub>

**Offer nitrous oxide to an anxious pregnant dental patient?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Local anesthetic and calming methods only / Nitrous oxide after asking the obstetric clinician / Postpone elective work
- *It depends on:* weeks of pregnancy, urgency, low vitamin B12 or a folate enzyme disorder, gas removal system, past reactions, obstetric advice
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAPD: nitrous oxide
- *Documents:* [Best Practices: Use of Nitrous Oxide for Pediatric Dental Patients](https://www.aapd.org/media/Policies_Guidelines/BP_UseofNitrous.pdf)
- <sub>`dental-145`, checked by an AI acting as a specialist</sub>

**Raise, hold or lower nitrous oxide during this child's visit?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Raise a little / Hold steady / Lower / Switch to oxygen only
- *It depends on:* response to voice, nausea, fidgeting or fear, step being done, oxygen level, mouth breathing
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAPD: nitrous oxide for children
- *Documents:* [Best Practices: Use of Nitrous Oxide for Pediatric Dental Patients](https://www.aapd.org/media/Policies_Guidelines/BP_UseofNitrous.pdf)
- <sub>`dental-298`, draft</sub>

**Give a reversal drug when breathing slows during dental sedation?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* open airway and assist breathing / add the matching reversal drug / advanced airway and ambulance
- *It depends on:* oxygen level, breathing effort, response to airway opening, drug given, seizure or benzodiazepine history
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: sedation and general anesthesia by dentists; ASA: moderate procedural sedation
- <sub>`dental-031`, checked by an AI acting as a specialist</sub>

**Send a child home after dental sedation, or keep watching?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with two adults and written advice / Watch longer in the office / Transfer to hospital
- *It depends on:* easily woken and holds up head, oxygen on room air, reversal drug given, long-acting sedative used, age, second adult in the car
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAPD/AAP: monitoring of children during sedation
- *Documents:* [Guidelines for Monitoring and Management of Pediatric Patients Before, During, and After…](https://doi.org/10.1542/peds.2019-1000) (2019)
- <sub>`dental-146`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Dental waiting lists</b> (3)</summary>

**Which walk-in with toothache should the dentist see first?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Chair now / Next in line / Later today with pain relief / Send to the emergency department
- *It depends on:* facial swelling or fever, trouble swallowing or opening, bleeding, knocked-out tooth, child or frail adult, immune weakness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: dental emergencies; Local policy
- <sub>`dental-279`, draft</sub>

**Which child goes first on the waiting list for dental care under general anesthesia?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Next list / Keep place / Interim treatment in the chair / Refer to another hospital
- *It depends on:* pain and infection, heart or immune disease, eating and sleep, antibiotic courses while waiting, months waited
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAPD: hospital dental care access; Canadian Dental Association: dental surgery waits
- *Documents:* [Prioritization for elective dental treatment under general anesthesia](https://pubmed.ncbi.nlm.nih.gov/17484795/) (2007)
- <sub>`dental-280`, draft</sub>

**Who should get a dental slot freed by a late cancellation?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Emergency patient / Unfinished treatment / Waiting list patient / Hygiene visit
- *It depends on:* pain or unfinished root canal, length of slot, travel time, medical preparation needed, past cancellations
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`dental-281`, draft</sub>

</details>

<details>
<summary><b>Dental X-rays</b> (3)</summary>

**Which X-rays, if any, for a new adult dental patient?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* None today / Bitewings with chosen root views / Full set / Panoramic with bitewings
- *It depends on:* decay and gum signs on exam, missing or root-filled teeth, age of past films, symptoms, decay risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: dental radiographic examination
- *Documents:* [American Dental Association and American Academy of Oral and Maxillofacial Radiology patient…](https://doi.org/10.1016/j.adaj.2025.10.013) (2026)
- <sub>`dental-289`, draft</sub>

**Wait for the last dentist's X-rays, or take new ones today?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Request and wait / Take only the views needed today / Take a new set
- *It depends on:* date and type of old films, pain today, treatment planned, time to get them, image quality
- *AI:* ■ acts. Today: early research
- *Guidance to check:* ADA: dental radiographic examination
- <sub>`dental-290`, draft</sub>

**Go on treating a patient who refuses dental X-rays?**

- *When:* Choose tests · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Explain and do a limited exam / Accept fewer views / Delay treatment that needs films / Help find another dentist
- *It depends on:* reason for refusal, treatment needed, last films, pregnancy worry, signs of hidden disease
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ADA: informed refusal; ADA: dental radiographic examination
- <sub>`dental-291`, draft</sub>

</details>

<details>
<summary><b>Dry mouth</b> (1)</summary>

**Test for Sjogren disease when dry mouth has no drug or radiation cause?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Antibody blood tests and rheumatology referral / Lip gland biopsy when blood tests are negative / Saliva flow test and eye check first / Treat the dryness and recheck
- *It depends on:* dry eyes, months of dryness, swollen salivary glands, joint pain or rash, rapid new decay at the gum line, measured saliva flow
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR (rheumatology): Sjogren disease classification; Sjogren's Foundation: oral disease management
- <sub>`dental-147`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Enamel and tooth form defects</b> (5)</summary>

**Which tests when a child under 5 sheds baby teeth early without an injury?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* alkaline phosphatase and vitamin B6 first / repeated blood counts with neutrophils first / both plus X-rays and genetics referral / urgent pediatric review when ill
- *It depends on:* whole root on the shed tooth, gum inflammation, repeated infections or fever, bowed legs or poor growth, skin thickening on palms, family history
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAPD: periodontal conditions
- *Documents:* [Best Practices: Periodontal Conditions, The Reference Manual of Pediatric Dentistry](https://www.aapd.org/globalassets/media/policies_guidelines/bp_periotherapy26.pdf) (2026)
- <sub>`dental-148`, checked by an AI acting as a specialist</sub>

**Crown a child's teeth early for inherited weak enamel or dentin, or wait?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* full steel crowns early / bonded coverings with close recall / fluoride and watch until adult crowns / genetics referral with early crowns
- *It depends on:* type of defect, speed of wear, pain, bone fragility or family history, how far the teeth have erupted, bite height
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAPD: heritable dental development anomalies
- <sub>`dental-149`, checked by an AI acting as a specialist</sub>

**Remove an extra tooth near a child's front teeth now or wait?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* remove now / wait until incisor roots mature and recheck / leave and image only if signs appear
- *It depends on:* permanent incisors blocked or not, position and root growth on imaging, age, cyst or root damage, cooperation, crowding
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAPD: management of the developing dentition
- *Documents:* [Management of the Developing Dentition and Occlusion in Pediatric Dentistry (The Reference…](https://www.aapd.org/globalassets/media/policies_guidelines/bp_developdentition26.pdf) (2026)
- <sub>`dental-150`, checked by an AI acting as a specialist</sub>

**Seal, crown or extract a crumbling first permanent molar in a child?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* sealant or glass ionomer cover / bonded filling / steel crown / planned extraction so the next molar moves forward
- *It depends on:* age and second molar root stage, amount of breakdown, sensitivity and failed numbing, wisdom teeth present, crowding or missing teeth, orthodontic opinion
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAPD: molar-incisor hypomineralization
- *Documents:* [Best Practices: Molar-Incisor Hypomineralization, The Reference Manual of Pediatric Dentistry](https://www.aapd.org/globalassets/media/policies_guidelines/bp_molarincisorhypomin26.pdf) (2024)
- <sub>`dental-151`, checked by an AI acting as a specialist</sub>

**Which treatment for white or brown marks on a child's or teen's permanent front teeth?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* leave alone / bleaching or gentle surface abrasion / resin infiltration / bonded composite with veneers kept for later
- *It depends on:* cause such as fluorosis, injury or weak enamel, depth and color, enamel breaking away, sensitivity, age and gum maturity, how much it bothers the child
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAPD: molar-incisor hypomineralization; AAPD: bleaching for children and adolescents
- *Documents:* [Best Practices: Molar-Incisor Hypomineralization, The Reference Manual of Pediatric Dentistry](https://www.aapd.org/globalassets/media/policies_guidelines/bp_molarincisorhypomin26.pdf) (2024)
- <sub>`dental-152`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Extraction problems</b> (6)</summary>

**Send a patient to hospital when the face swells and crackles during drilling or extraction?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ambulance now / Same-day hospital exam and CT / Stop work, observe and recheck next day if small and stable
- *It depends on:* spread to neck or chest, voice change or chest pain, breathing, eye closing, air-driven drill used, speed of onset
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOMS: dentoalveolar surgery
- <sub>`dental-153`, checked by an AI acting as a specialist</sub>

**Close an opening into the sinus right after an upper molar extraction, or let the clot heal it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Protect the clot and give sinus precautions / Place a plug and stitch / Close with a gum flap now / Clear sinus infection first, then close
- *It depends on:* size of the opening, sinus infection, root lost in the sinus, smoking, past jaw radiation, ability to avoid nose blowing
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOMS: dentoalveolar surgery
- <sub>`dental-154`, checked by an AI acting as a specialist</sub>

**Replant a wrongly extracted permanent tooth at once, or leave it out and plan a replacement?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Replant and splint now / Leave out and plan replacement / Ask the orthodontist whether the plan can use the space
- *It depends on:* minutes out of the mouth, root and gum health, root growth, decay, orthodontic plan, patient's choice after being told
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAE: traumatic dental injuries
- *Documents:* [Recommended Guidelines of the American Association of Endodontists for the Treatment of…](https://doi.org/10.1016/j.joen.2026.04.002) (2026)
- <sub>`dental-155`, checked by an AI acting as a specialist</sub>

**Retrieve a tooth or root pushed into the sinus or floor of the mouth now, or image and refer?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* One gentle attempt through the socket, then stop / CT and planned removal by an oral surgeon / Same-day hospital care
- *It depends on:* where it went, whole tooth or small root, visible through the socket, infection, swelling or breathing change, operator skill
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOMS: dentoalveolar surgery
- <sub>`dental-156`, checked by an AI acting as a specialist</sub>

**Add a chlorhexidine rinse or gel around an extraction to prevent dry socket?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Clot care advice only / Rinse before and after surgery / Gel in the socket
- *It depends on:* past dry socket, smoking, hormonal contraceptive use, lower wisdom tooth, difficult surgery, chlorhexidine allergy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOMS: dentoalveolar surgery
- <sub>`dental-270`, draft</sub>

**Which step when socket pain continues weeks after extraction despite repeated dry socket dressings?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat dressing with scheduled pain relief / X-ray and explore for root or bone fragments / CT and biopsy for bone infection or tumor / Assess for nerve pain
- *It depends on:* weeks since extraction, exposed or loose bone, pus, numb lip, bone drug or jaw radiation history, socket growth
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOMS: dentoalveolar surgery
- <sub>`dental-157`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Facial fractures</b> (7)</summary>

**Fix a broken jaw joint neck by open surgery, or treat with elastics and early movement?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Soft diet and exercises / Elastics or short wiring, then exercises / Open repair with plates / Camera-assisted repair
- *It depends on:* displacement and lost height, one or both sides, bite closes or not, age and growth, other jaw fractures, facial nerve risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOMS: facial trauma
- <sub>`dental-158`, checked by an AI acting as a specialist</sub>

**Keep or remove a tooth lying in a jaw fracture line?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep and follow with nerve tests / Remove during the repair / Keep now and root canal later
- *It depends on:* root broken or exposed, looseness, decay or abscess, blocks bone alignment, helps hold the fracture, wisdom tooth position
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOMS: facial trauma
- <sub>`dental-159`, checked by an AI acting as a specialist</sub>

**Plate a broken lower jaw or use wiring or a soft diet?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* soft diet and close checks / wiring or elastics / plates and screws
- *It depends on:* fracture site, displacement, bite change, teeth present, age and growth, airway or seizure risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOMS: facial trauma
- *Also faced in:* [Plastic surgery and burns](plastic-surgery-and-burns.md)
- <sub>`dental-034`, checked by an AI acting as a specialist</sub>

**Which repair for a broken thin, toothless lower jaw in an older adult?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Soft diet and watch / Wired-in denture or splint / Strong plate / Strong plate plus bone graft
- *It depends on:* bone height, displacement, anesthesia risk, bone drug use, own dentures available, eating and pain
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOMS: facial trauma
- <sub>`dental-160`, checked by an AI acting as a specialist</sub>

**Which treatment for a broken lower jaw in a growing child?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Soft diet and close checks / Splint or short elastics / Plates with later removal
- *It depends on:* age and tooth stage, displacement, jaw joint broken, bite change, cooperation, tooth buds in the way
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOMS: facial trauma
- <sub>`dental-161`, checked by an AI acting as a specialist</sub>

**Continue antibiotics beyond the day of surgery for a lower jaw fracture?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* No antibiotics outside the surgery period / Around surgery only / Treatment course for proven infection
- *It depends on:* break through a tooth socket or skin, infection now, delay to surgery, repair type, smoking or diabetes, allergy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SIS: antibiotics in facial fractures
- *Documents:* [Surgical Infection Society Guidelines for Antibiotic Use in Patients with Traumatic Facial…](https://doi.org/10.1089/sur.2020.107) (2021)
- <sub>`dental-162`, checked by an AI acting as a specialist</sub>

**Which step when the bite is off after jaw fracture repair?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Guiding elastics and recheck / CT and return to surgery / Bite adjustment or braces after healing
- *It depends on:* days since repair, plate or bone position on CT, jaw joint fracture, swelling, size of the mismatch, infection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOMS: facial trauma
- <sub>`dental-163`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Facial pain</b> (10)</summary>

**Send a patient with unexplained jaw pain for urgent heart evaluation?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* call an ambulance / same-day medical review / finish the dental exam and recheck
- *It depends on:* pain with exertion, sweating or breathlessness, heart risk factors, no tooth or joint finding, pain on chewing, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ACC: chest pain evaluation
- *Documents:* [2021 AHA/ACC/ASE/CHEST/SAEM/SCCT/SCMR Guideline for the Evaluation and Diagnosis of Chest…](https://doi.org/10.1161/cir.0000000000001029) (2021)
- <sub>`dental-068`, checked by an AI acting as a specialist</sub>

**Send an older adult with jaw ache on chewing and a new headache for same-day care?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* same-day emergency or rheumatology review / urgent blood tests through the physician today / treat as a jaw joint problem and recheck
- *It depends on:* age over 50, jaw tiring with chewing, new temple headache or scalp tenderness, vision change, shoulder and hip stiffness, normal teeth and jaw joint
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR (rheumatology): giant cell arteritis
- *Documents:* [2021 American College of Rheumatology/Vasculitis Foundation Guideline for the Management of…](https://doi.org/10.1002/art.41774) (2021)
- <sub>`dental-069`, checked by an AI acting as a specialist</sub>

**Look for hidden cancer when a chin or lip goes numb with no dental cause?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Panoramic X-ray or cone-beam CT today / Contrast MRI and cancer workup within days / Short watch after a recent dental injection
- *It depends on:* recent nerve block, implant or extraction, cancer history, bone change on X-ray, other nerve signs, swelling or weight loss, bone drug use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOMS: head and neck pathology; AAOP: orofacial pain
- <sub>`dental-164`, checked by an AI acting as a specialist</sub>

**Test for a hidden cause before calling a burning mouth a nerve disorder?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Blood count, iron, vitamins, sugar and thyroid tests / Yeast swab or trial treatment / Ask the prescriber to change a suspect drug / Treat as burning mouth without tests
- *It depends on:* visible change in the lining, dry mouth, new drugs such as ACE inhibitors, denture wear, diet or anemia, diabetes or thyroid disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOM: burning mouth syndrome
- <sub>`dental-165`, checked by an AI acting as a specialist</sub>

**Treat an aching upper back tooth as a dental, sinus or migraine problem?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Dental tests and X-ray, then treat the tooth / Sinus care, with CT if a tooth may be the source / Jaw muscle or joint pain care / Migraine treatment trial / Refer for nerve pain such as trigeminal neuralgia
- *It depends on:* cold and tapping tests, several teeth sore on bending, thick nasal discharge, light sensitivity or nausea, chewing-muscle tenderness, electric-shock triggers, attack length, old root canal nearby
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAE: non-odontogenic pain; AAO-HNS: adult sinusitis
- *Documents:* [Clinical Practice Guideline: Adult Sinusitis Update](https://doi.org/10.1002/ohn.1344) (2025)
- <sub>`dental-166`, checked by an AI acting as a specialist</sub>

**Treat brief electric-shock face pain as a nerve disorder instead of working on the teeth?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* trial of carbamazepine or oxcarbazepine with MRI / refer to neurology first / numb the tooth to test for a dental source
- *It depends on:* seconds-long attacks, trigger by touch or chewing, no tooth finding on tests and X-ray, numbness, age under 40 or both sides, earlier failed dental work
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN: trigeminal neuralgia; AAOP: orofacial pain
- <sub>`dental-070`, checked by an AI acting as a specialist</sub>

**Do a root canal or extraction for constant tooth-site pain with no dental finding?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* hold irreversible treatment and refer to an orofacial pain specialist / trial of a nerve pain drug / cone-beam CT to look for a hidden cause
- *It depends on:* normal nerve tests and X-rays, pain unchanged by local anesthetic, months of pain, earlier dental work without relief, burning or tingling quality, mood and sleep
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOP: orofacial pain; AAE: non-odontogenic pain
- <sub>`dental-071`, checked by an AI acting as a specialist</sub>

**Start an antiviral now for one-sided mouth blisters and toothache before shingles is confirmed?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Antiviral today / Antiviral today plus same-day eye or ear review / Hospital for antiviral by vein when immunity is weak or the rash spreads / Swab and wait for the result
- *It depends on:* days since onset, blisters stopping at the midline, forehead, nose or ear signs, immune status, kidney function, normal tooth tests
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: shingles; FDA: valacyclovir label
- <sub>`dental-167`, checked by an AI acting as a specialist</sub>

**Take an implant out at once when the lip is numb or burning after placement?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove or back out the implant now / CT within a day, then decide / Anti-inflammatory course and nerve mapping when CT shows clearance / Nerve repair surgeon
- *It depends on:* hours since surgery, local anesthetic worn off, implant tip against the nerve canal on CT, pain quality, area numb, implant grip
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOMS: trigeminal nerve injury
- <sub>`dental-168`, checked by an AI acting as a specialist</sub>

**Which treatment for burning mouth once tests are clean?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Explanation and avoiding irritants / Clonazepam held in the mouth / Cognitive behavioral therapy / Nerve pain drug by mouth
- *It depends on:* pain level, age and fall risk, opioids or other sedatives, sleep apnea, depression or anxiety, dry mouth
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOM: burning mouth syndrome
- <sub>`dental-169`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Gum disease</b> (16)</summary>

**Order a diabetes blood test from the dental office for severe gum disease?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* A1c in the dental office / refer to the medical clinic for testing / same-day medical care for high sugar symptoms / treat gums only when recently tested
- *It depends on:* last A1c date, age and weight, family history, repeated abscesses, thirst or weight loss, access to a medical clinic
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: screening for diabetes
- *Documents:* [2. Diagnosis and Classification of Diabetes: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S27/173031/2-Diagnosis-and-Classification-of-Diabetes) (2027)
- <sub>`dental-170`, checked by an AI acting as a specialist</sub>

**Order a same-day blood count before treating suddenly swollen, bleeding gums?**

- *When:* Triage · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* same-day blood count and hold cleaning / emergency department now / gentle cleaning and recheck within days
- *It depends on:* speed of onset, bruising or pinpoint spots, fever, tiredness, plaque too little to explain it, new drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CAP/ASH: acute leukemia workup
- <sub>`dental-171`, checked by an AI acting as a specialist</sub>

**Treat a painful gum swelling through the pocket, through the tooth or by extraction?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* drain and clean through the pocket / start a root canal / do both / extract a hopeless tooth
- *It depends on:* nerve test, pocket depth, past root canal, bone loss on X-ray, object stuck in the gum, fever or spread
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP (periodontology): acute periodontal lesions
- <sub>`dental-172`, checked by an AI acting as a specialist</sub>

**Trust the bone level measured on this X-ray in a patient aged 12 or older and chart the gums fully?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* full gum charting / retake the image / recheck at the next cleaning
- *It depends on:* measured bone level, film angle, pocket depths, age, earlier images, smoking or diabetes
- *AI:* ● recommends. Today: authorized product, such as Second Opinion BLE
- *Guidance to check:* AAP (periodontology): periodontal disease classification; ADA/AAOMR: patient selection for dental radiography
- *Documents:* [American Dental Association and American Academy of Oral and Maxillofacial Radiology patient…](https://doi.org/10.1016/j.adaj.2025.10.013) (2026)
- <sub>`dental-035`, checked by an AI acting as a specialist</sub>

**Refer to a periodontist at diagnosis or treat here first, given this adult's risk of losing teeth?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat here and recheck after deep cleaning / Refer now / Share care with alternating visits
- *It depends on:* gum disease stage and grade, teeth already lost, smoking, diabetes control, bone loss for age, root fork involvement
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAP (periodontology): periodontal disease classification
- *Documents:* [Multi-Centre External Validation of a Nomogram for 10-Year Periodontal Tooth Loss Prediction](https://doi.org/10.1111/jcpe.14143) (2025)
- <sub>`dental-260`, draft</sub>

**Add an antibiotic to deep cleaning for advanced gum disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* deep cleaning alone / add low-dose doxycycline / add systemic antibiotics / add local antimicrobial in deep pockets
- *It depends on:* age, speed of bone loss, pocket depth, smoking, diabetes, pregnancy, allergy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: nonsurgical treatment of periodontitis; AAP (periodontology): systemic antibiotics
- <sub>`dental-036`, checked by an AI acting as a specialist</sub>

**Add metronidazole to cleaning for sudden painful ulcers of the gum edge?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* gentle cleaning and mouth rinse / cleaning plus metronidazole / cleaning plus metronidazole with HIV and blood tests / hospital care for spreading tissue death
- *It depends on:* fever or swollen nodes, bone exposed, HIV or other weak immunity, poor nutrition, alcohol or warfarin use, pregnancy, pain limiting cleaning
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAPD: periodontal conditions; AAP (periodontology): necrotizing periodontal disease
- *Documents:* [Best Practices: Periodontal Conditions, The Reference Manual of Pediatric Dentistry](https://www.aapd.org/globalassets/media/policies_guidelines/bp_periotherapy26.pdf) (2026)
- <sub>`dental-173`, checked by an AI acting as a specialist</sub>

**Change the drug, clean or cut back gums that overgrow on a medicine?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* intensive cleaning and recheck / ask the prescriber to change the drug / surgical trimming after cleaning
- *It depends on:* drug such as phenytoin, cyclosporine or calcium channel blocker, safe alternatives, plaque control, eating or appearance problem, transplant or seizure control, attachment loss
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAPD: periodontal conditions
- *Documents:* [Best Practices: Periodontal Conditions, The Reference Manual of Pediatric Dentistry](https://www.aapd.org/globalassets/media/policies_guidelines/bp_periotherapy26.pdf) (2026)
- <sub>`dental-174`, checked by an AI acting as a specialist</sub>

**Graft a receding gum or watch it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* gentler brushing and yearly photos / tissue graft / graft using a biologic product or donor tissue / cover the root with bonded filling
- *It depends on:* change over time, thickness and width of firm gum, root sensitivity or decay, planned braces, brushing force, smoking, appearance concern
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP (periodontology): gum recession; AAPD: periodontal conditions
- *Documents:* [Best Practices: Periodontal Conditions, The Reference Manual of Pediatric Dentistry](https://www.aapd.org/globalassets/media/policies_guidelines/bp_periotherapy26.pdf) (2026); [American Academy of Periodontology best evidence consensus statement on the use of biologics…](https://doi.org/10.1002/jper.22-0361) (2022)
- <sub>`dental-176`, checked by an AI acting as a specialist</sub>

**Keep a loose tooth with heavy bone loss or extract it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* treat gums and splint / gum surgery to rebuild bone / keep with maintenance / extract with or without replacement
- *It depends on:* bone support left, mobility, root fork involvement, smoking, diabetes control, role in the bite, patient goals
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP (periodontology): periodontitis treatment
- <sub>`dental-037`, checked by an AI acting as a specialist</sub>

**Operate, clean again or maintain when deep gum pockets remain after deep cleaning?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* repeat deep cleaning with local antimicrobial / gum surgery for access / regular maintenance and recheck / refer to a periodontist
- *It depends on:* pocket depth and bleeding, bone defect shape, home cleaning, smoking, diabetes control, age and bleeding or bone drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP (periodontology): periodontitis treatment
- <sub>`dental-177`, checked by an AI acting as a specialist</sub>

**Rebuild lost bone beside a tooth with a graft or growth product, or trim the pocket?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* bone graft or membrane / growth product with or without graft / trim gum and bone / clean only and maintain
- *It depends on:* depth and width of the defect, bone walls left, root fork involved, smoking, plaque control, cancer history when growth factors are considered
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP (periodontology): regeneration and biologics
- *Documents:* [American Academy of Periodontology best evidence consensus statement on the use of biologics…](https://doi.org/10.1002/jper.22-0361) (2022)
- <sub>`dental-178`, checked by an AI acting as a specialist</sub>

**Refer a child or teenager with deep bone loss at the first molars, or treat in the office?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* refer to a periodontist now / deep cleaning plus antibiotics with early recheck / blood tests and pediatric review first
- *It depends on:* pocket depth and spread, plaque low for the damage, family history, repeated infections, loose baby teeth, drug allergy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAPD: periodontal conditions
- *Documents:* [Best Practices: Periodontal Conditions, The Reference Manual of Pediatric Dentistry](https://www.aapd.org/globalassets/media/policies_guidelines/bp_periotherapy26.pdf) (2026)
- <sub>`dental-179`, checked by an AI acting as a specialist</sub>

**Remove a bleeding gum lump during pregnancy or wait until after birth?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* clean and watch until after birth / remove now with local anesthetic / biopsy now if the look is unusual
- *It depends on:* bleeding amount, trouble eating, weeks of pregnancy, tartar beside it, growth speed or unusual look, bleeding risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: oral health care in pregnancy
- <sub>`dental-180`, checked by an AI acting as a specialist</sub>

**Clean all deep gum pockets in one visit, or split the work?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Whole mouth in one day / Half at a time / Quarter at a time
- *It depends on:* number of teeth and depth, fever risk, numbing limit, blood thinner, travel and time off, tolerance
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP (periodontology): periodontitis treatment
- <sub>`dental-306`, draft</sub>

**Which gap before the next gum maintenance cleaning after periodontal treatment?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Every 3 months / Every 4 months / Every 6 months / Back to active treatment
- *It depends on:* bleeding and pocket depth, smoking, diabetes, home cleaning, tooth loss since treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP (periodontology): periodontal maintenance
- <sub>`dental-307`, draft</sub>

</details>

<details>
<summary><b>Jaw bone death from drugs</b> (9)</summary>

**Delay the first osteoporosis injection or infusion until dental surgery is finished?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start now and do dental care alongside / Finish extractions first / Start another bone drug meanwhile
- *It depends on:* recent or hip or spine fracture, bone density, teeth beyond saving, healing time needed, drug planned, steroid use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOMS: medication-related osteonecrosis of the jaw
- *Documents:* [Medication-Related Osteonecrosis of the Jaw - 2022 Update (position paper)](https://aaoms.org/wp-content/uploads/2024/03/mronj_position_paper.pdf) (2022)
- <sub>`dental-181`, checked by an AI acting as a specialist</sub>

**Extract doubtful teeth before starting a bone-strengthening drug for cancer?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* extract and allow healing / root canal and keep / start the drug and maintain teeth
- *It depends on:* tooth outlook, urgency of the cancer drug, drug type, denture fit, weeks available for healing
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOMS: medication-related osteonecrosis of the jaw
- *Documents:* [Medication-Related Osteonecrosis of the Jaw - 2022 Update (position paper)](https://aaoms.org/wp-content/uploads/2024/03/mronj_position_paper.pdf) (2022)
- <sub>`dental-038`, checked by an AI acting as a specialist</sub>

**Treat jaw pain without exposed bone on a bone drug as early bone death or as a tooth problem?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat the tooth or gum cause without surgery / Cone-beam CT and specialist review / Rinses, pain relief and close recheck / Biopsy if cancer spread is suspected
- *It depends on:* tooth and gum tests, loose teeth, gum tract, numb lip, bone change on X-ray, cancer in the bone, drug and duration
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOMS: medication-related osteonecrosis of the jaw; MASCC/ISOO: jaw osteonecrosis imaging
- *Documents:* [Medication-Related Osteonecrosis of the Jaw - 2022 Update (position paper)](https://aaoms.org/wp-content/uploads/2024/03/mronj_position_paper.pdf) (2022); [MASCC/ISOO Clinical Practice Statement: imaging and clinical laboratory tests in the diagnosis…](https://doi.org/10.1007/s00520-025-09809-8) (2025)
- <sub>`dental-182`, checked by an AI acting as a specialist</sub>

**Extract an infected tooth during cancer bone-drug treatment, or save the root to avoid jaw bone death?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Root canal and keep the root / Extract with antibiotic cover and the gum closed / Drain now, then oral surgeon review within days
- *It depends on:* drug and months of use, tooth can be restored or not, pus or bone already exposed, steroid or anti-vessel cancer drug, looseness or root crack, cancer outlook
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOMS: medication-related osteonecrosis of the jaw; MASCC/ISOO/ASCO: medication-related osteonecrosis of the jaw
- *Documents:* [Medication-Related Osteonecrosis of the Jaw - 2022 Update (position paper)](https://aaoms.org/wp-content/uploads/2024/03/mronj_position_paper.pdf) (2022); [Medication-Related Osteonecrosis of the Jaw: MASCC/ISOO/ASCO Clinical Practice Guideline](https://doi.org/10.1200/jco.19.01186) (2019)
- <sub>`dental-263`, draft</sub>

**Add teriparatide for jaw bone death in a person treated for osteoporosis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Usual jaw care without it / Add teriparatide with the bone doctor / Operate on the jaw
- *It depends on:* cancer or bone radiation history, stage and surgery planned, fracture risk, calcium level, current bone drug, past teriparatide use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOMS: medication-related osteonecrosis of the jaw; FDA: teriparatide label
- *Documents:* [Medication-Related Osteonecrosis of the Jaw - 2022 Update (position paper)](https://aaoms.org/wp-content/uploads/2024/03/mronj_position_paper.pdf) (2022)
- <sub>`dental-183`, checked by an AI acting as a specialist</sub>

**Operate on exposed jaw bone or treat it with rinses and antibiotics?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* rinses and antibiotics / remove loose dead bone / resect the affected jaw
- *It depends on:* stage, pain and infection, loose dead bone, cancer outlook, general fitness, fracture risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOMS: medication-related osteonecrosis of the jaw
- *Documents:* [Medication-Related Osteonecrosis of the Jaw - 2022 Update (position paper)](https://aaoms.org/wp-content/uploads/2024/03/mronj_position_paper.pdf) (2022)
- <sub>`dental-040`, checked by an AI acting as a specialist</sub>

**Pause an osteoporosis drug before extraction?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue the drug / Time surgery late in the denosumab interval and restart once healing allows / Short pause of an oral drug with the prescriber
- *It depends on:* drug type including denosumab or romosozumab, years of use, time since last injection, fracture risk, steroid use, urgency of extraction
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOMS: medication-related osteonecrosis of the jaw; FDA: denosumab label
- *Documents:* [Medication-Related Osteonecrosis of the Jaw - 2022 Update (position paper)](https://aaoms.org/wp-content/uploads/2024/03/mronj_position_paper.pdf) (2022)
- <sub>`dental-039`, checked by an AI acting as a specialist</sub>

**Place a dental implant in a person taking a bone-strengthening drug?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Place the implant with consent on early and late risk / Fit a bridge or denture / Avoid implants during cancer-dose treatment
- *It depends on:* osteoporosis or cancer dose, years of treatment, steroid or anti-vessel drug, smoking, diabetes, denture tolerance
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOMS: medication-related osteonecrosis of the jaw
- *Documents:* [Medication-Related Osteonecrosis of the Jaw - 2022 Update (position paper)](https://aaoms.org/wp-content/uploads/2024/03/mronj_position_paper.pdf) (2022)
- <sub>`dental-184`, checked by an AI acting as a specialist</sub>

**Continue, pause or change the cancer bone drug once jaw bone death is found?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue with jaw care / Pause after agreeing with the oncologist / Space out or switch the drug
- *It depends on:* cancer type and bone spread, fracture risk, drug and years of use, jaw stage, surgery planned, high calcium in the past
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOMS: medication-related osteonecrosis of the jaw; MASCC/ISOO/ASCO: medication-related osteonecrosis of the jaw
- *Documents:* [Medication-Related Osteonecrosis of the Jaw - 2022 Update (position paper)](https://aaoms.org/wp-content/uploads/2024/03/mronj_position_paper.pdf) (2022); [Medication-Related Osteonecrosis of the Jaw: MASCC/ISOO/ASCO Clinical Practice Guideline](https://doi.org/10.1200/jco.19.01186) (2019)
- <sub>`dental-185`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Jaw cyst or tumor</b> (9)</summary>

**Check calcium and parathyroid hormone before operating on a giant cell jaw lesion?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Blood tests first, then plan / Operate now and test after / Add gene testing when both jaws or many sites are involved
- *It depends on:* kidney stones or tiredness, several bone lesions, age, kidney disease, family history of jaw tumors, bleeding or fast growth
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOMS: jaw cysts and tumors
- <sub>`dental-186`, checked by an AI acting as a specialist</sub>

**Sample a dark area in the jaw bone before surgery or remove it whole straight away?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* needle aspiration then biopsy / remove whole and send to pathology / contrast CT or MRI first / repeat X-ray in months
- *It depends on:* size, sharp or ragged border, root or bone destruction, pulsation or gum bleeding, lip numbness, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOMS: jaw cysts and tumors
- <sub>`dental-072`, checked by an AI acting as a specialist</sub>

**Test for Gorlin syndrome after a jaw keratocyst?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Skin, rib and skull check first / Genetics referral and gene test now / No test unless a second cyst appears
- *It depends on:* age, number of cysts, skin basal cell cancers, palm pits, rib or skull X-ray signs, family history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOMS: jaw cysts and tumors
- <sub>`dental-187`, checked by an AI acting as a specialist</sub>

**Treat long-lasting jaw bone pain and swelling as infection or as sterile bone inflammation?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Biopsy and culture before more antibiotics / Remove dead bone plus long antibiotics / Anti-inflammatory drug and rheumatology referral / Bisphosphonate or TNF inhibitor for sterile disease
- *It depends on:* bone biopsy and culture, pus or dead tooth, sites elsewhere in the skeleton, age, skin or joint disease, response to antibiotics, bone drug or radiation history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOMS: jaw osteomyelitis
- *Documents:* [Diagnosis, treatment and monitoring of chronic nonbacterial osteomyelitis (CNO) and chronic…](https://doi.org/10.1016/j.autrev.2026.104075) (2026)
- <sub>`dental-191`, checked by an AI acting as a specialist</sub>

**Give a BRAF-blocking drug for an ameloblastoma that has come back, has spread or would cost most of the jaw?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Resect and rebuild / BRAF-blocking drug first, then smaller surgery / Long-term drug when surgery is not possible / Clinical trial
- *It depends on:* BRAF mutation found, jaw left after resection, lung spread, age and growth, heart, eye and skin risks, pregnancy plans
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOMS: jaw cysts and tumors; FDA: dabrafenib and trametinib label
- <sub>`dental-188`, checked by an AI acting as a specialist</sub>

**Resect an aggressive benign jaw tumor or scrape it out?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* scrape out with added local treatment / resect with a margin / shrink with a drain first, then remove / BRAF-blocking drug first when the mutation is found
- *It depends on:* tumor type and BRAF mutation, bone edge breached, size and site, age and growth, first or repeat growth, follow-up reliability
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOMS: jaw cysts and tumors
- <sub>`dental-041`, checked by an AI acting as a specialist</sub>

**Reshape, remove or leave fibrous dysplasia of the jaws?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Leave and monitor / Shave down after growth ends / Resect and rebuild / Drug treatment for bone pain
- *It depends on:* growth finished, vision or hearing threatened, pain, bite and appearance, sudden fast growth, hormone problems or skin spots
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOMS: jaw cysts and tumors
- <sub>`dental-189`, checked by an AI acting as a specialist</sub>

**Shrink a giant cell jaw lesion with medicine first, or operate?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Scrape out / Steroid injections into the lesion / Denosumab, off label, with calcium checks after stopping / Resect
- *It depends on:* pain, growth and root loss, size and teeth at risk, age and growth left, parathyroid disease excluded, pregnancy, calcium and vitamin D level
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOMS: jaw cysts and tumors; FDA: denosumab label
- <sub>`dental-190`, checked by an AI acting as a specialist</sub>

**Which added step to lower the chance that a jaw keratocyst comes back?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Scrape out and trim the bone edge / Scrape out plus fluorouracil dressing or freezing / Drain for months, then remove / Resect
- *It depends on:* size, bone edge or soft tissue breached, tooth roots and nerve involved, first or repeat growth, Gorlin syndrome, reliable follow-up
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOMS: jaw cysts and tumors
- <sub>`dental-192`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Jaw joint disorder</b> (11)</summary>

**Order MRI or cone-beam CT for jaw joint pain?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* no imaging / panoramic image / cone-beam CT for bone / MRI for disc and inflammation
- *It depends on:* locking, limited opening, bite change, injury, arthritis, numbness or swelling, weeks of failed self-care
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOMR: temporomandibular joint imaging; AAOP: temporomandibular disorders
- <sub>`dental-042`, checked by an AI acting as a specialist</sub>

**Add early behavioral therapy when new jaw pain looks likely to become long-lasting?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Self-care and recheck in weeks / Self-care plus early cognitive behavioral therapy and exercise / Refer to an orofacial pain clinic now
- *It depends on:* pain days a month, pain elsewhere in the body, depression or worry, poor sleep, headache, pain limiting work
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOP: temporomandibular disorders; NIH: temporomandibular disorders
- <sub>`dental-268`, draft</sub>

**Add a night splint to self-care for jaw muscle or joint pain?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* self-care plus supervised jaw exercise / add hands-on therapy or cognitive behavioral therapy / add a removable night splint / refer to an orofacial pain specialist
- *It depends on:* months of pain, grinding or tooth wear, muscle or joint source, sleep apnea, headache and widespread pain, depression, earlier exercise tried
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOP: temporomandibular disorders; NIH: temporomandibular disorders
- *Documents:* [Management of chronic pain associated with temporomandibular disorders: a clinical practice…](https://doi.org/10.1136/bmj-2023-076227) (2023)
- <sub>`dental-043`, checked by an AI acting as a specialist</sub>

**Reassure, make a guard or refer for sleep testing when a child grinds the teeth?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* reassure and recheck / refer for sleep apnea assessment / guard or steel crowns for harmful wear / review medicines
- *It depends on:* snoring or pauses in breathing, large tonsils, daytime behavior, tooth pain or wear into the dentin, age and baby teeth, medicines or neurologic disability
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAPD: obstructive sleep apnea; AAP: childhood obstructive sleep apnea
- <sub>`dental-106`, checked by an AI acting as a specialist</sub>

**Reset a jaw stuck wide open right here, or sedate, image or transfer first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reset by hand with the patient awake / Numb or sedate, then reset / X-ray or CT first after injury / Hospital reset under anesthesia
- *It depends on:* hours since it slipped, injury or tooth fracture, one or both sides, past episodes, airway and sedation risk, recent drug that causes spasm
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOMS: temporomandibular joint surgery
- <sub>`dental-193`, checked by an AI acting as a specialist</sub>

**Send for open jaw joint surgery or a joint replacement when simpler care fails?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep to nonsurgical pain care / Joint washout or scope surgery / Open joint repair / Total joint replacement
- *It depends on:* joint fused or destroyed on imaging, opening in millimeters, pain source confirmed, earlier joint operations, growth finished, metal allergy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOMS: temporomandibular joint surgery; FDA: jaw joint implants
- *Documents:* [Management of temporomandibular disorders: a rapid review of systematic reviews and guidelines](https://doi.org/10.1016/j.ijom.2021.11.009) (2022)
- <sub>`dental-194`, checked by an AI acting as a specialist</sub>

**Treat a clicking jaw joint that does not hurt or lock, or leave it alone?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Explain and leave it alone / Teach self-care and when to return / Image and refer if catching or a bite change starts
- *It depends on:* pain on function, any catching or locking, opening range, change over time, planned dental or orthodontic work, worry
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOP: temporomandibular disorders; NIH: temporomandibular disorders
- <sub>`dental-195`, checked by an AI acting as a specialist</sub>

**Try botulinum toxin for jaw muscle pain when other care has failed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Restart supervised exercise and cognitive behavioral therapy / Botulinum toxin injection, off label / Treat migraine or poor sleep first / Trial of a nerve pain drug
- *It depends on:* months and quality of earlier exercise and behavioral therapy, muscle or joint source, migraine, pregnancy, muscle-weakness disease, jaw bone loss
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOP: temporomandibular disorders; FDA: botulinum toxin label
- *Documents:* [Management of chronic pain associated with temporomandibular disorders: a clinical practice…](https://doi.org/10.1136/bmj-2023-076227) (2023); [The Management of Myogenous Temporomandibular Disorders with Botulinum Toxin: A Narrative…](https://doi.org/10.1007/s11916-025-01463-3) (2026)
- <sub>`dental-196`, checked by an AI acting as a specialist</sub>

**Which next step for a jaw that opens only partway because the joint disc is stuck?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Jaw exercises and anti-inflammatory drug / Hands-on release after numbing the joint / MRI to confirm, then joint washout / Look for infection or tumor
- *It depends on:* weeks locked, opening in millimeters, earlier clicking, injury or fever, swelling or cancer history, response to exercises
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOMS: temporomandibular joint surgery; AAOP: temporomandibular disorders
- *Documents:* [Management of temporomandibular disorders: a rapid review of systematic reviews and guidelines](https://doi.org/10.1016/j.ijom.2021.11.009) (2022)
- <sub>`dental-197`, checked by an AI acting as a specialist</sub>

**Which prevention when the jaw keeps slipping out of joint?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Limit wide opening and teach support / Botulinum toxin into the jaw muscle / Inject the patient's blood into the joint / Surgery on the joint
- *It depends on:* episodes a month, loose joints, Parkinson disease or dementia, drugs that cause spasm, joint shape on imaging, fitness for surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOMS: temporomandibular joint surgery
- <sub>`dental-198`, checked by an AI acting as a specialist</sub>

**Change an antidepressant that seems to cause tooth grinding?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep the drug and fit a night guard / Ask the prescriber to lower or switch it / Ask the prescriber about adding buspirone / Sleep study first
- *It depends on:* time from drug start or dose rise, benefit for mood, tooth wear or jaw pain, sleep apnea signs, other stimulant drugs, relapse history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`dental-199`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Keeping the tooth dry</b> (1)</summary>

**Which way to keep this tooth dry: rubber dam, suction device or cotton rolls?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Rubber dam / Suction isolation device / Cotton rolls and gauze throat screen
- *It depends on:* procedure, tooth broken below the gum, nose breathing, latex allergy, gagging, child's tolerance
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAE: dental dams; AAPD: restorative dentistry
- <sub>`dental-303`, draft</sub>

</details>

<details>
<summary><b>Medical check before treatment</b> (1)</summary>

**Ask the physician before dental treatment, or go ahead on today's history?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Go ahead / Do only urgent work and phone the physician / Postpone for a medical visit / Send for emergency care now
- *It depends on:* recent hospital stay, breathlessness or chest pain, drug list known, stress of the procedure, pain or infection, blood pressure and pulse today
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: medical consultation; ASA: physical status classification
- <sub>`dental-294`, draft</sub>

</details>

<details>
<summary><b>Missed dental visits</b> (2)</summary>

**Is this patient likely enough to miss the visit to call ahead or change the slot?**

- *When:* Triage · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Standard reminder / Personal call / Shorter or sooner slot / Keep a standby patient
- *It depends on:* past missed visits, weeks since booking, treatment type and fear, cost owed, transport, working phone
- *AI:* ■ acts. Today: early research
- *Guidance to check:* Local policy
- <sub>`dental-282`, draft</sub>

**End the dentist-patient relationship after repeated missed visits, or keep trying?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Keep with reminders and help / Same-day visits only / Written notice with emergency cover and records
- *It depends on:* treatment left half done, reasons for missing, pain or infection, other dentist nearby, notice given
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ADA: ethics and patient dismissal; state dental boards: abandonment
- <sub>`dental-283`, draft</sub>

</details>

<details>
<summary><b>Missing teeth</b> (13)</summary>

**Rest a new bridge or partial denture on a tooth with past gum disease, or extract it first?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Use it once the gums are stable / Test it under a temporary bridge / Fit a denture that can take added teeth later / Extract and use an implant or longer bridge
- *It depends on:* bone support left, looseness, root fork involvement, months of gum stability, smoking and diabetes, length of the bridge
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American College of Prosthodontists: treatment planning; AAP (periodontology): periodontitis treatment
- <sub>`dental-261`, draft</sub>

**Place dental implants in a jaw that has had radiation, or fit a denture without surgery?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Denture without implants / Implants only in a low-dose part of the jaw / Implants in the treated area after specialist review and consent
- *It depends on:* radiation dose at the site, years since radiation, smoking, native or grafted bone, mouth opening and dry mouth, cancer outlook
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* American College of Prosthodontists: maxillofacial prosthetics
- <sub>`dental-267`, draft</sub>

**Close the gap or hold it for a later implant in a teen missing an upper side incisor?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Close the gap and reshape the canine / Hold the gap with a retainer tooth until growth ends / Bonded bridge now / Keep the baby tooth for the time being
- *It depends on:* growth finished, canine shape and color, crowding and bite, cleft at the site or sound baby tooth, gap on one or both sides, smile line
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAPD: management of the developing dentition; American Association of Orthodontists: orthodontic treatment
- *Documents:* [Management of the Developing Dentition and Occlusion in Pediatric Dentistry (The Reference…](https://www.aapd.org/globalassets/media/policies_guidelines/bp_developdentition26.pdf) (2026)
- <sub>`dental-200`, checked by an AI acting as a specialist</sub>

**Fit a conventional denture or an implant-held one for a toothless lower jaw?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* conventional denture / denture clipped to two implants / fixed bridge on four or more implants
- *It depends on:* ridge bone height, denture stability and sore spots, hand dexterity, medical fitness for surgery, jaw bone drug or radiation history, cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American College of Prosthodontists: care of the edentulous patient
- <sub>`dental-074`, checked by an AI acting as a specialist</sub>

**Graft the socket at extraction to save bone for a later implant?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Let it heal alone / Bone graft with a membrane / Graft plus growth product or blood concentrate
- *It depends on:* socket wall lost, front or back tooth, implant wanted and when, infection, bone drug or radiation history, views on donor or animal graft
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP (periodontology): ridge preservation
- *Documents:* [Efficacy of biologics for alveolar ridge preservation/reconstruction and implant site…](https://doi.org/10.1002/jper.22-0069) (2022)
- <sub>`dental-201`, checked by an AI acting as a specialist</sub>

**Lift the sinus or place a short implant when upper back bone is thin?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Short implant / Small lift through the implant hole / Side-window lift with graft / Bridge or partial denture instead
- *It depends on:* bone height in millimeters, sinus disease, smoking, grinding and bite load, number of teeth missing, wish to avoid surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP (periodontology): dental implants
- *Documents:* [Efficacy of biologics for alveolar ridge preservation/reconstruction and implant site…](https://doi.org/10.1002/jper.22-0069) (2022)
- <sub>`dental-202`, checked by an AI acting as a specialist</sub>

**Place an implant now or delay it for smoking, poor sugar control or active gum disease?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Treat the risk first and recheck / Place now with closer maintenance / Choose a bridge or denture instead
- *It depends on:* cigarettes a day, recent A1c, pockets and bleeding, plaque control, bone drug or radiation history, need for grafting
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP (periodontology): peri-implant diseases
- *Documents:* [AO/AAP consensus on prevention and management of peri-implant diseases and conditions: Summary…](https://doi.org/10.1002/jper.25-0270) (2025)
- <sub>`dental-203`, checked by an AI acting as a specialist</sub>

**Place an implant on the day of extraction or after the socket heals?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* delayed placement after healing / early placement after soft tissue heals / immediate placement / immediate placement with a temporary crown
- *It depends on:* socket wall intact, infection at the site, gum thickness, front or back tooth, bone for initial stability, smoking
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP (periodontology): dental implants; American College of Prosthodontists: dental implants
- <sub>`dental-073`, checked by an AI acting as a specialist</sub>

**Remove the remaining teeth for full-arch implants, or keep the sound ones?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep and repair with single implants or bridges / Keep and add a partial denture / Remove all and fit full-arch implants / Remove all and fit complete dentures
- *It depends on:* number and position of sound teeth, gum disease control, decay risk, reason for loss, health and smoking, cost and cleaning ability
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* American College of Prosthodontists: treatment planning
- <sub>`dental-204`, checked by an AI acting as a specialist</sub>

**Replace a missing tooth with an implant, a bridge or a denture?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* implant / fixed bridge, full or bonded / removable partial denture / leave the space or close it with braces
- *It depends on:* growth finished, bone volume, health of nearby teeth, smoking, diabetes control, jaw bone drug or radiation history, cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American College of Prosthodontists: tooth replacement
- <sub>`dental-044`, checked by an AI acting as a specialist</sub>

**Which step for a wobbly implant tooth?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Tighten or replace the screw and adjust the bite / Remake the crown or connector / Remove the implant
- *It depends on:* crown moves or whole implant moves, bone line on X-ray, screw or cement type, past loosening, bite load and grinding, pain or pus
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American College of Prosthodontists: dental implants
- <sub>`dental-205`, checked by an AI acting as a specialist</sub>

**Reline, adjust or remake a loose or sore denture?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Adjust the sore spot and recheck in days / Reline / Remake / Add implants to hold it
- *It depends on:* age of the denture, bone loss since, sore spot or lump, weight loss, thrush or dry mouth, bite worn down
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American College of Prosthodontists: care of the edentulous patient
- <sub>`dental-206`, checked by an AI acting as a specialist</sub>

**Save an implant with bone loss around it or remove it?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* deep cleaning and maintenance / open surgery / remove the implant
- *It depends on:* amount and shape of bone loss, looseness, pus, implant position, smoking, cleaning access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP (periodontology): peri-implant diseases
- *Documents:* [AO/AAP consensus on prevention and management of peri-implant diseases and conditions: Summary…](https://doi.org/10.1002/jper.25-0270) (2025)
- <sub>`dental-045`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Mouth care in hospital</b> (1)</summary>

**Assign staff to brush a hospital patient's teeth to prevent pneumonia, or supply a kit?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Kit and reminders for self-care / Staff brushing every day / Staff brushing with suction plus a swallow check
- *It depends on:* able to brush alone, swallowing trouble or feeding tube, bed-bound, drowsy or confused, expected stay, own teeth or dentures
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: oral health in healthcare settings; SHEA/IDSA/APIC: hospital-acquired pneumonia prevention
- *Documents:* [Effectiveness of oral care for the prevention of non-ventilator hospital-acquired pneumonia…](https://doi.org/10.1016/S1473-3099%2826%2900235-5) (2026); [Association Between Daily Toothbrushing and Hospital-Acquired Pneumonia: A Systematic Review…](https://doi.org/10.1001/jamainternmed.2023.6638) (2024)
- <sub>`dental-271`, draft</sub>

</details>

<details>
<summary><b>Mouth injury</b> (1)</summary>

**Stitch a cut tongue or inner lip, or let it heal on its own?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Leave open with rinses and soft food / Stitch under local anesthetic / Stitch in the operating room
- *It depends on:* length and depth, gaping edges or flap, tongue edge split, bleeding that continues, tooth piece inside the wound, age and cooperation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAPD: acute dental trauma
- <sub>`dental-274`, draft</sub>

</details>

<details>
<summary><b>Mouth lump</b> (1)</summary>

**Remove a soft fluid-filled lump on the lip now, or wait?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Wait a few weeks and recheck / Remove it with its small gland / Biopsy or refer a firm or upper-lip lump
- *It depends on:* lower or upper lip, weeks present, bursts and refills, firm or fixed, size, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAPD: pediatric oral surgery and oral pathology; AAOMS: head and neck pathology
- <sub>`dental-277`, draft</sub>

</details>

<details>
<summary><b>Mouth sores</b> (10)</summary>

**Take a daily antiviral to prevent cold sores, or treat at the first tingle?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Sunscreen and cream only / Tablets at the first tingle / Daily tablets / Tablets before a known trigger
- *It depends on:* attacks a year, known trigger such as sun or dental work, rash with target spots after attacks, weak immunity, kidney function, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: valacyclovir label
- <sub>`dental-207`, checked by an AI acting as a specialist</sub>

**Biopsy blistering or peeling gums with antibody staining?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* biopsy with antibody stain plus blood antibody tests / blood antibody tests first when biopsy must wait / plaque control and recheck
- *It depends on:* weeks present, skin, eye or throat lesions, response to plaque control, skin sloughing, drug history, fitness for biopsy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOM: mucous membrane pemphigoid
- *Documents:* [European Guidelines (S3) on diagnosis and management of mucous membrane pemphigoid, initiated…](https://doi.org/10.1111/jdv.17395) (2021)
- <sub>`dental-046`, checked by an AI acting as a specialist</sub>

**Order blood tests for mouth ulcers that keep coming back?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No tests for small ulcers in a well person / Blood count, iron, vitamin B12 and folate / Those tests plus celiac and HIV tests / Refer for suspected gut or whole-body disease
- *It depends on:* ulcer size and number, months without a break, gut symptoms or weight loss, genital, eye or skin sores, fevers, new drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOM: recurrent aphthous stomatitis
- *Documents:* [Recurrent aphthous stomatitis (RAS): guideline for differential diagnosis and management](https://doi.org/10.23804/ejpd.2022.23.01.14) (2022)
- <sub>`dental-208`, checked by an AI acting as a specialist</sub>

**Test for syphilis or tuberculosis when a mouth sore has no clear cause?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Syphilis and HIV blood tests now / Those tests plus biopsy with special stains / Chest image and tuberculosis tests / Treat the likely irritant and recheck within 2 weeks
- *It depends on:* painless firm sore, new or multiple sex partners, rash or swollen nodes, cough, weight loss or travel, HIV, weeks present
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: sexually transmitted infections; CDC: tuberculosis
- *Documents:* [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021); [Official American Thoracic Society/Infectious Diseases Society of America/Centers for Disease…](https://doi.org/10.1093/cid/ciw694) (2017)
- <sub>`dental-209`, checked by an AI acting as a specialist</sub>

**Give acyclovir for a child's first herpes mouth infection, or fluids and pain relief only?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fluids and pain relief / Add an oral antiviral / Hospital for fluids and intravenous antiviral
- *It depends on:* days since onset, drinking and wet diapers, age under 3 months, eczema or weak immunity, spread to eye or fingers, sleepiness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: herpes simplex virus infection
- <sub>`dental-210`, checked by an AI acting as a specialist</sub>

**Step up from steroid gel for painful oral lichen planus?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* stronger steroid rinse or gel / topical calcineurin inhibitor / steroid injection into the sore / systemic drug with specialist
- *It depends on:* biopsy result, area involved, weight loss, thrush, infection risk, liver and hepatitis C status, sores at other body sites
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOM: oral lichen planus
- <sub>`dental-047`, checked by an AI acting as a specialist</sub>

**Treat mouth thrush with a rinse, lozenge or tablet?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antifungal rinse or lozenge / Fluconazole tablets / Antifungal plus denture cleaning or inhaler rinsing
- *It depends on:* immune status, painful swallowing, extent, warfarin or other interacting drugs, liver disease, pregnancy, denture or steroid inhaler use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: candidiasis
- *Documents:* [Global guideline for the diagnosis and management of candidiasis: an initiative of the ECMM in…](https://doi.org/10.1016/s1473-3099%2824%2900749-7) (2025); [Clinical Practice Guideline for the Management of Candidiasis: 2016 Update by the Infectious…](https://doi.org/10.1093/cid/civ933) (2016)
- <sub>`dental-211`, checked by an AI acting as a specialist</sub>

**Which whole-body drug for severe repeated mouth ulcers when steroid gel fails and Behcet disease is excluded?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Short steroid course / Colchicine / Apremilast, off label / Dapsone or another specialist drug
- *It depends on:* ulcer-free days, weight loss, pregnancy plans, kidney and liver function, blood count, infection risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOM: recurrent aphthous stomatitis; FDA: apremilast label
- *Documents:* [Recurrent aphthous stomatitis (RAS): guideline for differential diagnosis and management](https://doi.org/10.23804/ejpd.2022.23.01.14) (2022)
- <sub>`dental-212`, checked by an AI acting as a specialist</sub>

**Which next step when mouth thrush does not clear on fluconazole?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Culture with drug sensitivity / Change to another azole / Treat the denture, inhaler or sugar problem and repeat / Endoscopy for swallowing pain
- *It depends on:* doses taken, earlier azole courses, HIV and immune cell count, denture or inhaler source, sugar control, painful swallowing
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: candidiasis
- *Documents:* [Global guideline for the diagnosis and management of candidiasis: an initiative of the ECMM in…](https://doi.org/10.1016/s1473-3099%2824%2900749-7) (2025); [Clinical Practice Guideline for the Management of Candidiasis: 2016 Update by the Infectious…](https://doi.org/10.1093/cid/civ933) (2016)
- <sub>`dental-213`, checked by an AI acting as a specialist</sub>

**Recheck oral lichen planus for cancer yearly or more often, or repeat the biopsy now?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Yearly exam / Exam every 3 to 6 months / Repeat biopsy now
- *It depends on:* red, ulcerated or thick areas, dysplasia on biopsy, tobacco and alcohol, immune-suppressing drugs, hepatitis C, change since last photo
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOM: oral lichen planus
- <sub>`dental-214`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Numbing for small fillings</b> (1)</summary>

**Numb this tooth for a small filling, or go without?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Go without and offer numbing if it hurts / Numb first / Gel or drill-free method
- *It depends on:* depth of decay, patient's choice, past pain, child who may bite a numb lip, heart disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAPD: local anesthesia; ADA: pain control
- <sub>`dental-301`, draft</sub>

</details>

<details>
<summary><b>School dental screening</b> (1)</summary>

**Who follows up when a school screening finds decay but no dentist visit happens?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* School nurse call / Mobile or school clinic / Public health case worker / Child protection advice
- *It depends on:* pain or swelling, weeks since the letter, insurance, parent language, mobile clinic dates
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASTDD: school oral health screening; CDC: school oral health
- <sub>`dental-313`, draft</sub>

</details>

<details>
<summary><b>Sensitive teeth</b> (1)</summary>

**Which treatment for exposed roots that sting with cold?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Desensitizing toothpaste and acid advice / Office varnish or sealing / Bonded filling / Gum graft
- *It depends on:* brief or lingering pain, decay or crack excluded, number of teeth, gum recession, acid drinks or reflux, toothpaste already tried
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: dentin hypersensitivity
- <sub>`dental-276`, draft</sub>

</details>

<details>
<summary><b>Sleep apnea oral device</b> (1)</summary>

**Fit a jaw-advancing sleep apnea device when teeth, gums or the jaw joint are weak?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fit a custom adjustable device and follow the bite / Treat teeth and gums first, then fit / Send back to the sleep physician for another treatment
- *It depends on:* number and health of teeth in each jaw, gum disease and loose teeth, jaw joint pain or limited forward movement, apnea severity on sleep study, CPAP tried or refused, grinding
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASM/AADSM: oral appliance therapy for sleep apnea
- <sub>`dental-215`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Sports mouth protection</b> (1)</summary>

**Which mouthguard for this athlete: custom, shaped at home or ready-made?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Custom-made / Boil and bite / Brace-friendly ready-made
- *It depends on:* sport and contact, braces or changing teeth, past injury, cost, breathing and speech, jaw size
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: athletic mouthguards; AAPD: sports-related injuries
- <sub>`dental-317`, draft</sub>

</details>

<details>
<summary><b>Suspicious mouth lesion</b> (14)</summary>

**Do a mouth cancer check in an adult with no mouth symptoms?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Look and feel exam at the dental visit / Exam in primary care when risk is high / Refer to a dentist for the exam
- *It depends on:* dental or medical visit, tobacco, alcohol or areca use, earlier head and neck cancer, sun-damaged lip, dentist access, neck lump
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: early detection of oral cancer; USPSTF: oral cancer screening
- *Documents:* [Living evidence-informed guideline on the early detection of oral squamous cell carcinoma and…](https://doi.org/10.1016/j.adaj.2026.04.010) (2026); [Living evidence-informed guideline on the early detection of oral squamous cell carcinoma and…](https://doi.org/10.1016/j.adaj.2026.01.014) (2026); [Oral Cancer: Screening (Final Recommendation Statement)](https://www.uspreventiveservicestaskforce.org/uspstf/index.php/recommendation/oral-cancer-screening) (2013)
- <sub>`dental-216`, checked by an AI acting as a specialist</sub>

**Refer a hard mouth ulcer with a neck lump today or within two weeks?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency department now / Head and neck cancer clinic within 2 weeks / Biopsy here today and refer at the same time
- *It depends on:* breathing or swallowing trouble, bleeding, weeks present, weight loss, node size and fixation, specialist wait
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO-HNS: neck mass in adults
- <sub>`dental-217`, checked by an AI acting as a specialist</sub>

**Biopsy a dark spot in the mouth or watch it?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* X-ray for metal, photograph and recheck / Biopsy or remove whole now / Test for adrenal or other body disease when spots are many
- *It depends on:* metal filling nearby or on X-ray, palate or gum site, size, border and growth, single or many spots, smoking or drug cause, past melanoma
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOMS: head and neck pathology
- <sub>`dental-218`, checked by an AI acting as a specialist</sub>

**Biopsy a mouth lesion now or recheck after removing the cause?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* biopsy now / remove the cause and recheck soon / refer to a specialist for biopsy
- *It depends on:* weeks present, red or mixed color, firmness or ulcer, tongue or floor of mouth site, tobacco and alcohol, likely irritant
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: early detection of oral cancer
- *Documents:* [Living evidence-informed guideline on the early detection of oral squamous cell carcinoma and…](https://doi.org/10.1016/j.adaj.2025.12.017) (2026)
- *Also faced in:* [Ear, nose and throat](ear-nose-and-throat.md)
- <sub>`dental-048`, checked by an AI acting as a specialist</sub>

**Image and biopsy before pulling a single loose tooth with no gum disease?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT or cone-beam CT, then biopsy / Extract and send socket tissue to pathology / Urgent head and neck referral with the tooth left in / Adjust the bite, clean and recheck in 2 weeks
- *It depends on:* bone destruction with ragged edges, numb lip, gum mass or ulcer, tobacco and alcohol, cancer history, pocket depths elsewhere
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOMS: head and neck pathology
- <sub>`dental-219`, checked by an AI acting as a specialist</sub>

**Use a special light, blue dye or saliva test before deciding on a mouth biopsy?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Go straight to biopsy or referral / Remove the irritant and recheck in 2 weeks / Use the light or dye only as an extra / Offer the saliva test in a study
- *It depends on:* suspicious or harmless look, weeks present, likely irritant, access to someone who biopsies, patient refuses biopsy, cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: early detection of oral cancer
- *Documents:* [Living evidence-informed guideline on the early detection of oral squamous cell carcinoma and…](https://doi.org/10.1016/j.adaj.2026.04.010) (2026); [Living evidence-informed guideline on the early detection of oral squamous cell carcinoma and…](https://doi.org/10.1016/j.adaj.2026.01.014) (2026); [Living evidence-informed guideline on the early detection of oral squamous cell carcinoma and…](https://doi.org/10.1016/j.adaj.2026.07.028) (2026)
- <sub>`dental-220`, checked by an AI acting as a specialist</sub>

**Use brush cytology when a patient cannot have a mouth biopsy?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* arrange a surgeon or hospital biopsy / brush cytology now / short recheck
- *It depends on:* reason biopsy is not possible, lesion appearance, access to a specialist, bleeding risk, reliability of return
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: early detection of oral cancer
- *Documents:* [Living evidence-informed guideline on the early detection of oral squamous cell carcinoma and…](https://doi.org/10.1016/j.adaj.2025.12.017) (2026)
- <sub>`dental-049`, checked by an AI acting as a specialist</sub>

**Repeat the biopsy when the report is benign but the patch still looks worrying?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Biopsy again at the worst site / Second pathologist reads the slide / Refer to a head and neck specialist / Recheck in weeks after treating inflammation
- *It depends on:* site and depth sampled, red or ulcerated part missed, growth since, tobacco and alcohol, mouth-floor or side-of-tongue site, inflammation on the slide
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOMS: oral mucosal dysplasia
- <sub>`dental-221`, checked by an AI acting as a specialist</sub>

**Add gene-loss or DNA content testing to the dysplasia grade before choosing surgery or watching?**

- *When:* Risk and prognosis · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Act on the grade and look alone / Ask a specialist pathologist to score risk features / Add gene-loss or DNA content testing / Map with more biopsies
- *It depends on:* dysplasia grade and who read it, tongue or mouth-floor site, size and uneven look, tobacco and alcohol, past mouth cancer, whether the result would change the plan
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOMS: oral mucosal dysplasia
- *Documents:* [Independent Multicentre Validation of the 'Six-Point' Model for Malignant Transformation Risk…](https://doi.org/10.1111/odi.70173) (2026)
- <sub>`dental-256`, draft</sub>

**Excise a precancerous mouth patch or keep watching it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* excise with clear edges / laser removal / stop tobacco and watch closely with repeat biopsy
- *It depends on:* dysplasia grade, site, size, non-uniform look, tobacco and alcohol use, past mouth cancer, reliable follow-up
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOMS: oral mucosal dysplasia
- <sub>`dental-050`, checked by an AI acting as a specialist</sub>

**Remove each new patch in spreading warty white mouth disease, or sample and watch?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Map with several biopsies and watch every few months / Remove or laser the worst areas / Resect when cancer is found
- *It depends on:* number and spread of patches, thick, red or firm areas, last biopsy grade, bone loss under the gum, earlier cancers, function lost by surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOMS: oral mucosal dysplasia
- <sub>`dental-222`, checked by an AI acting as a specialist</sub>

**Which treatment for a stiff, tight mouth from chewing areca or betel nut?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop areca and start mouth-opening exercises / Add steroid injections into the bands / Release surgery with grafting / Biopsy suspicious patches first
- *It depends on:* mouth opening in millimeters, still chewing, tight bands, white or red patches, burning and weight loss, opening loss over months
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`dental-223`, checked by an AI acting as a specialist</sub>

**Recheck a mouth patch every 3, 6 or 12 months after dysplasia is found or removed?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Every 3 months / Every 6 months / Yearly / Hand over to a head and neck cancer clinic
- *It depends on:* dysplasia grade, clear edges, tongue or mouth-floor site, still smoking, many patches, past mouth cancer
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOMS: oral mucosal dysplasia
- <sub>`dental-224`, checked by an AI acting as a specialist</sub>

**Who chases a mouth biopsy result that has not come back?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Dental office calls the lab / Specialist's office / Recall for repeat sample / Call the patient with an update
- *It depends on:* days since sample, lab receipt, level of worry, patient phone, who did the biopsy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOMS: biopsy follow-up; AAOMP: oral pathology services
- <sub>`dental-312`, draft</sub>

</details>

<details>
<summary><b>Teeth before surgery</b> (2)</summary>

**Secure, remove or work around a loose tooth before the breathing tube goes in?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Go ahead with care and a guard / Tie it / Remove with consent / Delay for dental review
- *It depends on:* how loose, baby or adult tooth, urgency of surgery, mask or tube plan, dentist available, consent
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: dental injury during anesthesia
- <sub>`dental-315`, draft</sub>

**Take dentures out on the ward, or leave them in until the operating room?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove and label on the ward / Keep until the operating room / Keep in for a local procedure
- *It depends on:* anesthesia type, loose or full denture, hearing and speech needs, distress without them, risk of loss
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AORN: preoperative patient care; ASA: airway assessment
- <sub>`dental-316`, draft</sub>

</details>

<details>
<summary><b>Tooth decay</b> (13)</summary>

**Take bitewing X-rays at this adult checkup or wait?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* take bitewings now / wait until the next checkup / image only the area of concern
- *It depends on:* time since last images, new decay in recent years, dry mouth, exam findings, gum disease, tight tooth contacts
- *AI:* ■ acts. Today: early research
- *Guidance to check:* ADA/AAOMR: patient selection for dental radiography
- *Documents:* [American Dental Association and American Academy of Oral and Maxillofacial Radiology patient…](https://doi.org/10.1016/j.adaj.2025.10.013) (2026)
- <sub>`dental-051`, checked by an AI acting as a specialist</sub>

**Take dental X-rays now or wait when the patient is pregnant?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* take only the images needed now / treat on exam findings alone / wait for routine images until after birth
- *It depends on:* pain, swelling or injury, whether the result changes care now, weeks of pregnancy, last images, patient concerns, decay risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: oral health care in pregnancy; ADA/AAOMR: patient selection for dental radiography
- *Documents:* [American Dental Association and American Academy of Oral and Maxillofacial Radiology patient…](https://doi.org/10.1016/j.adaj.2025.10.013) (2026)
- <sub>`dental-225`, checked by an AI acting as a specialist</sub>

**Count this bitewing shadow as decay in a patient aged 3 or older, or as a false alarm?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* chart as decay and plan care / dry and re-examine the surface / retake the image / compare at the next X-ray
- *It depends on:* shadow depth and shape, earlier images, visible cavity after drying, tooth overlap on the film, nearby filling edge, decay risk
- *AI:* ● recommends. Today: authorized product, such as Videa Dental AI
- *Guidance to check:* ADA/AAOMR: patient selection for dental radiography
- *Documents:* [American Dental Association and American Academy of Oral and Maxillofacial Radiology patient…](https://doi.org/10.1016/j.adaj.2025.10.013) (2026)
- <sub>`dental-052`, checked by an AI acting as a specialist</sub>

**Cap the nerve, remove part of it or do a root canal when decay removal exposes it in a permanent tooth?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* direct pulp cap / partial or full pulpotomy / root canal treatment
- *It depends on:* pain before treatment, nerve test, time for bleeding to stop, open or closed root tip, dark area at the root tip, ability to seal the tooth
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAPD: pulp therapy; AAE: vital pulp therapy
- *Documents:* [Best Practices: Pulp Therapy, The Reference Manual of Pediatric Dentistry](https://www.aapd.org/globalassets/media/policies_guidelines/bp_pulptherapy-26.pdf) (2026); [AAE Position Statement on Vital Pulp Therapy](https://doi.org/10.1016/j.joen.2021.07.015) (2021)
- <sub>`dental-226`, checked by an AI acting as a specialist</sub>

**Crown a back tooth that has lost much of its structure, or place another filling?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* large bonded filling / partial crown covering the cusps / full crown / temporary filling until decay is controlled
- *It depends on:* walls and cusps left, cracks, nerve health or past root canal, bite force and grinding, decay risk, cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American College of Prosthodontists: fixed restorations
- <sub>`dental-227`, checked by an AI acting as a specialist</sub>

**Drill an early cavity between two teeth or try to arrest it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* fluoride varnish and recheck / resin infiltration / drill and fill
- *It depends on:* surface broken or intact, depth on X-ray, change since last image, decay risk, recall reliability
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: nonrestorative caries treatment
- *Documents:* [Evidence-based clinical practice guideline on nonrestorative treatments for carious lesions: A…](https://doi.org/10.1016/j.adaj.2018.07.002) (2018)
- <sub>`dental-053`, checked by an AI acting as a specialist</sub>

**Leave soft decay over the nerve or remove all of it in a deep cavity?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* leave a soft layer and seal / two-step removal / remove all and treat the nerve if exposed
- *It depends on:* pain pattern, nerve test response, decay depth on X-ray, tooth restorability, ability to seal the tooth
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: restorative caries treatment
- *Documents:* [Evidence-based clinical practice guideline on restorative treatments for caries lesions: A…](https://doi.org/10.1016/j.adaj.2023.04.011) (2023)
- <sub>`dental-054`, checked by an AI acting as a specialist</sub>

**Rebuild widespread decay now or stabilize first when a patient uses methamphetamine?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* control pain and infection with fluoride and temporary fillings first / extract hopeless teeth and plan a denture / full repair now with addiction care
- *It depends on:* pain or infection, teeth that can be saved, current use and readiness for treatment, dry mouth and sugary drinks, heart rhythm or blood pressure, attendance
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ADA: patients with substance use disorders
- <sub>`dental-228`, checked by an AI acting as a specialist</sub>

**Repair, polish, replace or leave a filling with a stained or broken edge?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* leave and monitor / polish or seal the edge / repair the faulty part / replace the whole filling
- *It depends on:* soft decay at the edge, gap size, pain, X-ray shadow under the filling, size of the filling, decay risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: restorative caries treatment
- *Documents:* [Evidence-based clinical practice guideline on restorative treatments for caries lesions: A…](https://doi.org/10.1016/j.adaj.2023.04.011) (2023)
- <sub>`dental-229`, checked by an AI acting as a specialist</sub>

**Treat chalky white spots after braces with fluoride and time, or with resin?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* fluoride and cleaning with recheck / resin infiltration / gentle surface polishing with acid paste / bonded filling if the surface has broken
- *It depends on:* months since braces came off, surface smooth or broken, active or healed spot, depth, mouth cleaning, how much it shows
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: nonrestorative caries treatment
- *Documents:* [Evidence-based clinical practice guideline on nonrestorative treatments for carious lesions: A…](https://doi.org/10.1016/j.adaj.2018.07.002) (2018)
- <sub>`dental-230`, checked by an AI acting as a specialist</sub>

**Use amalgam or a mercury-free material for a back-tooth filling?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* resin composite / glass ionomer / amalgam
- *It depends on:* pregnant, planning pregnancy or breastfeeding, age under 6, kidney or nerve disease, metal allergy, cavity size and depth, ability to keep the tooth dry
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: dental amalgam recommendations; ADA: restorative caries treatment
- *Documents:* [Evidence-based clinical practice guideline on restorative treatments for caries lesions: A…](https://doi.org/10.1016/j.adaj.2023.04.011) (2023); [Dental Amalgam Fillings Recommendations - Graphics](https://www.fda.gov/medical-devices/dental-amalgam-fillings/dental-amalgam-fillings-recommendations-graphics) (2021)
- <sub>`dental-231`, checked by an AI acting as a specialist</sub>

**Which fluoride plan for an adult at high risk of new cavities?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* prescription high-fluoride toothpaste / office fluoride varnish every few months / both plus a chlorhexidine varnish for roots / over-the-counter fluoride paste and rinse
- *It depends on:* new cavities in recent years, dry mouth or past jaw radiation, exposed roots, sugar intake, ability to follow a daily routine, fluoride already used
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: topical fluoride for caries prevention; ADA: nonfluoride caries preventive agents
- <sub>`dental-232`, checked by an AI acting as a specialist</sub>

**Recall this adult for a dental checkup in 3, 6 or 12 months?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* 3 months / 6 months / 12 months
- *It depends on:* new decay, gum disease history, smoking, diabetes, dry mouth, home care
- *AI:* ■ acts. Today: early research
- *Guidance to check:* ADA: caries risk assessment; AAP (periodontology): periodontal maintenance
- <sub>`dental-055`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Tooth injury</b> (9)</summary>

**Tell the caller to replant a knocked-out tooth now or bring it in milk?**

- *When:* Triage · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* replant now and come in at once / store in milk and come in at once / do not replant a baby tooth but arrange a check / emergency department first
- *It depends on:* baby or permanent tooth, minutes out of the mouth, storage, alertness and other injuries, immune or heart condition
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAE: traumatic dental injuries; AAPD: acute dental trauma
- *Documents:* [Recommended Guidelines of the American Association of Endodontists for the Treatment of…](https://doi.org/10.1016/j.joen.2026.04.002) (2026); [International Association of Dental Traumatology guidelines for the management of traumatic…](https://doi.org/10.1111/edt.12573) (2020); [International Association of Dental Traumatology guidelines for the management of traumatic…](https://doi.org/10.1111/edt.12576) (2020)
- <sub>`dental-056`, checked by an AI acting as a specialist</sub>

**X-ray the lip, chest or both when tooth pieces are missing after a mouth injury?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* feel the wound and X-ray the lip / chest X-ray / both images / no imaging when all pieces are found
- *It depends on:* pieces found and matched, lip or tongue cut, cough or wheeze, loss of consciousness, swallowed denture or crown, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAPD: acute dental trauma
- *Documents:* [International Association of Dental Traumatology guidelines for the management of traumatic…](https://doi.org/10.1111/edt.12578) (2020)
- <sub>`dental-233`, checked by an AI acting as a specialist</sub>

**Cover the nerve, remove part of it or do a root canal when a broken front tooth exposes it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* direct cap / partial pulpotomy / root canal treatment / smooth the edge and seal until a specialist visit
- *It depends on:* open or closed root tip, time since injury, size of exposure, bleeding control, tooth also loosened, decay
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAE: traumatic dental injuries; AAPD: pulp therapy
- *Documents:* [Best Practices: Pulp Therapy, The Reference Manual of Pediatric Dentistry](https://www.aapd.org/globalassets/media/policies_guidelines/bp_pulptherapy-26.pdf) (2026); [Recommended Guidelines of the American Association of Endodontists for the Treatment of…](https://doi.org/10.1016/j.joen.2026.04.002) (2026); [International Association of Dental Traumatology guidelines for the management of traumatic…](https://doi.org/10.1111/edt.12578) (2020)
- <sub>`dental-234`, checked by an AI acting as a specialist</sub>

**Leave, reposition or extract a displaced baby tooth?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* leave to settle and recheck / reposition gently with or without a splint / extract
- *It depends on:* direction of displacement, bite blocked, choking risk from looseness, contact with the adult tooth bud, age, cooperation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAPD: acute dental trauma
- *Documents:* [International Association of Dental Traumatology guidelines for the management of traumatic…](https://doi.org/10.1111/edt.12576) (2020)
- <sub>`dental-235`, checked by an AI acting as a specialist</sub>

**Splint, treat the nerve or extract a permanent tooth with a broken root?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* reposition and splint / watch without a splint when stable / root canal of the crown-side part only / remove the loose part
- *It depends on:* height of the break, crown piece loose or displaced, open or closed root, nerve test later, infection beside the break, gum communication
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAE: traumatic dental injuries
- *Documents:* [Recommended Guidelines of the American Association of Endodontists for the Treatment of…](https://doi.org/10.1016/j.joen.2026.04.002) (2026); [International Association of Dental Traumatology guidelines for the management of traumatic…](https://doi.org/10.1111/edt.12578) (2020)
- <sub>`dental-236`, checked by an AI acting as a specialist</sub>

**Start a root canal within two weeks of replanting a tooth or wait for the nerve to recover?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* start root canal within two weeks / watch closely for blood supply to return / start when infection or root loss appears in an open root
- *It depends on:* open or closed root tip, time dry, storage liquid, pain or swelling, early root loss on X-ray, ability to attend checks
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAE: traumatic dental injuries
- *Documents:* [Recommended Guidelines of the American Association of Endodontists for the Treatment of…](https://doi.org/10.1016/j.joen.2026.04.002) (2026); [International Association of Dental Traumatology guidelines for the management of traumatic…](https://doi.org/10.1111/edt.12573) (2020)
- <sub>`dental-237`, checked by an AI acting as a specialist</sub>

**Wait for a pushed-in permanent front tooth to come down, or reposition it?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* wait for it to re-erupt / pull down with braces / reposition surgically and splint
- *It depends on:* root open or closed, depth pushed in, age, socket bone fracture, days since injury, tooth stuck to bone
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAE: traumatic dental injuries
- *Documents:* [Recommended Guidelines of the American Association of Endodontists for the Treatment of…](https://doi.org/10.1016/j.joen.2026.04.002) (2026); [International Association of Dental Traumatology guidelines for the management of traumatic…](https://doi.org/10.1111/edt.12578) (2020)
- <sub>`dental-238`, checked by an AI acting as a specialist</sub>

**Which plan when a replanted front tooth fuses to bone in a growing child?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch and build up the edge / Remove the crown and leave the root / Extract and hold or close the space / Move a premolar into the gap
- *It depends on:* growth left, depth sunk below its neighbors, speed of root loss, infection, neighbors tilting, crowding with a spare premolar
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAE: traumatic dental injuries; AAPD: acute dental trauma
- *Documents:* [Recommended Guidelines of the American Association of Endodontists for the Treatment of…](https://doi.org/10.1016/j.joen.2026.04.002) (2026); [International Association of Dental Traumatology guidelines for the management of traumatic…](https://doi.org/10.1111/edt.12573) (2020)
- <sub>`dental-275`, draft</sub>

**Take off the splint at two weeks or keep it longer after a tooth injury?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* remove at two weeks / keep for about four weeks / keep for months for a high root break
- *It depends on:* type of injury, broken socket bone, root break near the gum, mobility now, cleaning around the splint, bite pain
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAE: traumatic dental injuries
- *Documents:* [Recommended Guidelines of the American Association of Endodontists for the Treatment of…](https://doi.org/10.1016/j.joen.2026.04.002) (2026); [International Association of Dental Traumatology guidelines for the management of traumatic…](https://doi.org/10.1111/edt.12578) (2020); [International Association of Dental Traumatology guidelines for the management of traumatic…](https://doi.org/10.1111/edt.12573) (2020)
- <sub>`dental-239`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Tooth nerve disease</b> (16)</summary>

**Send a patient to hospital for sudden swelling after bleach leaks past a root tip?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* rinse, cold packs and pain relief with same-day recheck / urgent oral surgery review / emergency department now
- *It depends on:* speed of swelling, trouble breathing or swallowing, vision change or eye pain, numbness, bleeding from the canal, pain control
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAE: root canal irrigants
- <sub>`dental-240`, checked by an AI acting as a specialist</sub>

**Order a small cone-beam scan before this root canal?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* 2D X-rays only / small-field cone-beam scan before starting / start and scan only if a canal cannot be found
- *It depends on:* unclear 2D X-ray, extra or hidden canals, past injury, root resorption, earlier root canal, pregnancy or young age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAE/AAOMR: cone-beam CT in endodontics; ADA/AAOMR: patient selection for dental radiography
- *Documents:* [American Dental Association and American Academy of Oral and Maxillofacial Radiology patient…](https://doi.org/10.1016/j.adaj.2025.10.013) (2026); [AAE and AAOMR Joint Position Statement: Use of Cone-Beam Computed Tomography in Endodontics…](https://doi.org/10.1016/j.joen.2025.09.008) (2026)
- <sub>`dental-241`, checked by an AI acting as a specialist</sub>

**Which next test when toothache and cold tests do not point to one tooth?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* repeat nerve tests against healthy neighbors / numb one tooth at a time / small-field cone-beam scan / wait and re-test before treating any tooth
- *It depends on:* lingering cold pain, tapping and biting pain, X-ray findings, sinus symptoms, face pain pattern, recent dental work
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA/AAOMR: patient selection for dental radiography
- *Documents:* [American Dental Association and American Academy of Oral and Maxillofacial Radiology patient…](https://doi.org/10.1016/j.adaj.2025.10.013) (2026)
- <sub>`dental-242`, checked by an AI acting as a specialist</sub>

**Act on a dark area at a root tip on cone-beam CT in an adult?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* test the nerve and treat if dead / repeat imaging later / biopsy
- *It depends on:* nerve test response, tenderness to tapping, earlier root canal, size change over time, normal openings nearby, cancer history
- *AI:* ● recommends. Today: authorized product, such as Diagnocat
- *Guidance to check:* AAE/AAOMR: cone-beam CT in endodontics
- *Documents:* [AAE and AAOMR Joint Position Statement: Use of Cone-Beam Computed Tomography in Endodontics…](https://doi.org/10.1016/j.joen.2025.09.008) (2026)
- <sub>`dental-057`, checked by an AI acting as a specialist</sub>

**Extract a root-filled tooth for a suspected split root, or confirm the split first?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* small-field cone-beam scan / lift the gum and look / extract the tooth / remove only the split root
- *It depends on:* narrow deep pocket, gum pimple near the crown, bone loss shape on X-ray, post in the tooth, number of roots, symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA/AAOMR: patient selection for dental radiography; AAE: cracked teeth and root fracture
- *Documents:* [American Dental Association and American Academy of Oral and Maxillofacial Radiology patient…](https://doi.org/10.1016/j.adaj.2025.10.013) (2026); [AAE and AAOMR Joint Position Statement: Use of Cone-Beam Computed Tomography in Endodontics…](https://doi.org/10.1016/j.joen.2025.09.008) (2026)
- <sub>`dental-243`, checked by an AI acting as a specialist</sub>

**Do this root canal in the general office or refer to a root canal specialist?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat here / Refer before starting / Open the tooth for pain relief, then refer
- *It depends on:* curved or closed canals, earlier root canal, mouth opening, root resorption or open tip, unclear diagnosis, medical or anxiety limits
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAE: endodontic case difficulty assessment
- <sub>`dental-265`, draft</sub>

**Crown a back tooth soon after its root canal or restore it with a bonded filling?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* crown within weeks / bonded filling covering the cusps / simple bonded filling / temporary seal until symptoms settle
- *It depends on:* tooth walls lost, cracks, bite load and grinding, front or back tooth, healing and symptoms, cost and time without a seal
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAE: restoration of endodontically treated teeth
- <sub>`dental-244`, checked by an AI acting as a specialist</sub>

**Do a pulpotomy instead of a root canal for a permanent tooth with lingering pain?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* pulpotomy / root canal / start pulpotomy and convert if bleeding persists
- *It depends on:* bleeding control at exposure, root maturity, abscess on X-ray, nerve test response, tooth restorability, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAPD: vital pulp therapy in permanent teeth; AAE: vital pulp therapy
- *Documents:* [Best Practices: Pulp Therapy, The Reference Manual of Pediatric Dentistry](https://www.aapd.org/globalassets/media/policies_guidelines/bp_pulptherapy-26.pdf) (2026); [AAE Position Statement on Vital Pulp Therapy](https://doi.org/10.1016/j.joen.2021.07.015) (2021)
- <sub>`dental-058`, checked by an AI acting as a specialist</sub>

**Do a root canal on a symptom-free tooth whose canal has closed after an old injury?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* watch with X-rays / root canal with cone-beam guidance / whiten or veneer the crown only / root-tip surgery if canals cannot be found
- *It depends on:* pain or tapping tenderness, dark area at the root tip, change over time, nerve test, color change, planned crown
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAE: traumatic dental injuries
- *Documents:* [Recommended Guidelines of the American Association of Endodontists for the Treatment of…](https://doi.org/10.1016/j.joen.2026.04.002) (2026)
- <sub>`dental-245`, checked by an AI acting as a specialist</sub>

**Redo a failed root canal, operate on the root tip or extract the tooth?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* redo the root canal / root-tip surgery / extract and replace / watch a symptom-free lesion
- *It depends on:* quality of the old root filling, post or crown in the way, lesion size on imaging, root crack signs, remaining tooth structure, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAE: treatment planning
- <sub>`dental-075`, checked by an AI acting as a specialist</sub>

**Regrow the root or plug the open tip in a child's dead permanent tooth?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* regenerative root canal / mineral cement plug at the tip / long-term calcium hydroxide dressing / extract and plan the space
- *It depends on:* root length and wall thickness, age, cause of nerve death, ability to attend visits, need for a post, antibiotic paste allergy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAPD: pulp therapy
- *Documents:* [Best Practices: Pulp Therapy, The Reference Manual of Pediatric Dentistry](https://www.aapd.org/globalassets/media/policies_guidelines/bp_pulptherapy-26.pdf) (2026)
- <sub>`dental-246`, checked by an AI acting as a specialist</sub>

**Save an infected permanent tooth with a root canal or extract it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* root canal and crown / extraction with later replacement / extraction alone
- *It depends on:* remaining tooth structure, bone support, root crack, position in the mouth, cost and preference, jaw bone drug or radiation history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAE: treatment planning
- <sub>`dental-059`, checked by an AI acting as a specialist</sub>

**Treat or watch a tooth root that is being eaten away?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* watch with repeat images / root canal treatment / open the gum and repair the defect / extract
- *It depends on:* inside, neck or tip of the root on cone-beam scan, nerve alive or dead, speed of change, hole through the root, past injury or braces, bisphosphonate use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAE: root resorption; AAE/AAOMR: cone-beam CT in endodontics
- <sub>`dental-247`, checked by an AI acting as a specialist</sub>

**Leave, bypass or retrieve an instrument broken inside a root canal?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* bypass and fill / leave, tell the patient and fill to the fragment / specialist retrieval / root-tip surgery if disease persists
- *It depends on:* depth and curve of the canal, how clean the canal was, infection at the tip, dentin at risk, symptoms, access to an endodontist
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAE: treatment planning
- <sub>`dental-248`, checked by an AI acting as a specialist</sub>

**Start the root canal today, or relieve pain and rebook when time is short?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start and dress the canals / Partial nerve removal for relief / Rebook with an adjusted bite and pain plan
- *It depends on:* swelling, number of roots, minutes left, numbness achieved, medical risk, next slot
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAE: endodontic emergencies
- <sub>`dental-302`, draft</sub>

**Reopen the tooth, drain or use pain medicine alone when pain flares after a root canal visit?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* pain medicine and bite adjustment / reopen and clean again / drain the swelling / antibiotics plus drainage when illness is spreading
- *It depends on:* swelling or fever, high bite, canal still open or filled, pus, days since the visit, pain medicine tried
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAE: endodontic emergencies; ADA: antibiotics for dental pain and swelling
- *Documents:* [Evidence-based clinical practice guideline on antibiotic use for the urgent management of…](https://doi.org/10.1016/j.adaj.2019.08.020) (2019)
- <sub>`dental-249`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Treatment planning</b> (3)</summary>

**Which should come first in a mouth with many problems: pain, decay, gums or missing teeth?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Pain and infection first / Gums and decay control first / Test period before rebuilding
- *It depends on:* pain or infection, loose teeth, decay activity, cost and insurance year, planned surgery or braces
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: treatment planning; AAP (periodontology): phases of care
- <sub>`dental-284`, draft</sub>

**Which tooth to treat first when the patient can pay for only part of the plan?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Treat the most urgent tooth / Lower-cost option for more teeth / Refer to a low-cost clinic / Spread payments
- *It depends on:* pain, infection risk, tooth's value for chewing and looks, chance of lasting, cheaper option, charity or school clinic
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ADA: ethics and informed consent
- <sub>`dental-285`, draft</sub>

**Start this crown now, or wait for the insurer's answer?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start now / Interim filling while waiting / Send X-rays and wait
- *It depends on:* risk of the tooth breaking, pain, plan rules, patient's share of cost, interim filling possible
- *AI:* ■ acts. Today: early research
- *Guidance to check:* ADA: dental benefits and pre-treatment estimates
- <sub>`dental-286`, draft</sub>

</details>

<details>
<summary><b>Who does the visit</b> (2)</summary>

**Book this patient with a hygienist, the dentist or a specialist?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hygienist / Dentist / Specialist / Joint visit
- *It depends on:* reason for the visit, gum depth last time, medical risk, sedation need, treatment left to finish
- *AI:* ■ acts. Today: early research
- *Guidance to check:* ADHA: dental hygiene practice; ADA: referral
- <sub>`dental-287`, draft</sub>

**Treat this care-home resident on site, in the office or in hospital?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* On site with portable kit / Dental office / Hospital clinic or operating room
- *It depends on:* transfers and wheelchair, behavior, medical risk, treatment needed, portable kit on site, consent holder
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: long-term care dentistry; Special Care Dentistry Association: care settings
- <sub>`dental-288`, draft</sub>

</details>

<details>
<summary><b>Wisdom teeth</b> (9)</summary>

**Add cone-beam CT when a panoramic X-ray shows lower wisdom tooth roots over the nerve canal?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Rely on the panoramic X-ray / Order cone-beam CT / Refer to an oral surgeon who decides on the scan
- *It depends on:* darkened or bent roots, lost canal outline, whether the result would change the operation, age, pregnancy, earlier scans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA/AAOMR: patient selection for dental radiography; AAOMS: third molar management
- *Documents:* [American Dental Association and American Academy of Oral and Maxillofacial Radiology patient…](https://doi.org/10.1016/j.adaj.2025.10.013) (2026)
- <sub>`dental-250`, checked by an AI acting as a specialist</sub>

**Remove a wisdom tooth in the general office or refer, given the expected difficulty?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* General dental office / Oral surgeon's office / Hospital operating room
- *It depends on:* depth and angle, bone covering the tooth, roots near the nerve canal, mouth opening, age, medical and airway risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOMS: third molar management
- <sub>`dental-264`, draft</sub>

**Remove a lower wisdom tooth whole or leave roots that touch the nerve?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* remove whole / remove the crown only / defer removal
- *It depends on:* root contact with the canal, infection or decay in the roots, tooth looseness, age, planned jaw surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOMS: third molar management
- <sub>`dental-061`, checked by an AI acting as a specialist</sub>

**Remove symptom-free wisdom teeth or watch them?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* watch with periodic exam and images / remove now
- *It depends on:* age, position and depth, pockets or decay behind the second molar, cyst signs, nerve closeness, medical risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOMS: third molar management
- <sub>`dental-060`, checked by an AI acting as a specialist</sub>

**Remove the wisdom tooth, the damaged second molar or both when decay or bone loss lies between them?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove the wisdom tooth and repair the second molar / Remove the second molar and keep the wisdom tooth / Remove both
- *It depends on:* decay depth in the second molar, bone left behind it, wisdom tooth position and root growth, age, cleaning ability, nerve closeness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOMS: third molar management
- <sub>`dental-251`, checked by an AI acting as a specialist</sub>

**Which treatment for a swollen, painful gum flap over a partly erupted lower wisdom tooth?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Clean under the flap and teach rinsing / Clean and remove the upper tooth that bites it / Clean, add antibiotics and recheck next day / Extract the wisdom tooth now
- *It depends on:* fever or spreading swelling, how far the mouth opens, upper tooth biting on the flap, earlier episodes, room for the tooth to erupt, immune status
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOMS: third molar management; ADA: antibiotic stewardship
- <sub>`dental-252`, checked by an AI acting as a specialist</sub>

**Add a steroid dose around difficult wisdom tooth removal to limit swelling and jaw stiffness?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No steroid, standard pain relief and cold packs / Single dose at surgery / Short course after surgery
- *It depends on:* depth and bone removal expected, diabetes control, active infection, stomach ulcer, steroid reactions, anti-inflammatory drug use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: acute dental pain management; AAOMS: third molar management
- *Documents:* [Evidence-based clinical practice guideline for the pharmacologic management of acute dental…](https://doi.org/10.1016/j.adaj.2023.10.009) (2024)
- <sub>`dental-253`, checked by an AI acting as a specialist</sub>

**Give an antibiotic around wisdom tooth removal in a healthy adult?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No antibiotic / Single dose just before surgery / Treatment course only if infection is present
- *It depends on:* bone removal and length of surgery, gum infection now, smoking, past C. difficile infection, allergy, past infection after extraction
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOMS: third molar management; ADA: antibiotic stewardship
- <sub>`dental-254`, checked by an AI acting as a specialist</sub>

**Refer for nerve repair or keep watching a lip or tongue still numb after wisdom tooth removal?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Map sensation and recheck within weeks / Image and remove material pressing on the nerve / Refer to a nerve repair surgeon now
- *It depends on:* weeks since surgery, lip or tongue nerve, sensation mapping over time, burning pain, nerve seen cut, root or bone in the canal on imaging
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOMS: trigeminal nerve injury
- <sub>`dental-255`, checked by an AI acting as a specialist</sub>

</details>

## Documents behind this page

148 of 312 decisions name a document. When one of these changes, the decisions that use it need another look.

<details>
<summary>See all 90 documents</summary>

| Document | From | Decisions | How far AI read it |
| :--- | :--- | ---: | :--- |
| [American Dental Association and American Academy of Oral and Maxillofacial Radiology patient selection for dental radiography and cone-beam computed tomography: Clinical recommendations](https://doi.org/10.1016/j.adaj.2025.10.013) (2026) | ADA/AAOMR | 10 | AI opened the full text |
| [Management of the Developing Dentition and Occlusion in Pediatric Dentistry (The Reference Manual of Pediatric Dentistry, 2026)](https://www.aapd.org/globalassets/media/policies_guidelines/bp_developdentition26.pdf) (2026) | AAPD | 9 | AI opened the full text |
| [Medication-Related Osteonecrosis of the Jaw - 2022 Update (position paper)](https://aaoms.org/wp-content/uploads/2024/03/mronj_position_paper.pdf) (2022) | AAOMS | 9 | AI opened the full text |
| [Recommended Guidelines of the American Association of Endodontists for the Treatment of Traumatic Dental Injuries](https://doi.org/10.1016/j.joen.2026.04.002) (2026) | AAE | 9 | AI saw it only in search results |
| [Evidence-based clinical practice guideline on antibiotic use for the urgent management of pulpal- and periapical-related dental pain and intraoral swelling: A report from the American Dental Association](https://doi.org/10.1016/j.adaj.2019.08.020) (2019) | ADA | 7 | AI read the summary |
| [Best Practices: Periodontal Conditions, The Reference Manual of Pediatric Dentistry](https://www.aapd.org/globalassets/media/policies_guidelines/bp_periotherapy26.pdf) (2026) | AAPD | 5 | AI opened the full text |
| [Best Practices: Pulp Therapy, The Reference Manual of Pediatric Dentistry](https://www.aapd.org/globalassets/media/policies_guidelines/bp_pulptherapy-26.pdf) (2026) | AAPD | 5 | AI opened the full text |
| [Evidence-based clinical practice guideline for the pharmacologic management of acute dental pain in adolescents, adults, and older adults: A report from the American Dental Association Science and Research Institute, the University of Pittsburgh, and the University of Pennsylvania](https://doi.org/10.1016/j.adaj.2023.10.009) (2024) | ADA | 5 | AI opened the full text |
| [International Association of Dental Traumatology guidelines for the management of traumatic dental injuries: 1. Fractures and luxations](https://doi.org/10.1111/edt.12578) (2020) | IADT | 5 | AI read the summary |
| [Evidence-based clinical practice guideline on nonrestorative treatments for carious lesions: A report from the American Dental Association](https://doi.org/10.1016/j.adaj.2018.07.002) (2018) | ADA | 4 | AI read the summary |
| [International Association of Dental Traumatology guidelines for the management of traumatic dental injuries: 2. Avulsion of permanent teeth](https://doi.org/10.1111/edt.12573) (2020) | IADT | 4 | AI read the summary |
| [AAE and AAOMR Joint Position Statement: Use of Cone-Beam Computed Tomography in Endodontics 2025 Update](https://doi.org/10.1016/j.joen.2025.09.008) (2026) | AAE/AAOMR | 3 | AI read the summary |
| [Best Practices: Fluoride Therapy, The Reference Manual of Pediatric Dentistry](https://www.aapd.org/globalassets/media/policies_guidelines/bp_fluoridetherapy26.pdf) (2023) | AAPD | 3 | AI saw it only in search results |
| [Clinical Practice Guideline for the Management of Candidiasis: 2016 Update by the Infectious Diseases Society of America](https://doi.org/10.1093/cid/civ933) (2016) | IDSA | 3 | AI read the summary |
| [Evidence-based clinical practice guideline on restorative treatments for caries lesions: A report from the American Dental Association](https://doi.org/10.1016/j.adaj.2023.04.011) (2023) | ADA | 3 | AI read the summary |
| [Oral Anticoagulant and Antiplatelet Medications and Dental Procedures](https://www.ada.org/resources/ada-library/oral-health-topics/oral-anticoagulant-and-antiplatelet-medications-and-dental-procedures) | ADA | 3 | AI saw it only in search results |
| [Prevention and Management of Osteoradionecrosis in Patients With Head and Neck Cancer Treated With Radiation Therapy: ISOO-MASCC-ASCO Guideline](https://doi.org/10.1200/jco.23.02750) (2024) | ISOO-MASCC-ASCO | 3 | AI read the summary |
| [Prevention of Viridans Group Streptococcal Infective Endocarditis: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000000969) (2021) | AHA | 3 | AI read the summary |
| [2021 AHA/ACC/ASE/CHEST/SAEM/SCCT/SCMR Guideline for the Evaluation and Diagnosis of Chest Pain: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1161/cir.0000000000001029) (2021) | AHA/ACC/ASE/CHEST/SAEM/SCCT/SCMR | 2 | AI read the summary |
| [2022 American Society of Anesthesiologists Practice Guidelines for Management of the Difficult Airway](https://doi.org/10.1097/aln.0000000000004002) (2022) | ASA | 2 | AI read the summary |
| [AAE Position Statement on Vital Pulp Therapy](https://doi.org/10.1016/j.joen.2021.07.015) (2021) | AAE | 2 | AI saw it only in search results |
| [AO/AAP consensus on prevention and management of peri-implant diseases and conditions: Summary report](https://doi.org/10.1002/jper.25-0270) (2025) | AO/AAP (periodontology) | 2 | AI read the summary |
| [American Academy of Periodontology best evidence consensus statement on the use of biologics in clinical practice](https://doi.org/10.1002/jper.22-0361) (2022) | AAP (periodontology) | 2 | AI read the summary |
| [Antibiotic Prophylaxis Prior to Dental Procedures](https://www.ada.org/resources/ada-library/oral-health-topics/antibiotic-prophylaxis) | ADA | 2 | AI saw it only in search results |
| [Best Practices: Molar-Incisor Hypomineralization, The Reference Manual of Pediatric Dentistry](https://www.aapd.org/globalassets/media/policies_guidelines/bp_molarincisorhypomin26.pdf) (2024) | AAPD | 2 | AI opened the full text |
| [Best Practices: Restorative Dentistry, The Reference Manual of Pediatric Dentistry](https://www.aapd.org/globalassets/media/policies_guidelines/bp_restorativedent26.pdf) (2026) | AAPD | 2 | AI saw it only in search results |
| [Best Practices: Use of Nitrous Oxide for Pediatric Dental Patients](https://www.aapd.org/media/Policies_Guidelines/BP_UseofNitrous.pdf) | AAPD | 2 | AI saw it only in search results |
| [Clinical Consensus Statement: Ankyloglossia in Children](https://doi.org/10.1177/0194599820915457) (2020) | AAO-HNS | 2 | AI read the summary |
| [Dental Amalgam Fillings Recommendations - Graphics](https://www.fda.gov/medical-devices/dental-amalgam-fillings/dental-amalgam-fillings-recommendations-graphics) (2021) | FDA | 2 | AI saw it only in search results |
| [Efficacy of biologics for alveolar ridge preservation/reconstruction and implant site development: An American Academy of Periodontology best evidence systematic review](https://doi.org/10.1002/jper.22-0069) (2022) | AAP (periodontology) | 2 | AI read the summary |
| [Global guideline for the diagnosis and management of candidiasis: an initiative of the ECMM in cooperation with ISHAM and ASM](https://doi.org/10.1016/s1473-3099%2824%2900749-7) (2025) | ECMM/ISHAM/ASM | 2 | AI read the summary |
| [Guidelines for Monitoring and Management of Pediatric Patients Before, During, and After Sedation for Diagnostic and Therapeutic Procedures](https://doi.org/10.1542/peds.2019-1000) (2019) | AAP | 2 | AI read the summary |
| [Ingestible Fluoride Drug Products](https://www.fda.gov/news-events/public-health-focus/ingestible-fluoride-drug-products) (2025) | FDA | 2 | AI saw it only in search results |
| [International Association of Dental Traumatology guidelines for the management of traumatic dental injuries: 3. Injuries in the primary dentition](https://doi.org/10.1111/edt.12576) (2020) | IADT | 2 | AI read the summary |
| [Living evidence-informed guideline on the early detection of oral squamous cell carcinoma and potentially malignant disorders: Cytology adjuncts to determine the need for biopsy, Version 2026 1.0](https://doi.org/10.1016/j.adaj.2025.12.017) (2026) | ADA | 2 | AI read the summary |
| [Living evidence-informed guideline on the early detection of oral squamous cell carcinoma and potentially malignant disorders: Light-based adjuncts to determine the need for biopsy, Version 2026 1.0](https://doi.org/10.1016/j.adaj.2026.04.010) (2026) | ADA | 2 | AI read the summary |
| [Living evidence-informed guideline on the early detection of oral squamous cell carcinoma and potentially malignant disorders: Vital staining adjuncts to determine the need for biopsy, Version 2026 1.0](https://doi.org/10.1016/j.adaj.2026.01.014) (2026) | ADA | 2 | AI read the summary |
| [MASCC/ISOO clinical practice guidelines for the management of mucositis secondary to cancer therapy](https://doi.org/10.1002/cncr.33100) (2020) | MASCC/ISOO | 2 | AI opened the full text |
| [Management of chronic pain associated with temporomandibular disorders: a clinical practice guideline](https://doi.org/10.1136/bmj-2023-076227) (2023) | BMJ/MAGIC panel | 2 | AI read the summary |
| [Management of temporomandibular disorders: a rapid review of systematic reviews and guidelines](https://doi.org/10.1016/j.ijom.2021.11.009) (2022) | Rapid review | 2 | AI read the summary |
| [Medication-Related Osteonecrosis of the Jaw: MASCC/ISOO/ASCO Clinical Practice Guideline](https://doi.org/10.1200/jco.19.01186) (2019) | MASCC/ISOO/ASCO | 2 | AI read the summary |
| [Oral Health Policies and Recommendations: table of contents](https://www.aapd.org/research/oral-health-policies--recommendations/table-of-contents/) | AAPD | 2 | AI saw it only in search results |
| [Parameters of Care For Evaluation and Treatment of Individuals with Cleft Lip/Palate and/or Other Craniofacial Conditions](https://acpacares.org/wp-content/uploads/2025/02/2024-ACPA_ParametersOfCare_Final.pdf) (2024) | ACPA | 2 | AI opened the full text |
| [Policy on Management of the Frenulum in Pediatric Patients](https://www.aapd.org/media/Policies) (2026) | AAPD | 2 | AI saw it only in search results |
| [Recommendations for Pediatric Oral Health Assessment, Preventive Services, and Anticipatory Guidance/Counseling](https://www.aapd.org/assets/1/7/Periodicity-AAPDSchedule.pdf) | AAPD | 2 | AI saw it only in search results |
| [Recurrent aphthous stomatitis (RAS): guideline for differential diagnosis and management](https://doi.org/10.23804/ejpd.2022.23.01.14) (2022) | European review group | 2 | AI read the summary |
| [2. Diagnosis and Classification of Diabetes: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S27/173031/2-Diagnosis-and-Classification-of-Diabetes) (2027) | ADA | 1 | AI saw it only in search results |
| [2021 American College of Rheumatology/Vasculitis Foundation Guideline for the Management of Giant Cell Arteritis and Takayasu Arteritis](https://doi.org/10.1002/art.41774) (2021) | ACR and Vasculitis Foundation | 1 | AI opened the full text |
| [2026 AHA/ACC/ACS/ASNC/HRS/SCA/SCCT/SCMR/SVM Guideline for Perioperative Cardiovascular Management for Noncardiac Surgery: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1016/j.jacc.2026.06.017) (2026) | AHA/ACC and partners | 1 | AI read the summary |
| [AAOS Clinical Practice Guideline Summary Prevention of Total Hip and Knee Arthroplasty Periprosthetic Joint Infection in Patients Undergoing Dental Procedures](https://doi.org/10.5435/jaaos-d-25-00458) (2025) | AAOS | 1 | AI read the summary |
| [Association Between Daily Toothbrushing and Hospital-Acquired Pneumonia: A Systematic Review and Meta-Analysis](https://doi.org/10.1001/jamainternmed.2023.6638) (2024) | Systematic review | 1 | AI read the summary |
| [Best Practices: Antibiotic Prophylaxis](https://www.aapd.org/globalassets/media/policies_guidelines/bp_antibioticprophylaxis.pdf) | AAPD | 1 | AI saw it only in search results |
| [Bleeding Disorders Dental Program: Information for the Dentist](https://wv.bleeding.org/file_download/83ba7528-c021-44a3-92e0-6eee8789b238) | National Bleeding Disorders Foundation, West Virginia | 1 | AI saw it only in search results |
| [Canadian Airway Focus Group updated consensus-based recommendations for management of the difficult airway: part 2. Planning and implementing safe management of the patient with an anticipated difficult airway](https://doi.org/10.1007/s12630-021-02008-z) (2021) | Canadian Airway Focus Group | 1 | AI opened the full text |
| [Clear aligner orthodontic treatment: An international modified Delphi consensus study](https://doi.org/10.1016/j.ajodo.2025.07.012) (2025) | International Delphi panel | 1 | AI read the summary |
| [Clinical Practice Guideline: Adult Sinusitis Update](https://doi.org/10.1002/ohn.1344) (2025) | American Academy of Otolaryngology-Head and Neck Surgery | 1 | AI read the summary |
| [Diagnosis, treatment and monitoring of chronic nonbacterial osteomyelitis (CNO) and chronic recurrent multifocal osteomyelitis (CRMO) - Evidence, practice and consensus-based recommendations from the German pediatric rheumatology society (GKJR)](https://doi.org/10.1016/j.autrev.2026.104075) (2026) | German pediatric rheumatology society | 1 | AI read the summary |
| [Effectiveness of oral care for the prevention of non-ventilator hospital-acquired pneumonia (HAPPEN): a multicentre, stepped-wedge, cluster-randomised trial in Australia](https://doi.org/10.1016/S1473-3099%2826%2900235-5) (2026) | Cluster-randomized trial | 1 | AI read the summary |
| [European Guidelines (S3) on diagnosis and management of mucous membrane pemphigoid, initiated by the European Academy of Dermatology and Venereology - Part II](https://doi.org/10.1111/jdv.17395) (2021) | EADV | 1 | AI read the summary |
| [Evidence-based clinical practice guideline for the pharmacologic management of acute dental pain in children: A report from the American Dental Association Science and Research Institute, the University of Pittsburgh School of Dental Medicine, and the Center for Integrative Global Oral Health at the University of Pennsylvania](https://doi.org/10.1016/j.adaj.2023.06.014) (2023) | ADA | 1 | AI opened the full text |
| [Evidence-based clinical practice guideline for the use of pit-and-fissure sealants: A report of the American Dental Association and the American Academy of Pediatric Dentistry](https://doi.org/10.1016/j.adaj.2016.06.001) (2016) | ADA/AAPD | 1 | AI read the summary |
| [Expert consensus on early orthodontic treatment of class III malocclusion](https://doi.org/10.1038/s41368-025-00357-9) (2025) | Chinese expert panel | 1 | AI read the summary |
| [Expert consensus on orthodontic treatment of patients with periodontal disease](https://doi.org/10.1038/s41368-025-00356-w) (2025) | Chinese expert panel | 1 | AI read the summary |
| [Externally validated digital decision support tool for time-to-osteoradionecrosis risk-stratification using right-censored multi-institutional observational cohorts](https://doi.org/10.1016/j.radonc.2025.110890) (2025) | Validation study | 1 | AI read the summary |
| [Hypertension (High Blood Pressure)](https://www.ada.org/resources/ada-library/oral-health-topics/hypertension) | ADA | 1 | AI saw it only in search results |
| [Identification and Management of Ankyloglossia and Its Effect on Breastfeeding in Infants: Clinical Report](https://doi.org/10.1542/peds.2024-067605) (2024) | AAP | 1 | AI read the summary |
| [Independent Multicentre Validation of the 'Six-Point' Model for Malignant Transformation Risk in Oral Epithelial Dysplasia](https://doi.org/10.1111/odi.70173) (2026) | Validation study | 1 | AI read the summary |
| [JOURNAVX (suzetrigine) tablets prescribing information, revised July 2026](https://www.drugs.com/pro/journavx.html) (2026) | FDA label | 1 | AI saw it only in search results |
| [Living evidence-informed guideline on the early detection of oral squamous cell carcinoma and potentially malignant disorders: Salivary adjunct tests to determine the need for biopsy, Version 2026 1.0](https://doi.org/10.1016/j.adaj.2026.07.028) (2026) | ADA | 1 | AI read the summary |
| [MASCC/ISOO Clinical Practice Statement: imaging and clinical laboratory tests in the diagnosis and management of medication-related osteonecrosis of the jaw](https://doi.org/10.1007/s00520-025-09809-8) (2025) | MASCC/ISOO | 1 | AI read the summary |
| [Multi-Centre External Validation of a Nomogram for 10-Year Periodontal Tooth Loss Prediction](https://doi.org/10.1111/jcpe.14143) (2025) | Validation study | 1 | AI read the summary |
| [Multi-institutional Normal Tissue Complication Probability (NTCP) Prediction Model for Mandibular Osteoradionecrosis: Results from the PREDMORN Study](https://doi.org/10.1016/j.ijrobp.2025.12.044) (2026) | PREDMORN Consortium | 1 | AI read the summary |
| [Official American Thoracic Society/Infectious Diseases Society of America/Centers for Disease Control and Prevention Clinical Practice Guidelines: Diagnosis of Tuberculosis in Adults and Children](https://doi.org/10.1093/cid/ciw694) (2017) | ATS/IDSA/CDC | 1 | AI read the summary |
| [Oral Cancer: Screening (Final Recommendation Statement)](https://www.uspreventiveservicestaskforce.org/uspstf/index.php/recommendation/oral-cancer-screening) (2013) | USPSTF | 1 | AI saw it only in search results |
| [Perioperative Neurological Evaluation and Management to Lower the Risk of Acute Stroke in Patients Undergoing Noncardiac, Nonneurological Surgery: A Scientific Statement From the American Heart Association/American Stroke Association](https://doi.org/10.1161/cir.0000000000000968) (2021) | AHA/ASA (stroke) | 1 | AI read the summary |
| [Platelet Transfusion: 2025 AABB and ICTMG International Clinical Practice Guidelines](https://doi.org/10.1001/jama.2025.7529) (2025) | AABB/ICTMG | 1 | AI read the summary |
| [Prediction of intensive care unit admission using machine learning in patients with odontogenic infection](https://doi.org/10.5125/jkaoms.2024.50.4.216) (2024) | Model study | 1 | AI read the summary |
| [Predictive factors in difficult postoperative airway management of severe odontogenic deep neck infection](https://doi.org/10.1007/s10266-024-01041-w) (2025) | Cohort study | 1 | AI read the summary |
| [Prevention of Infective Endocarditis (AHA guideline)](https://www.ahajournals.org/doi/pdf/10.1161/circulationaha.106.183095) (2007) | AHA | 1 | AI saw it only in search results |
| [Prioritization for elective dental treatment under general anesthesia](https://pubmed.ncbi.nlm.nih.gov/17484795/) (2007) | J Can Dent Assoc | 1 | AI read the summary |
| [Recognizing and Responding to Medical Neglect: Clinical Report](https://doi.org/10.1542/peds.2026-079368) (2026) | AAP | 1 | AI read the summary |
| [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021) | CDC | 1 | AI opened the full text |
| [Sleep-disordered breathing and orthodontics: An American Association of Orthodontists white paper update](https://doi.org/10.1016/j.ajodo.2026.01.014) (2026) | AAO | 1 | AI read the summary |
| [Surgical Infection Society Guidelines for Antibiotic Use in Patients with Traumatic Facial Fractures](https://doi.org/10.1089/sur.2020.107) (2021) | Surgical Infection Society | 1 | AI read the summary |
| [Suzetrigine (JOURNAVX) Criteria for Use](https://www.va.gov/formularyadvisor/DOC_PDF/CFU_Suzetrigine_JOURNAVX_Criteria_June_2026.pdf) (2026) | VA | 1 | AI saw it only in search results |
| [The Management of Myogenous Temporomandibular Disorders with Botulinum Toxin: A Narrative Review and Management Recommendations](https://doi.org/10.1007/s11916-025-01463-3) (2026) | Narrative review | 1 | AI read the summary |
| [The Third American Society of Regional Anesthesia and Pain Medicine Practice Advisory on Local Anesthetic Systemic Toxicity: Executive Summary 2017](https://doi.org/10.1097/aap.0000000000000720) (2018) | ASRA | 1 | AI read the summary |
| [The evaluation of suspected child physical abuse](https://doi.org/10.1542/peds.2015-0356) (2015) | AAP | 1 | AI read the summary |
| [Vascular Liver Disorders, Portal Vein Thrombosis, and Procedural Bleeding in Patients With Liver Disease: 2020 Practice Guidance by the American Association for the Study of Liver Diseases](https://doi.org/10.1002/hep.31646) (2021) | AASLD | 1 | AI saw it only in search results |
| [White spot lesions in orthodontics: consensus statements for prevention and management](https://doi.org/10.2319/062523-440.1) (2023) | Orthodontic task force | 1 | AI read the summary |

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Test for local anesthetic allergy after a bad reaction at the dentist? ([Allergy and immunology](allergy-and-immunology.md))
- Use mouth cooling, light therapy or mouth care alone to prevent severe mouth sores? ([Oncology](oncology.md))
- Clip a tongue-tie in a breastfed newborn with painful or poor feeding? ([Pediatrics and newborn care](pediatrics-and-newborn-care.md))
