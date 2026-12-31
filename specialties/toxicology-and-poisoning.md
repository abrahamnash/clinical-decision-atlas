# Toxicology and poisoning

[← Public health, travel and occupational medicine](public-health-travel-and-occupational-medicine.md) · [All specialties](../README.md#explore-the-37-specialties) · [Cardiology →](cardiology.md)

[Who is working on this: hospitals, code and data](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/landscape/specialties/toxicology-and-poisoning.md)

**68 decisions across 33 clinical problems.** Open a problem to see its decisions, in order of care.

🟦 AI acts, clinician audits: 0 · 🟡 AI suggests, clinician confirms: 27 · 🔺 Clinician decides: 41

> Drafted and checked by AI agents. No clinician has reviewed this page. Don't use it for patient care.

<details>
<summary><b>Acetaminophen poisoning</b> (6)</summary>

**🟡 Send a caller reporting an acetaminophen dosing error to hospital, or monitor at home?**

- *When:* Triage
- *Options:* refer to emergency department / home monitoring with callback / no follow-up needed
- *It depends on:* exposure pattern, time elapsed, symptoms, intent, age and weight, liver risk factors
- *AI today:* Early research
- *Guidance to check:* America's Poison Centers: out-of-hospital acetaminophen exposure
- <sub>`toxico-001`, reviewed by an AI specialist</sub>

**🟡 Rely on the treatment nomogram for this acetaminophen level, or treat or retest without it?**

- *When:* Diagnose
- *Options:* use the nomogram / repeat the level / treat without the nomogram
- *It depends on:* certainty of ingestion time, single or repeated intake, slow-release product, co-ingested drugs, liver enzymes
- *AI today:* Early research
- *Guidance to check:* ACMT: acetaminophen poisoning consensus; America's Poison Centers: acetaminophen poisoning consensus
- <sub>`toxico-002`, reviewed by an AI specialist</sub>

**🔺 Refer a patient with acetaminophen liver failure to a transplant center tonight?**

- *When:* Judge risk and stage
- *Options:* transfer now / call the center and recheck in hours / continue local care
- *It depends on:* blood pH, lactate, INR trend, creatinine, encephalopathy grade, phosphate
- *AI today:* Validated tools
- *Guidance to check:* ACG: acute liver failure; AASLD: acute liver failure
- <sub>`toxico-003`, reviewed by an AI specialist</sub>

**🟡 Give acetylcysteine after repeated excess acetaminophen use over several days?**

- *When:* Choose treatment
- *Options:* start acetylcysteine / repeat blood tests and hold / stop acetaminophen only
- *It depends on:* acetaminophen level, liver enzymes, symptoms, alcohol use, fasting, age
- *AI today:* Early research
- *Guidance to check:* ACMT: acetaminophen poisoning consensus; America's Poison Centers: acetaminophen poisoning consensus
- <sub>`toxico-004`, reviewed by an AI specialist</sub>

**🔺 Escalate beyond standard acetylcysteine in a very large acetaminophen overdose?**

- *When:* Dose and deliver
- *Options:* standard regimen / higher acetylcysteine dosing plus fomepizole / higher dosing, fomepizole and dialysis
- *It depends on:* acetaminophen level against time, acidosis and lactate, mental state, kidney function, slow-release product
- *AI today:* Early research
- *Guidance to check:* ACMT: acetaminophen poisoning consensus; EXTRIP: acetaminophen
- <sub>`toxico-005`, reviewed by an AI specialist</sub>

**🟡 Stop acetylcysteine at the end of the protocol, or keep it running?**

- *When:* Monitor
- *Options:* stop now / continue and repeat blood tests / continue and call a liver center
- *It depends on:* acetaminophen level, liver enzyme trend, INR, mental state, creatinine, symptoms
- *AI today:* Early research
- *Guidance to check:* ACMT: duration of intravenous acetylcysteine
- <sub>`toxico-006`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Alcohol withdrawal</b> (2)</summary>

**🟡 Use phenobarbital or a benzodiazepine for moderate to severe alcohol withdrawal?**

- *When:* Choose treatment
- *Options:* benzodiazepine / phenobarbital / phenobarbital plus benzodiazepine
- *It depends on:* withdrawal severity, past severe withdrawal, liver disease, breathing risk, sedatives already given
- *AI today:* Early research
- *Guidance to check:* ASAM: alcohol withdrawal management; SAEM: alcohol withdrawal in the emergency department
- <sub>`toxico-007`, reviewed by an AI specialist</sub>

**🔺 Give treatment-dose thiamine for possible Wernicke encephalopathy, or preventive doses only?**

- *When:* Choose treatment
- *Options:* treatment-dose intravenous thiamine / preventive thiamine
- *It depends on:* eye movements, gait, confusion, poor nutrition, vomiting, past bariatric surgery
- *AI today:* Early research
- *Guidance to check:* ASAM: alcohol withdrawal management
- <sub>`toxico-008`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Anticholinergic poisoning</b> (1)</summary>

**🟡 Use physostigmine, rivastigmine or sedation alone for anticholinergic delirium?**

- *When:* Choose treatment
- *Options:* benzodiazepine alone / physostigmine / rivastigmine
- *It depends on:* delirium severity, QRS width, heart rate, seizures, asthma, imported physostigmine supply
- *AI today:* Early research
- *Guidance to check:* FDA: physostigmine injection temporary importation; Local policy
- <sub>`toxico-009`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Antidepressant overdose</b> (2)</summary>

**🔺 Admit a well-looking patient after bupropion overdose to watch for late seizures?**

- *When:* Judge risk and stage
- *Options:* monitored admission / extended emergency observation / discharge to psychiatric care
- *It depends on:* slow-release product, time since ingestion, tremor or agitation, heart rate, QRS width, seizure history
- *AI today:* Early research
- *Guidance to check:* Local policy
- <sub>`toxico-010`, reviewed by an AI specialist</sub>

**🔺 Give sodium bicarbonate for a widening QRS after overdose, or keep watching the ECG?**

- *When:* Choose treatment
- *Options:* bicarbonate now / repeat ECG within minutes / bicarbonate plus intubation
- *It depends on:* QRS width and change, heart rhythm, blood pressure, seizures, blood pH, potassium
- *AI today:* Early research
- *Guidance to check:* AHA: life-threatening toxicity due to poisoning
- <sub>`toxico-011`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Carbon monoxide poisoning</b> (3)</summary>

**🔺 Measure carboxyhemoglobin when several people at one address have headache or nausea?**

- *When:* Choose tests
- *Options:* blood co-oximetry on everyone exposed now / blood co-oximetry on the sickest, others if raised
- *It depends on:* shared symptoms, heating or engine source, season, pregnancy, fainting, time since leaving
- *AI today:* Early research
- *Guidance to check:* CDC: carbon monoxide poisoning; ACEP: acute carbon monoxide poisoning
- <sub>`toxico-012`, reviewed by an AI specialist</sub>

**🔺 Transfer for hyperbaric oxygen, or give high-flow oxygen locally?**

- *When:* Choose treatment
- *Options:* high-flow oxygen locally / transfer for hyperbaric oxygen / discuss with a chamber first
- *It depends on:* loss of consciousness, neurologic signs, heart injury, pregnancy, time since exposure, distance to chamber
- *AI today:* Early research
- *Guidance to check:* ACEP: acute carbon monoxide poisoning; Undersea and Hyperbaric Medical Society: carbon monoxide poisoning
- <sub>`toxico-013`, reviewed by an AI specialist</sub>

**🔺 Discharge a recovered patient before the carbon monoxide source has been found?**

- *When:* Hand over and follow up
- *Options:* discharge to another address / hold until the home is cleared / psychiatric evaluation
- *It depends on:* source inspection, other occupants, safe place to stay, symptoms, self-harm intent
- *AI today:* Early research
- *Guidance to check:* CDC: carbon monoxide poisoning
- <sub>`toxico-014`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Caustic ingestion</b> (1)</summary>

**🔺 Do early endoscopy after caustic ingestion, or CT or observation?**

- *When:* Choose tests
- *Options:* endoscopy within a day / contrast CT first / observe and test swallowing
- *It depends on:* drooling, stridor, abdominal signs, intent, product type, age
- *AI today:* Early research
- *Guidance to check:* Local policy
- <sub>`toxico-015`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Childhood poisoning</b> (3)</summary>

**🔺 Keep a child at home after an accidental exposure, or send to hospital?**

- *When:* Triage
- *Options:* home observation with callback / emergency department by car / emergency medical services
- *It depends on:* product and strength, worst-case exposure, age and weight, symptoms, caregiver reliability, travel time
- *AI today:* Early research
- *Guidance to check:* America's Poison Centers: out-of-hospital management
- <sub>`toxico-016`, reviewed by an AI specialist</sub>

**🔺 Admit a well toddler after possible exposure to an opioid or diabetes tablet?**

- *When:* Judge risk and stage
- *Options:* admit for monitoring / short observation then recheck / discharge with callback
- *It depends on:* drug and release type, time since exposure, glucose, breathing rate, reliability of pill count
- *AI today:* Early research
- *Guidance to check:* America's Poison Centers: out-of-hospital management; Local policy
- <sub>`toxico-017`, reviewed by an AI specialist</sub>

**🔺 Report a young child's drug exposure to child protection services?**

- *When:* Hand over and follow up
- *Options:* report now / social work review then decide / home safety teaching without report
- *It depends on:* child's age, substance, home storage, repeated events, delay in seeking care, reporting law
- *AI today:* Human judgment
- *Guidance to check:* AAP: child abuse and neglect; State or provincial law: mandatory reporting
- <sub>`toxico-018`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Diabetes drug poisoning</b> (1)</summary>

**🟡 Add octreotide for repeated low glucose after a sulfonylurea, or continue dextrose alone?**

- *When:* Choose treatment
- *Options:* dextrose plus octreotide / dextrose with frequent checks / dextrose infusion
- *It depends on:* glucose trend, relapse after dextrose, kidney function, drug duration, age, fluid tolerance
- *AI today:* Early research
- *Guidance to check:* Local policy
- <sub>`toxico-019`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Drug packet ingestion</b> (1)</summary>

**🔺 Operate on a person carrying swallowed drug packets, or use bowel irrigation and observe?**

- *When:* Choose treatment
- *Options:* whole-bowel irrigation with monitoring / surgery now / observe until packets pass
- *It depends on:* drug type, signs of packet leak, bowel obstruction, packet count on CT, packets passed, time since swallowing
- *AI today:* Early research
- *Guidance to check:* AACT: whole-bowel irrigation; Local policy
- <sub>`toxico-059`, draft</sub>

</details>

<details>
<summary><b>Heart drug poisoning</b> (2)</summary>

**🔺 Start heart-lung support for poisoning shock that is not responding to drugs?**

- *When:* Choose treatment
- *Options:* start now / transfer to a capable center / continue maximal drug treatment
- *It depends on:* vasopressor needs, lactate, rhythm, expected drug clearance, bleeding risk, center access
- *AI today:* Early research
- *Guidance to check:* AHA: life-threatening toxicity due to poisoning; ELSO: cardiac support in adults
- <sub>`toxico-020`, reviewed by an AI specialist</sub>

**🔺 Give digoxin antibody fragments to an older adult with long-term digoxin toxicity?**

- *When:* Choose treatment
- *Options:* give antibody fragments / stop digoxin and monitor / temporary pacing while antidote comes
- *It depends on:* rhythm and heart rate, potassium, kidney function, digoxin level timing, symptoms, need for digoxin
- *AI today:* Early research
- *Guidance to check:* AHA: life-threatening toxicity due to poisoning; FDA: digoxin immune fab label
- <sub>`toxico-021`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Iron poisoning</b> (1)</summary>

**🔺 Start deferoxamine for a child after iron ingestion, or observe?**

- *When:* Choose treatment
- *Options:* observe with repeat levels / deferoxamine / whole-bowel irrigation plus observation
- *It depends on:* blood pressure, consciousness, acidosis, iron level timing, vomiting, tablets on X-ray
- *AI today:* Early research
- *Guidance to check:* FDA: deferoxamine label; AACT: whole-bowel irrigation
- <sub>`toxico-022`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Irritant gas exposure</b> (1)</summary>

**🟡 Discharge a symptom-free worker after irritant gas exposure, or observe for late lung injury?**

- *When:* Judge risk and stage
- *Options:* discharge with return advice / observe for several hours / observe up to 24 hours for phosgene or nitrogen oxides / admit
- *It depends on:* gas identity and solubility, length and concentration of exposure, oxygen level on exertion, asthma, chest X-ray, poison center advice
- *AI today:* Early research
- *Guidance to check:* ATSDR: medical management guidelines for chemical exposures
- <sub>`toxico-023`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Lead poisoning</b> (1)</summary>

**🟡 Test this toddler's blood for lead, or use risk questions only?**

- *When:* Prevent and screen
- *Options:* finger-stick lead test / venous lead test / risk questions first
- *It depends on:* housing age, insurance program, recent immigration, imported spices or pottery, sibling result, local rules
- *AI today:* Early research
- *Guidance to check:* CDC: childhood lead poisoning prevention; CMS: Medicaid lead screening
- <sub>`toxico-024`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Lithium poisoning</b> (1)</summary>

**🔺 Dialyze for lithium toxicity, or treat with fluids and repeat levels?**

- *When:* Choose treatment
- *Options:* fluids with repeat levels / dialysis now / whole-bowel irrigation plus fluids
- *It depends on:* confusion or seizures, lithium level trend, kidney function, long-term use, slow-release product
- *AI today:* Early research
- *Guidance to check:* EXTRIP: lithium
- <sub>`toxico-025`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Marine sting</b> (2)</summary>

**🟡 Which first aid should a caller use for a jellyfish sting in North American waters?**

- *When:* Triage
- *Options:* hot water immersion after tentacle removal / vinegar rinse then hot water / emergency services now
- *It depends on:* region and likely species, tentacles on skin, pain severity, breathing or collapse, eye involvement
- *AI today:* Early research
- *Guidance to check:* AHA: first aid; Local policy
- <sub>`toxico-060`, draft</sub>

**🟡 Image and explore a stingray or lionfish wound after hot water, or send home?**

- *When:* Choose treatment
- *Options:* hot water and wound care alone / imaging plus exploration / imaging, exploration and antibiotics
- *It depends on:* pain after hot water, wound depth and site, retained spine risk, time since injury, diabetes or liver disease, tetanus status
- *AI today:* Early research
- *Guidance to check:* Local policy
- <sub>`toxico-061`, draft</sub>

</details>

<details>
<summary><b>Medetomidine withdrawal</b> (2)</summary>

**🔺 Treat sudden vomiting and high blood pressure after fentanyl use as medetomidine withdrawal?**

- *When:* Diagnose
- *Options:* treat for medetomidine plus opioid withdrawal / treat opioid withdrawal alone / investigate other causes first
- *It depends on:* speed of onset, heart rate, blood pressure, tremor, lack of diarrhea, local drug supply
- *AI today:* Early research
- *Guidance to check:* ASAM: medetomidine intoxication and withdrawal; CDC: medetomidine in the illegal drug supply
- *Also faced in:* [Psychiatry and addiction](psychiatry-and-addiction.md)
- <sub>`toxico-026`, reviewed by an AI specialist</sub>

**🔺 Move to a dexmedetomidine infusion when clonidine is not controlling withdrawal?**

- *When:* Monitor
- *Options:* increase clonidine and opioid treatment / ICU transfer for dexmedetomidine infusion / clonidine patch plus injected drugs
- *It depends on:* vomiting, blood pressure, heart rate, agitation, opioid withdrawal control, ICU access
- *AI today:* Early research
- *Guidance to check:* ASAM: medetomidine intoxication and withdrawal; CDC: medetomidine in the illegal drug supply
- <sub>`toxico-027`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Metal poisoning</b> (5)</summary>

**🟡 Act on a urine metal test taken after a chelating drug was given?**

- *When:* Diagnose
- *Options:* disregard and retest without chelator / look for an exposure source / refer to toxicology
- *It depends on:* exposure history, symptoms, timing of chelator, recent seafood, reference range used
- *AI today:* Early research
- *Guidance to check:* ACMT: post-chelator challenge urinary metal testing
- <sub>`toxico-028`, reviewed by an AI specialist</sub>

**🟡 Act on a raised total urine arsenic, or order speciation after a seafood-free period?**

- *When:* Diagnose
- *Options:* repeat with speciation after avoiding seafood / test well water and household / refer to toxicology now
- *It depends on:* seafood in past days, well water, symptoms, work exposure, nerve or skin findings, creatinine correction
- *AI today:* Early research
- *Guidance to check:* ATSDR: arsenic toxicity
- <sub>`toxico-062`, draft</sub>

**🟡 Refer for hip revision when blood cobalt is raised with a metal-on-metal implant?**

- *When:* Judge risk and stage
- *Options:* repeat levels and image the hip / heart, thyroid and nerve tests plus orthopedic referral / urgent orthopedic referral for revision
- *It depends on:* blood cobalt and chromium, hip pain, heart or thyroid changes, hearing or vision change, soft tissue imaging, kidney function
- *AI today:* Early research
- *Guidance to check:* FDA: metal-on-metal hip implants
- <sub>`toxico-063`, draft</sub>

**🟡 Remove a worker from cadmium exposure when urine or blood markers rise?**

- *When:* Choose treatment
- *Options:* continue with repeat monitoring / tighter controls and earlier retest / medical removal from exposure
- *It depends on:* urine cadmium, blood cadmium, urine beta-2 microglobulin, kidney function, years exposed, smoking
- *AI today:* Early research
- *Guidance to check:* OSHA: cadmium standard
- <sub>`toxico-029`, reviewed by an AI specialist</sub>

**🟡 Chelate for a raised blood mercury in a frequent fish eater, or change diet and retest?**

- *When:* Choose treatment
- *Options:* change fish intake and retest / look for non-diet sources and test urine / refer to toxicology for chelation decision
- *It depends on:* fish intake, mercury form tested, symptoms, pregnancy or plans, blood level trend, other mercury sources
- *AI today:* Early research
- *Guidance to check:* FDA: advice about eating fish; ATSDR: mercury toxicity
- <sub>`toxico-064`, draft</sub>

</details>

<details>
<summary><b>Methemoglobinemia</b> (1)</summary>

**🔺 Give methylene blue for methemoglobinemia, or oxygen and observation?**

- *When:* Choose treatment
- *Options:* oxygen and observation / methylene blue / ascorbic acid / exchange transfusion
- *It depends on:* symptoms, methemoglobin level, G6PD status, serotonin-raising drugs, anemia, heart disease
- *AI today:* Early research
- *Guidance to check:* AHA: life-threatening toxicity due to poisoning; FDA: methylene blue label
- <sub>`toxico-030`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Mushroom poisoning</b> (1)</summary>

**🔺 Admit a patient whose vomiting began many hours after eating wild mushrooms?**

- *When:* Judge risk and stage
- *Options:* admit with liver monitoring / transfer to a transplant center / observe with repeat liver tests
- *It depends on:* delay to symptoms, liver enzymes, INR, kidney function, hydration, mushroom identification
- *AI today:* Early research
- *Guidance to check:* ACG: acute liver failure; AASLD: acute liver failure
- <sub>`toxico-031`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Opioid overdose</b> (4)</summary>

**🟡 Supply take-home naloxone before discharge to someone who uses any street drug?**

- *When:* Prevent and screen
- *Options:* hand over naloxone now / prescribe naloxone / hand over naloxone plus drug-checking supplies
- *It depends on:* drug use pattern, past overdose, prescribed opioids, people at home, access to a pharmacy
- *AI today:* Early research
- *Guidance to check:* CDC: overdose prevention; ASAM: opioid use disorder
- <sub>`toxico-032`, reviewed by an AI specialist</sub>

**🟡 Reverse this overdose with naloxone or with longer-acting nalmefene?**

- *When:* Choose treatment
- *Options:* naloxone / nalmefene / assisted ventilation alone
- *It depends on:* opioid likely involved, opioid dependence, breathing, time to hospital, observation capacity
- *AI today:* Early research
- *Guidance to check:* ACMT: nalmefene for opioid overdose; FDA: nalmefene label
- <sub>`toxico-033`, reviewed by an AI specialist</sub>

**🔺 Repeat naloxone when breathing stays slow, or support breathing and seek another cause?**

- *When:* Monitor
- *Options:* repeat naloxone / start a naloxone infusion / assisted ventilation and search for another cause / intubate
- *It depends on:* breathing rate, oxygen level, response to first dose, long-acting opioid or sedative adulterant, head injury, glucose
- *AI today:* Early research
- *Guidance to check:* AHA: opioid-associated emergencies; CDC: medetomidine in the illegal drug supply
- <sub>`toxico-034`, reviewed by an AI specialist</sub>

**🟡 Start buprenorphine before discharge after an opioid overdose?**

- *When:* Hand over and follow up
- *Options:* start in the emergency department / supply for home start / refer for methadone / follow-up visit only
- *It depends on:* withdrawal score, time since last opioid, methadone use, sedative use, patient preference
- *AI today:* Early research
- *Guidance to check:* ACEP: opioids in the emergency department; ASAM: opioid use disorder
- <sub>`toxico-035`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Opioid withdrawal</b> (1)</summary>

**🟡 Start buprenorphine at standard, high or gradual low doses in a fentanyl user?**

- *When:* Choose treatment
- *Options:* standard start / high-dose start / low-dose start with continued opioid
- *It depends on:* withdrawal score, time since last use, past precipitated withdrawal, methadone use, setting
- *AI today:* Early research
- *Guidance to check:* ASAM: buprenorphine for people using high-potency opioids
- <sub>`toxico-036`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Pesticide poisoning</b> (3)</summary>

**🔺 Decontaminate a sick pesticide-exposed patient first, or start treatment at the same time?**

- *When:* Triage
- *Options:* decontaminate and treat together / decontaminate first / lifesaving treatment first in protective gear
- *It depends on:* breathing, secretions, clothing contamination, staff protection, number of patients
- *AI today:* Early research
- *Guidance to check:* ATSDR: medical management guidelines for chemical exposures; CDC: chemical emergencies
- <sub>`toxico-037`, reviewed by an AI specialist</sub>

**🔺 Add pralidoxime to atropine for organophosphate poisoning?**

- *When:* Choose treatment
- *Options:* atropine plus pralidoxime / atropine alone with ventilation support
- *It depends on:* weakness, breathing, time since exposure, product type, secretions, response to atropine
- *AI today:* Early research
- *Guidance to check:* AHA: life-threatening toxicity due to poisoning; FDA: pralidoxime label
- <sub>`toxico-038`, reviewed by an AI specialist</sub>

**🟡 Remove a pesticide handler from spraying when cholinesterase falls below baseline?**

- *When:* Choose treatment
- *Options:* remove from handling and retest / retest promptly and review work practices / continue work with routine testing
- *It depends on:* percent fall from baseline, red cell or plasma enzyme, symptoms, products handled, baseline quality, state rule
- *AI today:* Early research
- *Guidance to check:* EPA: recognition and management of pesticide poisonings; State or provincial law: cholinesterase monitoring
- <sub>`toxico-065`, draft</sub>

</details>

<details>
<summary><b>Salicylate poisoning</b> (3)</summary>

**🔺 Test an older adult with confusion and fast breathing for salicylate poisoning?**

- *When:* Choose tests
- *Options:* salicylate level plus sepsis workup / sepsis workup and blood gas, level only if unexplained
- *It depends on:* aspirin or topical salicylate use, acid-base pattern, fever, hearing change, kidney function
- *AI today:* Early research
- *Guidance to check:* ACMT: salicylate toxicity
- <sub>`toxico-039`, reviewed by an AI specialist</sub>

**🔺 Start dialysis for salicylate poisoning now, or continue urine alkalinization?**

- *When:* Choose treatment
- *Options:* dialysis plus alkalinization / alkalinization with frequent levels
- *It depends on:* mental state, blood pH, level trend, kidney function, fluid in the lungs, older age
- *AI today:* Early research
- *Guidance to check:* EXTRIP: salicylates; ACMT: salicylate toxicity
- <sub>`toxico-040`, reviewed by an AI specialist</sub>

**🔺 Intubate a tiring patient with severe salicylate poisoning, or avoid it and dialyze first?**

- *When:* Choose treatment
- *Options:* avoid intubation and dialyze urgently / intubate with matched high ventilation plus dialysis
- *It depends on:* breathing effort, blood pH and carbon dioxide, consciousness, time to dialysis, operator skill
- *AI today:* Early research
- *Guidance to check:* ACMT: salicylate toxicity
- <sub>`toxico-041`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Scorpion sting</b> (1)</summary>

**🔺 Give antivenom to a child with nerve signs after a scorpion sting, or sedate and observe?**

- *When:* Choose treatment
- *Options:* give antivenom / sedation and pain relief with monitoring / transfer for antivenom
- *It depends on:* eye movements, limb jerking, secretions, breathing, age, antivenom supply
- *AI today:* Early research
- *Guidance to check:* FDA: scorpion antivenom label
- <sub>`toxico-042`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Sedative overdose</b> (1)</summary>

**🔺 Give flumazenil to a deeply sedated patient after benzodiazepine exposure?**

- *When:* Choose treatment
- *Options:* supportive care without flumazenil / flumazenil / intubate and ventilate
- *It depends on:* long-term benzodiazepine use, seizure history, co-ingested drugs, ECG, breathing, child or procedural sedation
- *AI today:* Early research
- *Guidance to check:* AHA: life-threatening toxicity due to poisoning
- <sub>`toxico-066`, draft</sub>

</details>

<details>
<summary><b>Sedative withdrawal</b> (1)</summary>

**🔺 Treat fever and new spasticity in a patient with a baclofen pump as withdrawal?**

- *When:* Diagnose
- *Options:* give replacement drug and check the pump now / treat sepsis and check the pump / check the pump first
- *It depends on:* pump refill date, alarm, muscle tone, itching, mental state, infection signs
- *AI today:* Early research
- *Guidance to check:* FDA: intrathecal baclofen label
- <sub>`toxico-043`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Self-harm overdose</b> (2)</summary>

**🔺 Treat a self-harm patient who refuses the antidote?**

- *When:* Choose treatment
- *Options:* treat under emergency or mental health law / keep persuading and reassess capacity / respect refusal
- *It depends on:* decision-making capacity, intoxication, suicidal intent, time left for benefit, local law
- *AI today:* Human judgment
- *Guidance to check:* State or provincial law: consent and emergency treatment; Local policy
- <sub>`toxico-044`, reviewed by an AI specialist</sub>

**🟡 Clear an overdose patient for psychiatric care now, or keep medical observation?**

- *When:* Hand over and follow up
- *Options:* clear for psychiatric care / extend observation / admit medically
- *It depends on:* time since ingestion, slow-release product, mental state, repeat ECG, acetaminophen level, vital signs
- *AI today:* Early research
- *Guidance to check:* ACEP: adult psychiatric patient in the emergency department
- <sub>`toxico-045`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Smoke and cyanide poisoning</b> (1)</summary>

**🔺 Give hydroxocobalamin to a fire victim before cyanide can be confirmed?**

- *When:* Choose treatment
- *Options:* give now / oxygen and airway care then reassess / give only if shock or high lactate appears
- *It depends on:* soot in the airway, consciousness, blood pressure, lactate, cardiac arrest, burn size
- *AI today:* Early research
- *Guidance to check:* AHA: life-threatening toxicity due to poisoning; FDA: hydroxocobalamin label
- <sub>`toxico-046`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Snakebite</b> (3)</summary>

**🔺 Give antivenom for a pit viper bite now, or observe for progression?**

- *When:* Choose treatment
- *Options:* give antivenom / observe with repeat examinations and labs / transfer for antivenom
- *It depends on:* spread of swelling, clotting tests, platelets, blood pressure, bite site, snake region
- *AI today:* Early research
- *Guidance to check:* Wilderness Medical Society: pit viper bites
- <sub>`toxico-047`, reviewed by an AI specialist</sub>

**🔺 Give antivenom after a coral snake bite before weakness appears?**

- *When:* Choose treatment
- *Options:* give early / admit and give at first sign / transfer to a center holding antivenom
- *It depends on:* snake identification, fang marks, bite region, bulbar signs, breathing capacity, antivenom supply
- *AI today:* Early research
- *Guidance to check:* FDA: coral snake antivenin label
- <sub>`toxico-048`, reviewed by an AI specialist</sub>

**🔺 Perform fasciotomy for a tense swollen limb after snakebite, or give more antivenom first?**

- *When:* Choose treatment
- *Options:* more antivenom and remeasure / fasciotomy / surgical review with serial pressures
- *It depends on:* measured compartment pressure, pain, pulses, antivenom given, clotting, child or adult
- *AI today:* Early research
- *Guidance to check:* Wilderness Medical Society: pit viper bites
- <sub>`toxico-049`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Spider bite</b> (2)</summary>

**🟡 Treat a necrotic skin sore blamed on a spider as a recluse bite or as infection?**

- *When:* Diagnose
- *Options:* treat as skin infection with drainage or antibiotics / wound care as recluse bite with blood tests / biopsy and wider workup
- *It depends on:* recluse native range, spider seen, number of sores, pus or abscess, fever, dark urine or anemia
- *AI today:* Early research
- *Guidance to check:* Local policy
- <sub>`toxico-067`, draft</sub>

**🟡 Give antivenom for severe black widow bite pain, or use pain and muscle relaxant drugs alone?**

- *When:* Choose treatment
- *Options:* opioid plus benzodiazepine alone / antivenom after failed pain control / antivenom early
- *It depends on:* pain despite opioids, blood pressure, age, pregnancy, horse serum allergy or asthma, antivenom supply
- *AI today:* Early research
- *Guidance to check:* FDA: black widow spider antivenin label
- <sub>`toxico-068`, draft</sub>

</details>

<details>
<summary><b>Stimulant poisoning</b> (1)</summary>

**🔺 Use ice-water immersion or another cooling method for stimulant overheating?**

- *When:* Choose treatment
- *Options:* ice-water immersion / evaporative cooling with ice packs / sedation and paralysis plus active cooling
- *It depends on:* core temperature, mental state, rhythm, airway, equipment, staffing
- *AI today:* Early research
- *Guidance to check:* AHA: life-threatening toxicity due to poisoning; ASAM: stimulant use disorder
- <sub>`toxico-050`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Toxic alcohol poisoning</b> (2)</summary>

**🔺 Give fomepizole before methanol or ethylene glycol levels are back?**

- *When:* Choose treatment
- *Options:* give now / repeat blood gas and gaps in an hour
- *It depends on:* unexplained acidosis, osmolar gap, visual symptoms, kidney injury, history, result turnaround
- *AI today:* Early research
- *Guidance to check:* FDA: fomepizole label; AACT: methanol poisoning
- <sub>`toxico-051`, reviewed by an AI specialist</sub>

**🔺 Add dialysis to fomepizole for methanol or ethylene glycol poisoning?**

- *When:* Choose treatment
- *Options:* fomepizole plus dialysis / fomepizole alone with frequent blood gases
- *It depends on:* blood pH, anion gap, vision, kidney function, alcohol level, coma or seizures
- *AI today:* Early research
- *Guidance to check:* EXTRIP: methanol; EXTRIP: ethylene glycol
- <sub>`toxico-052`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Unknown poisoning</b> (6)</summary>

**🔺 Give an antidote now or wait for test results when the poison is unknown?**

- *When:* Triage
- *Options:* give the likely antidote now / supportive care while results come / poison center or toxicologist advice first
- *It depends on:* vital signs, pupils and skin, ECG, anion gap, bedside glucose, antidote risk
- *AI today:* Early research
- *Guidance to check:* AHA: life-threatening toxicity due to poisoning
- <sub>`toxico-053`, reviewed by an AI specialist</sub>

**🟡 Order a full laboratory drug screen, or only targeted drug levels?**

- *When:* Choose tests
- *Options:* acetaminophen and targeted levels only / targeted levels plus full screen
- *It depends on:* toxic syndrome on examination, history reliability, self-harm intent, ECG, acid-base result, time to result
- *AI today:* Early research
- *Guidance to check:* Local policy
- <sub>`toxico-054`, reviewed by an AI specialist</sub>

**🔺 Which toxic syndrome should guide treatment of an agitated patient with unknown exposure?**

- *When:* Diagnose
- *Options:* treat as anticholinergic / treat as stimulant / treat as serotonin toxicity / treat as sedative withdrawal
- *It depends on:* temperature, skin moisture, pupils, muscle tone and clonus, bowel sounds, medicine list
- *AI today:* Early research
- *Guidance to check:* AHA: life-threatening toxicity due to poisoning; Local policy
- <sub>`toxico-055`, reviewed by an AI specialist</sub>

**🟡 Admit this overdose patient to ICU, or observe on a monitored ward?**

- *When:* Judge risk and stage
- *Options:* ICU / monitored ward / emergency observation unit
- *It depends on:* consciousness, breathing, blood pressure, ECG intervals, substance and release type, age and illnesses
- *AI today:* Early research
- *Guidance to check:* SCCM: ICU admission, discharge and triage
- <sub>`toxico-056`, reviewed by an AI specialist</sub>

**🟡 Give activated charcoal to a patient arriving after an overdose?**

- *When:* Choose treatment
- *Options:* give one dose / give repeated doses / withhold charcoal
- *It depends on:* time since ingestion, substance, airway protection, vomiting, slow-release product, antidote available
- *AI today:* Early research
- *Guidance to check:* AACT: single-dose activated charcoal; AACT: multiple-dose activated charcoal
- <sub>`toxico-057`, reviewed by an AI specialist</sub>

**🔺 Intubate a deeply drowsy poisoned patient who is still breathing well, or observe?**

- *When:* Choose treatment
- *Options:* observe closely without intubation / intubate now / give a reversal drug first
- *It depends on:* consciousness trend, oxygen and carbon dioxide, vomiting, expected course, substance, staffing
- *AI today:* Early research
- *Guidance to check:* Local policy
- <sub>`toxico-058`, reviewed by an AI specialist</sub>

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Give lipid emulsion for a seizure or odd heart rhythm after a nerve block? ([Anesthesia and pain](anesthesia-and-pain.md))
- Start high-dose insulin or ECMO for shock from calcium channel or beta blocker overdose? ([Critical care](critical-care.md))
- Discharge, keep observing or start an infusion after a person wakes with naloxone? ([Emergency medicine](emergency-medicine.md))
- Start acetylcysteine before the drug level is back or when the time of ingestion is unknown? ([Emergency medicine](emergency-medicine.md))
- Start chelation, or remove the source and retest, for a child with a raised blood lead level? ([Pediatrics and newborn care](pediatrics-and-newborn-care.md))
- Is fever with stiffness neuroleptic malignant syndrome, serotonin syndrome or infection? ([Psychiatry and addiction](psychiatry-and-addiction.md))
- Remove a worker from lead work at this blood lead level? ([Public health, travel and occupational medicine](public-health-travel-and-occupational-medicine.md))
