# Public health, travel and occupational medicine

[← Geriatrics and palliative care](geriatrics-and-palliative-care.md) · [All specialties](README.md) · [Toxicology and poisoning →](toxicology-and-poisoning.md)

[Studies, code and data for this specialty](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/landscape/specialties/public-health-travel-and-occupational-medicine.md)

**316 decisions across 85 clinical problems.** Open a problem to see its decisions, in order of care.

■ AI acts, a clinician checks samples: 0 · ● AI recommends, the clinician decides: 178 · ▲ AI informs, the clinician decides: 138

AI might help with 280 of these. The other 36 rest on human judgment.

> **Research only. No clinician has reviewed it. Never use it for patient care.** AI wrote it. Each decision says how far it has been checked.

<details>
<summary><b>Adult vaccination</b> (4)</summary>

**Give a COVID-19 vaccine during this pregnancy?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaccinate now / Vaccinate later in pregnancy / No vaccine, with a plan for early treatment if infected
- *It depends on:* weeks of pregnancy, last dose or infection, high-risk conditions, past vaccine reaction, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: COVID-19 vaccination in pregnancy; SMFM: COVID-19 vaccination in pregnancy
- *Documents:* [Changes to CDC Vaccine Recommendations in 2025 and 2026](https://www.everycrsreport.com/files/2026-12-11_IN12684_d36d9b7b3d570de4f1810db6126a6b93fa773bc3.html) (2026)
- <sub>`public-002`, checked by an AI acting as a specialist</sub>

**Give live vaccines before starting immune-suppressing treatment, or start treatment now?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaccinate and delay treatment / Start treatment without the live vaccine / Non-live vaccines first, then treatment
- *It depends on:* urgency of treatment, planned drug, chickenpox and measles immunity, travel or outbreak exposure, current steroid use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: vaccination of the immunocompromised host; ACR (rheumatology): vaccination in rheumatic disease
- *Documents:* [IDSA Vaccination of the Immunocompromised Host Guideline Summary](https://www.guidelinecentral.com/guideline/21965/) (2013); [2022 American College of Rheumatology Guideline for Vaccinations in Patients With Rheumatic…](https://doi.org/10.1002/art.42386) (2023)
- <sub>`public-001`, checked by an AI acting as a specialist</sub>

**Give pregnancy vaccines together at one visit, or space them out?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* All due vaccines together / Space them over visits / Leave out RSV vaccine and plan baby antibody
- *It depends on:* weeks of pregnancy, flu and RSV season, past doses this pregnancy, past reaction, preterm birth or blood pressure risk, chance of return
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: maternal immunization
- <sub>`public-070`, checked by an AI acting as a specialist</sub>

**Accept a new health worker's record of measles and chickenpox immunity, or test?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Accept written doses / Vaccinate now without testing / Check antibody first / Work away from high-risk patients until settled
- *It depends on:* written doses and dates, laboratory proof, birth year, pregnancy or immune suppression, patient area, start date
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: immunization of health care personnel
- <sub>`public-071`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Altitude illness</b> (6)</summary>

**Advise a person with heart or lung disease against sleeping at high altitude?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Go with slow ascent and a drug plan / Tests or altitude simulation first / Go with oxygen / Choose a lower destination
- *It depends on:* planned altitude, resting and walking oxygen level, lung artery pressure, recent heart event, sickle cell disease, oxygen supply and rescue
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: high-altitude travel; WMS: acute altitude illness
- *Documents:* [Wilderness Medical Society Clinical Practice Guidelines for the Prevention, Diagnosis, and…](https://doi.org/10.1016/j.wem.2023.05.013) (2024)
- <sub>`public-072`, checked by an AI acting as a specialist</sub>

**Give a preventive drug to a climber who has had lung swelling at altitude?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Slow ascent only / Slow ascent plus nifedipine / Slow ascent plus tadalafil when nifedipine is unsuitable / Advise against the climb
- *It depends on:* altitude and speed of past episode, planned ascent rate, blood pressure, asthma, heart or lung vessel disease, current drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* WMS: acute altitude illness
- *Documents:* [Wilderness Medical Society Clinical Practice Guidelines for the Prevention, Diagnosis, and…](https://doi.org/10.1016/j.wem.2023.05.013) (2024)
- <sub>`public-073`, checked by an AI acting as a specialist</sub>

**Prescribe acetazolamide before this ascent?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Slow ascent only / Acetazolamide / Dexamethasone if unable to take it
- *It depends on:* sleeping altitude, speed of climb, past altitude illness, sulfa reaction, pregnancy, kidney disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* WMS: acute altitude illness; CDC: high-altitude travel
- *Documents:* [Wilderness Medical Society Clinical Practice Guidelines for the Prevention, Diagnosis, and…](https://doi.org/10.1016/j.wem.2023.05.013) (2024)
- <sub>`public-003`, checked by an AI acting as a specialist</sub>

**Treat a fussy, off-food toddler at altitude as altitude sickness, or look for another cause?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Descend and recheck / Rest at the same height with close watch / Medical care today for another illness
- *It depends on:* age, hours since ascent, fever, breathing rate and oxygen level, vomiting, sleepiness, heart defect or recent cold
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: high-altitude travel; WMS: acute altitude illness
- *Documents:* [Wilderness Medical Society Clinical Practice Guidelines for the Prevention, Diagnosis, and…](https://doi.org/10.1016/j.wem.2023.05.013) (2024)
- <sub>`public-074`, checked by an AI acting as a specialist</sub>

**Descend now, or treat at altitude and watch?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Descend now with treatment / Oxygen or pressure chamber until descent is possible / Rest and stop climbing
- *It depends on:* confusion or unsteady walk, breathlessness at rest, oxygen level, oxygen supply, weather and rescue access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* WMS: acute altitude illness
- *Documents:* [Wilderness Medical Society Clinical Practice Guidelines for the Prevention, Diagnosis, and…](https://doi.org/10.1016/j.wem.2023.05.013) (2024)
- <sub>`public-004`, checked by an AI acting as a specialist</sub>

**Let a climber go up again after altitude illness has settled?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Go up slowly with a preventive drug / Stay at the lower camp and review / End the climb
- *It depends on:* which illness, days without symptoms or drugs, oxygen level at rest and exertion, planned pace, oxygen and rescue, group pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* WMS: acute altitude illness
- *Documents:* [Wilderness Medical Society Clinical Practice Guidelines for the Prevention, Diagnosis, and…](https://doi.org/10.1016/j.wem.2023.05.013) (2024)
- <sub>`public-075`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Animal-borne infection at work</b> (1)</summary>

**Start doxycycline for suspected Q fever in a farm or slaughter worker before blood tests return?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Doxycycline now with paired blood samples / Sample first because mild and the exposure is doubtful / Specialist-led treatment for pregnancy or valve disease
- *It depends on:* animal births or slaughter contact, days of fever, pneumonia or raised liver enzymes, heart valve or vessel graft disease, pregnancy, coworkers ill
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Q fever
- <sub>`public-269`, draft</sub>

</details>

<details>
<summary><b>Asbestos exposure and disease</b> (4)</summary>

**Arrange medical tests after a family disturbs old insulation in a home renovation?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* No tests, stop work and have the material sampled / Record exposure and review if symptoms / Baseline exam for long or repeated exposure
- *It depends on:* hours and dust level, material sampled or not, repeated or one-time work, work clothes brought home, children present, symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* EPA: asbestos in the home; ATSDR: asbestos
- <sub>`public-076`, checked by an AI acting as a specialist</sub>

**Offer yearly low-dose CT to an asbestos-exposed worker who falls outside the smoking rules?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No screening CT / Yearly low-dose CT after a shared talk / Enroll in a former-worker screening program
- *It depends on:* age, pack-years and quit date, asbestos dose, scarring or plaques, fitness for lung surgery, worker program access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* USPSTF: lung cancer screening
- *Documents:* [Screening for Lung Cancer: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2021.1117) (2021)
- <sub>`public-077`, checked by an AI acting as a specialist</sub>

**Call lung scarring in a former asbestos worker asbestosis, or look for another cause?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Diagnose asbestosis from exposure and CT / Review by an interstitial lung disease team with blood tests / Lung biopsy
- *It depends on:* dose and years since exposure, CT pattern, plaques, joint or autoimmune signs, lung-damaging drugs, lung function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: nonmalignant asbestos disease; ATS: idiopathic pulmonary fibrosis
- *Documents:* [Idiopathic Pulmonary Fibrosis (an Update) and Progressive Pulmonary Fibrosis in Adults: An…](https://doi.org/10.1164/rccm.202202-0399st) (2022)
- <sub>`public-078`, checked by an AI acting as a specialist</sub>

**Refer pleural plaques seen on a scan, or reassure and record the exposure?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reassure and record the exposure / Breathing tests and planned review / Refer for new fluid, pain or spreading thickening
- *It depends on:* years since first exposure, breathlessness, spread of thickening or fluid, chest pain or weight loss, lung function, smoking
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: nonmalignant asbestos disease
- <sub>`public-079`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Beryllium disease</b> (2)</summary>

**Refer a worker with one abnormal beryllium blood test for lung evaluation?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat the blood test / Refer to a specialist center for bronchoscopy / Continue routine surveillance
- *It depends on:* number of abnormal and borderline tests, split-sample result, breathlessness or cough, lung function, chest imaging, exposure level
- *AI:* ● recommends. Today: early research
- *Guidance to check:* OSHA: beryllium standard; ATS: beryllium sensitization and chronic beryllium disease
- <sub>`public-058`, checked by an AI acting as a specialist</sub>

**Remove a beryllium-sensitized worker with normal lungs from exposure?**

- *When:* Monitor · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Stay with closer checks and tighter controls / Move to work below the action level / Stop all beryllium work
- *It depends on:* confirmed sensitization, air levels at the job, lung function trend, CT findings, wage protection period, worker preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* OSHA: beryllium standard; ATS: beryllium sensitization and chronic beryllium disease
- <sub>`public-059`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Biologic and nuclear threats</b> (4)</summary>

**Give potassium iodide after a nuclear reactor release?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give now / Shelter or evacuate without it / Give to children and pregnant people only
- *It depends on:* age, pregnancy or breastfeeding, projected thyroid dose, time to plume arrival, thyroid disease, iodine allergy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: potassium iodide in radiation emergencies; CDC: radiation emergencies
- <sub>`public-006`, checked by an AI acting as a specialist</sub>

**Start anthrax antibiotics for people near a suspicious powder?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start and stop if tests are negative / Hold pending rapid tests / Full course plus vaccine
- *It depends on:* credible threat, field test result, distance and airflow, time since exposure, pregnancy, symptoms
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: anthrax post-exposure prophylaxis
- *Documents:* [CDC Guidelines for the Prevention and Treatment of Anthrax, 2023](https://doi.org/10.15585/mmwr.rr7206a1) (2023)
- <sub>`public-005`, checked by an AI acting as a specialist</sub>

**Vaccinate close contacts of a suspected smallpox case before laboratory proof?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Isolate, trace and wait for urgent reference tests / Nonreplicating vaccine for close contacts now / Replicating vaccine for the highest exposures / Extend to contacts of contacts
- *It depends on:* rash pattern and fever before it, credible threat, type and days since contact, eczema or weak immunity, pregnancy, heart disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: smallpox vaccination; FDA: ACAM2000 label
- <sub>`public-264`, draft</sub>

**Add antitoxin to antibiotics for suspected inhaled anthrax before blood cultures return?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Combined antibiotics plus antitoxin now / Combined antibiotics now with antitoxin if proven or worsening / Treat usual pneumonia because exposure is unlikely
- *It depends on:* known release or hide and wool work, widened chest center or chest fluid on CT, shock, signs of meningitis, blood culture and gene test status, antitoxin supply
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: anthrax prevention and treatment
- *Documents:* [CDC Guidelines for the Prevention and Treatment of Anthrax, 2023](https://doi.org/10.15585/mmwr.rr7206a1) (2023)
- <sub>`public-265`, draft</sub>

</details>

<details>
<summary><b>Bird flu exposure</b> (3)</summary>

**Give flu antivirals to a worker exposed to infected birds or cattle?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Preventive antiviral / Monitor symptoms only / Test, isolate and treat because ill
- *It depends on:* protective gear used, type of contact, days since exposure, symptoms, high-risk conditions
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: novel influenza A exposure
- *Documents:* [Interim Guidance on Influenza Antiviral Post-exposure Prophylaxis of Persons Exposed to Birds…](https://cdc.gov/bird-flu/hcp/clinicians-evaluating-patients/interim-guidance-post-exposure.html)
- <sub>`public-008`, checked by an AI acting as a specialist</sub>

**Offer bird flu vaccine to farm, culling or laboratory workers before it spreads between people?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Seasonal flu vaccine and protective gear only / Offer to the highest-exposure workers / Offer to all animal and laboratory workers at risk
- *It depends on:* licensed and stocked vaccine, virus match, animal outbreaks nearby, frequency and type of contact, protective gear used, past vaccine reaction
- *AI:* ● recommends. Today: early research
- *Guidance to check:* PHAC: avian influenza vaccination
- <sub>`public-271`, draft</sub>

**Test a well worker after unprotected contact with infected birds or cattle?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Offer testing and preventive antiviral / Daily symptom checks only / Test only if symptoms start
- *It depends on:* splash to the face, protective gear failure, days since contact, preventive drug taken, other ill workers, fear of lost pay
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: avian influenza in exposed workers
- *Documents:* [Protecting farm workers from bird flu (spotlight page)](https://www.cdc.gov/bird-flu/spotlights/protect-farm-workers-bird-flu.html)
- <sub>`public-080`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Blood exposure at work</b> (5)</summary>

**Give hepatitis B immune globulin to an exposed health worker?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No treatment, immune / Test antibody first, then decide / Vaccine dose alone / Immune globulin with vaccine, or repeated for a non-responder
- *It depends on:* vaccine series done, antibody level after vaccine, source surface antigen result, hours since exposure, known non-responder, wound type
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: hepatitis B in health care personnel
- <sub>`public-010`, checked by an AI acting as a specialist</sub>

**Start HIV preventive drugs after this needlestick or splash?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start now / No drugs / Start and stop if the source tests negative
- *It depends on:* source HIV status and viral load, hours since exposure, device and depth, fluid type, prevention drugs already taken
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: occupational HIV exposure
- *Documents:* [2025 US Public Health Service Guidelines for the Management of Occupational Exposures to Human…](https://stacks.cdc.gov/view/cdc/258795) (2025)
- <sub>`public-009`, checked by an AI acting as a specialist</sub>

**Test the source patient's blood for HIV when they refuse or can't consent?**

- *When:* Choose tests · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Treat as unknown source and don't test / Ask the legal surrogate / Test stored blood where the law allows
- *It depends on:* state law on testing after exposure, stored sample, surrogate available, exposure severity, patient's risk factors, time since exposure
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CDC: occupational HIV exposure
- *Documents:* [2025 US Public Health Service Guidelines for the Management of Occupational Exposures to Human…](https://stacks.cdc.gov/view/cdc/258795) (2025)
- <sub>`public-081`, checked by an AI acting as a specialist</sub>

**Limit the operations of a surgeon living with hepatitis B, hepatitis C or HIV?**

- *When:* Monitor · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Practice without limits with viral load checks / Expert panel sets limits / Stop high-risk procedures until the virus is suppressed
- *It depends on:* virus and viral load, type of procedures, treatment adherence, past injuries, expert panel advice, state rules
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SHEA: health care personnel with bloodborne pathogens; CDC: hepatitis B infected health care providers
- <sub>`public-082`, checked by an AI acting as a specialist</sub>

**Keep testing a stuck worker for hepatitis C, or stop once the source result is known?**

- *When:* Hand over and follow up · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Stop after a negative source virus test / Early virus test and later antibody test / Refer for treatment because the worker is positive
- *It depends on:* source virus test, source's recent injection drug use, worker's baseline test, days since exposure, weak immunity, symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: hepatitis C exposure in health care personnel
- *Documents:* [Testing and Clinical Management of Health Care Personnel Potentially Exposed to Hepatitis C…](https://doi.org/10.15585/mmwr.rr6906a1) (2020)
- <sub>`public-083`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cancer clusters</b> (1)</summary>

**Investigate a reported cancer cluster further, or close the inquiry?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Close with a written explanation / Calculate a standardized incidence ratio / Launch an environmental and epidemiologic study
- *It depends on:* cancer types, observed versus expected count, shared exposure, latency, study area and population, community concern
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: unusual patterns of cancer; ATSDR: unusual patterns of cancer
- <sub>`public-060`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Care for work injuries</b> (2)</summary>

**Treat this work injury on site, at an occupational clinic or in the emergency department?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* First aid on site with a next-day check / Occupational clinic today / Emergency department / Call 911
- *It depends on:* body part and function, bleeding or deformity, head strike, chemical involved, tetanus status, distance to care
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOEM: occupational injury care; OSHA: medical services and first aid
- <sub>`public-311`, draft</sub>

**Which injured workers should the nurse case manager call first?**

- *When:* Risk and prognosis · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Call this week and plan return / Call in two weeks / Routine letters only
- *It depends on:* risk questionnaire score, days off so far, pain level, fears about work, modified duty offered, past long absence
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACOEM: risk of extended work absence
- *Documents:* [Predicting Return to Work in a Heterogeneous Sample of Recently Injured Workers Using the…](https://doi.org/10.1007/s10926-018-9784-8) (2019)
- <sub>`public-312`, draft</sub>

</details>

<details>
<summary><b>Childhood vaccination</b> (6)</summary>

**Accept a parent's request to delay or space out vaccines?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Explain and give all due vaccines today / Give the highest-risk ones today with a booked visit / Agree on a return date after more talk
- *It depends on:* age and doses due, parent's exact worry, local outbreak, chance of return, daycare, newborn or weak-immunity household member
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: vaccine hesitancy
- <sub>`public-084`, checked by an AI acting as a specialist</sub>

**Give a COVID-19 vaccine this season to a child over 2 with no risk condition?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No dose this season / One dose after a shared discussion with the family
- *It depends on:* age, product licensed for this age and risk, earlier doses, high-risk household member, past heart inflammation, parental wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: COVID-19 vaccines in children; FDA: COVID-19 vaccine labels
- *Documents:* [Changes to CDC Vaccine Recommendations in 2025 and 2026](https://www.everycrsreport.com/files/2026-12-11_IN12684_d36d9b7b3d570de4f1810db6126a6b93fa773bc3.html) (2026); [Recommended Childhood and Adolescent Immunization Schedule: United States, 2026: Policy…](https://doi.org/10.1542/peds.2025-075754) (2026)
- <sub>`public-013`, checked by an AI acting as a specialist</sub>

**Give two-month vaccines on time to a preterm baby still in hospital?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* All due vaccines on time with heart and breathing monitoring / Spread them over a few days / Wait briefly until stable
- *It depends on:* days since birth, weight, pauses in breathing, breathing support, recent steroids or illness, discharge date
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: immunization of preterm infants; CDC: general best practices for immunization
- <sub>`public-085`, checked by an AI acting as a specialist</sub>

**Start HPV vaccine at age 9, or wait until 11 or 12?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start at 9 or 10 / Give with other vaccines at 11 or 12
- *It depends on:* age, immune suppression, past sexual abuse, visit already booked, parent views, clinic completion rate
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: HPV vaccination; ACS: HPV vaccination
- <sub>`public-086`, checked by an AI acting as a specialist</sub>

**Tighten nonmedical school vaccine exemptions when coverage falls?**

- *When:* Prevent and screen · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Keep the rule and add school clinics / Require counseling before an exemption / End nonmedical exemptions / Exclude the unvaccinated only in outbreaks
- *It depends on:* vaccination rate by school, measles cases nearby, state law, reasons for exemption, clinic access, legal challenge risk
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: nonmedical exemptions from school immunization
- *Documents:* [Medical vs Nonmedical Immunization Exemptions for Child Care and School Attendance: Policy…](https://doi.org/10.1542/peds.2025-072714) (2025)
- <sub>`public-087`, checked by an AI acting as a specialist</sub>

**Which vaccine schedule to follow for a child when AAP and CDC lists differ?**

- *When:* Prevent and screen · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* AAP schedule / State or provincial schedule / CDC schedule in force / Shared talk for each disputed vaccine
- *It depends on:* state or province rules, current court status, insurance and free vaccine program cover, child's risk, standing orders, parent wishes
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* AAP: childhood immunization schedule; CDC: childhood immunization schedule
- *Documents:* [Changes to CDC Vaccine Recommendations in 2025 and 2026](https://www.everycrsreport.com/files/2026-12-11_IN12684_d36d9b7b3d570de4f1810db6126a6b93fa773bc3.html) (2026); [Recommended Childhood and Adolescent Immunization Schedule: United States, 2026: Policy…](https://doi.org/10.1542/peds.2025-075754) (2026)
- <sub>`public-088`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Clots on long flights</b> (2)</summary>

**Which clot prevention for a long flight in a person at raised risk?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Walking and calf exercises only / Fitted below-knee stockings / Single preventive heparin injection / Continue the current anticoagulant
- *It depends on:* past clot, recent surgery or injury, active cancer, pregnancy or estrogen use, flight hours, bleeding risk and kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASH: clot prevention in long-distance travelers
- *Documents:* [CDC Yellow Book: Air Travel](https://www.cdc.gov/yellow-book/hcp/travel-air-sea/air-travel.html) (2026)
- <sub>`public-089`, checked by an AI acting as a specialist</sub>

**Let a patient take a long flight in the first weeks after a leg or lung clot?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Fly on established anticoagulant treatment / Wait some weeks and review / Fly with oxygen or a medical escort
- *It depends on:* days on anticoagulant, oxygen level at rest and walking, heart strain, bleeding, flight length, reason for travel
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AsMA: medical guidelines for airline travel
- <sub>`public-090`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Confined space and gas emergencies</b> (2)</summary>

**Let workers back in after a gas alarm sounded?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Re-enter after clear readings / Stay out and ventilate / Enter with supplied air for repair only / Call the hazardous materials team
- *It depends on:* gas and level now, readings at several spots, source found and fixed, ventilation running, symptoms in anyone, monitor recently checked
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* OSHA: confined spaces; NIOSH: gas hazards
- <sub>`public-321`, draft</sub>

**Send home or admit a worker revived after low oxygen or fumes in a confined space?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with a companion and early review / Observe with heart monitoring / Admit with poison center advice
- *It depends on:* minutes unconscious, gas or solvent found, confusion now, ECG and troponin, oxygen level, late lung harm possible
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATSDR: medical management of chemical exposures
- <sub>`public-092`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Contacts under monitoring</b> (1)</summary>

**What to do when a contact in daily symptom monitoring stops answering?**

- *When:* Monitor · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Text again today / Phone another household member / Visit or ask local partners / Issue a legal order
- *It depends on:* disease and days since exposure, last symptom report, lives with someone at high risk, phone or language problem, travel plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: contact tracing and monitoring
- <sub>`public-282`, draft</sub>

</details>

<details>
<summary><b>Cruise ship illness</b> (1)</summary>

**How long should a passenger with vomiting or diarrhea stay in the cabin?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stay until a set time after symptoms stop / Extend during an outbreak / Transfer ashore / Release now
- *It depends on:* time since last symptoms, food worker or passenger, others ill on board, shares a cabin, test result, needs care ashore
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Vessel Sanitation Program
- <sub>`public-309`, draft</sub>

</details>

<details>
<summary><b>Dengue prevention</b> (1)</summary>

**Seek a dengue vaccine abroad for a person moving to a high-dengue area?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No vaccine, strict bite prevention / Two-dose vaccine licensed at the destination / Specialist advice first when past infection is unknown
- *It depends on:* laboratory proof of past dengue, age, length of stay, local transmission, immune suppression or pregnancy, risk of a second infection, vaccine licensed there
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: dengue vaccination
- *Documents:* [CDC Yellow Book: Long-Term Travelers and Expatriates](https://www.cdc.gov/yellow-book/hcp/travel-for-work-other/long-term-travelers-and-expatriates.html) (2026)
- <sub>`public-093`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Disaster response</b> (1)</summary>

**Stand down the emergency response now, scale it back or keep it running?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stand down / Scale back with triggers to restart / Keep running and review in days
- *It depends on:* new cases or injuries each day, hospitals coping, staff fatigue, unmet needs, forecast of a second wave or storm, money and supplies
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* FEMA: incident command and demobilization; CDC: emergency preparedness
- <sub>`public-305`, draft</sub>

</details>

<details>
<summary><b>Disaster shelters</b> (1)</summary>

**General shelter, medical shelter or hospital for an evacuee with health needs?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* General shelter with nurse checks / Medical needs shelter / Hospital / Shelter plus home care visits
- *It depends on:* needs oxygen or power, can move and wash alone, caregiver with them, dialysis due, infection, medicines in hand
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPR: medical needs in shelters; American Red Cross: shelter health services
- <sub>`public-304`, draft</sub>

</details>

<details>
<summary><b>Disease reports to public health</b> (3)</summary>

**Which new disease reports should the public health nurse call first this morning?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Call now / Call today / Letter or text with a questionnaire / Record only
- *It depends on:* disease and how it spreads, days since symptoms began, job with food or patients, preventive window closing, linked cases, missing details
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: notifiable disease surveillance; CSTE: case investigation
- <sub>`public-279`, draft</sub>

**Wake the on-call epidemiologist tonight for this report, or leave it until morning?**

- *When:* Triage · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Phone now / Arrange tests and call at start of day / File through routine reporting
- *It depends on:* disease suspected, how sure the clinic is, others exposed tonight, treatment or vaccine window, possible deliberate release, patient isolated already
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CSTE: immediately notifiable conditions; CDC: notifiable disease surveillance
- <sub>`public-280`, draft</sub>

**What next when a person with a reportable infection cannot be reached?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Try the clinic or pharmacy record / Visit the home / Send a letter and close after a set time / Ask another health department to trace
- *It depends on:* disease and contacts at risk, treatment confirmed by the clinic, calls and texts tried, home address, safety at home, language
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: case investigation and contact tracing
- <sub>`public-281`, draft</sub>

</details>

<details>
<summary><b>Drinking water safety</b> (3)</summary>

**Issue a boil-water notice after a pressure loss or a positive coliform test?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Issue a boil notice now / Resample and flush first / Issue a do-not-drink or do-not-use order
- *It depends on:* E. coli or coliform result, extent and length of pressure loss, disinfectant level, repeat samples, chemical or fuel entry, hospitals and dialysis units served
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EPA: drinking water public notification; CDC: drinking water advisories
- <sub>`public-061`, checked by an AI acting as a specialist</sub>

**Close a beach or lake for high germ counts or an algae bloom?**

- *When:* Prevent and screen · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Post a warning and resample / Close now until tests are clean / Close one area and keep the rest open
- *It depends on:* bacteria count, visible scum or toxin result, sewage spill or heavy rain, ill swimmers or dogs, children's event planned, hours until the next result
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* EPA: recreational water quality criteria; CDC: harmful algal blooms
- <sub>`public-275`, draft</sub>

**Lift a boil-water notice now, or wait for more clean samples?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Lift for the whole area with flushing advice / Wait for another clean set / Lift by zone as results clear
- *It depends on:* clean samples in a row, pressure and disinfectant level restored, cause found and fixed, hospitals and dialysis units served, state rule, area affected
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EPA: drinking water public notification; CDC: drinking water advisories
- <sub>`public-273`, draft</sub>

</details>

<details>
<summary><b>Drug overdose cluster</b> (5)</summary>

**Which patients to reach first when a pain or addiction clinic suddenly closes?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Call the highest-risk patients and arrange bridging prescriptions / Send all patients a referral list / Direct patients to emergency rooms with naloxone
- *It depends on:* daily opioid dose, methadone or buprenorphine patients, benzodiazepine use, days of drug left, pregnancy, suicide or overdose history
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: opioid rapid response; HHS: opioid tapering
- <sub>`public-094`, checked by an AI acting as a specialist</sub>

**Send drug and blood samples for wider testing when naloxone isn't waking people?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Send samples and notify public health while caring as usual / Treat and wait for routine toxicology / Ask the poison center which tests to add
- *It depends on:* slow pulse or low pressure, naloxone doses given, number affected, leftover drug sample, new sedative reported nearby, laboratory access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: medetomidine and illegal opioids
- *Documents:* [Overdoses Involving Medetomidine Mixed with Opioids - Chicago, Illinois, May 2024](https://doi.org/10.15585/mmwr.mm7415a1) (2025)
- <sub>`public-095`, checked by an AI acting as a specialist</sub>

**Send an outreach team to a person's home soon after an overdose they survived?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home visit with naloxone and a treatment offer / Phone or text contact first / Supplies and treatment link before leaving care only
- *It depends on:* overdoses in the past year, recent jail release or treatment stop, uses alone, housing and contact details, consent and privacy law, others at home
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: evidence-based overdose prevention
- <sub>`public-263`, draft</sub>

**Send a public alert when overdose calls suddenly rise?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Alert drug users, outreach teams and hospitals now / Alert responders and hospitals only / Confirm data for a set number of hours first
- *It depends on:* calls above the usual count, deaths, shared area or product, naloxone response, test results, risk of drawing buyers to the product
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: overdose data and response
- <sub>`public-096`, checked by an AI acting as a specialist</sub>

**Which supplies to put where when overdoses concentrate in one area?**

- *When:* Choose treatment · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Naloxone in public places and hot spots / Add drug test strips / Add a syringe services site or van / Move staff to link people to treatment
- *It depends on:* overdose map, smoked or injected use, state law on test strips and syringes, public places at night, existing services, HIV or hepatitis spread
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: evidence-based overdose prevention; CDC: syringe services programs
- <sub>`public-097`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Dust lung disease</b> (8)</summary>

**Call in the whole workshop for testing after one worker has silicosis?**

- *When:* Choose tests · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Test coworkers with symptoms only / Offer exams to all current and former workers / Add a report to health and safety agencies
- *It depends on:* dry cutting, artificial stone use, years of exposure of coworkers, former workers, air readings, fear of job loss
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDPH: silicosis in countertop workers; NIOSH: engineered stone silicosis
- *Documents:* [Active Surveillance of Engineered Stone Workers Facilitates Early Identification of Silicosis](https://stacks.cdc.gov/view/cdc/159408/cdc_159408_DS1.pdf)
- <sub>`public-098`, checked by an AI acting as a specialist</sub>

**Order a chest CT when a stone cutter's X-ray looks normal?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Low-dose CT now / Certified X-ray reading and breathing tests at the set interval / CT plus referral to a dust disease clinic
- *It depends on:* years cutting engineered stone, dry cutting, breathlessness, lung function trend, coworker cases, X-ray reading quality, state silica rule
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDPH: silicosis in countertop workers; OSHA: respirable crystalline silica
- *Documents:* [Guidance for California Clinicians Performing Silicosis Medical Surveillance Exams Per…](https://www.cdph.ca.gov/Programs/CCDPHP/DEODC/OHB/Pages/siliclinicianguid.aspx); [Silicosis in Countertop Fabrication Workers: What Providers Need to Know](https://www.cdph.ca.gov/Programs/CCDPHP/DEODC/OHB/CDPH%20Document%20Library/SilicosisinCountertopFabricationWorkersWhatProvidersNeedtoKnow.pdf)
- <sub>`public-014`, checked by an AI acting as a specialist</sub>

**Set closer check-ups for a worker whose silicosis is likely to worsen fast, or keep the usual interval?**

- *When:* Risk and prognosis · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Usual interval with exposure ended / Lung function and CT at short intervals / Short intervals plus early lung team and transplant center contact
- *It depends on:* engineered or natural stone, massive scarring on CT, rate of lung function loss, X-ray stage at diagnosis, still exposed, autoimmune signs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDPH: silicosis in countertop workers; NYC Health: engineered stone silicosis
- *Documents:* [2026 Health Advisory 24: Acute and Accelerated Silicosis in Engineered Stone Workers](https://www.nyc.gov/assets/doh/downloads/pdf/han/advisory/2026/han-advisory-24-engineered-stone-silicosis.pdf) (2026); [Risk Factors of Silicosis Progression: A Retrospective Cohort Study in China](https://doi.org/10.3389/fmed.2022.832052) (2022)
- <sub>`public-258`, draft</sub>

**Refer a young stone worker with silicosis for lung transplant evaluation now?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer now / Specialist review with repeat lung function first / Oxygen, rehabilitation and comfort care without transplant
- *It depends on:* speed of lung function loss, oxygen need, massive scarring on CT, tuberculosis ruled out, still exposed, insurance and support
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NYC Health: engineered stone silicosis; CDPH: silicosis in countertop workers
- *Documents:* [2026 Health Advisory 24: Acute and Accelerated Silicosis in Engineered Stone Workers](https://www.nyc.gov/assets/doh/downloads/pdf/han/advisory/2026/han-advisory-24-engineered-stone-silicosis.pdf) (2026)
- <sub>`public-099`, checked by an AI acting as a specialist</sub>

**Treat a positive tuberculosis blood test in a worker with silicosis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Preventive treatment once active disease is ruled out / Sputum cultures first because the scan is unclear / Full treatment for active disease
- *It depends on:* cough, fever or weight loss, new CT change, sputum results, past treatment, liver disease, drug interactions
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: latent tuberculosis infection
- *Documents:* [Guidelines for the Treatment of Latent Tuberculosis Infection: Recommendations from the…](https://doi.org/10.15585/mmwr.rr6901a1) (2020)
- <sub>`public-100`, checked by an AI acting as a specialist</sub>

**Move a coal miner with early dust changes on X-ray to a low-dust job?**

- *When:* Monitor · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Use the federal low-dust transfer right / Stay with closer checks and dust control / Leave mining and file a claim
- *It depends on:* X-ray category and second reading, lung function trend, years of mining, dust sample results, pay protection, miner's wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIOSH: coal workers' health surveillance; MSHA: miner transfer rights
- <sub>`public-101`, checked by an AI acting as a specialist</sub>

**Move a worker with early silicosis out of dusty work?**

- *When:* Monitor · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Stay with proven dust control and closer checks / Move to dust-free work / Stop work and refer
- *It depends on:* natural or engineered stone, CT and X-ray stage, lung function decline, dust levels, tuberculosis test, pay protection or claim rights in this state
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* OSHA: respirable crystalline silica; ACOEM: silica medical surveillance
- <sub>`public-015`, checked by an AI acting as a specialist</sub>

**Keep checking a retired miner or stone worker whose chest X-rays have stayed normal?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Stop routine checks and return if symptoms / Repeat X-ray and lung function every few years / One CT now, then decide
- *It depends on:* dust type and total years, years since last exposure, breathlessness, lung function trend, smoking, tuberculosis test result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIOSH: coal workers' health surveillance; ACOEM: silica medical surveillance
- <sub>`public-274`, draft</sub>

</details>

<details>
<summary><b>Ebola and similar fevers</b> (5)</summary>

**Give Ebola vaccine before a responder travels to an outbreak?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaccinate before departure / Go without vaccine and rely on protective gear because species differs / Don't deploy
- *It depends on:* virus species in the outbreak, patient or laboratory contact, days to departure, pregnancy, weak immunity, earlier dose
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: Ebola vaccination; FDA: Ervebo label
- *Documents:* [Use of Ebola Vaccine: Recommendations of the Advisory Committee on Immunization Practices,…](https://doi.org/10.15585/mmwr.rr7001a1) (2021)
- <sub>`public-102`, checked by an AI acting as a specialist</sub>

**Restrict the movement of a well person back from an Ebola outbreak area?**

- *When:* Prevent and screen · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Self-watch with a number to call / Daily public health monitoring / Monitoring plus limits on travel and work / Quarantine order
- *It depends on:* exposure risk level, protective equipment breach, days since return, reliable daily checks, home situation, current federal entry rules
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CDC: Ebola traveler management
- *Documents:* [Interim Guidance for Public Health Assessment and Management of Travelers from Countries…](https://www.cdc.gov/ebola/php/emergency-guidance) (2026)
- <sub>`public-016`, checked by an AI acting as a specialist</sub>

**Isolate and test a febrile traveler for Ebola before other work-up?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Isolate, call public health and run urgent tests such as malaria in parallel / Isolate and hold blood draws until public health advises / Usual care because no exposure
- *It depends on:* countries and districts visited, days since leaving, contact with ill people or funerals, bleeding or vomiting, malaria risk, symptom duration
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: Ebola disease evaluation
- <sub>`public-017`, checked by an AI acting as a specialist</sub>

**Move a patient with proven Ebola or a similar infection to a regional special treatment center?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transfer by specialist team now / Treat here with expert remote support / Stabilize here then transfer
- *It depends on:* stability for transport, trained staff and isolation room here, laboratory and waste capacity, bed at the regional center, travel time, pregnancy or child
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPR: special pathogen system; CDC: Ebola disease evaluation
- <sub>`public-266`, draft</sub>

**Let family visit a patient dying in strict isolation with a dangerous infection?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Video or window visit only / One trained visitor in protective gear at the bedside / Staff stay with the patient and relay messages
- *It depends on:* how the germ spreads, hours or days left, patient's and family's wishes, trained helper for protective gear, visitor pregnancy or illness, video access
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`public-267`, draft</sub>

</details>

<details>
<summary><b>Emergency planning</b> (8)</summary>

**Evacuate a hospital or nursing home before a hurricane, or shelter in place?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Shelter in place with added supplies / Move the most fragile patients early / Evacuate fully
- *It depends on:* surge and flood forecast, hours until landfall, patients on ventilators or dialysis, generator fuel days, receiving beds, transport
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPR: health care facility evacuation; CMS: emergency preparedness requirements
- <sub>`public-062`, checked by an AI acting as a specialist</sub>

**Issue a public heat emergency and open cooling centers at this forecast?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Routine heat messaging / Heat alert with cooling centers / Emergency with welfare checks and event cancellations
- *It depends on:* forecast heat risk level, night-time temperature, days of heat, power outages, older and unhoused residents, emergency visit trend
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* CDC: heat and health; NWS: HeatRisk
- <sub>`public-063`, checked by an AI acting as a specialist</sub>

**Which home patients on powered breathing or other devices to call or move first before a forecast power cut?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Move ventilator patients without backup first / Call everyone on the registry and send batteries / Open a medical-needs shelter and let households choose
- *It depends on:* hours able to breathe unaided, battery and generator hours, lives alone, outage area and length, transport needed, hospital and shelter beds
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPR: electricity-dependent patients
- <sub>`public-103`, checked by an AI acting as a specialist</sub>

**Release an unaccompanied child to an adult who comes forward after a disaster?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Release after identity and custody checks / Keep in a staffed child-safe area / Hand to child protection
- *It depends on:* child's age and own account, identity papers, custody orders, medical need, child's reaction, registry match
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: family reunification after disasters
- <sub>`public-104`, checked by an AI acting as a specialist</sub>

**Tell people near a chemical plant release to stay indoors or leave?**

- *When:* Triage · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Stay in with windows and air intakes shut / Leave now, moving across the wind / Move those with time to clear the plume and shelter the rest
- *It depends on:* chemical and heavier than air, wind and plume time, building tightness, release length, road access, people who can't move
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: chemical emergencies
- <sub>`public-105`, checked by an AI acting as a specialist</sub>

**Which casualties are treated and moved first when a mass casualty event exceeds ambulances?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat and transport first / Transport after the first group / Send to a self-care area / Comfort care on scene
- *It depends on:* breathing, pulse, obeys commands, major bleeding controlled, number of casualties, hospital capacity
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASPR: mass casualty triage; ACEP: mass casualty triage
- <sub>`public-064`, checked by an AI acting as a specialist</sub>

**Move a hospital to crisis standards of care when ventilators or staff run out?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Stay in contingency care with transfers / Request state or federal resources first / Declare crisis standards and start a triage team
- *It depends on:* ventilators and staff against demand, transfer options, regional load balancing, state declaration, expected length of surge
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASPR: crisis standards of care; NASEM: crisis standards of care
- <sub>`public-065`, checked by an AI acting as a specialist</sub>

**Dialyze patients early before a storm, or send them to another city?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Early session plus emergency diet / Travel to a distant unit / Admit the most unstable
- *It depends on:* days since last session, potassium and fluid, forecast closure, backup water and power, transport, home dialysis supplies
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CMS: dialysis emergency preparedness
- <sub>`public-106`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Fitness for duty</b> (13)</summary>

**Limit lifting, standing or infection contact for a pregnant worker?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Continue with usual controls / Modify specific tasks / Transfer away from the exposure
- *It depends on:* weeks of pregnancy, lifting load and frequency, hours standing, infection exposure and immunity, pregnancy complications, worker wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIOSH: reproductive health in the workplace; ACOG: employment considerations during pregnancy
- <sub>`public-018`, checked by an AI acting as a specialist</sub>

**Order an exercise stress test before clearing an older firefighter?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No test, manage risk factors / Exercise stress test / Coronary calcium scan / Cardiology and imaging before duty
- *It depends on:* age and heart risk score, chest symptoms, diabetes or smoking, fitness level, last test, duty type
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* NFPA: firefighter medical evaluation
- <sub>`public-107`, checked by an AI acting as a specialist</sub>

**Require a sleep study before certifying a commercial driver?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Certify without testing / Short certificate pending a study / Hold certification until treated
- *It depends on:* body mass index, neck size, snoring or witnessed pauses, sleepiness, past crash, resistant hypertension
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* FMCSA: driver medical examination; ACOEM: commercial driver sleep apnea
- *Documents:* [Medical Examiner's Handbook 2024 Edition](https://www.fmcsa.dot.gov/sites/fmcsa.dot.gov/files/2024-01/Medical%20Examiner%27s%20Handbook%202024%20Edition_0.pdf) (2024)
- <sub>`public-019`, checked by an AI acting as a specialist</sub>

**Certify a commercial driver who has had a seizure?**

- *When:* Risk and prognosis · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Certify after a provoked, low-risk event / Decline certification / Support a federal seizure exemption request
- *It depends on:* provoked or unprovoked, years seizure-free, seizure drug changes, epilepsy diagnosis, brain scan and EEG, interstate or in-state work
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FMCSA: driver seizure standard
- *Documents:* [Medical Examiner's Handbook 2024 Edition](https://www.fmcsa.dot.gov/sites/fmcsa.dot.gov/files/2024-01/Medical%20Examiner%27s%20Handbook%202024%20Edition_0.pdf) (2024); [Qualification of Drivers; Exemption Applications; Epilepsy and Seizure Disorders](https://www.federalregister.gov/documents/2026/06/18/2026-12323/qualification-of-drivers-exemption-applications-epilepsy-and-seizure-disorders) (2026)
- <sub>`public-108`, checked by an AI acting as a specialist</sub>

**Certify a commercial driver who uses insulin for the full year?**

- *When:* Risk and prognosis · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Certify for up to a year / Short or delayed certificate until records are complete / Decline after a severe low or advanced eye disease
- *It depends on:* months of glucose records, severe lows, eye disease, treating clinician's form, A1c trend, insulin changes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FMCSA: insulin-treated diabetes standard
- *Documents:* [49 CFR 391.46 Physical qualification standards for an individual with diabetes mellitus…](https://www.govinfo.gov/link/cfr/49/391?sectionnum=45)
- <sub>`public-109`, checked by an AI acting as a specialist</sub>

**Clear a commercial driver or pilot who has a pacemaker or defibrillator?**

- *When:* Risk and prognosis · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Certify with regular device checks / Decline certification / Request a federal exemption or special issuance
- *It depends on:* device type, reason for it, shocks or fainting, heart pumping strength, device check, driver or pilot class
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FMCSA: cardiovascular driver standard; FAA: aviation medical examiner guide
- *Documents:* [Medical Examiner's Handbook 2024 Edition](https://www.fmcsa.dot.gov/sites/fmcsa.dot.gov/files/2024-01/Medical%20Examiner%27s%20Handbook%202024%20Edition_0.pdf) (2024); [Guide for Aviation Medical Examiners](https://www.faa.gov/go/ameguide) (2026)
- <sub>`public-110`, checked by an AI acting as a specialist</sub>

**Clear a worker for driving or heights after a stroke or mini-stroke?**

- *When:* Risk and prognosis · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Return on a graded plan with tests passed / Wait the set period, then full evaluation / Permanent other duties
- *It depends on:* months since event, cause treated, vision field, attention and neglect, seizure, blood thinner use, job rules
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FMCSA: driver neurologic standard; FAA: aviation medical examiner guide
- *Documents:* [Medical Examiner's Handbook 2024 Edition](https://www.fmcsa.dot.gov/sites/fmcsa.dot.gov/files/2024-01/Medical%20Examiner%27s%20Handbook%202024%20Edition_0.pdf) (2024); [Guide for Aviation Medical Examiners](https://www.faa.gov/go/ameguide) (2026)
- <sub>`public-111`, checked by an AI acting as a specialist</sub>

**Clear a worker to wear a tight-fitting respirator?**

- *When:* Risk and prognosis · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Clear without limits / Clear with a powered or loose-fitting type / Examine and test before clearing
- *It depends on:* heart or lung disease, respirator type and weight, work effort, heat, claustrophobia, seizure or fainting history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* OSHA: respiratory protection; ACOEM: respirator medical evaluation
- <sub>`public-020`, checked by an AI acting as a specialist</sub>

**Clear, accommodate or turn down a job applicant when the exam finds a health limit?**

- *When:* Risk and prognosis · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Clear without limits / Clear with adjustments / Hold for specialist report / Not fit because danger can't be reduced
- *It depends on:* essential job tasks, objective test result, direct danger to self or others, possible adjustments, state law, treatment outlook
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* EEOC: disability-related inquiries and medical exams
- <sub>`public-112`, checked by an AI acting as a specialist</sub>

**Restrict safety-critical work while a worker takes opioids or sedatives?**

- *When:* Risk and prognosis · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* No restriction / Restrict safety-critical tasks / Change the drug with the prescriber first
- *It depends on:* job hazards, drug and timing, dose change, alertness, other sedatives, treatment for addiction
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOEM: opioids and safety-sensitive work; NIOSH: opioids in the workplace
- <sub>`public-021`, checked by an AI acting as a specialist</sub>

**Which certificate length for a commercial driver with high blood pressure today?**

- *When:* Risk and prognosis · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Certify for one year / One-time short certificate while treatment starts / Disqualify until pressure is controlled
- *It depends on:* blood pressure stage on repeat reading, earlier short certificate, treatment and side effects, heart, kidney or eye damage, symptoms now
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FMCSA: driver medical examination
- *Documents:* [Medical Examiner's Handbook 2024 Edition](https://www.fmcsa.dot.gov/sites/fmcsa.dot.gov/files/2024-01/Medical%20Examiner%27s%20Handbook%202024%20Edition_0.pdf) (2024)
- <sub>`public-113`, checked by an AI acting as a specialist</sub>

**Clear a driver, pilot or firefighter for duty after a heart attack or stent?**

- *When:* Risk and prognosis · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Stay off duty until the wait and tests are complete / Full duty after the set wait and tests / Restricted duty with repeat testing, or a special review by the regulator / Permanent other duties
- *It depends on:* weeks since the event, ejection fraction, exercise test result, leftover blocked arteries, dangerous rhythms, job class and physical demand
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FMCSA: cardiovascular driver standard; FAA: aviation medical examiner guide; NFPA: firefighter medical standard
- *Documents:* [Medical Examiner's Handbook 2024 Edition](https://www.fmcsa.dot.gov/sites/fmcsa.dot.gov/files/2024-01/Medical%20Examiner%27s%20Handbook%202024%20Edition_0.pdf) (2024); [Guide for Aviation Medical Examiners](https://www.faa.gov/go/ameguide) (2026)
- <sub>`public-259`, draft</sub>

**Which health details to give the employer after a fitness exam?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Work limits only / Limits plus a diagnosis the worker agrees to share / Wider disclosure because the law requires it
- *It depends on:* worker's written consent, job hazards, work limits needed, danger to others, workplace exposure finding, state and disability law
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* EEOC: disability-related inquiries and medical exams; ACOEM: confidentiality of medical information
- <sub>`public-278`, draft</sub>

</details>

<details>
<summary><b>Fitness to fly</b> (5)</summary>

**Advise the crew to divert the plane for an ill passenger?**

- *When:* Triage · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Continue with ground doctor advice / Continue with an ambulance at landing / Advise diversion now
- *It depends on:* breathing, pulse and alertness, chest pain or stroke signs, response to onboard kit, time to landing, hospital near diversion airport
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AsMA: in-flight medical events
- <sub>`public-114`, checked by an AI acting as a specialist</sub>

**Let an ill-looking passenger board at the gate?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Board / Hold for a phone medical review / Rebook and send for care / Notify the quarantine station
- *It depends on:* fever or breathing trouble, able to sit and speak, smells of alcohol or confused, medical letter, flight length, recent outbreak area
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: ill travelers and airlines; Aerospace Medical Association: medical guidelines for airline travel
- <sub>`public-310`, draft</sub>

**Clear a patient to fly after recent surgery, heart attack or collapsed lung?**

- *When:* Risk and prognosis · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Fly / Fly with oxygen or escort / Delay travel
- *It depends on:* days since event, resting oxygen level, trapped gas, anemia, flight length, escort
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AsMA: medical guidelines for airline travel; CDC: travelers with chronic illness
- *Documents:* [CDC Yellow Book: Travelers with Chronic Illnesses](https://www.cdc.gov/yellow-book/hcp/travelers-with-additional-considerations/travelers-with-chronic-illnesses.html) (2026); [CDC Yellow Book: Air Travel](https://www.cdc.gov/yellow-book/hcp/travel-air-sea/air-travel.html) (2026)
- <sub>`public-022`, checked by an AI acting as a specialist</sub>

**Clear a patient to fly soon after a stroke or with severe anemia?**

- *When:* Risk and prognosis · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Fly / Fly with oxygen or a medical escort / Treat or transfuse first / Delay travel
- *It depends on:* days since stroke, swallowing and confusion, hemoglobin and speed of fall, oxygen level, sickle cell disease, escort and flight length
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AsMA: medical guidelines for airline travel
- <sub>`public-115`, checked by an AI acting as a specialist</sub>

**Clear this pregnant patient to fly?**

- *When:* Risk and prognosis · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Fly with seat belt, walking and fluids / Fly with stockings or clot prevention / Do not fly
- *It depends on:* weeks of pregnancy, twins, bleeding or early labor signs, blood pressure, clot risk, flight length and airline rule, care at destination
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: air travel during pregnancy
- <sub>`public-116`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Food and pool inspections</b> (3)</summary>

**Which restaurants should inspectors visit first this week?**

- *When:* Prevent and screen · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Inspect today / Inspect this week / Keep the routine date / Phone check and self-report
- *It depends on:* past serious violations, days since last inspection, complaints or illness reports, foods handled, new owner, people served at risk
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* FDA: retail food program standards
- <sub>`public-296`, draft</sub>

**Keep a restaurant open during a loss of power, water or hot water?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Close until fixed / Limited menu with safe supplies / Stay open for a short outage with close checks
- *It depends on:* how long it will last, food temperatures, handwashing possible, type of menu, backup supply, sewage problem
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: Food Code imminent health hazards
- <sub>`public-297`, draft</sub>

**How long to keep a pool closed after a stool accident?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Close for the short disinfection time / Close for the long high-chlorine time / Close and drain a small pool
- *It depends on:* formed or loose stool, chlorine level and pH, stabilizer used, pool size and filter, known outbreak, swimmers who swallowed water
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: healthy swimming and fecal incidents
- <sub>`public-298`, draft</sub>

</details>

<details>
<summary><b>Food poisoning outbreak</b> (3)</summary>

**Test every child when one daycare child has Shiga toxin E. coli?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Exclude the case and test only those with symptoms / Test the whole room and exclude positives / Close the room while results return
- *It depends on:* toxin type, children in diapers, other children with diarrhea, kidney complication in a case, shared water play or petting zoo, state rule
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: Shiga toxin E. coli; AAP: infections in child care
- <sub>`public-117`, checked by an AI acting as a specialist</sub>

**Which samples and interviews come first when a shared meal makes a group sick?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stool samples plus interviews of ill and well guests / Food and kitchen samples as well, because leftovers remain / Interviews only, because the illness has passed
- *It depends on:* hours from meal to illness, vomiting or bloody diarrhea, number ill, days since onset, leftover food, guest list
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: foodborne outbreak response
- <sub>`public-118`, checked by an AI acting as a specialist</sub>

**Close a restaurant today after linked illnesses, or correct and keep it open?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Stay open with ill staff excluded and risky items stopped / Close until cleaned and reinspected / Close one kitchen or product line only
- *It depends on:* new cases still appearing, organism, ill food workers, temperature or sewage failure, past inspections, fix possible today
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* FDA: Food Code; CDC: foodborne outbreak response
- <sub>`public-119`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Health worker immunity</b> (1)</summary>

**Keep an exposed health worker off duty when immunity is unproven?**

- *When:* Prevent and screen · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Work with daily symptom checks and a mask / Preventive drug or vaccine, then work if the disease rules allow / Exclude for the risk period
- *It depends on:* disease, antibody result, vaccine doses, days since exposure, preventive drug taken, patient group cared for
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: infection control in health care personnel
- <sub>`public-023`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Heat and cold emergencies</b> (1)</summary>

**Which people on the welfare list should be called or visited first in a heat emergency?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Visit now / Call twice a day / Call once a day / Neighbor or building manager checks
- *It depends on:* no working cooling, lives alone, age, long-term or mental illness, medicines that raise heat risk, no answer yesterday
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: heat and health; EPA: excessive heat events
- <sub>`public-303`, draft</sub>

</details>

<details>
<summary><b>Heat illness at work</b> (6)</summary>

**Change a diuretic, psychiatric or heart drug before a season of hot work?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep the drug with a heat plan / Adjust dose or drug with the prescriber / Keep the drug and avoid hot work
- *It depends on:* drug and reason for it, kidney function and sodium, past fainting or heat illness, risk if stopped, job heat load
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: heat and medications
- <sub>`public-120`, checked by an AI acting as a specialist</sub>

**Start a new or returning worker in the heat on full shifts, or build up?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Full shift with water, shade and breaks / Build up hours over one to two weeks / Cooler duties only
- *It depends on:* days away from heat, heat and humidity, workload and protective clothing, age and heart disease, medicines, past heat illness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIOSH: occupational heat stress; OSHA: heat exposure
- <sub>`public-121`, checked by an AI acting as a specialist</sub>

**Stop outdoor work at today's heat level, or continue with extra breaks?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue with scheduled cooled breaks / Move heavy work to cooler hours / Stop work
- *It depends on:* heat index or wet-bulb reading, workload, clothing, shade and water, workers not yet used to heat, early illness in crew, state heat rule
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIOSH: occupational heat stress; OSHA: heat exposure
- <sub>`public-122`, checked by an AI acting as a specialist</sub>

**Rest a dizzy, vomiting worker in the shade, or call an ambulance?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cool on site with someone watching / Take to a clinic or hospital / Call an ambulance and start ice-water cooling
- *It depends on:* confusion or collapse, core temperature, time since stopping, able to drink, sweating, distance to hospital
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* OSHA: heat exposure; NIOSH: occupational heat stress
- *Documents:* [Consensus Statement- Prehospital Care of Exertional Heat Stroke](https://doi.org/10.1080/10903127.2017.1392666) (2018)
- <sub>`public-123`, checked by an AI acting as a specialist</sub>

**Require a medical review before hot work for a worker at raised risk of heat illness?**

- *When:* Risk and prognosis · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Training and gradual build-up only / Medical review before the season / Work with heart rate or body temperature monitoring / Cooler duties until reviewed
- *It depends on:* past heat illness, heart or kidney disease, weight and fitness, medicines, protective clothing and workload, days used to heat
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIOSH: occupational heat stress
- <sub>`public-260`, draft</sub>

**Clear a worker to go back to hot work after heat stroke?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Graded return with monitoring / Heat tolerance test first / Permanent move to cooler work
- *It depends on:* kidney, liver and muscle test recovery, weeks since the event, cause found, repeat episodes, job heat load, supervision
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACSM: exertional heat illness
- *Documents:* [National Athletic Trainers' Association Position Statement: Exertional Heat Illnesses](https://doi.org/10.4085/1062-6050-50.9.07) (2015)
- <sub>`public-124`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hepatitis A exposure</b> (3)</summary>

**Give vaccine, immune globulin or both after this hepatitis A exposure?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaccine alone / Vaccine plus immune globulin / Immune globulin alone / No treatment because vaccinated or too late
- *It depends on:* days since exposure, age under 12 months or over 40, chronic liver disease, immune suppression, earlier vaccine doses, household or sexual contact
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: hepatitis A post-exposure prophylaxis
- *Documents:* [Prevention of Hepatitis A Virus Infection in the United States: Recommendations of the…](https://doi.org/10.15585/mmwr.rr6905a1) (2020)
- <sub>`public-125`, checked by an AI acting as a specialist</sub>

**Tell restaurant customers when a food handler has hepatitis A?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* No public notice, vaccinate coworkers / Notify and offer protection to customers of the risky shifts / Public notice because customers can't be traced
- *It depends on:* bare-hand contact with ready-to-eat food, diarrhea at work, hygiene record, days since the meals, coworkers' vaccine record, customers traceable
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: hepatitis A post-exposure prophylaxis
- *Documents:* [Prevention of Hepatitis A Virus Infection in the United States: Recommendations of the…](https://doi.org/10.15585/mmwr.rr6905a1) (2020)
- <sub>`public-126`, checked by an AI acting as a specialist</sub>

**Vaccinate everyone in shelters and jails during a hepatitis A outbreak, without record checks?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaccinate all on site without waiting for records / Check the registry first and vaccinate gaps / Vaccinate only contacts of cases
- *It depends on:* cases among drug users or unhoused people, registry coverage, turnover, vaccine supply, liver disease or HIV in the group, site access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: hepatitis A vaccination in outbreaks
- *Documents:* [Prevention of Hepatitis A Virus Infection in the United States: Recommendations of the…](https://doi.org/10.15585/mmwr.rr6905a1) (2020)
- <sub>`public-127`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hepatitis B in newborns</b> (1)</summary>

**Who chases a baby born to a mother with hepatitis B who missed the blood test after the vaccines?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Clinic books the blood test / Program nurse phones and visits / Hand over to another county or state / Finish vaccines first
- *It depends on:* age now, vaccine doses on record, clinic named, family moved, language, last contact
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: perinatal hepatitis B prevention
- <sub>`public-293`, draft</sub>

</details>

<details>
<summary><b>Illness after travel</b> (5)</summary>

**Fly an ill traveler home now, or treat abroad until stable?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stay in local care until stable / Commercial flight with or without escort / Air ambulance transfer
- *It depends on:* oxygen, blood pressure and alertness, local hospital quality, contagious illness, days since surgery or heart event, insurance and escort, flight length
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: medical evacuation of travelers; AsMA: medical guidelines for airline travel
- <sub>`public-128`, checked by an AI acting as a specialist</sub>

**Isolate a returned traveler with fever and rash or cough before the cause is known?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Airborne room and same-day public health call / Mask and private room while testing / Usual care when a clear non-contagious cause is found
- *It depends on:* countries and dates, sick contacts or animal contact, rash type, breathing signs, vaccine record, outbreaks under way
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: returned traveler evaluation; CDC: isolation precautions
- <sub>`public-129`, checked by an AI acting as a specialist</sub>

**Test a well person who swam in fresh water in Africa for schistosomiasis?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Blood antibody test about two months after last contact / Test now because of symptoms / Treat without testing / No test when contact is ruled out
- *It depends on:* lake or river and country, date of last contact, itch or fever since, eosinophil count, urine blood, repeat travel planned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: schistosomiasis
- <sub>`public-130`, checked by an AI acting as a specialist</sub>

**Bring home a traveler who is dying abroad, or arrange comfort care there?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Comfort care where they are with family brought over / Air ambulance home / Airline flight with medical escort
- *It depends on:* expected time left, patient's wishes, oxygen and stability in flight, strong pain medicine available locally, cost and insurance, family able to travel
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CDC: medical evacuation of travelers
- <sub>`public-268`, draft</sub>

**Test a well traveler who is back from months in a low-income country?**

- *When:* Hand over and follow up · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No tests, with advice on fever / Tests chosen by exposure / Full set for a long stay
- *It depends on:* length and type of stay, freshwater contact, tick or animal contact, fever or diarrhea while away, new sexual partner, immune-suppressing drug planned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: screening returned travelers
- <sub>`public-308`, draft</sub>

</details>

<details>
<summary><b>Injury records and reports</b> (2)</summary>

**Does this injury go on the employer's OSHA log?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Record it / Keep as first aid only / Hold for the clinician's note and decide in time / Record as a privacy case
- *It depends on:* happened at or because of work, treatment beyond first aid, days away or limited duty, new case or flare of an old one, lost consciousness, clinician's diagnosis
- *AI:* ● recommends. Today: early research
- *Guidance to check:* OSHA: injury and illness recordkeeping
- <sub>`public-314`, draft</sub>

**Report this work injury to OSHA within hours, or only record it?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Phone OSHA now / Report within a day / Record on the log only
- *It depends on:* death, admitted for treatment or only watched, amputation or eye loss, time since the event, state plan rules, happened at work
- *AI:* ● recommends. Today: early research
- *Guidance to check:* OSHA: severe injury reporting
- <sub>`public-315`, draft</sub>

</details>

<details>
<summary><b>Isolation and quarantine orders</b> (4)</summary>

**Ask for a patient to be placed on the federal Do Not Board list?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Counsel and get a promise not to travel / Request the listing / Alert the airline or border post for one trip
- *It depends on:* contagious disease proven or likely, travel plans, told not to fly, stage of treatment, consulate or family contact, end date for removal
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CDC: public health travel restrictions
- <sub>`public-131`, checked by an AI acting as a specialist</sub>

**Ask for voluntary quarantine or issue a legal order?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Voluntary quarantine with support / Written order at home / Order to a facility after due process
- *It depends on:* disease and way it spreads, strength of exposure, past cooperation, safe place to stay, food and pay support, less strict options tried
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CDC: legal authorities for isolation and quarantine
- <sub>`public-132`, checked by an AI acting as a specialist</sub>

**Seek a court order for a person refusing tuberculosis treatment?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* More support with observed doses by video or visit / Written treatment order / Court-ordered detention in hospital
- *It depends on:* still infectious, drug resistance, missed doses, reasons such as housing or drug use, supports offered, vulnerable people at home
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* NTCA: tuberculosis program components; CDC: tuberculosis control law
- *Documents:* [Essential Components of a Public Health Tuberculosis Prevention, Control, and Elimination…](https://doi.org/10.15585/mmwr.rr6907a1) (2020)
- <sub>`public-133`, checked by an AI acting as a specialist</sub>

**How strictly to limit a tuberculosis patient living at home early in treatment?**

- *When:* Monitor · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* No limits, with treatment / Partial limits on indoor public places / Strict home isolation or separate housing
- *It depends on:* days of effective treatment, drug resistance, smear and cavities, young children or weak immunity at home, crowded housing, harm from isolation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NTCA: tuberculosis isolation in community settings
- *Documents:* [NTCA Guidelines for Respiratory Isolation and Restrictions to Reduce Transmission of Pulmonary…](https://doi.org/10.1093/cid/ciae199) (2024)
- <sub>`public-134`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Jet lag and motion sickness</b> (3)</summary>

**Give a drug for motion sickness to a child before a long drive or boat trip?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Food, seat and screen changes only / Antihistamine dose tested at home first / Different antihistamine after a bad reaction
- *It depends on:* age, past vomiting on trips, length of trip, sleepiness or excitement with antihistamines, breathing problems, other drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: motion sickness
- *Documents:* [CDC Yellow Book: Motion Sickness](https://www.cdc.gov/yellow-book/hcp/travel-air-sea/motion-sickness.html) (2026)
- <sub>`public-135`, checked by an AI acting as a specialist</sub>

**Which motion sickness measure for an older adult or a person with glaucoma?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Seat choice and habituation only / Antihistamine tablet before travel / Scopolamine patch after a trial on land
- *It depends on:* type of glaucoma, prostate or bladder trouble, memory problems, hours and roughness of travel, other sedating drugs, heat exposure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: motion sickness; FDA: scopolamine patch label
- *Documents:* [CDC Yellow Book: Motion Sickness](https://www.cdc.gov/yellow-book/hcp/travel-air-sea/motion-sickness.html) (2026)
- <sub>`public-136`, checked by an AI acting as a specialist</sub>

**Which plan for jet lag on this trip?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Timed light and shifted sleep / Add timed melatonin / Add a short course of a sleeping pill at the destination / Stay on home time for a short trip
- *It depends on:* number and direction of time zones, days at destination, important events on arrival, frequent travel, seizure or bipolar disorder, warfarin or sedating drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASM: circadian rhythm sleep disorders; CDC: jet lag
- *Documents:* [CDC Yellow Book: Jet Lag Disorder](https://www.cdc.gov/yellow-book/hcp/travel-air-sea/jet-lag-disorder.html) (2026)
- <sub>`public-137`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Lead exposure</b> (4)</summary>

**Which homes should the lead inspector visit first?**

- *When:* Prevent and screen · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Visit within days / Visit within the month / Phone advice and test the child again / Visit before any child has a high level
- *It depends on:* child's lead level, age of the youngest child, year built, peeling paint or repairs, pregnant resident, past cases at the address
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* CDC: childhood lead poisoning prevention; HUD: lead hazard control
- *Documents:* [Validation of a Machine Learning Model to Predict Childhood Lead Poisoning](https://doi.org/10.1001/jamanetworkopen.2020.12734) (2020)
- <sub>`public-294`, draft</sub>

**Chelate a lead worker with a high blood level, or stop the exposure and retest?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop the exposure and retest / Oral chelation once exposure has ended / Hospital treatment for severe symptoms or brain signs
- *It depends on:* blood lead level and trend, headache, confusion or belly pain, kidney function and anemia, pregnancy, exposure ended, retained lead fragments
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOEM: workplace lead exposure; CSTE: adult blood lead management
- <sub>`public-270`, draft</sub>

**Remove a worker from lead work at this blood lead level?**

- *When:* Monitor · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Stay with better controls and retest / Remove from exposure with pay protected / Remove and refer for treatment
- *It depends on:* blood lead level and trend, federal or state removal level, symptoms, pregnancy or plans to conceive, kidney function, air readings
- *AI:* ● recommends. Today: early research
- *Guidance to check:* OSHA: lead standards; ACOEM: workplace lead exposure
- *Documents:* [ACOEM Position Statement: Workplace Health and Safety Necessitates an Update to Occupational…](https://doi.org/10.1097/jom.0000000000002774) (2023)
- *Also faced in:* [Toxicology and poisoning](toxicology-and-poisoning.md)
- <sub>`public-024`, checked by an AI acting as a specialist</sub>

**How soon to repeat a lead worker's blood test?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat within weeks / Repeat in a few months / Repeat twice a year / Stop after leaving lead work
- *It depends on:* last two results, rising or falling, job task change, respirator fit, pregnancy plans, symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* OSHA: lead standards; ACOEM: occupational lead
- <sub>`public-295`, draft</sub>

</details>

<details>
<summary><b>Malaria prevention</b> (8)</summary>

**Advise a pregnant patient to put off travel to a malaria or Zika area?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Postpone / Travel with prevention measures / Change the destination
- *It depends on:* trimester, destination transmission, reason for travel, drug options, care available there
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CDC: pregnant travelers; ACOG: Zika virus
- *Documents:* [Management of Patients in the Context of Zika Virus: ACOG COMMITTEE OPINION, Number 784](https://doi.org/10.1097/aog.0000000000003399) (2019)
- <sub>`public-026`, checked by an AI acting as a specialist</sub>

**Give a long-stay traveler malaria treatment to carry as well as prevention pills?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Prevention pills and early testing only / Add a different-drug treatment supply / Treatment supply with bite prevention in very low-risk areas
- *It depends on:* months away, hours to reliable testing, fake drug risk, prevention drug taken, pregnancy, ability to follow a plan
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: malaria prevention in travelers
- *Documents:* [CDC Yellow Book: Long-Term Travelers and Expatriates](https://www.cdc.gov/yellow-book/hcp/travel-for-work-other/long-term-travelers-and-expatriates.html) (2026)
- <sub>`public-138`, checked by an AI acting as a specialist</sub>

**Prescribe malaria pills to a person visiting relatives who feels immune from childhood?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Full prevention with an affordable drug / Bite prevention only where risk is very low / Agree on pills for the children and pregnant travelers at least
- *It depends on:* years since leaving, rural or city stay, length of visit, season, pregnancy or children traveling, cost of drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: travelers visiting friends and relatives
- *Documents:* [CDC Yellow Book: Visiting Friends and Relatives, VFR Travel](https://www.cdc.gov/yellow-book/hcp/refugees-immigrants-migrants/visiting-friends-and-relatives-vfr-travel.html) (2026)
- <sub>`public-139`, checked by an AI acting as a specialist</sub>

**Which malaria prevention drug for a baby or young child?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Atovaquone-proguanil by weight / Weekly mefloquine, or chloroquine where it works / Primaquine after a normal G6PD test / Avoid the trip when too small for a drug
- *It depends on:* weight, age, destination resistance, seizure history, G6PD result, ability to take tablets
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: malaria prevention in travelers; AAP: malaria
- *Documents:* [CDC Yellow Book: Traveling Safely with Infants and Children](https://www.cdc.gov/yellow-book/hcp/family-travel/traveling-safely-with-infants-and-children.html) (2026)
- <sub>`public-140`, checked by an AI acting as a specialist</sub>

**Which malaria prevention drug suits this traveler?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Atovaquone-proguanil / Doxycycline / Weekly mefloquine, or chloroquine where it works / Primaquine or tafenoquine after a normal G6PD test
- *It depends on:* destination resistance and main species, days to departure and length of stay, pregnancy, kidney function, psychiatric or seizure history, G6PD result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: malaria prevention in travelers; FDA: tafenoquine label
- *Documents:* [CDC Yellow Book: Malaria](https://www.cdc.gov/yellow-book/hcp/travel-associated-infections-diseases/malaria.html) (2026); [CDC Yellow Book: Yellow Fever Vaccine and Malaria Prevention Information, by Country](https://www.cdc.gov/yellow-book/hcp/preparing-international-travelers/yellow-fever-vaccine-and-malaria-prevention-information-by-country.html) (2026); [Choosing a Drug to Prevent Malaria](https://www.cdc.gov/malaria/hcp/drug-malaria/index.html) (2026)
- <sub>`public-025`, checked by an AI acting as a specialist</sub>

**Which malaria prevention drug while breastfeeding?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Mefloquine, or chloroquine where it works / Atovaquone-proguanil when the baby is heavy enough / Short doxycycline course / Primaquine or tafenoquine after both test normal
- *It depends on:* baby's weight and age, mother and baby G6PD results, destination resistance, length of trip, psychiatric or seizure history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: malaria prevention in travelers
- *Documents:* [CDC Yellow Book: Malaria](https://www.cdc.gov/yellow-book/hcp/travel-associated-infections-diseases/malaria.html) (2026); [CDC Yellow Book: Travel and Breastfeeding](https://www.cdc.gov/yellow-book/hcp/family-travel/travel-and-breastfeeding.html) (2026)
- <sub>`public-141`, checked by an AI acting as a specialist</sub>

**Restart, extend or switch malaria pills after a late start or missed doses?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Resume and take the full course after leaving / Switch to a drug that works at once / Test for malaria today because of fever
- *It depends on:* which drug, doses missed, days already exposed, days left, fever now, other drug on hand
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: malaria prevention in travelers
- *Documents:* [CDC Yellow Book: Malaria](https://www.cdc.gov/yellow-book/hcp/travel-associated-infections-diseases/malaria.html) (2026)
- <sub>`public-142`, checked by an AI acting as a specialist</sub>

**Switch malaria drug when mood change, dizziness or vivid dreams start on mefloquine?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop and switch to daily atovaquone-proguanil or doxycycline / Same-day mental health care and stop / Watch a doubtful mild symptom closely
- *It depends on:* symptom severity, suicidal thoughts, weeks taken, days left in the area, drugs available locally, past mental illness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: mefloquine label; CDC: malaria prevention in travelers
- *Documents:* [CDC Yellow Book: Malaria](https://www.cdc.gov/yellow-book/hcp/travel-associated-infections-diseases/malaria.html) (2026)
- <sub>`public-143`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Measles</b> (5)</summary>

**Give an early extra measles vaccine dose to a baby aged 6 to 11 months?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Early dose now / Routine first dose at 12 months / Avoid exposure and delay the trip
- *It depends on:* exact age, international travel, community outbreak, planned domestic trip, immune status, health department advice
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: early measles vaccination; CDC: measles vaccination before travel
- *Documents:* [Health Alert Network CDCHAN-00534: Ongoing Measles Transmission in the United States](https://www.cdc.gov/han/php/notices/han00534.html) (2026)
- <sub>`public-027`, checked by an AI acting as a specialist</sub>

**Keep unvaccinated students out of school after a measles case?**

- *When:* Prevent and screen · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Exclude for the incubation period / Readmit after prompt vaccination / Home quarantine of close contacts only
- *It depends on:* shared class or airspace, immunity record, immune suppression, vaccine given in time, state law
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CDC: measles outbreak control; AAP: measles
- *Documents:* [Health Alert Network CDCHAN-00534: Ongoing Measles Transmission in the United States](https://www.cdc.gov/han/php/notices/han00534.html) (2026)
- <sub>`public-029`, checked by an AI acting as a specialist</sub>

**Which protection after measles exposure: vaccine, immune globulin or neither?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaccine / Immune globulin by muscle or vein / No treatment because immune / Quarantine and watch because too late
- *It depends on:* days since first exposure, age under 12 months, pregnancy, immune suppression, vaccine or antibody record, body weight
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: measles post-exposure prophylaxis; AAP: measles
- *Documents:* [Health Alert Network CDCHAN-00534: Ongoing Measles Transmission in the United States](https://www.cdc.gov/han/php/notices/han00534.html) (2026)
- <sub>`public-028`, checked by an AI acting as a specialist</sub>

**Test for measles when a vaccinated patient has fever and rash?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Isolate and send throat swab plus blood test / Mask and test for other viruses / Treat as another clear diagnosis
- *It depends on:* cough or red eyes, rash pattern, exposure or travel, doses received, day of rash, local outbreak
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: measles clinical and laboratory guidance; AAP: measles
- *Documents:* [Health Alert Network CDCHAN-00534: Ongoing Measles Transmission in the United States](https://www.cdc.gov/han/php/notices/han00534.html) (2026)
- <sub>`public-030`, checked by an AI acting as a specialist</sub>

**Run catch-up vaccine clinics in an under-vaccinated community before measles arrives?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Routine reminders only / School and community clinics now / Check records and call families first
- *It depends on:* vaccine coverage by school, cases in linked areas, travel and visitor links, number of infants too young for vaccine, clinic access, community trust
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: measles outbreak control; AAP: measles
- *Documents:* [Health Alert Network CDCHAN-00534: Ongoing Measles Transmission in the United States](https://www.cdc.gov/han/php/notices/han00534.html) (2026)
- <sub>`public-262`, draft</sub>

</details>

<details>
<summary><b>Meningococcal contacts</b> (3)</summary>

**Give preventive antibiotics to this contact of a meningococcal case?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotic now / No antibiotic, explain warning signs / Antibiotic plus vaccine
- *It depends on:* type of contact, hours together, exposure to mouth secretions, days since exposure, daycare or household
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: meningococcal disease contacts; AAP: meningococcal infections
- <sub>`public-031`, checked by an AI acting as a specialist</sub>

**Vaccinate a whole campus after linked meningococcal B cases?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaccinate the defined group / Antibiotics for close contacts only / Vaccinate a smaller linked group
- *It depends on:* number of linked cases, weeks between cases, population size, social links, strain match
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: meningococcal outbreaks; AAP: meningococcal infections
- <sub>`public-033`, checked by an AI acting as a specialist</sub>

**Which antibiotic for meningococcal contacts, given resistant strains in the area?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ciprofloxacin / Rifampin / Ceftriaxone injection / Azithromycin
- *It depends on:* recent ciprofloxacin-resistant cases nearby, age, pregnancy, drug interactions, ability to give an injection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: ciprofloxacin-resistant meningococcal disease
- <sub>`public-032`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Mental health at work</b> (5)</summary>

**Handle a worker's threat of violence on site, or send for emergency evaluation?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Threat assessment team review with work leave / Emergency psychiatric evaluation / Call police and secure the site
- *It depends on:* named target or plan, weapon access, psychosis or intoxication, past violence, suicidal thoughts, recent dismissal
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* OSHA: workplace violence
- <sub>`public-144`, checked by an AI acting as a specialist</sub>

**Report a colleague who may be impaired to a health program or the licensing board?**

- *When:* Risk and prognosis · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Private talk and self-referral / Tell the department chief or medical staff wellness committee / Refer to the physician health program / Remove from care now and report to the board
- *It depends on:* patient danger now, signs seen and by whom, state reporting law, substance or illness, insight, earlier warnings
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* FSMB: physician illness and impairment; AMA: physician impairment
- <sub>`public-145`, checked by an AI acting as a specialist</sub>

**Sign a worker with depression off work, or keep them working with adjustments?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Stay at work with treatment / Adjusted duties or hours / Short leave with a set review date / Same-day psychiatric assessment before any work plan
- *It depends on:* suicide risk, safety-critical job, concentration, conflict or bullying at work, worker wishes, pay during leave
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOEM: workplace mental health
- <sub>`public-146`, checked by an AI acting as a specialist</sub>

**Which support for staff in the days after an assault or death at work?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Practical support and planned check-in / Early trauma-focused therapy for those with marked symptoms / Same-day psychiatric assessment
- *It depends on:* direct threat or injury, sleep and flashbacks, past trauma, family support, days since event, suicidal thoughts
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: posttraumatic stress disorder
- *Documents:* [The Management of Posttraumatic Stress Disorder and Acute Stress Disorder: Synopsis of the…](https://doi.org/10.7326/m23-2757) (2024)
- <sub>`public-147`, checked by an AI acting as a specialist</sub>

**Change workload first or offer counseling when a clinic team shows burnout?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Cut workload and change schedules / Add confidential counseling and peer support / Both, with same-day care for anyone at risk of suicide
- *It depends on:* survey scores, hours and after-hours charting, staff leaving, recent violence or deaths, suicidal thoughts, control over schedules
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIOSH: health worker mental health
- <sub>`public-276`, draft</sub>

</details>

<details>
<summary><b>Mold, radon and indoor air</b> (4)</summary>

**Advise replacing a gas stove when a child's asthma stays uncontrolled?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Work on medicine and other triggers first / Vent hood, windows and portable electric burner / Replace with electric
- *It depends on:* attacks and controller use, vented hood, other triggers at home, tenant or owner, cost, nitrogen dioxide reading
- *AI:* ● recommends. Today: early research
- *Guidance to check:* EPA: indoor nitrogen dioxide
- <sub>`public-148`, checked by an AI acting as a specialist</sub>

**Install a radon repair system at this home reading, or test again first?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repair now / Second test to confirm / Leave and retest after a set time or building work
- *It depends on:* reading and test length, season and floor tested, smokers at home, planned sale or move, hours in the basement, cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* EPA: radon
- <sub>`public-149`, checked by an AI acting as a specialist</sub>

**Order urine mold toxin tests for a patient who blames mold for fatigue?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No toxin test, fix damp and look for usual causes / Mold allergy test for asthma or nose symptoms / Refer for lung or immune disease
- *It depends on:* visible damp or mold, asthma or nose symptoms, weak immunity, symptoms away from home, usual fatigue tests done, cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: mold; AAAAI: health effects of mold
- <sub>`public-150`, checked by an AI acting as a specialist</sub>

**Test the air, inspect or move people out when many in one building feel ill?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Walk-through inspection and symptom survey / Add air sampling for a suspected source / Move people out and check for carbon monoxide now
- *It depends on:* carbon monoxide reading, speed of onset, damp or recent renovation, ventilation, better when away, number ill
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIOSH: indoor environmental quality; EPA: indoor air quality in schools
- <sub>`public-151`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Mosquito-borne disease in area</b> (3)</summary>

**Test a pregnant traveler for Oropouche virus after a trip to an outbreak area?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Test because symptomatic, with dengue and Zika tests / No test, watch for symptoms / Test and arrange repeat ultrasound because of fetal findings
- *It depends on:* symptoms and dates, days since return, trimester, insect bites, dengue and Zika exposure, ultrasound findings
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Oropouche in pregnancy
- *Documents:* [Oropouche Virus Disease Among U.S. Travelers - United States, 2024](https://doi.org/10.15585/mmwr.mm7335e1) (2024)
- <sub>`public-152`, checked by an AI acting as a specialist</sub>

**Test well neighbors after a locally acquired malaria case?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Alert clinicians and test people with fever / Test everyone living with or near the case / Test shared-exposure groups only
- *It depends on:* travel by household members, other local cases, species, fever in neighbors, transfusion or needle exposure, mosquito findings
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: locally acquired malaria
- *Documents:* [CDC Operational Guidance for Investigating Locally Acquired Mosquito-Transmitted Malaria -…](https://doi.org/10.15585/mmwr.rr7501a1) (2026)
- <sub>`public-153`, checked by an AI acting as a specialist</sub>

**Spray for mosquitoes after a locally caught dengue or West Nile case?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove breeding sites and warn residents only / Spray around the case homes as well / Area-wide truck or aerial spraying
- *It depends on:* number of local cases, mosquito species and count, infected mosquito pools, season, insecticide resistance, resident consent
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: dengue vector control; CDC: West Nile virus surveillance and control
- <sub>`public-154`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Mpox exposure</b> (1)</summary>

**Give mpox vaccine after this exposure?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaccinate now / Monitor without vaccine because low risk or fully vaccinated / Test and isolate because ill
- *It depends on:* days since exposure, skin or sexual contact, virus clade, earlier doses, immune suppression, symptoms already present
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: mpox vaccination
- *Documents:* [Use of JYNNEOS (Smallpox and Mpox Vaccine, Live, Nonreplicating) for Persons Aged ≥18 Years at…](https://doi.org/10.15585/mmwr.mm7422a3) (2025)
- <sub>`public-034`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Newcomer health</b> (7)</summary>

**Screen a newly arrived refugee for trauma and depression at the first visit?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Short screen now / Build trust and screen at a later visit / Urgent mental health referral
- *It depends on:* suicidal thoughts, sleep and daily function, torture or sexual violence, trained interpreter, housing safety, care available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: refugee mental health
- <sub>`public-155`, checked by an AI acting as a specialist</sub>

**Treat a newly arrived refugee for intestinal worms without testing first?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat without testing / Test first, then treat / Hold ivermectin until Loa loa is excluded
- *It depends on:* country lived in, treatment given before departure, Loa loa risk area, pregnancy, age, eosinophil count
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: refugee health
- *Documents:* [Intestinal Parasites: refugee health domestic guidance](https://www.cdc.gov/immigrant-refugee-health/hcp/domestic-guidance/intestinal-parasites.html) (2025)
- <sub>`public-035`, checked by an AI acting as a specialist</sub>

**Repeat the full tuberculosis work-up in a newcomer whose overseas X-ray was abnormal?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* New X-ray and sputum tests / New X-ray first, sputum if abnormal or symptoms / Accept recent overseas results and offer preventive treatment
- *It depends on:* overseas sputum and treatment papers, symptoms, HIV or diabetes, new blood test, age, months since the last film
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: tuberculosis in newcomers
- <sub>`public-156`, checked by an AI acting as a specialist</sub>

**Which tests at the first visit for a newly arrived refugee or asylum seeker?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Full recommended test set now / Tests chosen from overseas records and risk / Urgent needs first, the rest at a booked visit
- *It depends on:* age and pregnancy, countries lived in or crossed, overseas medical papers, treatment before departure, symptoms, consent and interpreter
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: refugee health; AAP: immigrant child health
- <sub>`public-157`, checked by an AI acting as a specialist</sub>

**Accept overseas vaccine papers, test antibodies or vaccinate a newly arrived child again?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Accept valid written doses and fill gaps / Vaccinate again without tests / Check antibodies for chosen diseases
- *It depends on:* written dates, ages and intervals, vaccine names, age, disease history, chance of return, test cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: general best practices for immunization; AAP: immunization of internationally adopted and refugee children
- *Documents:* [General Best Practice Guidelines for Immunization](https://www.cdc.gov/vaccines/hcp/acip-recs/general-recs/downloads/general-recs.pdf) (2022)
- <sub>`public-158`, checked by an AI acting as a specialist</sub>

**Reopen a sealed genital scar after female genital cutting, and when?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Open before pregnancy / Open in mid-pregnancy / Open during labor / No operation, support and pelvic care
- *It depends on:* type of cutting, pregnancy week, urine or period problems, pain, infections, the woman's wishes, privacy and interpreter
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* SOGC: female genital cutting
- <sub>`public-159`, checked by an AI acting as a specialist</sub>

**Repeat a blood lead test in a newly arrived child whose first result was low?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat after some months / Check the home and product sources too / No repeat when older and no exposure
- *It depends on:* age, months in the new home, home age and condition, traditional remedies or cookware, anemia, household member with high level
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: refugee lead screening; AAP: childhood lead exposure
- <sub>`public-160`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Nurse visits for new families</b> (1)</summary>

**Which pregnant patients get the few places in a nurse home visiting program?**

- *When:* Prevent and screen · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Offer a place now / Offer a lower-intensity program / Waiting list with phone check-ins
- *It depends on:* first baby, weeks of pregnancy, income and housing, age, depression or violence, already has other support
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HRSA: maternal and infant home visiting program
- <sub>`public-302`, draft</sub>

</details>

<details>
<summary><b>Outbreak control</b> (10)</summary>

**Give flu antivirals to every nursing home resident after two flu cases?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Preventive antiviral for all residents / Preventive antiviral on affected units only / Test and treat the ill only
- *It depends on:* confirmed cases, days between cases, units affected, kidney function, vaccine coverage, circulating strain resistance
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: influenza outbreaks in long-term care; IDSA: seasonal influenza
- *Documents:* [2018 Update on Diagnosis, Treatment, Chemoprophylaxis, and Institutional Outbreak Management…](https://www.idsociety.org/globalassets/idsa/practice-guidelines/2018-seasonal-influenza.pdf) (2018)
- *Also faced in:* [Geriatrics and palliative care](geriatrics-and-palliative-care.md)
- <sub>`public-036`, checked by an AI acting as a specialist</sub>

**Repeat facility-wide Candida auris swabs after a first new case?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Swab close contacts once / Repeat unit-wide swabs until rounds are clear / Swab linked facilities too
- *It depends on:* ventilator unit, shared equipment or dialysis chairs, days before isolation, new positives in the first round, transfers in and out, cleaning product
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: containment of resistant organisms
- *Documents:* [Candida auris Containment Responses in Health Care Facilities that Provide Hemodialysis…](https://doi.org/10.15585/mmwr.mm7425a1) (2025); [Interim Guidance for a Public Health Response to Contain Novel or Targeted Multidrug-resistant…](https://www.cdc.gov/hai/containment/guidelines.html) (2022)
- <sub>`public-161`, checked by an AI acting as a specialist</sub>

**Swab residents and staff after invasive group A strep in a nursing home?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Review cases and watch closely / Swab residents and linked staff, then treat carriers / Preventive antibiotics for the unit without swabs
- *It depends on:* cases in recent months, wound care links, matching strains, staff with sore throat or skin lesions, shared unit, deaths
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: group A strep in long-term care
- <sub>`public-162`, checked by an AI acting as a specialist</sub>

**Test all residents and staff, or only close contacts, after one nursing home COVID case?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Test close contacts in rounds / Test the whole unit in rounds / Test the whole building
- *It depends on:* unit layout, staff shared across units, contacts identifiable, days since exposure, residents' frailty, test supply
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: COVID-19 infection control in nursing homes
- <sub>`public-163`, checked by an AI acting as a specialist</sub>

**Investigate this rise in case reports as a true outbreak?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Launch an investigation / Verify laboratory and reporting data first / Keep watching
- *It depends on:* expected count, change in testing or reporting, shared time and place, strain or genome match, severity
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* CDC: outbreak investigation; CSTE: surveillance case definitions
- <sub>`public-037`, checked by an AI acting as a specialist</sub>

**Notify and test past patients after unsafe injections at a clinic?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Notify and test all exposed patients / Investigate known infections first / Notify only the highest-risk procedures or dates
- *It depends on:* syringe or vial reuse seen, linked hepatitis B or C cases, years of unsafe practice, records available, genome match, drug theft by staff
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: patient notification after unsafe injections
- <sub>`public-164`, checked by an AI acting as a specialist</sub>

**Shut off or treat a building's water after linked Legionella cases?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Restrict water and treat now / Test first with filters fitted / Shut down the suspect device
- *It depends on:* number of cases, time spent on site, water test results, immune-suppressed residents, cooling tower nearby
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: Legionella investigation
- <sub>`public-039`, checked by an AI acting as a specialist</sub>

**Warn the public about a suspected food source before laboratory proof?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Warn now / Quietly trace and test first / Ask the firm for a voluntary recall
- *It depends on:* strength of interview data, severity of illness, product still on sale, genome match, harm if wrong
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: foodborne outbreak response; FDA: food recalls
- <sub>`public-038`, checked by an AI acting as a specialist</sub>

**Declare this outbreak over?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Declare over and lift controls / Wait through two incubation periods / Lift controls in steps and keep testing
- *It depends on:* days since last case, longest incubation period, carriers without symptoms, testing still active, source removed, new admissions at risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: outbreak investigation
- <sub>`public-165`, checked by an AI acting as a specialist</sub>

**Let a food handler or childcare child return after an infectious diarrhea?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Return when well / Exclude until clearance tests / Move to non-food work
- *It depends on:* organism, days since symptoms ended, clearance tests, job or age, hygiene, state rules
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* CDC: enteric disease exclusion; FDA: Food Code
- <sub>`public-040`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Overuse injury at work</b> (4)</summary>

**Redesign a job after several workers report the same strain, or treat cases one by one?**

- *When:* Prevent and screen · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Treat each case and watch / Job analysis and redesign / Stop the task until it is fixed
- *It depends on:* number of cases and dates, shared task, force and lifting load, injury records, fix available, production limits
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIOSH: ergonomics; OSHA: ergonomics
- <sub>`public-166`, checked by an AI acting as a specialist</sub>

**Change the job task, or treat alone, for tendon pain from repetitive hand or elbow work?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Treat and keep the task / Change the task plus splint or exercise therapy / Refer for injection or surgical opinion
- *It depends on:* force and repetition, weeks of pain, grip strength, splint or therapy tried, modified work offered, second job
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOEM: hand, wrist and forearm disorders; ACOEM: elbow disorders
- <sub>`public-167`, checked by an AI acting as a specialist</sub>

**Which first step for neck and arm pain in a desk worker?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Workstation change plus exercise / Physical therapy referral / Prompt imaging or specialist for weakness
- *It depends on:* arm weakness or numbness, weeks of pain, screen and chair setup, stress and sleep, hours at the desk, past neck injury
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOEM: cervical and thoracic spine disorders
- <sub>`public-168`, checked by an AI acting as a specialist</sub>

**Take a worker with white, numb fingers off vibrating tools?**

- *When:* Monitor · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Continue with low-vibration tools and time limits / Move off vibrating tools / Refer for circulation and nerve tests
- *It depends on:* frequency and extent of blanching, constant numbness, grip and dexterity, daily tool hours, nicotine use, autoimmune signs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIOSH: hand-arm vibration
- <sub>`public-169`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Partner notification</b> (4)</summary>

**Which cases get staff partner tracing first when the team can't reach everyone?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Early syphilis and pregnancy first / New HIV diagnoses first / Suspected resistant gonorrhea first / Patient-led notification for the rest
- *It depends on:* syphilis stage, pregnancy or pregnant partner, new HIV diagnosis, HIV viral load, suspected resistant gonorrhea, days since diagnosis
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: partner services
- *Documents:* [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021)
- <sub>`public-170`, checked by an AI acting as a specialist</sub>

**How to notify partners when the patient fears violence?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Delay with a safety plan and advocate / Health department notice that hides the source and date / No notice to that partner, with a revisit date
- *It depends on:* past or threatened harm, partner able to guess the source, partner pregnant, children at home, exposure date, patient's wishes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CDC: partner services
- *Documents:* [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021)
- <sub>`public-171`, checked by an AI acting as a specialist</sub>

**How to respond when HIV gene sequences show a fast-growing cluster?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Contact members to reconnect care and trace partners / Widen testing, prevention drugs and syringe supply without contacting members / Keep watching the cluster
- *It depends on:* cluster size and growth, share with unsuppressed virus, needle sharing, privacy law, community trust, local prevention drug access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: HIV cluster detection and response
- <sub>`public-172`, checked by an AI acting as a specialist</sub>

**What next when a patient refuses to name sexual partners?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Respect refusal and give anonymous messaging tools / Second talk with a trained specialist / Health department uses details already on file / Test the wider social group instead
- *It depends on:* reason for refusal, disease and stage, pregnant or unaware partner, contact only by app, minors involved, state duty-to-notify law
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CDC: partner services
- *Documents:* [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021)
- <sub>`public-173`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pertussis contacts</b> (3)</summary>

**Give preventive antibiotics to people exposed to whooping cough?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat household and high-risk contacts / Watch for cough and treat early / Treat a whole defined setting
- *It depends on:* infant under 12 months at home, third trimester, days since cough began, chronic lung disease, household contact
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: pertussis post-exposure prophylaxis; AAP: pertussis
- <sub>`public-041`, checked by an AI acting as a specialist</sub>

**How to protect a newborn when the mother is exposed to whooping cough late in pregnancy?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Preventive antibiotic for mother and household / Antibiotic plus the pregnancy booster if not yet given / Booster only because exposure was brief
- *It depends on:* weeks of pregnancy, vaccine this pregnancy, household case, days since exposure, mother coughing, sick siblings
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: pertussis post-exposure prophylaxis; ACOG: Tdap in pregnancy
- <sub>`public-174`, checked by an AI acting as a specialist</sub>

**Test, treat or both when a contact of whooping cough starts to cough?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat now and swab / Swab and treat if positive / No drugs because cough is weeks old
- *It depends on:* days of cough, infant or pregnant person at home, health or child care job, age, vaccine record, heart rhythm drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: pertussis; AAP: pertussis
- <sub>`public-175`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>PFAS exposure</b> (2)</summary>

**Order a PFAS blood test for a patient worried about contaminated water?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No test, reduce exposure / Blood test after discussing its limits / Refer to environmental medicine
- *It depends on:* water test results, years of exposure, firefighting or chemical work, pregnancy or breastfeeding, how the result would change care, cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATSDR: PFAS information for clinicians
- <sub>`public-066`, checked by an AI acting as a specialist</sub>

**Add extra screening tests when a patient's PFAS blood level is high?**

- *When:* Risk and prognosis · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Usual age-based care only / Lipid check plus exposure reduction / Add thyroid, kidney and testicular checks
- *It depends on:* summed PFAS level, age, pregnancy, lipid results, thyroid symptoms, kidney or testicular symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATSDR: PFAS information for clinicians; NASEM: PFAS testing and clinical follow-up
- <sub>`public-067`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Plague, tularemia or hantavirus</b> (5)</summary>

**Give antibiotics to contacts of a patient with plague pneumonia?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Preventive antibiotic now / Fever watch only / Isolate and treat because ill
- *It depends on:* distance and time together, patient's hours on treatment, mask use, days since contact, pregnancy, fever or cough
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: plague
- <sub>`public-176`, checked by an AI acting as a specialist</sub>

**Give preventive antibiotics after a laboratory or animal exposure to tularemia?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Preventive antibiotic / Fever watch without drugs / Treat and test because ill
- *It depends on:* open culture handling, needlestick, bite or splash, proven infection in the animal, days since exposure, pregnancy, able to report fever
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: tularemia
- *Documents:* [Tularemia Antimicrobial Treatment and Prophylaxis: CDC Recommendations for Naturally Acquired…](https://doi.org/10.15585/mmwr.rr7402a1) (2025)
- <sub>`public-177`, checked by an AI acting as a specialist</sub>

**Isolate and treat for plague before proof?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Isolate, sample and start plague antibiotics now / Sample first and treat usual causes / Usual care because exposure is absent
- *It depends on:* swollen painful node, bloody cough, fleas or dead rodents, sick cat, travel to a plague area, shock
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: plague
- <sub>`public-178`, checked by an AI acting as a specialist</sub>

**Keep a well high-risk Andes virus contact at home or in a quarantine unit?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Home with limits and daily checks / National or local quarantine unit / Symptom watch only because low risk
- *It depends on:* type and length of exposure, days since exposure, separate room, distance to a critical care hospital, daily checks reliable, others at home
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CDC: Andes virus contacts; PHAC: Andes virus contacts
- *Documents:* [Interim Guidance for Public Health Assessment and Management of People with Potential Exposure…](https://www.cdc.gov/hantavirus/php/emergency-guidance/index.html) (2026); [Hantavirus Outbreak Caused by Andes Virus Linked to International Cruise Ship Travel - United…](https://doi.org/10.15585/mmwr.mm7543a1) (2026); [Interim guidance: Public health management of contacts of Andes virus cases from MV Hondius…](https://www.canada.ca/en/public-health/services/diseases/hantaviruses/health-professionals-treating-hantavirus-infection/interim-guidance-public-health-management-contacts-andes-virus-cases-mv-hondius-cruise-ship.html) (2026)
- <sub>`public-179`, checked by an AI acting as a specialist</sub>

**Move early to a heart-lung bypass center for suspected hantavirus lung disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transfer now before collapse / Stay in local ICU with hourly checks / Test and watch on the ward because oxygen is normal
- *It depends on:* rodent exposure or Andes contact, falling platelets, rising oxygen need, blood pressure, transport time, bed at a specialist center
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: hantavirus pulmonary syndrome
- <sub>`public-180`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Polio or diphtheria case</b> (5)</summary>

**Give a fully vaccinated adult a polio booster?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* One booster now / No booster / Complete the primary series because records are lacking
- *It depends on:* travel to a polio area, contact with a case, stool specimen work, earlier adult booster, length of stay, proof of full series
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: polio vaccination in adults
- *Documents:* [Use of Inactivated Polio Vaccine Among U.S. Adults: Updated Recommendations of the Advisory…](https://doi.org/10.15585/mmwr.mm7249a3) (2023)
- <sub>`public-181`, checked by an AI acting as a specialist</sub>

**How to protect close contacts of a diphtheria case?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Swab, antibiotics and booster if due / Swab and daily checks while the strain's toxin is tested / Isolate and treat because ill or carrying the germ
- *It depends on:* household or secretion contact, years since last booster, symptoms, health or food work, allergy, throat or skin disease in the case
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: diphtheria
- *Documents:* [Clinical Guidance for Diphtheria](https://www.cdc.gov/diphtheria/hcp/clinical-guidance/index.html); [Diphtheria: epidemiology and control in healthcare personnel](https://cdc.gov/infection-control/hcp/healthcare-personnel-epidemiology-control/diphtheria.html)
- <sub>`public-182`, checked by an AI acting as a specialist</sub>

**Test and report possible polio in a child with a suddenly limp leg?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Call public health, send stool and throat samples and image the spine / Work up Guillain-Barre and other causes first
- *It depends on:* lost reflexes with normal feeling, days since weakness, vaccine record, travel or visitors, breathing, virus found in local wastewater
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: acute flaccid myelitis; CDC: polio
- <sub>`public-183`, checked by an AI acting as a specialist</sub>

**Give diphtheria antitoxin for a throat membrane before culture proof?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Request antitoxin and start antibiotics now / Swabs and antibiotics while the toxin result returns / Treat another cause because diphtheria is unlikely
- *It depends on:* membrane beyond the tonsils, swollen neck, noisy breathing, travel or contact, vaccine record, horse serum reaction
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: diphtheria
- *Documents:* [Clinical Guidance for Diphtheria](https://www.cdc.gov/diphtheria/hcp/clinical-guidance/index.html)
- <sub>`public-184`, checked by an AI acting as a specialist</sub>

**Launch a catch-up campaign when poliovirus is found in wastewater?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Catch-up campaign with a clinician alert now / More sampling sites first / Extra dose for under-vaccinated districts only
- *It depends on:* repeat samples, vaccine-derived or wild type, local child coverage, link to a paralysis case, linked regions, trust in the community
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: polio
- <sub>`public-185`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pre-travel visit</b> (5)</summary>

**Advise parents to take a young baby to a high-risk country now, or to wait?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Travel with early vaccines and malaria protection / Postpone until more vaccines are given / Change the route or leave out high-risk areas
- *It depends on:* baby's age and weight, vaccines given so far, malaria and measles at destination, reason for the trip, medical care there, breastfeeding
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CDC: international travel with infants and children; AAP: immunization for international travel
- *Documents:* [CDC Yellow Book: Traveling Safely with Infants and Children](https://www.cdc.gov/yellow-book/hcp/family-travel/traveling-safely-with-infants-and-children.html) (2026); [CDC Yellow Book: Travel Vaccine Recommendations for Infants and Children](https://www.cdc.gov/yellow-book/hcp/family-travel/travel-vaccine-recommendations-for-infants-and-children.html) (2026)
- <sub>`public-186`, checked by an AI acting as a specialist</sub>

**Refer this traveler to a travel clinic, or give the pre-travel care here?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give the care here today / Refer to a travel medicine clinic / Start routine vaccines here and refer for the rest
- *It depends on:* destinations and remote stays, pregnancy or weak immunity, age, yellow fever vaccine needed, days to departure, clinician's travel experience
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: pre-travel consultation
- *Documents:* [CDC Yellow Book: The Pre-Travel Consultation](https://www.cdc.gov/yellow-book/hcp/preparing-international-travelers/the-pre-travel-consultation.html) (2026)
- <sub>`public-187`, checked by an AI acting as a specialist</sub>

**Which vaccines and drugs come first for a traveler leaving within a week?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Single-dose vaccines plus a malaria drug that starts at once / Add a shortened multi-dose series / Finish the series at the destination / Delay departure
- *It depends on:* hours or days to departure, destination and season, vaccine record, entry rules, length of stay, malaria risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: last-minute travelers
- *Documents:* [CDC Yellow Book: Last-Minute Travelers](https://www.cdc.gov/yellow-book/hcp/preparing-international-travelers/last-minute-travelers.html) (2026)
- <sub>`public-188`, checked by an AI acting as a specialist</sub>

**Advise buying medical evacuation cover for this trip?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Buy evacuation and medical cover / Medical cover only / Rely on existing cover after checking / Change the trip
- *It depends on:* destination's medical care, existing insurance abroad, age and illness, pregnancy, risky activities, cost the traveler can bear
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* CDC: travel insurance and medical evacuation; US Department of State: insurance abroad
- <sub>`public-307`, draft</sub>

**Which travelers get the earliest travel clinic visits?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Next open slot / Within two weeks / Routine slot / Phone or video visit now
- *It depends on:* days until departure, destination, pregnancy or weak immunity, vaccines that need several doses, visiting relatives, length of stay
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: pre-travel consultation
- <sub>`public-306`, draft</sub>

</details>

<details>
<summary><b>Public exposure notices</b> (1)</summary>

**Name the places a measles patient visited, or contact only the people known to be there?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Publish places and times / Contact known people only / Notify through the venue / Do both
- *It depends on:* able to list who was there, hours since the visit, vaccine cover in the area, size of the venue, patient could be identified, window for preventive treatment
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CDC: measles public health response; Local policy
- <sub>`public-285`, draft</sub>

</details>

<details>
<summary><b>Rabies exposure</b> (6)</summary>

**Continue, change or restart rabies treatment begun abroad?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue the United States schedule from the missed point / Restart with vaccine and immune globulin / Continue and check the antibody level
- *It depends on:* vaccine name and type, doses and dates, shot route, immune globulin given, days since bite, immune suppression
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: rabies post-exposure prophylaxis; CDC: rabies and travel
- *Documents:* [Rabies Post-exposure Prophylaxis Guidance](https://www.cdc.gov/rabies/hcp/clinical-care/post-exposure-prophylaxis.html) (2026); [Health Alert Network CDCHAN-00533: increase in rabies exposures and post-exposure prophylaxis…](https://www.cdc.gov/han/php/notices/han00533.html) (2026)
- <sub>`public-189`, checked by an AI acting as a specialist</sub>

**Delay rabies vaccine when immune globulin isn't available tonight?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaccine now and immune globulin within days / Transfer now for both / Vaccine only because previously vaccinated
- *It depends on:* earlier full vaccine series, hours to supply, bite to head or hand, animal risk, nearest stocked hospital, immune suppression
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: rabies post-exposure prophylaxis
- *Documents:* [Health Alert Network CDCHAN-00533: increase in rabies exposures and post-exposure prophylaxis…](https://www.cdc.gov/han/php/notices/han00533.html) (2026)
- <sub>`public-190`, checked by an AI acting as a specialist</sub>

**Give rabies vaccine before travel or animal work?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No vaccine, bite avoidance and a care plan / Two-dose series before departure / Series plus a later antibody check or booster for ongoing risk
- *It depends on:* dog rabies risk at destination, hours to care with immune globulin, length of stay, animal or cave contact, child traveler, weeks to departure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACIP: rabies prevention; CDC: rabies and travel
- <sub>`public-191`, checked by an AI acting as a specialist</sub>

**Treat for rabies when a bat was in the bedroom but no bite was seen?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Test the bat first / Start treatment now / Start and stop if the bat tests negative / No treatment, no contact likely
- *It depends on:* sleeping person, young child, unable to report contact, bat available for testing, wound found, earlier rabies vaccine
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: bats and rabies; ACIP: rabies prevention
- <sub>`public-042`, checked by an AI acting as a specialist</sub>

**Continue or restart the rabies vaccine series after a missed dose?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Give now and keep the remaining intervals / Restart the series / Stop because the animal is well or tested negative
- *It depends on:* doses given, days late, immune suppression, bite site, immune globulin given, animal result
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: rabies post-exposure prophylaxis
- *Documents:* [Health Alert Network CDCHAN-00533: increase in rabies exposures and post-exposure prophylaxis…](https://www.cdc.gov/han/php/notices/han00533.html) (2026)
- <sub>`public-192`, checked by an AI acting as a specialist</sub>

**How to adapt rabies treatment for a person with weak immunity?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Five-dose series, then antibody check / Pause the immune drug during the series / Extra doses because antibody is low
- *It depends on:* drug or disease, date of last immune drug, earlier rabies vaccine, bite severity, transplant, laboratory for antibody test
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: rabies post-exposure prophylaxis
- *Documents:* [Rabies Post-exposure Prophylaxis Guidance](https://www.cdc.gov/rabies/hcp/clinical-care/post-exposure-prophylaxis.html) (2026)
- <sub>`public-193`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Respirator use at work</b> (2)</summary>

**Send a respirator user for a fresh medical review before the next shift?**

- *When:* Risk and prognosis · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Stop use until reviewed / Review soon with limited use / Carry on to the routine date
- *It depends on:* new breathlessness or dizziness in use, answers on the questionnaire, job now heavier or hotter, new heart or lung diagnosis, supervisor concern
- *AI:* ● recommends. Today: early research
- *Guidance to check:* OSHA: respiratory protection
- <sub>`public-317`, draft</sub>

**Change the model, switch to a powered hood or move the worker when the fit test fails?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Try another size or model / Shave and retest / Loose-fitting powered respirator / Task without the hazard
- *It depends on:* facial hair, sizes and brands tried, face shape or weight change, glasses, hazard at work, breathing trouble
- *AI:* ● recommends. Today: early research
- *Guidance to check:* OSHA: respiratory protection; NIOSH: respirator fit testing
- <sub>`public-316`, draft</sub>

</details>

<details>
<summary><b>Respiratory season and pandemic response</b> (6)</summary>

**Require masks for everyone in clinics and hospitals this month?**

- *When:* Prevent and screen · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Masks for ill people and by choice / Staff masks during patient care / Everyone masked in care areas
- *It depends on:* local virus activity, staff absence, outbreaks inside, patients with weak immunity, harm to communication, season forecast
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: respiratory virus prevention in health care
- <sub>`public-194`, checked by an AI acting as a specialist</sub>

**Is a cluster of human bird flu cases a sign of person-to-person spread?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Raise the alarm and trace contacts as human spread / Complete exposure interviews and sequencing first / Manage as shared animal exposure
- *It depends on:* shared animal exposure, days between onsets, cases with no animal contact, genome changes, health worker illness, contact test results
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: novel influenza A investigations
- *Documents:* [Highly Pathogenic Avian Influenza A(H5N1) Virus: Interim Recommendations for Prevention,…](https://www.cdc.gov/bird-flu/prevention/hpai-interim-recommendations.html)
- <sub>`public-195`, checked by an AI acting as a specialist</sub>

**Open surge beds or postpone planned operations when forecasts show a heavy respiratory virus wave?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Keep the schedule and review the forecast weekly / Open surge beds and flex staff / Postpone selected operations
- *It depends on:* forecast admissions and error range, staffed beds free, staff sickness, share of children or frail elders, transfer options, harm of delayed operations
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: respiratory disease season outlook; ASPR: medical surge
- <sub>`public-261`, draft</sub>

**Close schools during a severe flu or new-virus wave?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Stay open with sick pupils home and cleaner air / Close single schools that can't run / Close the district early to slow spread
- *It depends on:* severity in children, share of pupils and staff absent, stage of the wave, meals and child care loss, local hospital strain, remote teaching
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: community mitigation for pandemic influenza
- <sub>`public-196`, checked by an AI acting as a specialist</sub>

**Who gets a scarce vaccine or antiviral first in a pandemic?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Highest risk of death first / Health and essential workers first / Hard-hit areas first / Lottery within a group
- *It depends on:* risk of death by age and illness, essential role, exposure at work, hard-hit neighborhoods, doses due, shelf life
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CDC: pandemic vaccine allocation; NASEM: equitable vaccine allocation
- <sub>`public-197`, checked by an AI acting as a specialist</sub>

**When may someone with flu or COVID return to work or school?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Return once better, with precautions / Stay home longer / Follow the stricter health care rule
- *It depends on:* hours without fever, symptom trend, high-risk people there, able to wear a mask, health care job, weak immunity
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: respiratory virus guidance
- <sub>`public-198`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>School health office</b> (3)</summary>

**Can a child with missing vaccine records start school today?**

- *When:* Prevent and screen · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Start on a conditional basis / Vaccinate on site today / Wait until records arrive / Look up the registry first
- *It depends on:* state grace period, homeless or foster status, doses in the registry, appointment booked, exemption on file, outbreak at the school
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* CDC: school vaccination requirements; AAP: school immunization
- <sub>`public-301`, draft</sub>

**Keep an unwell child in class, rest in the health office, call a parent or call 911?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Return to class / Rest and recheck / Call a parent to collect / Call 911
- *It depends on:* temperature, breathing, acts normally, vomiting or loose stools, known condition with a care plan, outbreak at school
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: school health and infectious disease exclusion; NASN: school nursing practice
- <sub>`public-299`, draft</sub>

**Let a child with live head lice stay in class today?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Stay and tell the parent at day's end / Go home at day's end and return after treatment / Check close contacts
- *It depends on:* live lice or only old eggs, head-to-head contact, past shaming, family able to treat, school rule, treatment begun
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: head lice; CDC: head lice in schools
- <sub>`public-300`, draft</sub>

</details>

<details>
<summary><b>Shelter, jail and dorm infections</b> (5)</summary>

**Which tuberculosis check on entry to a jail or shelter?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Symptom questions at the door / Chest X-ray at entry / Blood or skin test for longer stays / Separate and test today because of symptoms
- *It depends on:* length of stay, cough or weight loss, birth or past residence country, HIV, earlier test result, X-ray on site
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: tuberculosis in correctional facilities; NTCA: tuberculosis in homeless shelters
- <sub>`public-199`, checked by an AI acting as a specialist</sub>

**Move sick people to a separate hall during a shelter stomach or flu outbreak?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Separate hall by illness / Sick people stay in place, spaced and masked / Move the frailest people out to hotels or clinics
- *It depends on:* number ill, organism or test access, toilets available, space and staff, families and disability needs, frail residents
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: infection control in disaster shelters
- *Documents:* [Norovirus, COVID-19, and Influenza Outbreaks Among Residents and Staff Members at the Eaton…](https://doi.org/10.15585/mmwr.mm7526a2) (2026)
- <sub>`public-200`, checked by an AI acting as a specialist</sub>

**Stop transfers and new entries after chickenpox in a jail or detention unit?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Vaccinate and keep units open / Restrict only non-immune people / Lock the unit to transfers for the incubation period
- *It depends on:* people without immunity, pregnancy or weak immunity, days since rash began, court dates, vaccine supply, spare cells
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: varicella outbreak control
- <sub>`public-201`, checked by an AI acting as a specialist</sub>

**Treat a whole shelter or jail unit after several scabies cases?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ivermectin for the whole unit, with skin cream for those who can't take it / Treat cases and close contacts only / Skin-check the whole unit first, then treat cases and contacts
- *It depends on:* number and spread of cases, crusted case, pregnancy, small children, bed turnover, laundry capacity
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: scabies
- *Documents:* [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021)
- <sub>`public-202`, checked by an AI acting as a specialist</sub>

**Vaccinate a whole shelter against measles after one case, before records are checked?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaccinate all eligible people now / Check records and vaccinate those without proof / Vaccinate and add immune globulin for those who can't have the vaccine
- *It depends on:* people sharing air, share with proof of vaccine, days since exposure, pregnancy, babies under 6 months, immune suppression
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: measles outbreak control
- *Documents:* [Measles Outbreak Associated with a Migrant Shelter - Chicago, Illinois, February-May 2024](https://doi.org/10.15585/mmwr.mm7319a1) (2024)
- <sub>`public-203`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Shift work and fatigue</b> (3)</summary>

**Take a pregnant worker off night or very long shifts?**

- *When:* Prevent and screen · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Keep the current shifts / Cut nights and long hours / Day shifts only
- *It depends on:* weeks of pregnancy, past miscarriage or preterm birth, nights a month, lifting and standing, sleep, worker wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: employment considerations during pregnancy
- <sub>`public-204`, checked by an AI acting as a specialist</sub>

**Stop a worker driving or running machines after a sleepy near-miss?**

- *When:* Risk and prognosis · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Safe ride home and rest before the next shift / Off safety-critical work until assessed / Continue with a fatigue plan
- *It depends on:* hours awake, recent shift length, sleep disorder signs, sedating medicines, job hazard, way home
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOEM: fatigue risk management
- <sub>`public-205`, checked by an AI acting as a specialist</sub>

**Add a wake-promoting drug for a sleepy night worker, or change sleep and schedule first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Schedule change, planned naps and bright light / Add a wake-promoting drug to these steps / Sleep study first
- *It depends on:* hours slept by day, snoring or apnea signs, shift pattern, heart disease or high blood pressure, pregnancy or hormonal birth control, job danger
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASM: shift work disorder
- *Documents:* [Management of shift work disorder: an American Academy of Sleep Medicine clinical practice…](https://doi.org/10.1007/s44470-026-00084-w) (2026)
- <sub>`public-206`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Soil, fish and well contamination</b> (5)</summary>

**Let a family garden and children play in soil near an old smelter or highway?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Continue with washing and raised beds / Cover soil and stop root crops until tested / Child blood lead test plus cleanup request
- *It depends on:* soil lead and arsenic results, child's age and hand-to-mouth habit, blood lead level, bare soil, crops grown, cleanup program
- *AI:* ● recommends. Today: early research
- *Guidance to check:* EPA: lead in soil; ATSDR: lead
- <sub>`public-207`, checked by an AI acting as a specialist</sub>

**Let a family mix infant formula with private well water?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Use it while yearly tests are clean / Bottled water until a test is back / Bottled water long term, or treat the well
- *It depends on:* last nitrate and germ test, baby's age, nearby farm or septic tank, recent flood, treatment system, breastfeeding
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: drinking water from private wells; EPA: private wells
- *Documents:* [Where We Stand: Testing of Well Water](https://www.healthychildren.org/english/safety-prevention/all-around/pages/where-we-stand-testing-of-well-water.aspx); [Private Wells and Drinking Water Safety and Infants](https://www.epa.gov/node/290481)
- <sub>`public-208`, checked by an AI acting as a specialist</sub>

**Which advice on locally caught fish for a pregnant or breastfeeding woman?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Eat low-mercury choices each week / Skip local catch until the advisory is checked / Stop high-mercury species and test mercury
- *It depends on:* species and size, water body advisory, meals a week, other fish eaten, family dependence on fishing, past mercury result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: advice about eating fish; EPA: fish advisories
- <sub>`public-209`, checked by an AI acting as a specialist</sub>

**Add metals to a private well test, or check germs and nitrate only?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Germs and nitrate yearly / Add arsenic, lead and manganese / Wider panel after a flood, spill or well damage
- *It depends on:* local rock and known arsenic areas, well age and depth, pregnancy or infant, mining or farming nearby, taste or stain, flood
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: drinking water from private wells; EPA: private wells
- *Documents:* [Where We Stand: Testing of Well Water](https://www.healthychildren.org/english/safety-prevention/all-around/pages/where-we-stand-testing-of-well-water.aspx); [News release on AAP policy statement Drinking Water from Private Wells and Risks to Children](https://www.nih.gov/node/17631); [Promoting Healthy Environments](https://downloads.aap.org/AAP/PDF/PromotingHealthyEnvironments.pdf)
- <sub>`public-210`, checked by an AI acting as a specialist</sub>

**Test family members for arsenic after a high well result?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Switch water, no body test / Urine arsenic by type / Urine test plus skin and nerve exam and referral
- *It depends on:* water level and years of use, pregnancy or young child, skin or nerve signs, seafood in the past days, date of water switch
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATSDR: arsenic; ACOEM: arsenic exposure
- *Documents:* [Arsenic Exposure, Assessment, Toxicity, Diagnosis, and Management: Guidance for Occupational…](https://doi.org/10.1097/jom.0000000000001485) (2018)
- <sub>`public-211`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Solvent and chemical exposure</b> (5)</summary>

**Let a pregnant or breastfeeding nurse or pharmacist keep handling hazardous cancer drugs?**

- *When:* Prevent and screen · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Continue with full protective controls / Stop mixing and spill work only / Move to duties without hazardous drugs
- *It depends on:* weeks of pregnancy, drug and task, closed-system devices, spill risk, other staff, worker wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIOSH: hazardous drugs in health care
- <sub>`public-212`, checked by an AI acting as a specialist</sub>

**Test or observe a worker who feels well after one brief chemical splash or fume exposure?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No tests, with written return advice / Targeted blood or urine marker in its time window / Observe or treat now because harm can be delayed
- *It depends on:* chemical name and safety sheet, delayed harm known, amount and time, skin or eye contact, pregnancy, symptoms
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATSDR: medical management of chemical exposures
- <sub>`public-213`, checked by an AI acting as a specialist</sub>

**Attribute numb feet, tremor or memory trouble to years of solvent work?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Usual cause tests while exposure is cut / Add nerve or memory testing and exposure records / Move off solvents and refer to occupational medicine
- *It depends on:* solvent and dose, years exposed, alcohol use, diabetes and vitamin B12, timing against exposure, mood and sleep
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIOSH: organic solvents
- <sub>`public-214`, checked by an AI acting as a specialist</sub>

**Remove a pesticide handler from spraying when the cholinesterase level falls?**

- *When:* Monitor · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Retest and review work practices / Remove from handling until the level recovers / Remove and treat because of symptoms
- *It depends on:* percent fall from baseline, red cell or plasma enzyme, symptoms, pesticide class and hours handled, protective gear, state monitoring rule
- *AI:* ● recommends. Today: early research
- *Guidance to check:* EPA: pesticide poisonings; Washington L&amp;I: cholinesterase monitoring
- *Also faced in:* [Toxicology and poisoning](toxicology-and-poisoning.md)
- <sub>`public-215`, checked by an AI acting as a specialist</sub>

**Take a worker off benzene work when the blood count drifts down?**

- *When:* Monitor · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Repeat the count promptly before changing work / Remove from exposure and repeat / Remove and refer to a blood specialist
- *It depends on:* size and trend of the fall, cell lines affected, repeat count, air and urine readings, new drugs or infection, smoking
- *AI:* ● recommends. Today: early research
- *Guidance to check:* OSHA: benzene standard
- <sub>`public-216`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>State laboratory testing</b> (1)</summary>

**Does this sample qualify for free testing at the state public health laboratory?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Approve and ship / Ask for more facts or a better sample / Send to a commercial lab
- *It depends on:* symptoms fit the case definition, exposure or travel, test sold by commercial labs, sample type and age, outbreak link, treatment already begun
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APHL: public health laboratory testing; CDC: specimen submission
- <sub>`public-283`, draft</sub>

</details>

<details>
<summary><b>Syphilis in a community</b> (4)</summary>

**Offer doxycycline after sex to prevent syphilis and other infections?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Offer a supply with regular testing / Discuss and decide together for groups without trial data / No doxycycline, testing and condoms
- *It depends on:* bacterial infection in the past year, sex of partners, pregnancy potential, local syphilis rate, other drugs, resistance concern
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: doxycycline post-exposure prophylaxis
- *Documents:* [CDC Clinical Guidelines on the Use of Doxycycline Postexposure Prophylaxis for Bacterial…](https://doi.org/10.15585/mmwr.rr7302a1) (2024)
- <sub>`public-217`, checked by an AI acting as a specialist</sub>

**Test every pregnancy for syphilis three times in this area, or only by risk?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Test all at first visit, third trimester and birth / First visit for all, repeats by risk / Also test at any emergency visit in pregnancy
- *It depends on:* county syphilis rate, congenital cases, state law, late or no prenatal care, drug use, new partners
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: syphilis screening in pregnancy; CDC: sexually transmitted infections
- *Documents:* [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021)
- <sub>`public-218`, checked by an AI acting as a specialist</sub>

**Treat on the spot after a reactive rapid syphilis test in outreach?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat now and draw confirming blood / Draw blood and treat on return / Check the registry first because treated before
- *It depends on:* pregnancy, past syphilis treatment, sore or rash, known exposure, chance of return, penicillin allergy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: sexually transmitted infections
- *Documents:* [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021)
- <sub>`public-219`, checked by an AI acting as a specialist</sub>

**Who gets long-acting penicillin injections first during a shortage?**

- *When:* Choose treatment · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Hold penicillin for pregnancy and exposed babies, doxycycline for others / Penicillin also for those who can't take doxycycline / FDA-allowed imported penicillin for all
- *It depends on:* pregnancy, exposed baby, syphilis stage, HIV, able to take doxycycline, doses and imported product in stock
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: syphilis treatment during shortages; FDA: drug shortages
- <sub>`public-220`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Travel vaccines</b> (3)</summary>

**Give chikungunya vaccine before this trip?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bite prevention only / Vaccinate with the virus-like particle vaccine / Postpone travel
- *It depends on:* current outbreak at destination, length of stay, age 12 or over, pregnancy, immune status, days until departure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: chikungunya vaccine for travelers; FDA: Vimkunya label
- *Documents:* [FDA Update on the Safety of Ixchiq (Chikungunya Vaccine, Live)](https://www.fda.gov/safety/medical-product-safety-information/fda-update-safety-ixchiq-chikungunya-vaccine-live-fda-suspends-biologics-license-fda-safety) (2025)
- <sub>`public-044`, checked by an AI acting as a specialist</sub>

**Give meningococcal vaccine before travel to the African meningitis belt or the Hajj?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Four-group vaccine now / Booster because the last dose is old / No vaccine because outside the area and season
- *It depends on:* destination and season, entry rule, years since last dose, age, spleen or complement problem, close contact with local people
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: meningococcal vaccination for travelers
- <sub>`public-221`, checked by an AI acting as a specialist</sub>

**Which hepatitis B vaccine schedule for a traveler leaving within a month?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Two-dose vaccine finished before departure / Fast combined hepatitis A and B schedule with a later booster / Start the usual series and finish after return
- *It depends on:* days to departure, age, pregnancy, past doses, care or blood contact expected abroad, hepatitis A vaccine also due
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: hepatitis B vaccination; CDC: last-minute travelers
- *Documents:* [CDC Yellow Book: Last-Minute Travelers](https://www.cdc.gov/yellow-book/hcp/preparing-international-travelers/last-minute-travelers.html) (2026)
- <sub>`public-272`, draft</sub>

</details>

<details>
<summary><b>Travel with chronic illness</b> (5)</summary>

**Let a traveler carry opioid, stimulant or sedative medicine abroad?**

- *When:* Prevent and screen · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Carry a permitted amount with a letter / Get an official permit first / Change to a permitted drug well before travel / Change the itinerary
- *It depends on:* drug and amount, laws in each country including transit, length of trip, letter and original package, addiction treatment, safe substitute
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: traveling abroad with medicine
- <sub>`public-222`, checked by an AI acting as a specialist</sub>

**Support a holiday abroad for a person on dialysis?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Book dialysis at a vetted center / Choose a trip near a trusted center / Postpone the trip
- *It depends on:* dialysis place confirmed abroad, hepatitis B status and vaccine, fluid gains and stability, transplant waiting list, funding, infection control there
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CDC: travelers with chronic illness
- *Documents:* [CDC Yellow Book: Travelers with Chronic Illnesses](https://www.cdc.gov/yellow-book/hcp/travelers-with-additional-considerations/travelers-with-chronic-illnesses.html) (2026)
- <sub>`public-223`, checked by an AI acting as a specialist</sub>

**Clear a person with a long-term illness for a remote expedition?**

- *When:* Risk and prognosis · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Clear with a written care plan / Further tests before deciding / Advise a shorter or supported trip / Advise against going
- *It depends on:* condition and last flare, exercise ability, hours to rescue and hospital, altitude or cold, medicine supply, team medical skill
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: adventure travel
- *Documents:* [CDC Yellow Book: Adventure Travel](https://www.cdc.gov/yellow-book/hcp/travel-for-work-other/adventure-travel.html) (2026)
- <sub>`public-224`, checked by an AI acting as a specialist</sub>

**Clear a traveler with asthma, heart disease or diabetes to scuba dive?**

- *When:* Risk and prognosis · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Clear to dive within agreed limits / Hold until control is proven, then retest / Refer to a dive medicine doctor first / Advise against diving
- *It depends on:* lung function and recent attacks, exercise capacity, low sugars or seizures, hole in the heart or past decompression illness, medicines, dive depth and remoteness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: scuba diving; UHMS: diver medical screening
- <sub>`public-225`, checked by an AI acting as a specialist</sub>

**Change insulin doses when a traveler crosses several time zones?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Stay on home time for a short stay / Shift long-acting insulin in steps / Reset pump clock on arrival with extra checks
- *It depends on:* hours gained or lost, insulin types or pump, days at destination, past severe low sugars, meal and flight times, glucose sensor use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: travelers with chronic illness
- *Documents:* [CDC Yellow Book: Travelers with Chronic Illnesses](https://www.cdc.gov/yellow-book/hcp/travelers-with-additional-considerations/travelers-with-chronic-illnesses.html) (2026)
- <sub>`public-226`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Traveler with weak immunity</b> (3)</summary>

**Add immune globulin to hepatitis A vaccine before travel in a person with weak immunity?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaccine alone / Vaccine plus immune globulin / Check antibody and give more doses if low
- *It depends on:* degree of immune suppression, days to departure, past doses, antibody result, liver disease, length and area of travel
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: hepatitis A prevention
- *Documents:* [Prevention of Hepatitis A Virus Infection in the United States: Recommendations of the…](https://doi.org/10.15585/mmwr.rr6905a1) (2020); [CDC Yellow Book: Immunocompromised Travelers](https://www.cdc.gov/yellow-book/hcp/travelers-with-additional-considerations/immunocompromised-travelers.html) (2026)
- <sub>`public-227`, checked by an AI acting as a specialist</sub>

**Postpone a high-risk trip after a transplant or strong immune-suppressing treatment?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Travel now with an agreed plan / Delay until immunity recovers / Choose a lower-risk destination
- *It depends on:* months since transplant or last dose, current drugs, live vaccines needed, disease outbreaks there, care at destination, reason for travel
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: immunocompromised travelers; AST: travel after organ transplant
- *Documents:* [CDC Yellow Book: Immunocompromised Travelers](https://www.cdc.gov/yellow-book/hcp/travelers-with-additional-considerations/immunocompromised-travelers.html) (2026)
- <sub>`public-228`, checked by an AI acting as a specialist</sub>

**Which malaria prevention drug for a traveler on HIV or transplant drugs?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Atovaquone-proguanil / Doxycycline / Mefloquine with drug level checks
- *It depends on:* exact HIV or transplant drugs, heart rhythm interval, kidney function, destination resistance, sun exposure, time to check drug levels
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: immunocompromised travelers; NIH: HIV opportunistic infections
- *Documents:* [CDC Yellow Book: Immunocompromised Travelers](https://www.cdc.gov/yellow-book/hcp/travelers-with-additional-considerations/immunocompromised-travelers.html) (2026)
- <sub>`public-229`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Travelers' diarrhea</b> (3)</summary>

**Give a daily drug to prevent diarrhea on a short, high-stakes trip?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Food and hand care only / Daily bismuth / Preventive rifaximin for a high-risk traveler
- *It depends on:* trip length and purpose, bowel or kidney disease, weak immunity, aspirin allergy or anticoagulant, pregnancy, resistance at destination
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISTM: travelers' diarrhea; CDC: travelers' diarrhea
- *Documents:* [Guidelines for the prevention and treatment of travelers' diarrhea: a graded expert panel…](https://doi.org/10.1093/jtm/tax026) (2017)
- <sub>`public-230`, checked by an AI acting as a specialist</sub>

**Prescribe antibiotics for a traveler to carry in case of diarrhea?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fluids and loperamide only / Standby azithromycin / Standby rifamycin drug
- *It depends on:* destination, access to care, immune suppression, bowel disease, heart rhythm drugs, resistance pattern
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: travelers' diarrhea; ACG: acute diarrhea in adults
- *Documents:* [Guidelines for the prevention and treatment of travelers' diarrhea: a graded expert panel…](https://doi.org/10.1093/jtm/tax026) (2017)
- <sub>`public-045`, checked by an AI acting as a specialist</sub>

**Take the carried antibiotic, stick to fluids or seek care for diarrhea on a trip?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fluids with or without loperamide / Start the carried antibiotic / Seek care today
- *It depends on:* blood or high fever, stools and disruption to plans, dehydration, inflammatory bowel disease, age or pregnancy, hours to a clinic
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISTM: travelers' diarrhea; CDC: travelers' diarrhea
- *Documents:* [Guidelines for the prevention and treatment of travelers' diarrhea: a graded expert panel…](https://doi.org/10.1093/jtm/tax026) (2017)
- <sub>`public-231`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Tuberculosis checks for health workers</b> (1)</summary>

**Test this health worker for tuberculosis every year, or only after an exposure?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Yearly symptom questions and teaching only / Test after the exposure / Yearly test for a high-risk group
- *It depends on:* first test result, unit worked in, known exposure, spread in the facility, time lived abroad, symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: tuberculosis screening of health care personnel
- *Documents:* [Tuberculosis Screening, Testing, and Treatment of U.S. Health Care Personnel: Recommendations…](https://doi.org/10.15585/mmwr.mm6819a3) (2019)
- <sub>`public-289`, draft</sub>

</details>

<details>
<summary><b>Tuberculosis contacts</b> (8)</summary>

**Give full preventive treatment to a contact with HIV whose tuberculosis tests are negative?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Full preventive course once disease is excluded / Treat only until the repeat test / Watch with repeat tests / Investigate further for active disease
- *It depends on:* HIV control and immune cell count, closeness of contact, chest X-ray, symptoms, drug interactions, source drug resistance
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: tuberculosis contact investigation; HHS: opportunistic infections in HIV
- *Documents:* [Essential Components of a Public Health Tuberculosis Prevention, Control, and Elimination…](https://doi.org/10.15585/mmwr.rr6907a1) (2020); [Guidelines for the Treatment of Latent Tuberculosis Infection: Recommendations from the…](https://doi.org/10.15585/mmwr.rr6901a1) (2020)
- <sub>`public-232`, checked by an AI acting as a specialist</sub>

**Start preventive tuberculosis drugs now or after birth in a newly infected pregnant contact?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start during pregnancy with liver checks / Wait until after birth / Investigate for active disease first
- *It depends on:* recent test conversion, HIV or immune suppression, weeks of pregnancy, liver disease, chest X-ray, source drug resistance
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: tuberculosis and pregnancy
- *Documents:* [Guidelines for the Treatment of Latent Tuberculosis Infection: Recommendations from the…](https://doi.org/10.15585/mmwr.rr6901a1) (2020)
- <sub>`public-233`, checked by an AI acting as a specialist</sub>

**Start tuberculosis drugs in a young child contact whose first test is negative?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Treat until the repeat test once disease is excluded / Repeat the test without drugs / Investigate further for active disease / Ask an expert because the source is resistant
- *It depends on:* age under 5, HIV or immune suppression, closeness of contact, weeks since last exposure, chest X-ray and exam, source drug resistance
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: tuberculosis contact investigation; AAP: tuberculosis
- *Documents:* [Essential Components of a Public Health Tuberculosis Prevention, Control, and Elimination…](https://doi.org/10.15585/mmwr.rr6907a1) (2020)
- <sub>`public-046`, checked by an AI acting as a specialist</sub>

**Trace airline passengers after a tuberculosis patient flew?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Trace nearby rows / Trace nobody / Trace more widely because of resistant or very infectious disease
- *It depends on:* flight hours, months since flight, smear and cavities, drug resistance, seat map available, evidence of spread to closer contacts
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: contact investigation on aircraft
- <sub>`public-234`, checked by an AI acting as a specialist</sub>

**Widen tuberculosis contact testing beyond the household?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop at close contacts / Test workplace or school contacts / Test high-risk contacts only
- *It depends on:* smear result, cavities on X-ray, infection rate in close contacts, shared air space, vulnerable contacts
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: tuberculosis contact investigation
- *Documents:* [Essential Components of a Public Health Tuberculosis Prevention, Control, and Elimination…](https://doi.org/10.15585/mmwr.rr6907a1) (2020)
- <sub>`public-047`, checked by an AI acting as a specialist</sub>

**Which newcomers with a positive tuberculosis blood test get nurse-supported preventive treatment first?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Nurse case management and observed doses now / Clinic referral with reminder calls / Yearly symptom check when risk is low or liver harm is likely
- *It depends on:* five-year risk score, strength of the test result, years since arrival and birth country, known contact or X-ray scarring, HIV or weak immunity, liver risk
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* CDC: latent tuberculosis infection; NTCA: latent tuberculosis treatment
- *Documents:* [Guidelines for the Treatment of Latent Tuberculosis Infection: Recommendations from the…](https://doi.org/10.15585/mmwr.rr6901a1) (2020); [Discovery and validation of a personalized risk predictor for incident tuberculosis in low…](https://doi.org/10.1038/s41591-020-1076-0) (2020)
- <sub>`public-256`, draft</sub>

**Which tuberculosis contacts should be seen first?**

- *When:* Choose treatment · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* See within days / See within two weeks / Test after closer contacts are done
- *It depends on:* hours spent together, age under five, HIV or weak immunity, patient's sputum result, cough already, shared small space
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NTCA: tuberculosis contact investigation; CDC: tuberculosis contact investigation
- <sub>`public-286`, draft</sub>

**Test a tuberculosis contact again after a first negative test, and when?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat after the waiting period / Evaluate now for symptoms / Restart the clock after more exposure / No repeat
- *It depends on:* date of last exposure, still living together, weak immunity, type of first test, symptoms since, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: tuberculosis contact investigation
- <sub>`public-288`, draft</sub>

</details>

<details>
<summary><b>Tuberculosis treatment support</b> (1)</summary>

**Watch tuberculosis doses by video, in person or a mix?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Video for all doses / In person for all doses / In person first, then video / Home visits plus video on weekends
- *It depends on:* phone and data access, missed doses, side effects, drug resistance, injected drugs or hospital-only care, privacy at home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: video directly observed therapy
- *Documents:* [Recommendations for Use of Video Directly Observed Therapy During Tuberculosis Treatment -…](https://doi.org/10.15585/mmwr.mm7212a4) (2023)
- <sub>`public-287`, draft</sub>

</details>

<details>
<summary><b>Typhoid, cholera and encephalitis vaccines</b> (5)</summary>

**Give Japanese encephalitis vaccine for travel in Asia?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bite prevention only / Full vaccine series / Shortened series for a late departure / Booster after an earlier series
- *It depends on:* total weeks in the area, season, rural or outdoor nights, bed net or screened room, repeat travel plans, earlier doses
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Japanese encephalitis vaccination
- *Documents:* [Japanese Encephalitis Vaccine: Recommendations of the Advisory Committee on Immunization…](https://doi.org/10.15585/mmwr.rr6802a1) (2019)
- <sub>`public-235`, checked by an AI acting as a specialist</sub>

**Give oral cholera vaccine before this trip?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Safe water and rehydration salts only / Vaccinate now / Vaccinate after an antibiotic-free gap
- *It depends on:* active cholera at destination, aid or health work, access to clean water and care, age 2 to 64, heart or kidney disease, antibiotics in the past 14 days
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: cholera vaccination
- *Documents:* [CDC Yellow Book: Vaccination and Immunoprophylaxis, General Principles](https://www.cdc.gov/yellow-book/hcp/preparing-international-travelers/vaccination-and-immunoprophylaxis-general-principles.html) (2026); [Cholera Vaccine: Recommendations of the Advisory Committee on Immunization Practices, 2022](https://doi.org/10.15585/mmwr.rr7102a1) (2022)
- <sub>`public-236`, checked by an AI acting as a specialist</sub>

**Give tick-borne encephalitis vaccine before a trip or move to Europe or Asia?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Tick bite prevention only / Start the series before departure / Finish or start the series at the destination
- *It depends on:* affected region, season, hiking or camping plans, length of stay, weeks left for the series, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: tick-borne encephalitis vaccination
- *Documents:* [Tick-Borne Encephalitis Vaccine: Recommendations of the Advisory Committee on Immunization…](https://doi.org/10.15585/mmwr.rr7205a1) (2023)
- <sub>`public-237`, checked by an AI acting as a specialist</sub>

**Give typhoid vaccine for this trip?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaccinate / Repeat the vaccine because protection has worn off / Food and water care only
- *It depends on:* destination and resistant-strain area, rural stay or visiting relatives, length of stay, age, date of last typhoid vaccine, stomach acid drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: typhoid vaccination for travelers
- *Documents:* [CDC Yellow Book: Travel Vaccine Recommendations for Infants and Children](https://www.cdc.gov/yellow-book/hcp/family-travel/travel-vaccine-recommendations-for-infants-and-children.html) (2026); [CDC Yellow Book: Travel Health Advice for Resource-Limited Travelers](https://www.cdc.gov/yellow-book/hcp/preparing-international-travelers/travel-health-advice-for-resource-limited-travelers.html) (2026); [CDC Yellow Book: China](https://www.cdc.gov/yellow-book/hcp/asia/china.html) (2026)
- <sub>`public-238`, checked by an AI acting as a specialist</sub>

**Which typhoid vaccine: the injected shot or live oral capsules?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Injected shot / Oral capsules
- *It depends on:* age, immune suppression, pregnancy, days to departure, current antibiotics, able to store and finish the capsules
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: typhoid vaccination for travelers
- *Documents:* [CDC Yellow Book: Immunocompromised Travelers](https://www.cdc.gov/yellow-book/hcp/travelers-with-additional-considerations/immunocompromised-travelers.html) (2026)
- <sub>`public-239`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Vaccine clinics</b> (2)</summary>

**Which neighborhoods get the mobile vaccine van this week?**

- *When:* Prevent and screen · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Send the van to the area with lowest cover / Send it where cases are rising / Split the week between areas / Use a fixed clinic or home visits instead
- *It depends on:* vaccine cover by area, recent cases, distance to a clinic, trusted host, past turnout, staff languages
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: immunization coverage and access
- <sub>`public-292`, draft</sub>

**Who gets the opened vaccine doses left at closing time?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Call the standby list by risk / Offer to eligible people on site / Record as waste
- *It depends on:* minutes until the vial expires, standby list, age and risk, due for this dose, can arrive in time, any reason not to have it
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* CDC: vaccine storage and handling; Local policy
- <sub>`public-291`, draft</sub>

</details>

<details>
<summary><b>Vaccine safety</b> (10)</summary>

**Give a flu vaccine to a person who has had Guillain-Barre syndrome?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaccinate / Do not vaccinate, plan early antiviral / Neurology advice first
- *It depends on:* weeks between an earlier vaccine and illness, other cause found, recovery, heart or lung risk, age, flu season activity
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: influenza vaccination
- *Documents:* [Recommended Adult Immunization Schedule for ages 19 years or older; 2025 U.S.](https://www.cdc.gov/vaccines/hcp/imz-schedules/downloads/adult/adult-combined-schedule.pdf) (2025)
- <sub>`public-240`, checked by an AI acting as a specialist</sub>

**Give a toddler the combined measles-chickenpox shot, or two separate shots?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Two separate shots at one visit / Combined shot when the parent prefers it / Combined shot for a later dose
- *It depends on:* age, seizures in child or close family, first or second dose, parent preference, products in stock
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: measles and varicella vaccination; AAP: measles and varicella vaccines
- *Documents:* [Changes to CDC Vaccine Recommendations in 2025 and 2026](https://www.everycrsreport.com/files/2026-12-11_IN12684_d36d9b7b3d570de4f1810db6126a6b93fa773bc3.html) (2026); [Contraindications and Precautions, General Best Practices for Immunization](https://www.cdc.gov/vaccines/hcp/imz-best-practices/contraindications-precautions.html) (2024); [Pink Book Chapter 2: General Best Practice Guidance for Immunization](https://www.cdc.gov/pinkbook/hcp/table-of-contents/chapter-2-general-best-practice-guidance.html) (2026)
- <sub>`public-241`, checked by an AI acting as a specialist</sub>

**Give the next dose after a reaction to an earlier one?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give with longer observation / Allergy review first / Switch product / Stop the series
- *It depends on:* reaction type, time to onset, shared ingredients, disease risk now, neurologic event, doses left
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: vaccine contraindications and precautions; AAAAI: adverse reactions to vaccines
- *Documents:* [Contraindications and Precautions, General Best Practices for Immunization](https://www.cdc.gov/vaccines/hcp/imz-best-practices/contraindications-precautions.html) (2024)
- <sub>`public-048`, checked by an AI acting as a specialist</sub>

**Repeat a vaccine dose given too early, wrongly or after a refrigerator failure?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Count the dose / Repeat now / Repeat after the minimum interval
- *It depends on:* vaccine type, error, days early, storage temperature log, live or non-live, maker's stability data
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: general best practices for immunization; CDC: vaccine storage and handling
- *Documents:* [General Best Practice Guidelines for Immunization](https://www.cdc.gov/vaccines/hcp/acip-recs/general-recs/downloads/general-recs.pdf) (2022)
- <sub>`public-049`, checked by an AI acting as a specialist</sub>

**Treat collapse, hives or wheeze minutes after a vaccine as anaphylaxis?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Epinephrine now and call an ambulance / Lay flat and watch for simple fainting / Observe an isolated local reaction
- *It depends on:* time since the shot, skin signs, breathing, pulse rate, blood pressure, vomiting
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: anaphylaxis at vaccination sites; AAAAI/ACAAI: anaphylaxis
- *Documents:* [Anaphylaxis: A 2023 practice parameter update](https://doi.org/10.1016/j.anai.2023.09.015) (2024)
- <sub>`public-050`, checked by an AI acting as a specialist</sub>

**Vaccinate or refer first when a person reports gelatin allergy?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Refer to an allergist first / Give a gelatin-free product / Vaccinate in a monitored setting on specialist advice
- *It depends on:* reaction signs and timing, amount eaten, allergy test result, gelatin-free product available, disease risk now
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: general best practices for immunization; AAAAI: adverse reactions to vaccines
- *Documents:* [Pink Book Chapter 2: General Best Practice Guidance for Immunization](https://www.cdc.gov/pinkbook/hcp/table-of-contents/chapter-2-general-best-practice-guidance.html) (2026); [General Best Practice Guidelines for Immunization](https://www.cdc.gov/vaccines/hcp/acip-recs/general-recs/downloads/general-recs.pdf) (2022)
- <sub>`public-242`, checked by an AI acting as a specialist</sub>

**Test the heart when a young person has chest pain days after an mRNA vaccine?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Same-day ECG and troponin / Emergency department with heart monitoring and ultrasound / Watch at home when pain is clearly muscular
- *It depends on:* age and sex, days since dose, breathlessness or fainting, fever, ECG change, other cause of pain
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: heart inflammation after COVID-19 vaccine; ACC: myocarditis
- <sub>`public-243`, checked by an AI acting as a specialist</sub>

**Pause a vaccine program when a new safety signal appears?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue with closer monitoring / Pause in the affected group / Pause all use
- *It depends on:* event severity, observed versus expected rate, group affected, disease activity, alternative product, data quality
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* CDC: vaccine safety monitoring; FDA: vaccine safety surveillance
- <sub>`public-051`, checked by an AI acting as a specialist</sub>

**Report or help claim for a serious illness after a vaccine?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Report to the safety system only / Report and explain the compensation program / Clinical follow-up only for an expected minor reaction
- *It depends on:* diagnosis and timing, listed injury or not, vaccine and program that covers it, deadline since first symptom, other cause
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HRSA: vaccine injury compensation; CDC: vaccine adverse event reporting
- <sub>`public-244`, checked by an AI acting as a specialist</sub>

**Which advice when pregnancy is found just after a live vaccine?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Reassure and continue usual prenatal care / Specialist review after live smallpox or yellow fever vaccine / Test and follow because symptoms appeared
- *It depends on:* vaccine given, days between dose and conception, symptoms since, immunity before the dose, patient's worry
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: maternal immunization; CDC: vaccines in pregnancy
- <sub>`public-245`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Vaccine storage</b> (1)</summary>

**Use, hold or throw away vaccines after the refrigerator went out of range overnight?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Label do not use and call the maker / Move to a working unit and keep using cleared stock / Discard and reorder
- *It depends on:* lowest and highest temperature, hours out of range, vaccine type, frozen or warm, logger accurate, past excursions
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: vaccine storage and handling
- <sub>`public-290`, draft</sub>

</details>

<details>
<summary><b>Wastewater signals</b> (1)</summary>

**Is this jump in virus level in wastewater a real rise in infections?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Alert partners now / Repeat the sample early / Wait for the next result / Mark as a lab or flow effect
- *It depends on:* number of samples in a row, rain or flow change, lab method change, nearby sites, clinic visits and test positivity, size of area served
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: national wastewater surveillance
- <sub>`public-284`, draft</sub>

</details>

<details>
<summary><b>Wildfire smoke</b> (2)</summary>

**Advise a patient with lung or heart disease to leave the area during wildfire smoke?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Stay indoors with filtered air / Stay, with a fitted respirator for outdoor trips / Daytime hours in a clean-air center / Relocate until the smoke clears
- *It depends on:* air quality index, days of smoke forecast, disease severity, home air filtration, age or pregnancy, ability to relocate
- *AI:* ● recommends. Today: early research
- *Guidance to check:* EPA: wildfire smoke and health; CDC: wildfire smoke
- <sub>`public-068`, checked by an AI acting as a specialist</sub>

**Close schools or cancel outdoor events at this smoke level?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Keep open with indoor activity only / Open clean-air rooms and cancel outdoor events / Close schools
- *It depends on:* air quality index and forecast, school air filtration, expected duration, children with asthma, heat at the same time
- *AI:* ● recommends. Today: early research
- *Guidance to check:* EPA: wildfire smoke guide for public health officials; CDC: wildfire smoke
- <sub>`public-069`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Work injury recovery</b> (8)</summary>

**Order a functional capacity test before return to heavy work?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Exam plus graded work trial / Formal functional capacity test / Work simulation or conditioning program first
- *It depends on:* job demands known, time since injury, effort and pain behavior, heart risk, treating exam, dispute about ability
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOEM: functional capacity evaluation
- <sub>`public-246`, checked by an AI acting as a specialist</sub>

**Attribute this illness to work for a compensation claim?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Support the claim / Do not support / Get exposure records or an independent review first
- *It depends on:* exposure dose and duration, timing, known link, non-work causes, similar cases, legal standard
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACOEM: work-relatedness; NIOSH: work-relatedness of disease
- <sub>`public-052`, checked by an AI acting as a specialist</sub>

**Add a return-to-work coordinator early when an injured worker looks likely to stay off for long?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Usual care with a set review date / Coordinator and workplace meeting now / Coordinator plus early rehabilitation with talking therapy
- *It depends on:* short screening score in the first weeks, worker's own expectation of return, pain and low mood, job conflict, modified work offered, warning signs of missed injury
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACOEM: screening injured workers for long absence
- *Documents:* [Screening Injured Workers for Risk of Extended Work Absence and Work Disability: Understanding…](https://doi.org/10.1097/JOM.0000000000003773) (2026); [Predicting Return to Work in a Heterogeneous Sample of Recently Injured Workers Using the…](https://doi.org/10.1007/s10926-018-9784-8) (2019)
- <sub>`public-257`, draft</sub>

**Continue opioids for an injured worker still in pain after the first weeks?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop with non-opioid care / Short extension with a stop date / Slow taper if dependent / Offer opioid use disorder treatment
- *It depends on:* function gained, dose and other sedatives, overdose risk score, safety-critical job, state claim rules, non-drug care tried
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOEM: opioids; CDC: opioid prescribing for pain
- *Documents:* [CDC Clinical Practice Guideline for Prescribing Opioids for Pain - United States, 2022](https://doi.org/10.15585/mmwr.rr7103a1) (2022)
- <sub>`public-247`, checked by an AI acting as a specialist</sub>

**What next when a worker is still off weeks after the injury should have healed?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Screen for psychosocial barriers and add talking therapy / Work conditioning with a return date / Second specialist opinion
- *It depends on:* fear and low mood, job conflict, missed diagnosis signs, sleep and opioid use, claim dispute, modified work offered
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACOEM: chronic pain
- <sub>`public-248`, checked by an AI acting as a specialist</sub>

**Raise, hold or cut hours this week for a worker on a graded return?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Raise hours / Hold for another week / Cut hours or tasks / Pause and re-examine
- *It depends on:* hours and tasks managed last week, pain or fatigue next day, strength on exam, modified tasks available, worker confidence, safety-critical job
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOEM: return to work and stay at work
- <sub>`public-313`, draft</sub>

**Return a worker with back pain to modified duty now?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Full duty / Modified duty now / Short time off with a review date / Urgent assessment before any return
- *It depends on:* leg weakness or bladder signs, job demands, fear of movement, earlier absence, modified work offered
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOEM: low back disorders
- <sub>`public-053`, checked by an AI acting as a specialist</sub>

**Declare an injured worker fully recovered as far as possible and rate lasting impairment, or treat further?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Declare stable and rate now / Delay while a planned treatment is tried / Ask for an independent exam
- *It depends on:* months since injury, change in function over recent visits, planned surgery or rehabilitation, missed diagnosis signs, state rating rules, worker's goals
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AMA: evaluation of permanent impairment; ACOEM: independent medical exams
- <sub>`public-277`, draft</sub>

</details>

<details>
<summary><b>Work-related asthma</b> (3)</summary>

**Test at work before moving a worker with suspected job-caused asthma?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Serial peak flows on and off work / Refer for challenge testing / Remove now because severe
- *It depends on:* symptom change on days off, exposure agent, severity, still working there, specialist testing access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACCP: work-related asthma; ACOEM: occupational asthma
- *Also faced in:* [Pulmonology and sleep](pulmonology-and-sleep.md)
- <sub>`public-054`, checked by an AI acting as a specialist</sub>

**Call lasting cough and wheeze after one heavy fume exposure irritant asthma?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat as asthma and repeat airway tests / Voice box exam for vocal cord spasm / Challenge test and occupational lung referral
- *It depends on:* asthma before, hours to onset, agent and dose, airway test result, throat tightness or voice change, chest imaging
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACCP: work-related asthma
- <sub>`public-249`, checked by an AI acting as a specialist</sub>

**Keep a worker with allergy-type job asthma at work with a respirator, or end exposure?**

- *When:* Monitor · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* End all exposure and support a claim / Move to a low-exposure area with close checks / Short trial with respirator while a new post is found
- *It depends on:* agent such as flour or isocyanate, attack severity, lung function trend, months of symptoms, other jobs and income, exposure level
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACCP: work-related asthma; ACOEM: occupational asthma
- <sub>`public-250`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Work-related hearing loss</b> (1)</summary>

**Repeat a worker's shifted hearing test, or refer now?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Retest after a quiet period / Refer to audiology or ear specialist now / Refit protection and train
- *It depends on:* size and pitch of the shift, one ear or both, sudden onset, noise in the past day, earwax, earlier tests
- *AI:* ● recommends. Today: early research
- *Guidance to check:* OSHA: occupational noise exposure; ACOEM: noise-induced hearing loss
- <sub>`public-055`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Work-related skin disease</b> (3)</summary>

**Test a health worker with hives or wheeze around gloves for latex allergy?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Switch to latex-free gloves without testing / Latex antibody blood test / Refer for supervised skin or glove testing
- *It depends on:* hives, wheeze or only a dry rash, minutes to onset, past surgery or spina bifida, fruit reactions, glove type
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIOSH: latex allergy
- <sub>`public-251`, checked by an AI acting as a specialist</sub>

**Keep a worker with proven glove or cement allergy in the job, or move them?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Same job with a safe substitute / Different tasks / Leave the trade with a claim and retraining
- *It depends on:* patch test result and its match to work, substitute product, severity, healing on days off, trade skills, claim rights
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIOSH: skin exposures and effects
- <sub>`public-252`, checked by an AI acting as a specialist</sub>

**Take a nurse or hairdresser with cracked hand eczema off wet work?**

- *When:* Monitor · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Stay with barrier care and gloves / Limit wet tasks until healed / Off patient or client work until healed
- *It depends on:* open or infected skin, patient contact, wet hours a day, glove and soap type, response to treatment, sick pay
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIOSH: skin exposures and effects; CDC: hand hygiene in health care
- <sub>`public-253`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Workplace drug testing</b> (4)</summary>

**What next when a worker cannot give a urine sample or gives one at the wrong temperature?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Wait with measured fluids / Collect again under direct watch / Switch to a saliva test if allowed / Send to the medical review officer
- *It depends on:* temperature strip, minutes waited, fluids offered, medical reason, tampering signs, federal or company test
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* DOT: workplace drug and alcohol testing
- <sub>`public-318`, draft</sub>

**Order a drug and alcohol test after this workplace crash or accident?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Test both now / Test after emergency care / Alcohol only or drugs only within the time limit / No test, with reason written
- *It depends on:* death or serious injury, traffic ticket, safety-sensitive job, hours since the event, signs of impairment, emergency care needed first, vehicle towed, federal driver rules or employer policy only
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* FMCSA: post-accident testing; DOT: workplace drug and alcohol testing
- <sub>`public-319`, draft</sub>

**Verify a positive opioid drug test as negative when the worker shows a prescription?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Report negative / Report negative, then allow five business days for prescriber contact before raising a safety concern / Report negative with a safety concern to the employer / Report a verified positive
- *It depends on:* drug and metabolite found, level, valid prescription and dates, safety-sensitive job, signs of misuse, specimen validity
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* DOT: workplace drug testing
- <sub>`public-056`, checked by an AI acting as a specialist</sub>

**Let a driver return to safety-sensitive work after a failed drug test?**

- *When:* Risk and prognosis · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Return with unannounced follow-up tests / Stay off until steps are finished / Move to a job that is not safety-sensitive
- *It depends on:* substance professional's report, treatment finished, return test result, clearinghouse status, follow-up test plan, other health limits
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* DOT: return-to-duty process; FMCSA: drug and alcohol clearinghouse
- <sub>`public-320`, draft</sub>

</details>

<details>
<summary><b>Yellow fever vaccine</b> (3)</summary>

**Give a first yellow fever vaccine to a traveler over 60?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaccinate / Change the itinerary / Travel unvaccinated with bite prevention and a waiver
- *It depends on:* age, destination risk, thymus disease, immune suppression, egg allergy, length of trip
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: yellow fever vaccination; FDA: YF-Vax label
- *Documents:* [CDC Yellow Book: Yellow Fever](https://www.cdc.gov/yellow-book/hcp/travel-associated-infections-diseases/yellow-fever.html) (2026)
- <sub>`public-057`, checked by an AI acting as a specialist</sub>

**Give yellow fever vaccine to a person with HIV or on an immune-suppressing drug?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaccinate / Write a waiver and prevent bites / Change the itinerary / Delay travel until the drug can be stopped safely
- *It depends on:* CD4 count or drug and dose, thymus disease, real infection risk, entry rule only, trip flexibility, past yellow fever vaccine
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: yellow fever vaccination
- *Documents:* [CDC Yellow Book: Immunocompromised Travelers](https://www.cdc.gov/yellow-book/hcp/travelers-with-additional-considerations/immunocompromised-travelers.html) (2026); [CDC Yellow Book: Yellow Fever](https://www.cdc.gov/yellow-book/hcp/travel-associated-infections-diseases/yellow-fever.html) (2026)
- <sub>`public-254`, checked by an AI acting as a specialist</sub>

**Repeat yellow fever vaccine when the last dose was over ten years ago?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* No further dose / One booster for higher risk / Antibody test when available / Update the certificate only
- *It depends on:* years since dose, pregnancy, HIV or transplant at the time, outbreak or long stay, laboratory work, country entry rule
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: yellow fever vaccination
- *Documents:* [CDC Yellow Book: Yellow Fever](https://www.cdc.gov/yellow-book/hcp/travel-associated-infections-diseases/yellow-fever.html) (2026)
- <sub>`public-255`, checked by an AI acting as a specialist</sub>

</details>

## Documents behind this page

132 of 316 decisions name a document. When one of these changes, the decisions that use it need another look.

<details>
<summary>See all 99 documents</summary>

| Document | From | Decisions | How far AI read it |
| :--- | :--- | ---: | :--- |
| [Medical Examiner's Handbook 2024 Edition](https://www.fmcsa.dot.gov/sites/fmcsa.dot.gov/files/2024-01/Medical%20Examiner%27s%20Handbook%202024%20Edition_0.pdf) (2024) | FMCSA | 6 | AI saw it only in search results |
| [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021) | CDC | 6 | AI opened the full text |
| [Wilderness Medical Society Clinical Practice Guidelines for the Prevention, Diagnosis, and Treatment of Acute Altitude Illness: 2024 Update](https://doi.org/10.1016/j.wem.2023.05.013) (2024) | WMS | 6 | AI read the summary |
| [CDC Yellow Book: Immunocompromised Travelers](https://www.cdc.gov/yellow-book/hcp/travelers-with-additional-considerations/immunocompromised-travelers.html) (2026) | CDC | 5 | AI saw it only in search results |
| [Health Alert Network CDCHAN-00534: Ongoing Measles Transmission in the United States](https://www.cdc.gov/han/php/notices/han00534.html) (2026) | CDC | 5 | AI saw it only in search results |
| [CDC Yellow Book: Malaria](https://www.cdc.gov/yellow-book/hcp/travel-associated-infections-diseases/malaria.html) (2026) | CDC | 4 | AI saw it only in search results |
| [Changes to CDC Vaccine Recommendations in 2025 and 2026](https://www.everycrsreport.com/files/2026-12-11_IN12684_d36d9b7b3d570de4f1810db6126a6b93fa773bc3.html) (2026) | CRS | 4 | AI opened the full text |
| [Essential Components of a Public Health Tuberculosis Prevention, Control, and Elimination Program: Recommendations of the Advisory Council for the Elimination of Tuberculosis and the National Tuberculosis Controllers Association](https://doi.org/10.15585/mmwr.rr6907a1) (2020) | ACET/NTCA | 4 | AI opened the full text |
| [Guidelines for the Treatment of Latent Tuberculosis Infection: Recommendations from the National Tuberculosis Controllers Association and CDC, 2020](https://doi.org/10.15585/mmwr.rr6901a1) (2020) | NTCA/CDC | 4 | AI opened the full text |
| [Prevention of Hepatitis A Virus Infection in the United States: Recommendations of the Advisory Committee on Immunization Practices, 2020](https://doi.org/10.15585/mmwr.rr6905a1) (2020) | ACIP/CDC | 4 | AI opened the full text |
| [CDC Yellow Book: Travelers with Chronic Illnesses](https://www.cdc.gov/yellow-book/hcp/travelers-with-additional-considerations/travelers-with-chronic-illnesses.html) (2026) | CDC | 3 | AI saw it only in search results |
| [CDC Yellow Book: Yellow Fever](https://www.cdc.gov/yellow-book/hcp/travel-associated-infections-diseases/yellow-fever.html) (2026) | CDC | 3 | AI saw it only in search results |
| [General Best Practice Guidelines for Immunization](https://www.cdc.gov/vaccines/hcp/acip-recs/general-recs/downloads/general-recs.pdf) (2022) | ACIP | 3 | AI saw it only in search results |
| [Guide for Aviation Medical Examiners](https://www.faa.gov/go/ameguide) (2026) | FAA | 3 | AI saw it only in search results |
| [Guidelines for the prevention and treatment of travelers' diarrhea: a graded expert panel report](https://doi.org/10.1093/jtm/tax026) (2017) | ISTM | 3 | AI read the summary |
| [Health Alert Network CDCHAN-00533: increase in rabies exposures and post-exposure prophylaxis errors](https://www.cdc.gov/han/php/notices/han00533.html) (2026) | CDC | 3 | AI saw it only in search results |
| [2025 US Public Health Service Guidelines for the Management of Occupational Exposures to Human Immunodeficiency Virus and Recommendations for Post-exposure Prophylaxis in Healthcare Settings](https://stacks.cdc.gov/view/cdc/258795) (2025) | PHS and CDC | 2 | AI saw it only in search results |
| [2026 Health Advisory 24: Acute and Accelerated Silicosis in Engineered Stone Workers](https://www.nyc.gov/assets/doh/downloads/pdf/han/advisory/2026/han-advisory-24-engineered-stone-silicosis.pdf) (2026) | NYC Health | 2 | AI saw it only in search results |
| [CDC Guidelines for the Prevention and Treatment of Anthrax, 2023](https://doi.org/10.15585/mmwr.rr7206a1) (2023) | CDC | 2 | AI opened the full text |
| [CDC Yellow Book: Air Travel](https://www.cdc.gov/yellow-book/hcp/travel-air-sea/air-travel.html) (2026) | CDC | 2 | AI saw it only in search results |
| [CDC Yellow Book: Last-Minute Travelers](https://www.cdc.gov/yellow-book/hcp/preparing-international-travelers/last-minute-travelers.html) (2026) | CDC | 2 | AI saw it only in search results |
| [CDC Yellow Book: Long-Term Travelers and Expatriates](https://www.cdc.gov/yellow-book/hcp/travel-for-work-other/long-term-travelers-and-expatriates.html) (2026) | CDC | 2 | AI saw it only in search results |
| [CDC Yellow Book: Motion Sickness](https://www.cdc.gov/yellow-book/hcp/travel-air-sea/motion-sickness.html) (2026) | CDC | 2 | AI saw it only in search results |
| [CDC Yellow Book: Travel Vaccine Recommendations for Infants and Children](https://www.cdc.gov/yellow-book/hcp/family-travel/travel-vaccine-recommendations-for-infants-and-children.html) (2026) | CDC | 2 | AI saw it only in search results |
| [CDC Yellow Book: Traveling Safely with Infants and Children](https://www.cdc.gov/yellow-book/hcp/family-travel/traveling-safely-with-infants-and-children.html) (2026) | CDC | 2 | AI saw it only in search results |
| [Clinical Guidance for Diphtheria](https://www.cdc.gov/diphtheria/hcp/clinical-guidance/index.html) | CDC | 2 | AI saw it only in search results |
| [Contraindications and Precautions, General Best Practices for Immunization](https://www.cdc.gov/vaccines/hcp/imz-best-practices/contraindications-precautions.html) (2024) | CDC | 2 | AI saw it only in search results |
| [Pink Book Chapter 2: General Best Practice Guidance for Immunization](https://www.cdc.gov/pinkbook/hcp/table-of-contents/chapter-2-general-best-practice-guidance.html) (2026) | CDC | 2 | AI saw it only in search results |
| [Predicting Return to Work in a Heterogeneous Sample of Recently Injured Workers Using the Brief ÖMPSQ-SF](https://doi.org/10.1007/s10926-018-9784-8) (2019) | Journal of Occupational Rehabilitation study | 2 | AI read the summary |
| [Rabies Post-exposure Prophylaxis Guidance](https://www.cdc.gov/rabies/hcp/clinical-care/post-exposure-prophylaxis.html) (2026) | CDC | 2 | AI opened the full text |
| [Recommended Childhood and Adolescent Immunization Schedule: United States, 2026: Policy Statement](https://doi.org/10.1542/peds.2025-075754) (2026) | AAP | 2 | AI saw it only in search results |
| [Where We Stand: Testing of Well Water](https://www.healthychildren.org/english/safety-prevention/all-around/pages/where-we-stand-testing-of-well-water.aspx) | AAP | 2 | AI saw it only in search results |
| [2018 Update on Diagnosis, Treatment, Chemoprophylaxis, and Institutional Outbreak Management of Seasonal Influenza](https://www.idsociety.org/globalassets/idsa/practice-guidelines/2018-seasonal-influenza.pdf) (2018) | IDSA | 1 | AI saw it only in search results |
| [2022 American College of Rheumatology Guideline for Vaccinations in Patients With Rheumatic and Musculoskeletal Diseases](https://doi.org/10.1002/art.42386) (2023) | ACR (rheumatology) | 1 | AI opened the full text |
| [49 CFR 391.46 Physical qualification standards for an individual with diabetes mellitus treated with insulin for control](https://www.govinfo.gov/link/cfr/49/391?sectionnum=45) | FMCSA | 1 | AI saw it only in search results |
| [ACOEM Position Statement: Workplace Health and Safety Necessitates an Update to Occupational Lead Standard Provisions for Medical Removal Protection, Medical Surveillance Triggers, and the Action Level and Permissible Exposure Level for Lead in Workplace Air: ACOEM Response to OSHA](https://doi.org/10.1097/jom.0000000000002774) (2023) | ACOEM | 1 | AI saw it only in search results |
| [Active Surveillance of Engineered Stone Workers Facilitates Early Identification of Silicosis](https://stacks.cdc.gov/view/cdc/159408/cdc_159408_DS1.pdf) | UCSF and CDPH | 1 | AI saw it only in search results |
| [Anaphylaxis: A 2023 practice parameter update](https://doi.org/10.1016/j.anai.2023.09.015) (2024) | AAAAI/ACAAI | 1 | AI read the summary |
| [Arsenic Exposure, Assessment, Toxicity, Diagnosis, and Management: Guidance for Occupational and Environmental Physicians](https://doi.org/10.1097/jom.0000000000001485) (2018) | ACOEM | 1 | AI read the summary |
| [CDC Clinical Guidelines on the Use of Doxycycline Postexposure Prophylaxis for Bacterial Sexually Transmitted Infection Prevention, United States, 2024](https://doi.org/10.15585/mmwr.rr7302a1) (2024) | CDC | 1 | AI opened the full text |
| [CDC Clinical Practice Guideline for Prescribing Opioids for Pain - United States, 2022](https://doi.org/10.15585/mmwr.rr7103a1) (2022) | CDC | 1 | AI opened the full text |
| [CDC Operational Guidance for Investigating Locally Acquired Mosquito-Transmitted Malaria - United States, 2026](https://doi.org/10.15585/mmwr.rr7501a1) (2026) | CDC | 1 | AI opened the full text |
| [CDC Yellow Book: Adventure Travel](https://www.cdc.gov/yellow-book/hcp/travel-for-work-other/adventure-travel.html) (2026) | CDC | 1 | AI saw it only in search results |
| [CDC Yellow Book: China](https://www.cdc.gov/yellow-book/hcp/asia/china.html) (2026) | CDC | 1 | AI saw it only in search results |
| [CDC Yellow Book: Jet Lag Disorder](https://www.cdc.gov/yellow-book/hcp/travel-air-sea/jet-lag-disorder.html) (2026) | CDC | 1 | AI saw it only in search results |
| [CDC Yellow Book: The Pre-Travel Consultation](https://www.cdc.gov/yellow-book/hcp/preparing-international-travelers/the-pre-travel-consultation.html) (2026) | CDC | 1 | AI saw it only in search results |
| [CDC Yellow Book: Travel Health Advice for Resource-Limited Travelers](https://www.cdc.gov/yellow-book/hcp/preparing-international-travelers/travel-health-advice-for-resource-limited-travelers.html) (2026) | CDC | 1 | AI saw it only in search results |
| [CDC Yellow Book: Travel and Breastfeeding](https://www.cdc.gov/yellow-book/hcp/family-travel/travel-and-breastfeeding.html) (2026) | CDC | 1 | AI saw it only in search results |
| [CDC Yellow Book: Vaccination and Immunoprophylaxis, General Principles](https://www.cdc.gov/yellow-book/hcp/preparing-international-travelers/vaccination-and-immunoprophylaxis-general-principles.html) (2026) | CDC | 1 | AI saw it only in search results |
| [CDC Yellow Book: Visiting Friends and Relatives, VFR Travel](https://www.cdc.gov/yellow-book/hcp/refugees-immigrants-migrants/visiting-friends-and-relatives-vfr-travel.html) (2026) | CDC | 1 | AI saw it only in search results |
| [CDC Yellow Book: Yellow Fever Vaccine and Malaria Prevention Information, by Country](https://www.cdc.gov/yellow-book/hcp/preparing-international-travelers/yellow-fever-vaccine-and-malaria-prevention-information-by-country.html) (2026) | CDC | 1 | AI saw it only in search results |
| [Candida auris Containment Responses in Health Care Facilities that Provide Hemodialysis Services - New Jersey, North Carolina, South Carolina, and Tennessee, 2020-2023](https://doi.org/10.15585/mmwr.mm7425a1) (2025) | CDC | 1 | AI opened the full text |
| [Cholera Vaccine: Recommendations of the Advisory Committee on Immunization Practices, 2022](https://doi.org/10.15585/mmwr.rr7102a1) (2022) | ACIP | 1 | AI read the summary |
| [Choosing a Drug to Prevent Malaria](https://www.cdc.gov/malaria/hcp/drug-malaria/index.html) (2026) | CDC | 1 | AI saw it only in search results |
| [Consensus Statement- Prehospital Care of Exertional Heat Stroke](https://doi.org/10.1080/10903127.2017.1392666) (2018) | Prehospital Emergency Care consensus group | 1 | AI read the summary |
| [Diphtheria: epidemiology and control in healthcare personnel](https://cdc.gov/infection-control/hcp/healthcare-personnel-epidemiology-control/diphtheria.html) | CDC | 1 | AI saw it only in search results |
| [Discovery and validation of a personalized risk predictor for incident tuberculosis in low transmission settings](https://doi.org/10.1038/s41591-020-1076-0) (2020) | Nature Medicine study | 1 | AI read the summary |
| [FDA Update on the Safety of Ixchiq (Chikungunya Vaccine, Live)](https://www.fda.gov/safety/medical-product-safety-information/fda-update-safety-ixchiq-chikungunya-vaccine-live-fda-suspends-biologics-license-fda-safety) (2025) | FDA | 1 | AI saw it only in search results |
| [Guidance for California Clinicians Performing Silicosis Medical Surveillance Exams Per Cal/OSHA's Silica Regulation for General Industry](https://www.cdph.ca.gov/Programs/CCDPHP/DEODC/OHB/Pages/siliclinicianguid.aspx) | CDPH | 1 | AI saw it only in search results |
| [Hantavirus Outbreak Caused by Andes Virus Linked to International Cruise Ship Travel - United States, 2026](https://doi.org/10.15585/mmwr.mm7543a1) (2026) | CDC | 1 | AI read the summary |
| [Highly Pathogenic Avian Influenza A(H5N1) Virus: Interim Recommendations for Prevention, Monitoring, and Public Health Investigations](https://www.cdc.gov/bird-flu/prevention/hpai-interim-recommendations.html) | CDC | 1 | AI saw it only in search results |
| [IDSA Vaccination of the Immunocompromised Host Guideline Summary](https://www.guidelinecentral.com/guideline/21965/) (2013) | IDSA | 1 | AI saw it only in search results |
| [Idiopathic Pulmonary Fibrosis (an Update) and Progressive Pulmonary Fibrosis in Adults: An Official ATS/ERS/JRS/ALAT Clinical Practice Guideline](https://doi.org/10.1164/rccm.202202-0399st) (2022) | ATS/ERS/JRS/ALAT | 1 | AI opened the full text |
| [Interim Guidance for Public Health Assessment and Management of People with Potential Exposure to Andes Virus](https://www.cdc.gov/hantavirus/php/emergency-guidance/index.html) (2026) | CDC | 1 | AI saw it only in search results |
| [Interim Guidance for Public Health Assessment and Management of Travelers from Countries Affected by the 2026 Ebola Outbreak](https://www.cdc.gov/ebola/php/emergency-guidance) (2026) | CDC | 1 | AI saw it only in search results |
| [Interim Guidance for a Public Health Response to Contain Novel or Targeted Multidrug-resistant Organisms (MDROs)](https://www.cdc.gov/hai/containment/guidelines.html) (2022) | CDC | 1 | AI saw it only in search results |
| [Interim Guidance on Influenza Antiviral Post-exposure Prophylaxis of Persons Exposed to Birds or Other Animals with Novel Influenza A Viruses](https://cdc.gov/bird-flu/hcp/clinicians-evaluating-patients/interim-guidance-post-exposure.html) | CDC | 1 | AI saw it only in search results |
| [Interim guidance: Public health management of contacts of Andes virus cases from MV Hondius cruise ship (May 26, 2026)](https://www.canada.ca/en/public-health/services/diseases/hantaviruses/health-professionals-treating-hantavirus-infection/interim-guidance-public-health-management-contacts-andes-virus-cases-mv-hondius-cruise-ship.html) (2026) | PHAC | 1 | AI saw it only in search results |
| [Intestinal Parasites: refugee health domestic guidance](https://www.cdc.gov/immigrant-refugee-health/hcp/domestic-guidance/intestinal-parasites.html) (2025) | CDC | 1 | AI saw it only in search results |
| [Japanese Encephalitis Vaccine: Recommendations of the Advisory Committee on Immunization Practices](https://doi.org/10.15585/mmwr.rr6802a1) (2019) | ACIP | 1 | AI read the summary |
| [Management of Patients in the Context of Zika Virus: ACOG COMMITTEE OPINION, Number 784](https://doi.org/10.1097/aog.0000000000003399) (2019) | ACOG | 1 | AI read the summary |
| [Management of shift work disorder: an American Academy of Sleep Medicine clinical practice guideline](https://doi.org/10.1007/s44470-026-00084-w) (2026) | AASM | 1 | AI read the summary |
| [Measles Outbreak Associated with a Migrant Shelter - Chicago, Illinois, February-May 2024](https://doi.org/10.15585/mmwr.mm7319a1) (2024) | CDC | 1 | AI opened the full text |
| [Medical vs Nonmedical Immunization Exemptions for Child Care and School Attendance: Policy Statement](https://doi.org/10.1542/peds.2025-072714) (2025) | AAP | 1 | AI read the summary |
| [NTCA Guidelines for Respiratory Isolation and Restrictions to Reduce Transmission of Pulmonary Tuberculosis in Community Settings](https://doi.org/10.1093/cid/ciae199) (2024) | NTCA | 1 | AI saw it only in search results |
| [National Athletic Trainers' Association Position Statement: Exertional Heat Illnesses](https://doi.org/10.4085/1062-6050-50.9.07) (2015) | NATA | 1 | AI read the summary |
| [News release on AAP policy statement Drinking Water from Private Wells and Risks to Children](https://www.nih.gov/node/17631) | NIH and AAP | 1 | AI saw it only in search results |
| [Norovirus, COVID-19, and Influenza Outbreaks Among Residents and Staff Members at the Eaton Wildfire Evacuation Shelter - Pasadena, California, January-February 2025](https://doi.org/10.15585/mmwr.mm7526a2) (2026) | CDC | 1 | AI opened the full text |
| [Oropouche Virus Disease Among U.S. Travelers - United States, 2024](https://doi.org/10.15585/mmwr.mm7335e1) (2024) | CDC | 1 | AI read the summary |
| [Overdoses Involving Medetomidine Mixed with Opioids - Chicago, Illinois, May 2024](https://doi.org/10.15585/mmwr.mm7415a1) (2025) | CDC | 1 | AI opened the full text |
| [Private Wells and Drinking Water Safety and Infants](https://www.epa.gov/node/290481) | EPA | 1 | AI saw it only in search results |
| [Promoting Healthy Environments](https://downloads.aap.org/AAP/PDF/PromotingHealthyEnvironments.pdf) | AAP | 1 | AI saw it only in search results |
| [Protecting farm workers from bird flu (spotlight page)](https://www.cdc.gov/bird-flu/spotlights/protect-farm-workers-bird-flu.html) | CDC | 1 | AI saw it only in search results |
| [Qualification of Drivers; Exemption Applications; Epilepsy and Seizure Disorders](https://www.federalregister.gov/documents/2026/06/18/2026-12323/qualification-of-drivers-exemption-applications-epilepsy-and-seizure-disorders) (2026) | FMCSA | 1 | AI saw it only in search results |
| [Recommendations for Use of Video Directly Observed Therapy During Tuberculosis Treatment - United States, 2023](https://doi.org/10.15585/mmwr.mm7212a4) (2023) | CDC | 1 | AI read the summary |
| [Recommended Adult Immunization Schedule for ages 19 years or older; 2025 U.S.](https://www.cdc.gov/vaccines/hcp/imz-schedules/downloads/adult/adult-combined-schedule.pdf) (2025) | CDC | 1 | AI saw it only in search results |
| [Risk Factors of Silicosis Progression: A Retrospective Cohort Study in China](https://doi.org/10.3389/fmed.2022.832052) (2022) | Frontiers in Medicine study | 1 | AI read the summary |
| [Screening Injured Workers for Risk of Extended Work Absence and Work Disability: Understanding the Evidence](https://doi.org/10.1097/JOM.0000000000003773) (2026) | ACOEM | 1 | AI read the summary |
| [Screening for Lung Cancer: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2021.1117) (2021) | USPSTF | 1 | AI read the summary |
| [Silicosis in Countertop Fabrication Workers: What Providers Need to Know](https://www.cdph.ca.gov/Programs/CCDPHP/DEODC/OHB/CDPH%20Document%20Library/SilicosisinCountertopFabricationWorkersWhatProvidersNeedtoKnow.pdf) | CDPH | 1 | AI saw it only in search results |
| [Testing and Clinical Management of Health Care Personnel Potentially Exposed to Hepatitis C Virus - CDC Guidance, United States, 2020](https://doi.org/10.15585/mmwr.rr6906a1) (2020) | CDC | 1 | AI read the summary |
| [The Management of Posttraumatic Stress Disorder and Acute Stress Disorder: Synopsis of the 2023 U.S. Department of Veterans Affairs and U.S. Department of Defense Clinical Practice Guideline](https://doi.org/10.7326/m23-2757) (2024) | VA/DoD | 1 | AI read the summary |
| [Tick-Borne Encephalitis Vaccine: Recommendations of the Advisory Committee on Immunization Practices, United States, 2023](https://doi.org/10.15585/mmwr.rr7205a1) (2023) | ACIP | 1 | AI read the summary |
| [Tuberculosis Screening, Testing, and Treatment of U.S. Health Care Personnel: Recommendations from the National Tuberculosis Controllers Association and CDC, 2019](https://doi.org/10.15585/mmwr.mm6819a3) (2019) | CDC/NTCA | 1 |  |
| [Tularemia Antimicrobial Treatment and Prophylaxis: CDC Recommendations for Naturally Acquired Infections and Bioterrorism Response - United States, 2025](https://doi.org/10.15585/mmwr.rr7402a1) (2025) | CDC | 1 | AI opened the full text |
| [Use of Ebola Vaccine: Recommendations of the Advisory Committee on Immunization Practices, United States, 2020](https://doi.org/10.15585/mmwr.rr7001a1) (2021) | ACIP/CDC | 1 | AI opened the full text |
| [Use of Inactivated Polio Vaccine Among U.S. Adults: Updated Recommendations of the Advisory Committee on Immunization Practices - United States, 2023](https://doi.org/10.15585/mmwr.mm7249a3) (2023) | ACIP/CDC | 1 | AI opened the full text |
| [Use of JYNNEOS (Smallpox and Mpox Vaccine, Live, Nonreplicating) for Persons Aged ≥18 Years at Risk for Mpox During an Mpox Outbreak: Recommendations of the Advisory Committee on Immunization Practices - United States, 2023](https://doi.org/10.15585/mmwr.mm7422a3) (2025) | ACIP/CDC | 1 | AI read the summary |
| [Validation of a Machine Learning Model to Predict Childhood Lead Poisoning](https://doi.org/10.1001/jamanetworkopen.2020.12734) (2020) | JAMA Network Open study | 1 | AI read the summary |

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Start rabies prevention now or wait for animal observation or testing? ([Emergency medicine](emergency-medicine.md))
- Test for malaria here today, or send elsewhere tonight, for fever after travel to a malaria area? ([Infectious disease](infectious-disease.md))
- Which preventive tuberculosis regimen for this person? ([Infectious disease](infectious-disease.md))
- Give the RSV vaccine in late pregnancy, or rely on the antibody shot for the baby? ([Obstetrics and gynecology](obstetrics-and-gynecology.md))
- Cool a collapsed athlete on site before transport, or leave at once for hospital? ([Orthopedics and sports medicine](orthopedics-and-sports-medicine.md))
- Give RSV antibody to a baby whose mother was vaccinated in pregnancy? ([Pediatrics and newborn care](pediatrics-and-newborn-care.md))
- Give hepatitis B immune globulin with the vaccine when the mother is positive or untested? ([Pediatrics and newborn care](pediatrics-and-newborn-care.md))
- Give the hepatitis B vaccine at birth when the mother tests negative? ([Pediatrics and newborn care](pediatrics-and-newborn-care.md))
- Start chelation, or remove the source and retest, for a child with a raised blood lead level? ([Pediatrics and newborn care](pediatrics-and-newborn-care.md))
- Give an RSV vaccine to an adult aged 50 to 74, or wait until 75? ([Primary care and prevention](primary-care-and-prevention.md))
- Offer a pneumococcal vaccine now, and which product given past doses? ([Primary care and prevention](primary-care-and-prevention.md))
- Request botulism antitoxin before laboratory confirmation? ([Toxicology and poisoning](toxicology-and-poisoning.md))
- Tell callers to pull a collapsed worker from a pit or tank, or stay out? ([Toxicology and poisoning](toxicology-and-poisoning.md))
