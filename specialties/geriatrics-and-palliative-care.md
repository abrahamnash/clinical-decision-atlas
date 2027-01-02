# Geriatrics and palliative care

[← Pediatrics and newborn care](pediatrics-and-newborn-care.md) · [All specialties](README.md) · [Public health, travel and occupational medicine →](public-health-travel-and-occupational-medicine.md)

[Studies, code and data for this specialty](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/landscape/specialties/geriatrics-and-palliative-care.md)

**314 decisions across 73 clinical problems.** Open a problem to see its decisions, in order of care.

■ AI acts, a clinician checks samples: 1 · ● AI recommends, the clinician decides: 144 · ▲ AI informs, the clinician decides: 169

AI might help with 271 of these. The other 43 rest on human judgment.

> **Research only. No clinician has reviewed it. Never use it for patient care.** AI wrote it. Each decision says how far it has been checked.

<details>
<summary><b>Bowel leakage and impaction</b> (2)</summary>

**Which bowel plan for daily stool leakage in a person with dementia?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Toilet trips after meals with diet and drug changes / Planned suppository or enema days / Pads with skin care only
- *It depends on:* stool form, impaction on exam, reaction to toileting help, laxative or metformin use, walking, caregiver capacity
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCRS: fecal incontinence
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the…](https://www.guidelinecentral.com/guideline/9290/) (2023)
- <sub>`geriat-072`, checked by an AI acting as a specialist</sub>

**Change the feed, change drugs or test for infection when a tube-fed adult gets diarrhea?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Review liquid drugs and laxatives first / Test for C. difficile / Slow or change the feed / Clear impaction
- *It depends on:* recent antibiotics, liquid drugs with sorbitol, feed rate and type, fever or pain, impaction on exam, dehydration
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: adult enteral nutrition
- <sub>`geriat-073`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Bowel obstruction in cancer</b> (1)</summary>

**Choose surgery, stent, drain tube or drugs for bowel blockage in advanced cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drugs for vomiting, secretions and swelling, including a steroid / Stent / Surgery / Venting stomach tube
- *It depends on:* number of blocked sites, ascites, function, nutrition, life expectancy, perforation signs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* MASCC: malignant bowel obstruction; NCCN: palliative care
- *Documents:* [MASCC multidisciplinary evidence-based recommendations for the management of malignant bowel…](https://doi.org/10.1007/s00520-022-06889-8) (2022)
- <sub>`geriat-001`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Breathlessness in serious illness</b> (5)</summary>

**Add a benzodiazepine or a steroid when an opioid does not relieve breathlessness?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Benzodiazepine for panic / Short steroid course for tumor or wheeze / Raise the opioid / Look again for fluid, clot or infection
- *It depends on:* panic with breathlessness, airway tumor or swelling, wheeze, breathing rate and sedation, delirium or falls, infection or diabetes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: dyspnea in advanced cancer
- *Documents:* [Management of Dyspnea in Advanced Cancer: ASCO Guideline](https://doi.org/10.1200/jco.20.03465) (2021)
- <sub>`geriat-074`, checked by an AI acting as a specialist</sub>

**Start a low-dose opioid for breathlessness that persists after treating the cause?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Fan, positioning and breathing training / Add low-dose opioid / Oxygen when oxygen is low
- *It depends on:* breathlessness at rest, underlying disease, carbon dioxide retention, prior opioid use, kidney function, life expectancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: dyspnea in advanced cancer; ATS: palliative care in respiratory disease
- *Documents:* [Management of Dyspnea in Advanced Cancer: ASCO Guideline](https://doi.org/10.1200/jco.20.03465) (2021)
- <sub>`geriat-002`, checked by an AI acting as a specialist</sub>

**Try oxygen for breathlessness when the oxygen level is normal?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fan or cool air on the face / Short oxygen trial with a stop rule / Go straight to a low-dose opioid
- *It depends on:* oxygen level at rest and on walking, relief from a fan, carbon dioxide retention, smoking in the home, cost and tubing burden, patient belief in it
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: dyspnea in advanced cancer
- *Documents:* [Management of Dyspnea in Advanced Cancer: ASCO Guideline](https://doi.org/10.1200/jco.20.03465) (2021)
- <sub>`geriat-075`, checked by an AI acting as a specialist</sub>

**Which first step for sudden severe breathlessness in the last days of life?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fast-acting opioid with a sedative and sitting up / Diuretic or other quick fix with opioid / Continuous sedation when distress persists
- *It depends on:* likely cause such as fluid or airway bleed, opioid use so far, injection route, alertness, comfort plan on file, family present
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: dyspnea in advanced cancer; ATS: palliative care in respiratory disease
- *Documents:* [Management of Dyspnea in Advanced Cancer: ASCO Guideline](https://doi.org/10.1200/jco.20.03465) (2021)
- <sub>`geriat-076`, checked by an AI acting as a specialist</sub>

**Fan and positioning, an opioid or treatment of the cause first for new breathlessness?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Treat the cause first / Comfort steps first / Opioid first with cause treated alongside / Call for urgent help
- *It depends on:* sudden or gradual, oxygen level, likely cause can be fixed, goals of care, anxiety, drug already tried
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: dyspnea in advanced cancer; ATS: palliative care in respiratory illness
- *Documents:* [Management of Dyspnea in Advanced Cancer: ASCO Guideline](https://doi.org/10.1200/jco.20.03465) (2021)
- <sub>`geriat-315`, draft</sub>

</details>

<details>
<summary><b>Cancer wounds and bleeding</b> (4)</summary>

**Plan for a sudden fatal bleed at home, move to a hospice unit, or treat the vessel first?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Home plan with dark towels and a ready sedative / Move to an inpatient hospice unit / Stent or embolize the vessel first
- *It depends on:* tumor near a major artery, small warning bleed, life expectancy and goals, caregiver ability, blood thinner use, distance to help
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCI: last days of life
- <sub>`geriat-080`, checked by an AI acting as a specialist</sub>

**Sedate and stay, or try to stop the bleeding, in a massive tumor bleed near the end of life?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Sedative, pressure and stay with the patient / Emergency transfer for embolization or surgery / Reverse the blood thinner and give tranexamic acid
- *It depends on:* known wishes and code status, bleeding speed, awake and frightened, treatable vessel, blood thinner on board, minutes to hospital
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* NCI: last days of life
- <sub>`geriat-077`, checked by an AI acting as a specialist</sub>

**Which step next when a cancer wound keeps oozing blood despite pressure?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Non-stick hemostatic dressing / Tranexamic acid on the wound / Palliative radiation / Embolization or surgery
- *It depends on:* bleeding rate, blood thinner use, platelet count, nearby major vessel, past radiation to the site, life expectancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Nurses Specialized in Wound, Ostomy and Continence Canada: malignant skin wounds
- *Documents:* [Executive Summary: Topical Management of Malignant Cutaneous Wounds: Canadian Best Practice…](https://doi.org/10.1097/won.0000000000001142) (2024)
- <sub>`geriat-078`, checked by an AI acting as a specialist</sub>

**Which treatment for bad odor from an open cancer wound?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Metronidazole on the wound / Charcoal or silver dressing / Antibiotic by mouth for spreading infection / Gentle removal of dead tissue
- *It depends on:* dead tissue, spreading infection signs, amount of drainage, bleeding tendency, pain at dressing change, distress and isolation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Nurses Specialized in Wound, Ostomy and Continence Canada: malignant skin wounds
- *Documents:* [Executive Summary: Topical Management of Malignant Cutaneous Wounds: Canadian Best Practice…](https://doi.org/10.1097/won.0000000000001142) (2024)
- <sub>`geriat-079`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Caregiver strain</b> (2)</summary>

**Report rough handling by an exhausted caregiver, or support the family first?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Report and separate them now / Report and add urgent respite / Urgent respite and early visit where law leaves discretion
- *It depends on:* injury or fear seen in private interview, single event or pattern, reporting duty, caregiver drinking, patient capacity and wish, respite available today
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* State or provincial law: adult protective services
- <sub>`geriat-081`, checked by an AI acting as a specialist</sub>

**Which relief for a caregiver who can no longer cope?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Day program or more home hours / Short stay in a facility / Pay a family member through a public program / Permanent move to a care home
- *It depends on:* nights without sleep, caregiver illness or suicide thoughts, lifting and behavior needs, veteran or Medicaid status, savings, patient wish
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CMS: home and community-based services; Department of Veterans Affairs: caregiver support
- <sub>`geriat-082`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Children with serious illness</b> (7)</summary>

**Add palliative care or hospice while a child still gets disease-directed treatment?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Palliative care with ongoing treatment / Hospice with ongoing treatment / Hospital team alone
- *It depends on:* illness stage, symptom burden, family goals, child's own voice, insurance rules, home nursing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: pediatric palliative and hospice care; CMS: concurrent care for children in hospice
- <sub>`geriat-003`, checked by an AI acting as a specialist</sub>

**Plan comfort care or intensive care at birth for a fetus with a life-limiting condition?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Comfort care at birth / Trial of intensive care / Full intensive care
- *It depends on:* certainty of diagnosis, expected survival, gestational age, parental values, delivery risks to mother, treatable parts
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACOG: perinatal palliative care; AAP: pediatric palliative and hospice care
- <sub>`geriat-004`, checked by an AI acting as a specialist</sub>

**Stop tube feeding in a child with a permanent, severe condition near the end of life?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Lower the feeds to a comfortable amount / Stop feeds with comfort care / Continue feeds / Ethics consultation
- *It depends on:* feeding pain or intolerance, chance of awareness, expected survival, parents' values, ethics input, state law
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: forgoing medically provided nutrition and hydration in children
- <sub>`geriat-083`, checked by an AI acting as a specialist</sub>

**Tell a teenager that the illness is terminal when parents object?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Coach parents and tell the teenager together / Answer the teenager's direct questions honestly / Wait and meet parents again / Ethics consultation
- *It depends on:* teenager's questions and maturity, parents' reasons, treatment choices waiting, mood, faith and culture, time left
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: pediatric palliative and hospice care; AAP: informed consent in children
- *Documents:* [Informed Consent in Decision-Making in Pediatric Practice](https://doi.org/10.1542/peds.2016-1485) (2016)
- <sub>`geriat-084`, checked by an AI acting as a specialist</sub>

**Try a drug or keep searching when a child with severe brain impairment cries without clear cause?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Search again for a hidden source / Gabapentin trial / Change feeds or treat a gut cause / Treat muscle spasm
- *It depends on:* signs of fracture or ear or tooth trouble, shunt or feeding tube in place, link to feeds, constipation, muscle spasm, pain behavior score
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: pain in children with severe central nervous system impairment
- <sub>`geriat-270`, draft</sub>

**Which opioid route for a dying baby with pain or hard breathing?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Low-dose morphine by mouth or tube / Fentanyl spray in the nose / Continuous infusion by vein or under the skin
- *It depends on:* feeding tube or vein in place, breathing pattern, kidney and liver function, prematurity, home or hospital, nurse visits
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: pediatric palliative and hospice care
- <sub>`geriat-085`, checked by an AI acting as a specialist</sub>

**Plan for a child to die at home, in hospital or in a hospice house?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with children's hospice / Hospital with a familiar team / Hospice house / Home first with an agreed hospital bed
- *It depends on:* family wish, expected symptoms such as seizures or bleeding, children's hospice nearby, siblings, equipment, state rules on death at home
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: end-of-life care for children
- *Documents:* [Guidance for Pediatric End-of-Life Care](https://doi.org/10.1542/peds.2022-057011) (2022)
- <sub>`geriat-086`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Conflict over treatment</b> (4)</summary>

**Follow the surrogate when choices go against the patient's written wishes?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Follow the written wishes and explain / Ethics consultation before acting / Follow the surrogate when the document does not fit / Seek court review
- *It depends on:* exact words of the document, how well it fits this illness, later talks with the patient, surrogate's reasons, legal power given, urgency
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* State or provincial law: advance directives and surrogates; SCCM: end-of-life care in the ICU
- *Documents:* [Society of Critical Care Medicine Clinical Practice Guidelines on Adult End-of-Life Care in…](https://doi.org/10.1097/ccm.0000000000006856) (2025)
- <sub>`geriat-087`, checked by an AI acting as a specialist</sub>

**Offer a time-limited trial when nobody can agree whether more treatment will help?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Trial with a set review date / Start comfort-focused care / Continue without a limit / Ethics consultation
- *It depends on:* chance of benefit, clear signs of success or failure, burden of treatment, patient's values, who will review and when, reversible cause
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AHA: palliative care in critical heart illness; SCCM: end-of-life care in the ICU
- *Documents:* [Palliative and End-of-Life Care During Critical Cardiovascular Illness: A Scientific Statement…](https://doi.org/10.1161/cir.0000000000001334) (2025); [Society of Critical Care Medicine Clinical Practice Guidelines on Adult End-of-Life Care in…](https://doi.org/10.1097/ccm.0000000000006856) (2025)
- <sub>`geriat-088`, checked by an AI acting as a specialist</sub>

**Tell a capable patient the diagnosis when the family asks the team to hide it?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Ask the patient how much to share and with whom / Tell the patient now / Patient names a relative to receive news and decide
- *It depends on:* how much the patient wants to know, who the patient wants told, culture and faith, treatment consent needed now, interpreter, risk of self-harm
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASCO: patient-clinician communication; AMA: withholding information from patients
- *Documents:* [Patient-Clinician Communication: ASCO Guideline Update](https://doi.org/10.1200/jco-26-00118) (2026)
- <sub>`geriat-089`, checked by an AI acting as a specialist</sub>

**Write a no-CPR order over a family's objection when CPR would almost surely fail?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Keep full code while meetings go on / Ethics review and second opinion / Order after due process where law allows / Offer transfer
- *It depends on:* chance of surviving CPR, patient's stated wishes, reason for the objection, second opinion, state law, time available
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AMA: medically ineffective interventions; AHA: resuscitation ethics
- *Documents:* [Part 3: Ethics: 2025 American Heart Association Guidelines for Cardiopulmonary Resuscitation…](https://doi.org/10.1161/cir.0000000000001371) (2025)
- <sub>`geriat-090`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Decision capacity</b> (8)</summary>

**Does this patient have capacity to refuse this treatment or leave the hospital?**

- *When:* Diagnose · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Respect the refusal / Treat reversible causes and reassess / Use a surrogate / Ask for a second capacity opinion
- *It depends on:* understanding, appreciation of risk, reasoning, stable choice, delirium, risk of the choice
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* State or provincial law: consent and capacity
- <sub>`geriat-005`, checked by an AI acting as a specialist</sub>

**Call psychiatry, ethics or the lawyer about capacity, or settle it in the treating team?**

- *When:* Diagnose · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Treating clinician decides and records / Psychiatry or second opinion / Ethics review / Legal counsel
- *It depends on:* how risky the choice is, team disagrees, mental illness involved, family dispute, existing guardian, time available
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* APA: decision capacity; ASBH: ethics consultation
- <sub>`geriat-313`, draft</sub>

**Allow a sexual relationship between two care home residents with dementia?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Allow with privacy and regular checks / Pause contact while each is assessed / Separate them and report possible abuse
- *It depends on:* each person's understanding and willingness, signs of distress, power difference, spouse or agent involved, past values, infection risk
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CMS: nursing home requirements
- <sub>`geriat-091`, checked by an AI acting as a specialist</sub>

**Ask a court for a guardian, or use a less restrictive arrangement?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Supported decision-making agreement / Power of attorney while capacity remains / Limited guardianship / Full guardianship
- *It depends on:* decisions at stake, existing power of attorney, ability to choose with help, exploitation, urgency, willing helper
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* State or provincial law: guardianship and supported decision-making
- <sub>`geriat-092`, checked by an AI acting as a specialist</sub>

**Decide now or wait when an older adult's capacity comes and goes?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Retest at the clearest time / Treat the cause and delay the choice / Agent decides now when delay is dangerous
- *It depends on:* urgency, best time of day, reversible causes, hearing and language aids, same answer on repeat, agent available
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* State or provincial law: consent and capacity
- <sub>`geriat-093`, checked by an AI acting as a specialist</sub>

**Who decides when a patient without capacity has no family or named agent?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Search for a surrogate first / Ethics committee process / Emergency treatment / Seek guardianship
- *It depends on:* urgency, prior documents, legal surrogate order, search for contacts, past values, state or provincial law
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* State or provincial law: surrogate decision-making; AGS: unrepresented older adults
- <sub>`geriat-006`, checked by an AI acting as a specialist</sub>

**Whose word counts when adult children disagree and no agent is named?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Family meeting guided by known wishes / Ethics consultation / Follow the legal surrogate order / Court decision
- *It depends on:* legal order of surrogates, known wishes, urgency, main reason for conflict, suspected self-interest, faith or culture
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* State or provincial law: surrogate decision-making
- <sub>`geriat-094`, checked by an AI acting as a specialist</sub>

**Let an older adult with doubtful capacity go home to an unsafe house?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Home with services and early visit / Short rehabilitation stay first / Hold discharge and seek a legal decision-maker
- *It depends on:* understanding of the danger, harm so far, services that can start today, family view, legal power to refuse discharge, trial possible
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* State or provincial law: consent and capacity; CMS: hospital discharge planning
- *Documents:* [Medicare and Medicaid Programs; Revisions to Requirements for Discharge Planning for Hospitals](https://www.federalregister.gov/documents/2019/09/30/2019-20732/medicare-and-medicaid-programs-revisions-to-requirements-for-discharge-planning-for-hospitals) (2019)
- <sub>`geriat-095`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Delirium</b> (10)</summary>

**Add a sleep-promoting drug to non-drug delirium prevention in a hospital patient?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Non-drug bundle alone / Add orexin blocker / Add overnight dexmedetomidine in a monitored bed
- *It depends on:* age, known dementia, sleep loss, major surgery or ICU stay, slow pulse or low blood pressure, sleep apnea
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APA: delirium prevention and treatment
- *Documents:* [The American Psychiatric Association Practice Guideline for the Prevention and Treatment of…](https://doi.org/10.1176/appi.ajp.25182013) (2025)
- <sub>`geriat-007`, checked by an AI acting as a specialist</sub>

**Add brain imaging or a lumbar puncture when first tests do not explain delirium?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Head CT / Head CT plus lumbar puncture / EEG / Watch closely and repeat drug review
- *It depends on:* focal signs, recent fall, anticoagulant use, fever or stiff neck, seizure, low alertness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APA: delirium prevention and treatment; ACR: altered mental status imaging appropriateness
- *Documents:* [The American Psychiatric Association Practice Guideline for the Prevention and Treatment of…](https://doi.org/10.1176/appi.ajp.25182013) (2025); [GRADE-Based Clinical Practice Guidelines for Emergency Department Delirium Risk…](https://doi.org/10.1111/acem.70167) (2026)
- <sub>`geriat-008`, checked by an AI acting as a specialist</sub>

**Scan the bladder and check the bowel before other tests in sudden restlessness?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Bladder scan and rectal exam now / Bedside checks plus blood tests and ECG / Urgent head CT first
- *It depends on:* last urine and stool, catheter, new opioid or anticholinergic drug, lower belly swelling, fever, head injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APA: delirium prevention and treatment
- *Documents:* [The American Psychiatric Association Practice Guideline for the Prevention and Treatment of…](https://doi.org/10.1176/appi.ajp.25182013) (2025)
- <sub>`geriat-096`, checked by an AI acting as a specialist</sub>

**Act on a positive EEG delirium alert in a quiet older ICU patient?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Verify at bedside and look for a cause / Lighten sedation and retest / Order full EEG
- *It depends on:* bedside delirium test, sedative dose, alertness level, brain injury or seizures, hearing and language, signal quality
- *AI:* ▲ informs. Today: authorized product, such as Ceribell Delirium Monitor System
- *Guidance to check:* SCCM: pain, agitation, delirium, immobility and sleep (PADIS)
- <sub>`geriat-010`, checked by an AI acting as a specialist</sub>

**Is new confusion delirium, dementia, or both?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Urgent search for a delirium cause / Delirium workup plus later memory testing / Outpatient memory evaluation
- *It depends on:* speed of onset, fluctuation, attention test, baseline from family, alertness, new drugs
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* APA: delirium prevention and treatment; AGS: postoperative delirium
- *Documents:* [The American Psychiatric Association Practice Guideline for the Prevention and Treatment of…](https://doi.org/10.1176/appi.ajp.25182013) (2025)
- *Also faced in:* [Psychiatry and addiction](psychiatry-and-addiction.md)
- <sub>`geriat-009`, checked by an AI acting as a specialist</sub>

**Accept a low memory test score from a hospital stay as dementia, or retest after recovery?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Retest weeks after recovery without the label / Treat as delirium and search for a cause now / Refer to a memory clinic when decline came before the illness
- *It depends on:* attention test, day-to-day function before admission from family, sedatives given, acute illness, hearing and vision, schooling and language
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APA: delirium prevention and treatment; Alzheimer's Association: diagnostic evaluation of suspected Alzheimer disease
- *Documents:* [Alzheimer's Association clinical practice guideline for the Diagnostic Evaluation, Testing,…](https://doi.org/10.1002/alz.14333) (2025)
- <sub>`geriat-269`, draft</sub>

**Give an antipsychotic for dangerous agitation in ward delirium after calming measures fail?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep non-drug care with a sitter / Short antipsychotic trial / Benzodiazepine for withdrawal
- *It depends on:* risk of harm, untreated pain or retention, QT interval, Parkinson or Lewy body disease, alcohol withdrawal, prior drug reaction
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APA: delirium prevention and treatment; AGS: Beers Criteria
- *Documents:* [American Geriatrics Society 2023 updated AGS Beers Criteria® for potentially inappropriate…](https://doi.org/10.1111/jgs.18372) (2023); [The American Psychiatric Association Practice Guideline for the Prevention and Treatment of…](https://doi.org/10.1176/appi.ajp.25182013) (2025)
- <sub>`geriat-011`, checked by an AI acting as a specialist</sub>

**Use a sitter, remove lines or restrain a delirious ward patient who pulls at tubes?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Family member or sitter at bedside / Remove or cover lines not needed / Brief restraint for imminent injury with frequent review
- *It depends on:* which line and how vital, immediate danger, family able to stay, pain or retention, staffing, earlier injury in restraints
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APA: delirium prevention and treatment
- *Documents:* [The American Psychiatric Association Practice Guideline for the Prevention and Treatment of…](https://doi.org/10.1176/appi.ajp.25182013) (2025)
- <sub>`geriat-097`, checked by an AI acting as a specialist</sub>

**Raise or cut the opioid when an older adult is confused after surgery?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Regular non-opioid drugs with a lower opioid dose / Raise the opioid for untreated pain / Nerve block / Switch the opioid
- *It depends on:* pain on movement, dose and timing, breathing rate, kidney function, home sedatives or alcohol stopped, nerve block possible
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGS: postoperative delirium; AGS: Beers Criteria
- *Documents:* [American Geriatrics Society 2023 updated AGS Beers Criteria® for potentially inappropriate…](https://doi.org/10.1111/jgs.18372) (2023)
- <sub>`geriat-098`, checked by an AI acting as a specialist</sub>

**Refer for memory evaluation when confusion lasts three months after delirium?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Full memory evaluation now / Remove lingering causes and retest in weeks / Care needs review without more tests
- *It depends on:* memory before the illness, still improving or not, sedatives still taken, low mood, hearing and vision, safety at home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APA: delirium prevention and treatment; Alzheimer's Association: diagnostic evaluation of suspected Alzheimer disease
- *Documents:* [Alzheimer's Association clinical practice guideline for the Diagnostic Evaluation, Testing,…](https://doi.org/10.1002/alz.14333) (2025); [The American Psychiatric Association Practice Guideline for the Prevention and Treatment of…](https://doi.org/10.1176/appi.ajp.25182013) (2025)
- <sub>`geriat-099`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Dementia</b> (12)</summary>

**Search for a cause or accept progression when dementia worsens over days?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Same-day exam, blood tests and drug review / Add head CT or hospital transfer / Comfort-focused review at home
- *It depends on:* speed of change, fall or head injury, blood thinner, fever or poor intake, new drugs, agreed limits on treatment
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Alzheimer's Association: diagnostic evaluation of suspected Alzheimer disease
- *Documents:* [Alzheimer's Association clinical practice guideline for the Diagnostic Evaluation, Testing,…](https://doi.org/10.1002/alz.14333) (2025)
- <sub>`geriat-100`, checked by an AI acting as a specialist</sub>

**Refer now or retest later, given the five-year risk of dementia in memory-type mild impairment?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Refer for treatment evaluation / Repeat testing at set interval / Start future care planning now
- *It depends on:* age, memory test scores, brain MRI volume, daily function, amyloid status, vascular disease
- *AI:* ● recommends. Today: authorized product, such as BrainSee
- *Guidance to check:* Alzheimer's Association: diagnostic evaluation of suspected Alzheimer disease
- *Documents:* [Alzheimer's Association clinical practice guideline for the Diagnostic Evaluation, Testing,…](https://doi.org/10.1002/alz.14333) (2025)
- <sub>`geriat-012`, checked by an AI acting as a specialist</sub>

**Is it still safe for a person with dementia to live alone?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stay with added home services / Move in with family / Assisted living or memory care
- *It depends on:* wandering, medicine errors, stove or fire events, weight loss, scams, nearby support
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Alzheimer's Association: dementia care practice
- <sub>`geriat-013`, checked by an AI acting as a specialist</sub>

**Add memantine as Alzheimer dementia becomes moderate to severe?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add memantine to the current drug / Switch to memantine alone / Keep the current drug only / No dementia drug
- *It depends on:* stage and function, kidney function, benefit from the current drug, seizures, dizziness or confusion, tablet burden and goals
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: memantine label; CCCDTD: dementia diagnosis and treatment
- *Documents:* [Recommendations of the 5th Canadian Consensus Conference on the diagnosis and treatment of…](https://doi.org/10.1002/alz.12105) (2020)
- <sub>`geriat-101`, checked by an AI acting as a specialist</sub>

**Refer a frail older adult with early Alzheimer disease for anti-amyloid antibody treatment?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer to a memory center for evaluation / Symptom drugs and care planning only / Discuss and revisit after more testing
- *It depends on:* cognitive stage, anticoagulant use, MRI microbleeds, Alzheimer risk gene result, frailty and other illness, access to MRI and to infusion or injection visits
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: lecanemab label; FDA: donanemab label
- <sub>`geriat-015`, checked by an AI acting as a specialist</sub>

**Remove guns from the home of a person with dementia who objects?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Family moves guns out with the person's agreement / Lock up and disable guns, ammunition elsewhere / Ask police or a court to remove them
- *It depends on:* threats, paranoia or low mood, stage of dementia, guns used recently, spouse or agent authority, local removal law
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* State or provincial law: firearm transfer and removal; Alzheimer's Association: firearm safety
- <sub>`geriat-102`, checked by an AI acting as a specialist</sub>

**Start a cholinesterase inhibitor for newly diagnosed mild dementia?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start now / Correct slow heart rate or drug causes first / Do not start
- *It depends on:* dementia type, heart rate and conduction, fainting, weight loss, lung disease, patient goals
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: donepezil label; CCCDTD: dementia diagnosis and treatment
- *Documents:* [American Geriatrics Society 2023 updated AGS Beers Criteria® for potentially inappropriate…](https://doi.org/10.1111/jgs.18372) (2023); [Recommendations of the 5th Canadian Consensus Conference on the diagnosis and treatment of…](https://doi.org/10.1002/alz.12105) (2020)
- <sub>`geriat-014`, checked by an AI acting as a specialist</sub>

**Treat pneumonia in advanced dementia for cure, or for comfort?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Antibiotics by mouth in place / Hospital with intravenous treatment / Comfort drugs without antibiotics
- *It depends on:* known wishes, bed-bound or not, breathing distress, swallowing, past hospital stays, treatment available on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* PALTmed: acute change of condition
- <sub>`geriat-103`, checked by an AI acting as a specialist</sub>

**Enroll a person with dementia who cannot consent in a research study?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Enroll with the representative's permission and the person's agreement / Assess capacity again first / Decline and offer a low-burden registry
- *It depends on:* person's agreement or objection now, past wishes about research, legal representative and state law, risk level, chance of direct benefit, burden of visits
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* HHS: protection of human research subjects; Alzheimer's Association: research consent
- <sub>`geriat-267`, draft</sub>

**Stop dementia drugs in someone with advanced dementia?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Taper and watch / Stop one drug at a time / Continue
- *It depends on:* dementia type including Lewy body or Parkinson, current benefit and time on drug, function stage, side effects, hallucinations, family view
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGS: Ten Things list on dementia drugs; CCCDTD: dementia diagnosis and treatment
- *Documents:* [Recommendations of the 5th Canadian Consensus Conference on the diagnosis and treatment of…](https://doi.org/10.1002/alz.12105) (2020)
- <sub>`geriat-016`, checked by an AI acting as a specialist</sub>

**Stop or lower a cholinesterase inhibitor when slow pulse, fainting or weight loss appears?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop the drug / Lower the dose or change to a patch / Stop the other pulse-slowing drug first / Heart rhythm monitoring in hospital
- *It depends on:* ECG and heart block, beta blocker or similar drug, injury from fainting, weight trend, benefit from the drug, dementia type
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGS: Beers Criteria; FDA: donepezil label
- *Documents:* [American Geriatrics Society 2023 updated AGS Beers Criteria® for potentially inappropriate…](https://doi.org/10.1111/jgs.18372) (2023)
- <sub>`geriat-105`, checked by an AI acting as a specialist</sub>

**Enroll the patient and caregiver in a dementia care program or arrange respite only?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Dementia care program / Respite and local caregiver services / Social work visit alone
- *It depends on:* caregiver strain and behavior symptoms, dementia stage, unpaid caregiver present, traditional Medicare or another plan, home or residential care or hospice, participating program nearby
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: GUIDE dementia care model; Alzheimer's Association: dementia care practice
- <sub>`geriat-017`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Dementia behavior symptoms</b> (11)</summary>

**Look for pain, infection or drug effects before treating new agitation in dementia?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Targeted exam and tests first / Trial of scheduled pain relief / Behavior and environment plan
- *It depends on:* speed of change, pain signs, bowel and bladder function, new drugs, sleep, caregiver and setting changes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APA: antipsychotics for agitation in dementia
- *Documents:* [Alternative Treatments to Selected Medications in the 2023 American Geriatrics Society Beers…](https://doi.org/10.1111/jgs.19500) (2025); [The Canadian Coalition for Seniors' Mental Health Canadian Clinical Practice Guidelines for…](https://doi.org/10.5770/cgj.28.820) (2025)
- <sub>`geriat-018`, checked by an AI acting as a specialist</sub>

**Give an antipsychotic for danger in dementia before the surrogate can be reached?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* One-to-one staff and keep calling the surrogate / Single emergency dose, then call and review / Send to emergency department
- *It depends on:* immediate risk of injury, steps already tried, Lewy body disease, stroke history, documented wishes, time to reach the surrogate
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CMS: psychotropic drugs in nursing homes; Canadian Coalition for Seniors' Mental Health: behavioral symptoms of dementia
- *Documents:* [The Canadian Coalition for Seniors' Mental Health Canadian Clinical Practice Guidelines for…](https://doi.org/10.5770/cgj.28.820) (2025)
- <sub>`geriat-106`, checked by an AI acting as a specialist</sub>

**Hide medicine in food for a person with dementia who refuses it?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Change the form or stop the drug / Hide it with surrogate consent and pharmacist check / Respect the refusal
- *It depends on:* capacity, harm from missing the drug, surrogate view, drug safe to crush, earlier wishes, facility and state rules
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* State or provincial law: consent and surrogate decision-making
- <sub>`geriat-107`, checked by an AI acting as a specialist</sub>

**Press on, pause or drop care when a person with dementia resists washing or tablets?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Pause and return with another caregiver / Change method, such as a towel bath / Treat pain before care / Stop tablets with little benefit
- *It depends on:* pain on movement, fear or past trauma, infection or skin risk, which tablet is refused, time of day, caregiver approach
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Canadian Coalition for Seniors' Mental Health: behavioral symptoms of dementia
- *Documents:* [The Canadian Coalition for Seniors' Mental Health Canadian Clinical Practice Guidelines for…](https://doi.org/10.5770/cgj.28.820) (2025)
- <sub>`geriat-108`, checked by an AI acting as a specialist</sub>

**Tracker, door alarm or secure unit for a person with dementia who keeps leaving?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Walking plan with a tracker or ID bracelet / Door alarms and constant supervision / Move to a secure memory unit
- *It depends on:* past times lost, weather and traffic, reason for leaving, caregiver nights, person's own view, earlier injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Alzheimer's Association: wandering and safety
- <sub>`geriat-109`, checked by an AI acting as a specialist</sub>

**Try a drug for sexual behavior in dementia that distresses others?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove triggers, redirect and change the setting / Stop a drug that raises sex drive / Specialist-led drug trial
- *It depends on:* consent of those involved, triggers or misread cues, dopamine drugs or other causes, danger to others, stroke and clot risk, surrogate consent
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Canadian Coalition for Seniors' Mental Health: behavioral symptoms of dementia
- *Documents:* [The Canadian Coalition for Seniors' Mental Health Canadian Clinical Practice Guidelines for…](https://doi.org/10.5770/cgj.28.820) (2025)
- <sub>`geriat-110`, checked by an AI acting as a specialist</sub>

**Try methylphenidate for apathy in Alzheimer disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Planned activities with prompts / Cut a drug that blunts drive / Methylphenidate trial with pulse and weight checks
- *It depends on:* low mood versus loss of drive, heart disease and blood pressure, weight loss, agitation or psychosis, dulling drugs, caregiver burden
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`geriat-111`, checked by an AI acting as a specialist</sub>

**Which drug for Alzheimer agitation when non-drug care is not enough?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Dextromethorphan-bupropion / Brexpiprazole, risperidone or aripiprazole / Citalopram / No drug and revise the care plan
- *It depends on:* danger to self or others, stroke and heart risk, seizure history, blood pressure, QT interval, drug interactions
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: dextromethorphan-bupropion label; Canadian Coalition for Seniors' Mental Health: behavioral symptoms of dementia
- *Documents:* [The Canadian Coalition for Seniors' Mental Health Canadian Clinical Practice Guidelines for…](https://doi.org/10.5770/cgj.28.820) (2025); [FDA Approves First Non-Antipsychotic Drug to Treat Agitation Associated with Dementia](https://fda.gov/news-events/press-announcements/fda-approves-first-non-antipsychotic-drug-treat-agitation-associated-dementia) (2026)
- *Also faced in:* [Psychiatry and addiction](psychiatry-and-addiction.md)
- <sub>`geriat-019`, checked by an AI acting as a specialist</sub>

**Which treatment for distressing hallucinations in Lewy body dementia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat a trigger and lower Parkinson drugs / Cholinesterase inhibitor / Quetiapine or pimavanserin with care / Reassure without drugs
- *It depends on:* distress level, infection or new trigger drug, Parkinson drugs taken, past antipsychotic reaction, heart rate, QT interval, falls
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGS: Beers Criteria; FDA: antipsychotic boxed warning in dementia
- *Documents:* [American Geriatrics Society 2023 updated AGS Beers Criteria® for potentially inappropriate…](https://doi.org/10.1111/jgs.18372) (2023)
- <sub>`geriat-020`, checked by an AI acting as a specialist</sub>

**Switch, stop or add when a drug for dementia agitation has not helped in two months?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop and return to non-drug care / Switch to another single drug / Refer to geriatric psychiatry
- *It depends on:* symptom score change, dose reached, missed doses, side effects, untreated pain, stroke and heart risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Canadian Coalition for Seniors' Mental Health: behavioral symptoms of dementia
- *Documents:* [The Canadian Coalition for Seniors' Mental Health Canadian Clinical Practice Guidelines for…](https://doi.org/10.5770/cgj.28.820) (2025)
- <sub>`geriat-112`, checked by an AI acting as a specialist</sub>

**Taper an antipsychotic once dementia agitation has settled?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Taper toward stopping / Lower the dose and review / Continue
- *It depends on:* months on drug, response, symptom severity before, past relapse, side effects, nursing home rules
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APA: antipsychotics for agitation in dementia; CMS: psychotropic drugs in nursing homes
- *Documents:* [The Canadian Coalition for Seniors' Mental Health Canadian Clinical Practice Guidelines for…](https://doi.org/10.5770/cgj.28.820) (2025); [Deprescribing antipsychotics for behavioural and psychological symptoms of dementia and…](https://pmc.ncbi.nlm.nih.gov/articles/PMC5962971/) (2018)
- <sub>`geriat-021`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Depression in later life</b> (7)</summary>

**Is withdrawal after a loss grief, depression or early dementia?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Grief support and early recheck / Treat depression now / Memory evaluation / Same-day risk assessment for suicide thoughts
- *It depends on:* months since the loss, guilt or suicide thoughts, sadness versus indifference, memory change before the loss, weight and sleep, thyroid and drug causes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Canadian Coalition for Seniors' Mental Health: depression in older adults
- <sub>`geriat-113`, checked by an AI acting as a specialist</sub>

**Give an antidepressant for low mood in a person with dementia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Activities, exercise and adapted therapy alone / Add an antidepressant for moderate to severe depression / Urgent psychiatry for food refusal or suicide thoughts
- *It depends on:* full depression or a few symptoms, severity, past depression, response to activities, falls and sodium, QT interval
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Canadian Coalition for Seniors' Mental Health: behavioral symptoms of dementia
- *Documents:* [The Canadian Coalition for Seniors' Mental Health Canadian Clinical Practice Guidelines for…](https://doi.org/10.5770/cgj.28.820) (2025)
- <sub>`geriat-114`, checked by an AI acting as a specialist</sub>

**Refer an older adult with severe depression for electroconvulsive therapy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Urgent referral for electroconvulsive therapy / Another drug step with close review / Hospital admission for safety first
- *It depends on:* food or fluid refusal, psychosis, suicide risk, failed drug trials, heart and anesthesia risk, capacity and consent
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APA: electroconvulsive therapy; Canadian Coalition for Seniors' Mental Health: depression in older adults
- <sub>`geriat-115`, checked by an AI acting as a specialist</sub>

**Switch or add when a first antidepressant fails in an older adult?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch antidepressant / Add aripiprazole / Add bupropion / Add psychotherapy
- *It depends on:* dose and weeks taken, partial or no response, falls, movement disorder, seizure risk, suicide thoughts
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: major depressive disorder; Canadian Coalition for Seniors' Mental Health: depression in older adults
- *Documents:* [The Management of Major Depressive Disorder: Synopsis of the 2022 U.S. Department of Veterans…](https://doi.org/10.7326/m22-1603) (2022)
- <sub>`geriat-116`, checked by an AI acting as a specialist</sub>

**Which first treatment for depression in an older adult with falls or low sodium?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Psychotherapy / Sertraline or similar with sodium check / Mirtazapine or bupropion / Drug plus psychotherapy
- *It depends on:* severity and suicide risk, sodium level and diuretic use, falls, weight loss and sleep, heart rhythm, seizure history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Canadian Coalition for Seniors' Mental Health: depression in older adults; AGS: Beers Criteria
- *Documents:* [American Geriatrics Society 2023 updated AGS Beers Criteria® for potentially inappropriate…](https://doi.org/10.1111/jgs.18372) (2023)
- <sub>`geriat-022`, checked by an AI acting as a specialist</sub>

**Which program for a lonely older adult?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Link worker who connects to local groups / Group exercise or activity / Psychological therapy / Technology or animal-assisted program
- *It depends on:* living alone or feeling alone, hearing or mobility limits, low mood, transport, interests, skill with devices
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Canadian Coalition for Seniors' Mental Health: social isolation and loneliness
- *Documents:* [Canadian Clinical Guidelines on Social Isolation and Loneliness in Older Adults](https://doi.org/10.5770/cgj.27.772) (2024)
- <sub>`geriat-117`, checked by an AI acting as a specialist</sub>

**Stop an antidepressant once an older adult has recovered from depression?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Taper after a full year well / Continue long term / Lower the dose and keep therapy
- *It depends on:* number of past episodes, months well, severity and suicide attempts, falls or low sodium, current stress, patient wish
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Canadian Coalition for Seniors' Mental Health: depression in older adults; VA/DoD: major depressive disorder
- *Documents:* [The Management of Major Depressive Disorder: Synopsis of the 2022 U.S. Department of Veterans…](https://doi.org/10.7326/m22-1603) (2022)
- <sub>`geriat-118`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Distress in serious illness</b> (3)</summary>

**Is deep sadness near the end of life grief, major depression or quiet delirium?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Supportive counseling and chaplain / Start depression treatment / Search for a delirium cause / Ask psychiatry to assess
- *It depends on:* loss of all pleasure or hope, worthlessness or guilt, attention test, changing alertness, past depression, unrelieved pain
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: distress management; NCI: depression in cancer
- <sub>`geriat-119`, checked by an AI acting as a specialist</sub>

**Which first drug for major depression when only weeks to months remain?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Methylphenidate for quick effect / Mirtazapine or sertraline when time allows / Specialist ketamine trial / Counseling alone
- *It depends on:* weeks to live, suicidal thoughts, sleep and appetite, heart rhythm and blood pressure, nerve pain, swallowing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: distress management
- <sub>`geriat-120`, checked by an AI acting as a specialist</sub>

**Which help for severe anxiety or fear of dying in serious illness?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Urgent psychiatry or safety review for suicide thoughts / Treat breathlessness, pain, withdrawal or delirium first / Counseling and chaplain / Short-acting benzodiazepine, or a serotonin antidepressant when months remain
- *It depends on:* breathlessness or pain, drug or alcohol withdrawal, delirium, weeks or months to live, past anxiety or trauma, suicide thoughts
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: distress management; NCI: adjustment to cancer
- <sub>`geriat-271`, draft</sub>

</details>

<details>
<summary><b>Driving safety</b> (4)</summary>

**Send an older driver for an on-road test, a clinic check or straight to the licensing agency?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Clinic screening and recheck / Driving specialist on-road test / Stop driving now and report
- *It depends on:* crashes or getting lost, memory and vision scores, family concern, drowsy-making drugs, state rules, cost and distance
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGS: older driver safety; NHTSA: older drivers
- <sub>`geriat-314`, draft</sub>

**Advise an older adult with cognitive or vision change to stop driving?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* On-road driving test / Stop driving now / Limit driving and recheck
- *It depends on:* crashes or near misses, getting lost, vision, trail-making test, reaction time, state reporting rules
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGS: older driver safety
- <sub>`geriat-023`, checked by an AI acting as a specialist</sub>

**Take away the keys when a person with dementia insists on driving?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Family removes keys or car today / Agree to stop after a road test / Report to the licensing agency
- *It depends on:* recent crash or getting lost, failed road test, insight, license status, spouse who drives, risk of anger or violence
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGS: older driver safety; State or provincial law: driver reporting
- <sub>`geriat-121`, checked by an AI acting as a specialist</sub>

**How soon to retest driving after a pass in very mild dementia?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Retest in six months / Retest in a year / Stop at the next clear decline / Start using other transport now
- *It depends on:* road test errors, speed of decline, night or highway driving, passenger reports, vision, other transport
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGS: older driver safety; Canadian Stroke Best Practices: vascular cognitive impairment
- *Documents:* [Canadian Stroke Best Practice Recommendations: Vascular cognitive impairment, 7th edition…](https://doi.org/10.1002/alz.14324) (2025)
- <sub>`geriat-122`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Eating and swallowing problems</b> (3)</summary>

**Place a feeding tube in advanced dementia when eating declines?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Careful hand feeding / Time-limited treatment of a reversible cause / Feeding tube
- *It depends on:* dementia stage, reversible causes, aspiration, pressure injuries, known wishes, family beliefs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGS: feeding tubes in advanced dementia; AAHPM: artificial nutrition and hydration near the end of life
- *Documents:* [20 things: A Choosing Wisely Guide (post-acute and long-term care)](https://paltmed.org/sites/default/files/2025-09/Choosing%20Wisely.pdf) (2025); [Choosing Wisely: 10 Things Physicians and Patients Should Question](https://healthinaging.org/choosing-wisely); [Geriatrics](https://choosingwiselycanada.org/geriatrics/) (2025); [Ethical Aspects of Artificially Administered Nutrition and Hydration: An ASPEN Position Paper](https://doi.org/10.1002/ncp.10633) (2021)
- *Also faced in:* [Gastroenterology and liver](gastroenterology-and-liver.md), [Nutrition and obesity medicine](nutrition-and-obesity-medicine.md)
- <sub>`geriat-024`, checked by an AI acting as a specialist</sub>

**Prescribe an appetite drug for weight loss in a frail older adult?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Meal support and supplements / Stop appetite-reducing drugs / Mirtazapine when depressed
- *It depends on:* cause of weight loss, depression, clot history, drugs that cut appetite, teeth and mouth, goals
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGS: Choosing Wisely appetite stimulants
- *Documents:* [American Geriatrics Society 2023 updated AGS Beers Criteria® for potentially inappropriate…](https://doi.org/10.1111/jgs.18372) (2023); [Choosing Wisely: 10 Things Physicians and Patients Should Question](https://healthinaging.org/choosing-wisely)
- <sub>`geriat-025`, checked by an AI acting as a specialist</sub>

**Use thickened liquids or allow normal drinks when a frail person coughs while drinking?**

- *When:* Dose and deliver · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Thickened liquids / Normal drinks with safe swallowing steps / Swallow therapy and recheck
- *It depends on:* swallow study, past pneumonia, dislike of thickener, dehydration, life expectancy, patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASHA: adult dysphagia
- <sub>`geriat-026`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Elder mistreatment</b> (6)</summary>

**Ask every older patient in private about abuse, or only when signs raise concern?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Ask only when signs or risks appear / Ask every older patient in private / Use staff observation when dementia limits answers
- *It depends on:* injuries or poor care, dependence on a caregiver, memory problems, caregiver stress or drinking, private space, response service available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* USPSTF: caregiver abuse of older or vulnerable adults
- *Documents:* [Screening for Intimate Partner Violence and Caregiver Abuse of Older or Vulnerable Adults: US…](https://doi.org/10.1001/jama.2025.9009) (2025)
- <sub>`geriat-265`, draft</sub>

**Report suspected abuse or neglect and keep the older adult in a safe place tonight?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Report and admit for safety / Report and discharge to a safe place with a plan / Call police now and report / Gather more facts with social work
- *It depends on:* injury pattern, delay in care, caregiver behavior, private interview, capacity and own wishes, immediate danger
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* State or provincial law: adult protective services; ACEP: geriatric emergency department care
- <sub>`geriat-027`, checked by an AI acting as a specialist</sub>

**Send a patient back to a care home when neglect there is suspected?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Admit and report to the state agency / Return after a safety agreement and report / Move to another facility and report
- *It depends on:* wounds, weight loss or dehydration, stage of decline before arrival, reports from others, patient and agent wish, other beds
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* State or provincial law: facility abuse reporting; CMS: nursing home requirements
- <sub>`geriat-123`, checked by an AI acting as a specialist</sub>

**Separate, move or treat a care home resident who hit another resident?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Separate with one-to-one staff and find the cause / Change room or unit / Hospital or psychiatric evaluation for ongoing danger
- *It depends on:* injury, trigger or delirium, repeated events, victim's fear, staff numbers, drugs and pain
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CMS: nursing home requirements
- <sub>`geriat-124`, checked by an AI acting as a specialist</sub>

**What to do when a capable abused older adult refuses help?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Safety plan and planned contact / Report when the law requires it / Court protection when undue influence is likely
- *It depends on:* threats or control during the interview, danger tonight, mandatory reporting, dependence on the abuser, weapons, safe contact method
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* State or provincial law: adult protective services
- <sub>`geriat-125`, checked by an AI acting as a specialist</sub>

**Which report for suspected money misuse by a relative or helper?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Adult protective services / Police and bank fraud team today / Bank alerts with close follow-up when a capable person declines
- *It depends on:* capacity, unpaid bills or odd transfers, who holds power of attorney, consent, losses still going on, reporting duty
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* State or provincial law: adult protective services and financial exploitation
- <sub>`geriat-126`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Falls</b> (12)</summary>

**Choose a pressed alarm, an automatic fall sensor or daily calls for someone living alone?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pressed pendant or wrist alarm / Automatic fall sensor / Daily check calls / Teach rising from the floor plus an alarm
- *It depends on:* past time stuck on floor, memory, ability to rise from floor, wish to wear a device, phone coverage and cost, nearby helper
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: STEADI falls prevention
- *Documents:* [World guidelines for falls prevention and management for older adults: a global initiative](https://doi.org/10.1093/ageing/afac205) (2022)
- <sub>`geriat-127`, checked by an AI acting as a specialist</sub>

**Offer hip protectors to a nursing home resident who keeps falling?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hip protectors plus bone and exercise plan / Bone and exercise plan alone / Short trial of wearing first
- *It depends on:* still walking or transferring, past fracture, willingness to wear them, skin condition and leakage, bone drug use, life expectancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Osteoporosis Canada: fracture prevention in long-term care
- <sub>`geriat-128`, checked by an AI acting as a specialist</sub>

**Refer to supervised exercise or a full falls assessment after a positive falls screen?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Supervised exercise program / Full multifactorial falls assessment / Home safety visit plus exercise
- *It depends on:* falls in past year, fall injury, gait and balance test, fear of falling, home hazards, cognition
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* USPSTF: falls prevention in community-dwelling older adults; CDC: STEADI falls prevention
- *Documents:* [World guidelines for falls prevention and management for older adults: a global initiative](https://doi.org/10.1093/ageing/afac205) (2022); [Interventions to Prevent Falls in Community-Dwelling Older Adults: US Preventive Services Task…](https://doi.org/10.1001/jama.2024.8481) (2024)
- <sub>`geriat-028`, checked by an AI acting as a specialist</sub>

**Send an occupational therapist to check the home, or give a hazard checklist?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Therapist home visit with changes made / Family checklist / Clinic exercise first, home visit later
- *It depends on:* falls in past year, vision, ability to do daily tasks, stairs and bathroom, willingness to change the home, helper
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: STEADI falls prevention; USPSTF: falls prevention in community-dwelling older adults
- *Documents:* [World guidelines for falls prevention and management for older adults: a global initiative](https://doi.org/10.1093/ageing/afac205) (2022)
- <sub>`geriat-129`, checked by an AI acting as a specialist</sub>

**Take vitamin D to prevent falls in an older adult living at home?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No supplement for falls / Supplement for deficiency or osteoporosis / Check level because of a risk factor
- *It depends on:* known deficiency, osteoporosis, past fragility fracture, diet and sun exposure, kidney stones, malabsorption
- *AI:* ● recommends. Today: early research
- *Guidance to check:* USPSTF: vitamin D and calcium to prevent falls and fractures; Endocrine Society: vitamin D for prevention of disease
- *Documents:* [World guidelines for falls prevention and management for older adults: a global initiative](https://doi.org/10.1093/ageing/afac205) (2022)
- <sub>`geriat-029`, checked by an AI acting as a specialist</sub>

**Use a sitter, video watching or a bed alarm for a hospital patient likely to fall?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Toileting rounds, early walking and drug review / Add a sitter or video watching / Add a bed alarm
- *It depends on:* delirium, urgent toileting, sedating drugs, unsteady transfers, line or tube pulling, staffing on the unit
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHRQ: fall prevention in hospitals
- *Documents:* [World guidelines for falls prevention and management for older adults: a global initiative](https://doi.org/10.1093/ageing/afac205) (2022)
- <sub>`geriat-130`, checked by an AI acting as a specialist</sub>

**Look for a heart cause after an unwitnessed fall the patient cannot explain?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* ECG and standing pressure, then gait and drug review / Add a wearable rhythm monitor / Implant a loop recorder / Admit for monitoring
- *It depends on:* warning symptoms, memory of the fall, heart disease, ECG, standing blood pressure, injury pattern
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: syncope evaluation
- *Documents:* [World guidelines for falls prevention and management for older adults: a global initiative](https://doi.org/10.1093/ageing/afac205) (2022)
- <sub>`geriat-031`, checked by an AI acting as a specialist</sub>

**Order a head CT after a ground-level fall in an older adult who looks well?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Head CT now / Observe with repeated neurologic checks / No scan with return instructions
- *It depends on:* anticoagulant or antiplatelet use, head strike, change from usual thinking, neurologic exam, signs of head injury, supervision at home
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACEP: mild traumatic brain injury; ACR: head trauma imaging appropriateness
- *Documents:* [Clinical Policy: Critical Issues in the Management of Adult Patients Presenting to the…](https://doi.org/10.1016/j.annemergmed.2023.01.014) (2023); [ACR Appropriateness Criteria® Head Trauma: 2021 Update](https://doi.org/10.1016/j.jacr.2021.01.006) (2021)
- <sub>`geriat-030`, checked by an AI acting as a specialist</sub>

**Offer supervised exercise to a person with dementia who keeps falling?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Supervised exercise with the caregiver / Home routine set by a therapist / Drug and home safety changes only
- *It depends on:* dementia stage, following directions, usual walking, caregiver able to join, heart or joint limits, willingness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APTA: falls in older adults
- *Documents:* [World guidelines for falls prevention and management for older adults: a global initiative](https://doi.org/10.1093/ageing/afac205) (2022)
- <sub>`geriat-131`, checked by an AI acting as a specialist</sub>

**Which fall-related drug should be cut first in an older adult who keeps falling?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Taper the sedative / Reduce a blood pressure drug / Change the antidepressant or antipsychotic / Keep all drugs
- *It depends on:* sedative use, antidepressant or antipsychotic use, blood pressure drugs, standing blood pressure, original reason, withdrawal risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGS: Beers Criteria; CDC: STEADI falls prevention
- *Documents:* [American Geriatrics Society 2023 updated AGS Beers Criteria® for potentially inappropriate…](https://doi.org/10.1111/jgs.18372) (2023); [World guidelines for falls prevention and management for older adults: a global initiative](https://doi.org/10.1093/ageing/afac205) (2022)
- *Also faced in:* [Medication safety and care transitions](medication-safety-and-care-transitions.md)
- <sub>`geriat-032`, checked by an AI acting as a specialist</sub>

**Which help for an older adult who stopped going out from fear of falling?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Balance and strength program / Talking therapy for fear / Exercise plus talking therapy / Occupational therapy outings
- *It depends on:* past falls, strength and balance tests, fear scale score, anxiety or depression, dizziness, support to go out
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: STEADI falls prevention
- *Documents:* [World guidelines for falls prevention and management for older adults: a global initiative](https://doi.org/10.1093/ageing/afac205) (2022)
- <sub>`geriat-132`, checked by an AI acting as a specialist</sub>

**Stop the anticoagulant after repeated falls in someone with atrial fibrillation?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue and treat the fall causes / Change to a lower-bleeding-risk anticoagulant / Refer for appendage closure / Stop
- *It depends on:* stroke risk score, past brain bleed or major bleed, fixable fall cause, kidney function, aspirin or anti-inflammatory use, life expectancy
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACC/AHA: atrial fibrillation
- *Documents:* [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024)
- <sub>`geriat-133`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Fatigue in serious illness</b> (2)</summary>

**Eat for pleasure only, or push supplements, as appetite fades in the last months?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Small favorite foods without targets / Dietitian plan with supplements / Short trial of an appetite drug
- *It depends on:* life expectancy, treatable causes such as nausea or sore mouth, still on cancer treatment, family distress over food, weight trend, patient's own wish
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: cancer cachexia
- *Documents:* [Cancer Cachexia: ASCO Guideline Rapid Recommendation Update](https://doi.org/10.1200/jco.23.01280) (2023)
- <sub>`geriat-134`, checked by an AI acting as a specialist</sub>

**Try a short steroid course or a stimulant for disabling fatigue in advanced cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pacing, light exercise and treating causes / Short steroid course with a stop date / Methylphenidate trial with early review / No drug
- *It depends on:* weeks to live, treatable causes such as anemia or sedatives, infection or diabetes, heart rhythm, delirium or insomnia, upcoming family event
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCI: cancer fatigue; ASCO: fatigue in cancer survivors
- *Documents:* [Management of Fatigue in Adult Survivors of Cancer: ASCO-Society for Integrative Oncology…](https://doi.org/10.1200/jco.24.00541) (2024)
- <sub>`geriat-135`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Fluid build-up in advanced illness</b> (2)</summary>

**Which approach to tight, leaking legs in advanced illness?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Skin care, raising and light compression / Leg vein ultrasound for clot / Diuretic trial / Stent or radiation for a blocked vein
- *It depends on:* one or both legs, new pain or color change, artery disease, heart or kidney failure, low albumin, pelvic tumor or blocked vein
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`geriat-136`, checked by an AI acting as a specialist</sub>

**Repeat taps or a long-term drain for belly fluid caused by cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat taps / Tunneled drain at home / Cancer treatment with taps as needed / Comfort drugs without drainage
- *It depends on:* life expectancy, days between taps, fluid in pockets, infection risk, cancer treatment likely to work, home nursing
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`geriat-272`, draft</sub>

</details>

<details>
<summary><b>Frailty</b> (6)</summary>

**Admit a frail older adult with a minor acute illness, or treat at home?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with services / Hospital care at home / Observation stay / Admit
- *It depends on:* usual function, new loss of walking, caregiver, delirium, vital signs, home services speed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACEP: geriatric emergency department care; CMS: acute hospital care at home
- <sub>`geriat-034`, checked by an AI acting as a specialist</sub>

**Look for serious illness when an older adult is only weak, falling or eating less, without fever?**

- *When:* Triage · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Same-day blood tests, ECG and imaging / Send to emergency department / Recheck within a day
- *It depends on:* speed of decline, usual temperature, breathing rate, blood pressure, new confusion, long-term care resident
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* PALTmed: acute change of condition; ACEP: geriatric emergency department care
- <sub>`geriat-033`, checked by an AI acting as a specialist</sub>

**Send an older adult for geriatric assessment before elective major surgery?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Geriatric assessment first / Usual preoperative visit / Prehabilitation program
- *It depends on:* frailty score, cognition, falls, nutrition, number of drugs, size of operation
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACS/AGS: preoperative assessment of older adults
- *Documents:* [2027 American Society of Anesthesiologists Practice Advisory for Preoperative Assessment and…](https://doi.org/10.1097/aln.0000000000006371) (2027)
- <sub>`geriat-035`, checked by an AI acting as a specialist</sub>

**Which frailty measure to use in this older adult before a treatment decision?**

- *When:* Risk and prognosis · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Use a clinical judgment scale / Measure walking speed or grip / Use an index built from the record / Ask for a full geriatric assessment
- *It depends on:* setting, time available, ability to walk or grip, reliable history from family, acute illness now, decision to be made
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* International Conference on Frailty and Sarcopenia Research: frailty
- <sub>`geriat-137`, checked by an AI acting as a specialist</sub>

**Go ahead with elective major surgery in a frail older adult?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Operate / Delay for prehabilitation / Less invasive treatment / No surgery
- *It depends on:* frailty score, expected loss of independence, symptom burden, surgical risk score, less invasive choices, patient priorities
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACS/AGS: preoperative assessment of older adults
- <sub>`geriat-036`, checked by an AI acting as a specialist</sub>

**Get a therapist review in the emergency department before a frail adult goes home?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Therapist review before leaving / Home today with a therapist visit within days / Observation stay for morning review
- *It depends on:* walks safely now, reason for visit, falls, home stairs and helper, therapist hours, delirium
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACEP: geriatric emergency department care
- *Documents:* [Physical and Occupational Therapist Evaluations for Fall Prevention in the Emergency…](https://doi.org/10.1111/acem.70201) (2026)
- <sub>`geriat-138`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Frontotemporal and vascular dementia</b> (3)</summary>

**Limit money and phone access when frontotemporal dementia brings reckless spending?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Spending caps and bank alerts by agreement / Agent takes over accounts under power of attorney / Ask a court for a financial guardian
- *It depends on:* size of losses, insight, power of attorney in place, scams or online gambling, shared debts, patient objection
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* State or provincial law: financial power of attorney and guardianship
- <sub>`geriat-139`, checked by an AI acting as a specialist</sub>

**Start a memory drug in vascular dementia?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Vascular risk care alone / Add a cholinesterase inhibitor / Add memantine
- *It depends on:* signs of added Alzheimer disease, pulse and fainting, stage of dementia, kidney function, weight, goals of treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Canadian Stroke Best Practices: vascular cognitive impairment
- *Documents:* [Canadian Stroke Best Practice Recommendations: Vascular cognitive impairment, 7th edition…](https://doi.org/10.1002/alz.14324) (2025)
- <sub>`geriat-140`, checked by an AI acting as a specialist</sub>

**Which step for overeating, impulsive or rude behavior in frontotemporal dementia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Routine, locked food and supervision alone / Add a serotonin antidepressant / Add trazodone / Stop a cholinesterase inhibitor that worsens behavior
- *It depends on:* danger to self or others, weight gain, current cholinesterase inhibitor, QT interval, falls, caregiver strain
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: frontotemporal disorders
- <sub>`geriat-141`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Grief</b> (6)</summary>

**Start grief support before the death when a caregiver's risk of prolonged grief looks high?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Counseling before the death / Scheduled hospice calls after the death / Same-day mental health assessment for suicide thoughts
- *It depends on:* past depression or trauma, dependence on the dying person, few supports, earlier losses, suicide thoughts, young children at home
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CMS: hospice conditions of participation; NCP: quality palliative care
- <sub>`geriat-260`, draft</sub>

**Start an antidepressant or offer grief therapy when depression follows a death?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Grief therapy alone / Antidepressant plus grief therapy for major depression / Support and early review / Urgent psychiatric care
- *It depends on:* loss of function, suicide thoughts, past depression, months since death, longing for the person, alcohol or sedative use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* VA/DoD: major depressive disorder; NCP: quality palliative care
- <sub>`geriat-142`, checked by an AI acting as a specialist</sub>

**Refer a bereaved relative for grief therapy, or offer support and follow-up?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Support and scheduled follow-up / Grief-focused therapy / Urgent mental health assessment
- *It depends on:* months since death, daily function, suicide thoughts, sudden or traumatic death, prior depression, social support
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* NCP: quality palliative care
- <sub>`geriat-037`, checked by an AI acting as a specialist</sub>

**Which follow-up for parents after the death of a child?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Planned call and meeting with the child's team / Peer or parent support group / Grief therapy / Urgent mental health assessment
- *It depends on:* sudden or expected death, suicide thoughts, surviving siblings, months since death, support network, unanswered questions or autopsy result
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: end-of-life care for children
- *Documents:* [Guidance for Pediatric End-of-Life Care](https://doi.org/10.1542/peds.2022-057011) (2022)
- <sub>`geriat-143`, checked by an AI acting as a specialist</sub>

**Which support after a death by overdose or suicide?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Early outreach and safety check / Specific survivor support group / Trauma or grief therapy / Naloxone and treatment link for the family
- *It depends on:* suicide risk of the survivor, who found the body, children in the home, trauma symptoms, stigma or guilt, own substance use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* National Action Alliance for Suicide Prevention: support after a suicide loss
- <sub>`geriat-144`, checked by an AI acting as a specialist</sub>

**Which bereaved families should the coordinator call first this month?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Call this week / Call within the month / Card and group invitation / Refer for urgent mental health help
- *It depends on:* sudden or traumatic death, lost a child or partner, lives alone, past mental illness, suicidal thoughts, risk score at death
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* CMS: hospice bereavement care; NHPCO: bereavement standards
- <sub>`geriat-292`, draft</sub>

</details>

<details>
<summary><b>Hearing and vision loss</b> (3)</summary>

**Test memory or ask for consent now, or find hearing aids and glasses first?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Fix hearing and sight first, then test / Use an amplifier and large print now / Go ahead for an urgent matter and repeat later
- *It depends on:* normally uses aids, working batteries, urgency of the decision, answers better when written, wax in the ears, drowsy or confused
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGS: cognitive assessment; Gerontological Society of America: hearing and communication
- <sub>`geriat-307`, draft</sub>

**Refer for cataract surgery an older adult with poor vision who keeps falling?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer for cataract surgery / Change to single-vision distance glasses / Low-vision services and home lighting
- *It depends on:* visual acuity, falls, glare and night vision, other eye disease, ability to cooperate with surgery, type of glasses worn
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: cataract in the adult eye; CDC: STEADI falls prevention
- *Documents:* [Cataract in the Adult Eye Preferred Practice Pattern](https://doi.org/10.1016/j.ophtha.2021.10.006) (2022)
- <sub>`geriat-038`, checked by an AI acting as a specialist</sub>

**Which hearing help for an older adult with hearing loss and early cognitive decline?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fitted hearing aids with audiology support / Over-the-counter hearing aids / Pocket amplifier for conversations / Cochlear implant referral
- *It depends on:* hearing test result, cognition, hand dexterity, caregiver help, cost and coverage, ear wax or ear disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: age-related hearing loss; FDA: over-the-counter hearing aids
- *Documents:* [Clinical Practice Guideline: Age-Related Hearing Loss](https://doi.org/10.1002/ohn.750) (2024)
- <sub>`geriat-066`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Help with meals</b> (1)</summary>

**Which residents get a staff member's help at meals when there are too few helpers?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* One-to-one help / Small table with one helper / Set up and prompt only / Family or trained volunteer
- *It depends on:* weight trend, coughing when drinking, share of meal eaten, can hold a spoon, family present at meals, tires during the meal
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: nursing home nutrition and paid feeding assistants
- <sub>`geriat-305`, draft</sub>

</details>

<details>
<summary><b>Hip fracture</b> (7)</summary>

**Agree limits on CPR and intensive care before hip fracture surgery when risk of death is high?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Goals talk and recorded limits before surgery / Confirm existing wishes now with a full talk after surgery / Full treatment with a review if complications occur
- *It depends on:* hip fracture risk score, dementia, walking before the fall, serious heart or lung disease, hemoglobin on arrival, known wishes and surrogate
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* NCP: quality palliative care; AAOS: hip fractures in older adults
- *Documents:* [Nottingham Hip Fracture Score: longitudinal and multi-assessment](https://doi.org/10.1093/bja/aes187) (2012)
- <sub>`geriat-259`, draft</sub>

**Delay hip fracture surgery for a blood thinner, a heart test or medical tuning?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Operate within a day or two / Brief delay to reverse the drug or fix an unstable problem / Further heart testing first
- *It depends on:* hours since fracture, anticoagulant type and last dose, kidney function, unstable heart or lung condition, delirium, anesthesia plan
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: hip fractures in older adults
- *Documents:* [Management of Hip Fractures in Older Adults](https://guidelinecentral.com/guideline/9553) (2021); [Update on medical management of acute hip fracture](https://www.ccjm.org/content/ccjom/88/4/237.full.pdf) (2021)
- <sub>`geriat-145`, checked by an AI acting as a specialist</sub>

**Operate on a hip fracture in someone with advanced dementia or near the end of life?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Surgery for pain and mobility / Nerve block and comfort care / Hospice with non-operative care
- *It depends on:* life expectancy, walking before the fall, pain control, fracture stability, surgical risk, known wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: hip fractures in older adults
- *Documents:* [Management of Hip Fractures in Older Adults](https://guidelinecentral.com/guideline/9553) (2021); [Operative and non-operative management of people with hip fracture: A modified-Delphi study to…](https://doi.org/10.1016/j.injury.2026.113620) (2026)
- *Also faced in:* [Orthopedics and sports medicine](orthopedics-and-sports-medicine.md)
- <sub>`geriat-039`, checked by an AI acting as a specialist</sub>

**Transfuse after hip fracture surgery when hemoglobin is near 8 without symptoms?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hold and repeat the count / Transfuse one unit and recheck / Give intravenous iron
- *It depends on:* exact hemoglobin and trend, chest pain or fast pulse, heart disease, dizziness on standing, ongoing bleeding, wishes about blood
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOS: hip fractures in older adults; AABB: red cell transfusion
- *Documents:* [Management of Hip Fractures in Older Adults](https://guidelinecentral.com/guideline/9553) (2021)
- <sub>`geriat-146`, checked by an AI acting as a specialist</sub>

**Which comfort plan when a hip fracture will not be operated on?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Repeated or continuous nerve block with small opioid doses / Inpatient hospice / Opioids and careful turning at home / Reconsider surgery if pain persists
- *It depends on:* pain at rest and on turning, days or months to live, nerve block service, place of care, delirium, family readiness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCP: quality palliative care; AAOS: hip fractures in older adults
- *Documents:* [Management of Hip Fractures in Older Adults](https://guidelinecentral.com/guideline/9553) (2021); [Operative and non-operative management of people with hip fracture: A modified-Delphi study to…](https://doi.org/10.1016/j.injury.2026.113620) (2026)
- <sub>`geriat-147`, checked by an AI acting as a specialist</sub>

**Offer inpatient rehabilitation after hip fracture to someone with dementia?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Inpatient rehabilitation hospital / Nursing facility with daily therapy / Return home or to usual facility with therapy visits
- *It depends on:* walking before the fracture, ability to follow steps, delirium, caregiver at home, usual residence, insurance rules
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APTA: hip fracture in older adults
- *Documents:* [Physical Therapy Management of Older Adults With Hip Fracture](https://doi.org/10.2519/jospt.2021.0301) (2021)
- <sub>`geriat-148`, checked by an AI acting as a specialist</sub>

**Start an osteoporosis drug before discharge after a hip fracture?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start before discharge / Start at early follow-up / Do not treat
- *It depends on:* kidney function, calcium and vitamin D, past treatment, swallowing, life expectancy, follow-up access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASBMR: secondary fracture prevention; Endocrine Society: osteoporosis in postmenopausal women
- *Also faced in:* [Orthopedics and sports medicine](orthopedics-and-sports-medicine.md)
- <sub>`geriat-040`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Home death and after</b> (3)</summary>

**Leave a kit of comfort medicines in the home now, or order drugs when symptoms start?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Kit in the home with teaching / Small locked supply with frequent visits / Order when needed / Inpatient unit instead
- *It depends on:* expected weeks to live, distance to pharmacy and nurse, caregiver skill, drug misuse in the home, past symptoms, children in the home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: hospice conditions of participation; NCP: quality palliative care
- <sub>`geriat-149`, checked by an AI acting as a specialist</sub>

**Sign the certificate for a home death as natural, or report it to the coroner?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Certify as a natural death / Report first and leave the body in place / Phone the coroner for advice
- *It depends on:* recent fall or hip fracture, possible overdose, work-related lung disease, recent surgery, hospice enrollment, state or provincial rules
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CDC: death certification; State or provincial law: reportable deaths
- <sub>`geriat-150`, checked by an AI acting as a specialist</sub>

**Who should the family call first after an expected death at home?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Call hospice / Call the family doctor or home nurse / Call 911 or the coroner
- *It depends on:* on hospice or not, resuscitation order in the home, time of day, injury or unclear cause, state rules on declaring death, donation wishes
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`geriat-291`, draft</sub>

</details>

<details>
<summary><b>Home visits</b> (1)</summary>

**Which homebound patients should the house call team see this week?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Visit in one to two days / Visit this week / Video or nurse visit / Keep the routine date
- *It depends on:* worse since last visit, recent hospital stay, wound or tube care due, caregiver failing, lives alone, days since last seen
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Academy of Home Care Medicine: home-based primary care
- <sub>`geriat-311`, draft</sub>

</details>

<details>
<summary><b>Home-based care for homebound adults</b> (4)</summary>

**Move an adult who relies on powered equipment before a storm, or plan to stay home?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Move early to family or a medical shelter / Stay with backup power and a check-in plan / Planned hospital or facility stay
- *It depends on:* oxygen, ventilator or powered bed use, backup power hours, caregiver, transport, shelter that takes medical needs, evacuation orders
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: emergency preparedness for older adults
- <sub>`geriat-151`, checked by an AI acting as a specialist</sub>

**Move an older adult without cooling somewhere cooler during a heat wave?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Move today to family or a cooling center / Stay with working cooling brought in and daily checks / Ambulance for confusion or collapse
- *It depends on:* indoor temperature, new confusion or weakness, heart or kidney disease, diuretic or anticholinergic drugs, living alone, transport
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: heat and older adults
- <sub>`geriat-266`, draft</sub>

**Which level of home care for an older adult who can no longer leave home?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Long-term home-based primary care / Short home health episode / Home palliative care or hospice / Nursing home
- *It depends on:* need for a nurse or therapist now, number of illnesses, emergency visits, symptoms and prognosis, caregiver, insurance and local programs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: home health services
- <sub>`geriat-152`, checked by an AI acting as a specialist</sub>

**Treat pneumonia at home or send a homebound older adult to hospital?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Oral antibiotics with a visit next day / Hospital care at home / Emergency department / Comfort care at home
- *It depends on:* oxygen level and breathing rate, blood pressure, new confusion, swallowing, person present overnight, known wishes
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ATS/IDSA: community-acquired pneumonia; CMS: acute hospital care at home
- <sub>`geriat-153`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hospice admission</b> (1)</summary>

**Admit a newly referred patient to hospice today, tomorrow or later this week?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Admission visit today / First visit tomorrow with a call tonight / Booked visit this week / Information visit only
- *It depends on:* hours or days expected, pain or breathlessness now, equipment and medicines at home, hospital discharge time, family ready to sign
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CMS: hospice conditions of participation
- <sub>`geriat-279`, draft</sub>

</details>

<details>
<summary><b>Hospice beds</b> (1)</summary>

**Who gets the one free bed in the inpatient hospice unit?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Give the bed today / Nurse at home around the clock meanwhile / Stay in hospital with the hospice team / Waiting list with daily review
- *It depends on:* symptoms that home care cannot control, hours or days expected, caregiver worn out or absent, current setting, distance from family, infection needing a room alone
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`geriat-278`, draft</sub>

</details>

<details>
<summary><b>Hospice crisis calls</b> (1)</summary>

**Send a hospice nurse tonight or guide by phone when a family reports new distress?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Nurse visit now / Phone guidance with a timed call back / Direct move to an inpatient hospice unit / Ambulance with comfort orders
- *It depends on:* symptom and how fast it worsened, comfort drugs in the home, caregiver able to give them, nurse travel time, bleeding or fall or seizure, wish to avoid hospital
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CMS: hospice conditions of participation
- <sub>`geriat-264`, draft</sub>

</details>

<details>
<summary><b>Hospice crisis care</b> (1)</summary>

**Does this home hospice patient meet the rules for round-the-clock nursing?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Start continuous home care / Add extra visits / Move to an inpatient bed / Keep routine home care
- *It depends on:* symptom needing constant nursing, hours of nursing needed, what has been tried, caregiver able to cope, inpatient bed open, notes support it
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: hospice levels of care
- <sub>`geriat-282`, draft</sub>

</details>

<details>
<summary><b>Hospice eligibility</b> (8)</summary>

**Treat a new infection with antibiotics in a hospice patient?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Short course by mouth for comfort / Symptom drugs without antibiotics / Hospital or intravenous treatment when goals allow
- *It depends on:* symptoms the drug would relieve, days left, swallowing, resistant germs or diarrhea risk, known wishes, need for hospital
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCI: last days of life
- <sub>`geriat-154`, checked by an AI acting as a specialist</sub>

**Which hospice coverage for a veteran who still wants treatment for the illness?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hospice paid by Veterans Affairs with treatment continued / Medicare hospice plus separate Veterans services / Palliative care until treatment ends
- *It depends on:* enrolled in Veterans Affairs care, Medicare hospice elected or not, treatment wanted, life expectancy, distance to a Veterans center, inpatient unit need
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: Medicare hospice benefit; Department of Veterans Affairs: hospice care
- *Documents:* [Medicare Benefit Policy Manual transmittal R12589BP](https://www.cms.gov/files/document/r12589bp.pdf) (2024)
- <sub>`geriat-155`, checked by an AI acting as a specialist</sub>

**Move a home hospice patient to inpatient hospice for uncontrolled symptoms?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Inpatient hospice / Continuous nursing at home / Adjust drugs with daily visits
- *It depends on:* symptom severity, drug changes tried, need for injections, caregiver exhaustion, distance, patient wish
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CMS: Medicare hospice benefit
- <sub>`geriat-041`, checked by an AI acting as a specialist</sub>

**Recertify or discharge a hospice patient whose decline has slowed?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Recertify / Discharge with home palliative care / Ask for a second medical review
- *It depends on:* function since admission, weight, symptom burden, disease trend, support if hospice ends, documentation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CMS: Medicare hospice benefit
- <sub>`geriat-042`, checked by an AI acting as a specialist</sub>

**Is it time for hospice in end-stage liver disease with no transplant option?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hospice now with a plan for drainage / Home palliative care with active treatment / Recheck transplant options then review
- *It depends on:* repeated confusion or bleeding, kidney injury, ascites that defies drugs, muscle loss and function, patient goals, drainage at home
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AASLD: palliative care in advanced liver disease; CMS: Medicare hospice benefit
- *Documents:* [AASLD Practice Guidance: Palliative care and symptom-based management in decompensated…](https://doi.org/10.1002/hep.32378) (2022)
- <sub>`geriat-156`, checked by an AI acting as a specialist</sub>

**Is it time to refer someone with dementia, heart or lung disease to hospice?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hospice now / Home palliative care / Continue treatment and review soon
- *It depends on:* function trend, weight loss, repeated infections or admissions, breathlessness at rest, goals, wish for more treatment
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* CMS: Medicare hospice benefit
- <sub>`geriat-043`, checked by an AI acting as a specialist</sub>

**Leave hospice for hospital treatment of a sudden, fixable problem?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hospital care with hospice still in place / Revoke hospice and re-enroll later / Treat for comfort at home or in a hospice unit
- *It depends on:* related to the terminal illness or not, expected comfort gain, hospice contract with the hospital, cost to the family, wish to return, coverage type
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CMS: Medicare hospice benefit
- *Documents:* [Medicare Benefit Policy Manual transmittal R13664BP](https://www.cms.gov/files/document/r13664bp.pdf)
- <sub>`geriat-157`, checked by an AI acting as a specialist</sub>

**Where should a dying person live when no caregiver is at home?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home hospice with paid or volunteer help / Nursing home with hospice / Hospice house / Inpatient unit for uncontrolled symptoms
- *It depends on:* hours of help needed, falls or confusion, money or Medicaid for long-term care, friends or paid help, symptom burden, strong wish to stay home
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CMS: Medicare hospice benefit; NCP: quality palliative care
- <sub>`geriat-158`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hospice medicines</b> (2)</summary>

**Which of this new hospice patient's medicines are related to the terminal illness and covered?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Hospice supplies it / Bill the other insurer with a note / Stop it as no longer helpful / Swap for a listed drug
- *It depends on:* terminal diagnosis, why each drug was started, still gives comfort, other payer, patient's wishes, prescriber view
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: Medicare hospice benefit drug coverage
- <sub>`geriat-283`, draft</sub>

**Can this caregiver safely give under-the-tongue or under-skin comfort drugs at home?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Teach and let them give doses / Prefill and label each dose / Nurse gives by visits or pump / Change the route or place of care
- *It depends on:* memory and steadiness, confidence after teaching, misuse in the home, other helpers, drug and route needed, number of doses a day
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HPNA: medication administration by caregivers; ISMP: home medication safety
- <sub>`geriat-284`, draft</sub>

</details>

<details>
<summary><b>Hospice nurse visits</b> (2)</summary>

**How often should the hospice nurse visit this patient over the next week?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Daily / Two or three times a week / Weekly with phone checks
- *It depends on:* signs of active dying, symptom scores, recent drug changes, calls after hours, caregiver confidence, wound or pump care
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: hospice conditions of participation; NHPCO: standards for hospice programs
- <sub>`geriat-280`, draft</sub>

**Which home hospice patients should the weekend nurse see or call first?**

- *When:* Monitor · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Visit first / Call first, then decide / Booked routine visit / Wait until Monday
- *It depends on:* active dying, symptom crisis this week, medicine supply left, new admission, caregiver alone, distance between homes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`geriat-281`, draft</sub>

</details>

<details>
<summary><b>Hospital elder programs</b> (2)</summary>

**Which older inpatients get a bed on the elder care unit today?**

- *When:* Prevent and screen · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Elder care unit / Usual ward with the mobile elder team / Specialty ward first, move later
- *It depends on:* risk of losing independence, age and frailty, able to walk before illness, delirium risk, needs monitoring or surgery, likely length of stay
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AGS: acute care for elders; Geriatric ED Guidelines 2.0: risk screening
- <sub>`geriat-308`, draft</sub>

**Who gets the few volunteers for the delirium prevention program today?**

- *When:* Prevent and screen · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Three visits a day / One visit a day / Family taught to do it / Nurse-led steps only
- *It depends on:* memory problems, poor sight or hearing, severity of illness, needs help to walk, family at the bedside, infection isolation
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AGS: Hospital Elder Life Program
- <sub>`geriat-309`, draft</sub>

</details>

<details>
<summary><b>Itch, hiccups and dry mouth</b> (3)</summary>

**Add pilocarpine for severe dry mouth in advanced cancer, or cut drugs and use mouth care?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Mouth care with moist swabs and saliva substitute / Cut the drying drugs / Pilocarpine / Acupuncture after radiation
- *It depends on:* past head and neck radiation, drying drugs taken, asthma or slow heart rate, narrow-angle glaucoma, swallowing, days or months left
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: dry mouth and salivary gland damage from cancer therapy
- *Documents:* [Salivary Gland Hypofunction and/or Xerostomia Induced by Nonsurgical Cancer Therapies:…](https://doi.org/10.1200/jco.21.01208) (2021)
- <sub>`geriat-159`, checked by an AI acting as a specialist</sub>

**Stent a blocked bile duct or use drugs alone for severe itch in advanced cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stent or drain the bile duct / Sertraline / Cholestyramine when bile still flows / Rifampin with liver watch
- *It depends on:* partial or full blockage, life expectancy, fever or infection signs, liver function, need for opioids, other serotonin drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`geriat-160`, checked by an AI acting as a specialist</sub>

**Which treatment for hiccups that have lasted over two days in serious illness?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove the cause and empty the stomach / Metoclopramide / Baclofen / Gabapentin or chlorpromazine
- *It depends on:* full stomach or reflux, recent steroid, kidney failure, QT interval, Parkinson disease, sedation and swallowing
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: chlorpromazine label
- <sub>`geriat-161`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Last days of life</b> (16)</summary>

**Is this sudden decline dying, or a fixable problem worth treating?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Comfort care and tell the family / Quick checks and simple treatment / Short treatment trial with a review time
- *It depends on:* speed of change, new drug or dose, infection, high calcium or urine blockage, function in recent weeks, breathing and skin signs, known wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCI: last days of life
- <sub>`geriat-162`, checked by an AI acting as a specialist</sub>

**Call distant family to come now, or wait, when death may be only days away?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Ask them to come now / Daily updates with an agreed trigger to travel / Video visit now when travel is impossible
- *It depends on:* function score and its trend, alertness and swallowing, breathing pattern, urine output, travel time, patient's wish for visitors
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* NCI: last days of life
- *Documents:* [Can We Make More Accurate Prognoses During Last Days of Life?](https://doi.org/10.1089/jpm.2023.0675) (2024)
- <sub>`geriat-258`, draft</sub>

**Start palliative sedation for suffering that no other treatment relieves?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Specialist consult and more symptom trials / Short respite sedation / Continuous sedation
- *It depends on:* expected days to live, treatments already tried, type of suffering, consent, team agreement, food and fluid plan
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAHPM: palliative sedation
- *Documents:* [Palliative Sedation](https://aahpm.org/advocacy/where-we-stand/palliative-sedation/) (2014)
- <sub>`geriat-044`, checked by an AI acting as a specialist</sub>

**Treat noisy breathing from throat secretions in a dying patient, and with what?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reposition, cut fluids and explain to family / Add glycopyrrolate / Add scopolamine patch or atropine drops under the tongue
- *It depends on:* signs of patient distress, family distress, level of consciousness, fluid intake, lung fluid or infection as cause, dry mouth or urine retention
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: palliative care
- <sub>`geriat-067`, checked by an AI acting as a specialist</sub>

**Which drug for severe agitation in the last days when simple causes are treated?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Calm care and treat the cause / Antipsychotic / Benzodiazepine alone / Antipsychotic plus benzodiazepine
- *It depends on:* full bladder or bowel, pain, opioid toxicity, alcohol or sedative withdrawal, Parkinson or Lewy body disease, wish to stay alert
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: palliative care
- <sub>`geriat-045`, checked by an AI acting as a specialist</sub>

**Place a urinary catheter in a restless dying patient?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Catheter for retention or painful moves / Pads and turning with skin care / One-time bladder drainage / Treat other causes of restlessness
- *It depends on:* bladder scan volume, pain on turning, skin breakdown, dignity and wishes, hours or days left, blood or clots in urine
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: catheter-associated urinary infection prevention
- <sub>`geriat-163`, checked by an AI acting as a specialist</sub>

**Remove the breathing tube at once or wean the ventilator first when stopping life support for comfort?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Give comfort drugs then remove the tube / Wean support in steps then remove the tube / Wean support and leave the tube in
- *It depends on:* level of consciousness, ventilator settings, expected breathlessness, opioid and sedative doses running, paralytic drug still active, family wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: end-of-life care in the ICU; ATS: palliative care in respiratory disease
- *Documents:* [Society of Critical Care Medicine Clinical Practice Guidelines on Adult End-of-Life Care in…](https://doi.org/10.1097/ccm.0000000000006856) (2025)
- <sub>`geriat-068`, checked by an AI acting as a specialist</sub>

**Continue or stop fluids by vein as death nears?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Stop and give mouth care / Small time-limited fluid trial / Continue current fluids
- *It depends on:* thirst, swelling or lung fluid, delirium from dehydration, family beliefs, expected days, known wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAHPM: artificial nutrition and hydration near the end of life
- *Documents:* [AAHPM Position Statements](https://aahpm.org/about/position-statements)
- <sub>`geriat-046`, checked by an AI acting as a specialist</sub>

**Stop glucose checks and insulin in the last days of life?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop checks and all drugs in type 2 / Small once-daily long-acting insulin in type 1 / Check only when symptoms appear
- *It depends on:* type 1 or type 2 diabetes, still eating, steroid use, thirst or high sugar symptoms, low sugar risk, patient and family views
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: diabetes in older adults
- *Documents:* [13. Older Adults: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S311/173026/13-Older-Adults-Standards-of-Care-in-Diabetes-2027) (2027)
- *Also faced in:* [Endocrinology and diabetes](endocrinology-and-diabetes.md)
- <sub>`geriat-164`, checked by an AI acting as a specialist</sub>

**Which heart failure drugs to keep for comfort in the last weeks?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep the diuretic and stop drugs without symptom gain / Lower doses step by step / Diuretic under the skin / Continue all
- *It depends on:* blood pressure and dizziness, breathlessness and swelling, kidney function, swallowing, angina or fast heart rate, home heart infusion
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: palliative drug treatment in heart disease
- *Documents:* [Palliative Pharmacotherapy for Cardiovascular Disease: A Scientific Statement From the…](https://doi.org/10.1161/hcq.0000000000000131) (2024)
- <sub>`geriat-165`, checked by an AI acting as a specialist</sub>

**Stop routine vital signs, blood tests and monitors on the ward when a patient is dying?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop all and check comfort instead / Keep only the checks that guide comfort / Continue until the goals talk is finished
- *It depends on:* comfort goals agreed, fixable problem still being treated, checks that guide comfort drugs, alarm distress, family view, low sugar risk
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* NCI: last days of life
- <sub>`geriat-273`, draft</sub>

**Wean off oxygen in an unresponsive dying patient who looks comfortable?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Lower it step by step and restart for distress / Keep low flow by nose tube / Leave it unchanged
- *It depends on:* alertness, signs of hard breathing, oxygen flow, distress when the mask slips, comfort drugs ready, what oxygen means to the family
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS: palliative care in respiratory disease
- <sub>`geriat-274`, draft</sub>

**Raise, hold or lower the sedation infusion in a dying patient?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Give an extra dose and raise the rate / Hold the rate and recheck soon / Lower the rate / Call the palliative specialist
- *It depends on:* distress at rest and when moved, sedation score, breathing pattern, extra doses used, family understanding, aim agreed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAHPM: palliative sedation
- <sub>`geriat-288`, draft</sub>

**Take a dying ward patient home today, or stay in hospital?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home today with hospice ready / Stay with palliative care in hospital / Inpatient hospice unit
- *It depends on:* patient's wish, hours or days left, symptoms and infusions, caregivers tonight, hospice able to start the same day, drugs and bed delivered
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CMS: Medicare hospice benefit; NCP: quality palliative care
- <sub>`geriat-275`, draft</sub>

**Hold the family meeting today, or wait for a distant relative or the specialist?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Meet today with those present / Meet today with others by video / Set a time in the next two days
- *It depends on:* how fast the patient is failing, decision that cannot wait, legal decision maker present, remote link possible, family conflict, patient able to join
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* SCCM: adult end-of-life care; National Consensus Project: clinical practice guidelines for quality palliative care
- <sub>`geriat-289`, draft</sub>

**Bring a young child to visit a dying parent or grandparent, and how?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Visit after preparation / Short visit with a child life worker / Video, letter or drawing instead
- *It depends on:* child's age and wishes, what the child has been told, patient's appearance or agitation, infection rules, support person, hours left
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Association of Child Life Professionals: children visiting seriously ill relatives
- <sub>`geriat-290`, draft</sub>

</details>

<details>
<summary><b>Lewy body dementia care</b> (3)</summary>

**How to calm an agitated hospital patient with Lewy body dementia tonight?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Find the cause, restart missed drugs and add a sitter / Low-dose quetiapine / Small single benzodiazepine dose for danger
- *It depends on:* missed Parkinson drugs, past antipsychotic reaction, pain or urinary retention, immediate danger, QT interval, breathing risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APA: delirium prevention and treatment; FDA: antipsychotic boxed warning in dementia
- *Documents:* [The American Psychiatric Association Practice Guideline for the Prevention and Treatment of…](https://doi.org/10.1176/appi.ajp.25182013) (2025)
- <sub>`geriat-166`, checked by an AI acting as a specialist</sub>

**Start levodopa for stiffness and falls in Lewy body dementia with hallucinations?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Small trial, raised slowly / Physical therapy without the drug / Settle hallucinations first, then try
- *It depends on:* how far stiffness limits walking, severity of hallucinations, standing blood pressure, sleepiness, cholinesterase inhibitor use, caregiver ability to watch
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: carbidopa-levodopa label
- <sub>`geriat-167`, checked by an AI acting as a specialist</sub>

**Send to hospital a person with Lewy body dementia who turns rigid and drowsy after an antipsychotic?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop the drug and send to hospital now / Stop the drug with comfort care on site when wishes rule out transfer
- *It depends on:* temperature, alertness, pulse and blood pressure, swallowing, hours since the dose, comfort-only care plan
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: antipsychotic label warnings
- <sub>`geriat-168`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Life expectancy and care goals</b> (3)</summary>

**Order a full geriatric review or a short clinic check for an older adult with many problems?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Full geriatric team review / Short clinic check of memory, falls, drugs and mood / Refer for the single worst problem
- *It depends on:* frailty score, falls, memory change, hospital stays in past year, number of drugs, caregiver strain
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGS: multimorbidity in older adults
- <sub>`geriat-169`, checked by an AI acting as a specialist</sub>

**Use a survival score before deciding on screening and long-term prevention drugs?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Use a validated survival score, then discuss it / Rely on function trend and judgment / Leave prognosis out until the patient wants it
- *It depends on:* age, walking and self-care, weight loss, heart, lung or kidney disease, hospital stays, wish to know
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AGS: multimorbidity in older adults
- *Documents:* [Choosing Wisely: 10 Things Physicians and Patients Should Question](https://healthinaging.org/choosing-wisely)
- <sub>`geriat-170`, checked by an AI acting as a specialist</sub>

**Relax blood pressure, sugar and cholesterol goals together in one plan for a frail adult?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Relax all goals and simplify / Relax only the goal causing harm / Keep current goals and review at a set date
- *It depends on:* life expectancy, time each treatment takes to help, falls or low sugar spells, past stroke or heart attack, pill burden, what matters most
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGS: multimorbidity in older adults; PALTmed: Choosing Wisely
- *Documents:* [20 things: A Choosing Wisely Guide (post-acute and long-term care)](https://paltmed.org/sites/default/files/2025-09/Choosing%20Wisely.pdf) (2025)
- <sub>`geriat-171`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Loss of independence in hospital</b> (2)</summary>

**Plan a permanent care home move now, or allow more recovery time, after a disabling hospital stay?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* More therapy with a set review date / Trial at home with full support / Permanent care home
- *It depends on:* function before the illness, gains in therapy so far, delirium or dementia, treatable causes such as low mood or poor intake, caregiver and home, person's wish
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CMS: skilled nursing facility care; CMS: hospital discharge planning
- <sub>`geriat-257`, draft</sub>

**Is loss of walking or self-care likely enough to start daily therapy on day one?**

- *When:* Hand over and follow up · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Therapist daily from today / Nurse-led walking plan / Therapist only if function drops
- *It depends on:* walking and self-care two weeks ago, weakness now, delirium, tubes and lines, age, reason for admission
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* APTA: hospital mobility in older adults; AGS: acute care for elders
- <sub>`geriat-310`, draft</sub>

</details>

<details>
<summary><b>Low muscle strength</b> (3)</summary>

**Add a muscle mass scan, or treat on a weak grip or slow chair rise alone?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Treat on the strength test alone / Add a muscle mass scan / Test for nerve, thyroid or muscle disease first
- *It depends on:* grip strength or chair rise time, walking speed, recent weight loss, swelling that distorts scans, other causes of weakness, plans for surgery or cancer care
- *AI:* ● recommends. Today: early research
- *Guidance to check:* International Conference on Frailty and Sarcopenia Research: sarcopenia
- *Documents:* [Identification and management of sarcopenia in patients with multimorbidity: An EFIM…](https://doi.org/10.1016/j.ejim.2026.107121) (2026)
- <sub>`geriat-172`, checked by an AI acting as a specialist</sub>

**Add a protein supplement to strength training for an older adult with weak muscles?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Strength training with protein from food / Strength training plus a protein supplement / Dietitian review first
- *It depends on:* usual protein intake, weight trend, eGFR, chewing and appetite, ability to train, cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* International Conference on Frailty and Sarcopenia Research: sarcopenia
- *Documents:* [Identification and management of sarcopenia in patients with multimorbidity: An EFIM…](https://doi.org/10.1016/j.ejim.2026.107121) (2026)
- <sub>`geriat-173`, checked by an AI acting as a specialist</sub>

**Give testosterone to an older man with weak muscles and low energy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Strength training and food without hormones / Morning testosterone tests first / Testosterone for proven deficiency with monitoring
- *It depends on:* two morning testosterone levels, symptoms of deficiency, prostate cancer or high PSA, heart attack or clot history, red cell count, sleep apnea
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: testosterone therapy in hypogonadism; AGS: Beers Criteria
- *Documents:* [American Geriatrics Society 2023 updated AGS Beers Criteria® for potentially inappropriate…](https://doi.org/10.1111/jgs.18372) (2023)
- <sub>`geriat-174`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Low standing blood pressure</b> (3)</summary>

**Add a drug for a standing blood pressure drop when non-drug steps are not enough?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue non-drug steps / Stop a causative drug / Midodrine or droxidopa / Fludrocortisone
- *It depends on:* symptoms, lying blood pressure, heart failure, drugs that lower pressure, Parkinson disease, urinary retention
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: syncope evaluation; FDA: midodrine label
- *Documents:* [The recommendations of a consensus panel for the screening, diagnosis, and treatment of…](https://doi.org/10.1007/s00415-016-8375-x) (2017)
- <sub>`geriat-047`, checked by an AI acting as a specialist</sub>

**Which non-drug step first for an older adult whose pressure drops on standing?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Abdominal binder when upright / Waist-high compression / More salt and fluid / Raised bed head and slow rising
- *It depends on:* heart failure or swelling, lying blood pressure, ability to put on stockings, salt and fluid intake, time of day of symptoms, drugs that lower pressure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Autonomic Society: neurogenic orthostatic hypotension
- *Documents:* [The recommendations of a consensus panel for the screening, diagnosis, and treatment of…](https://doi.org/10.1007/s00415-016-8375-x) (2017)
- <sub>`geriat-175`, checked by an AI acting as a specialist</sub>

**Keep, change or cut blood pressure drugs when both high pressure and standing drops occur?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Swap the drug most likely to cause drops / Move doses to another time / Lower the total dose / Keep drugs and add standing measures
- *It depends on:* sitting and standing readings, past stroke, falls or faints, drug classes taken, heart failure or kidney disease, timing of doses
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: orthostatic hypotension in adults with hypertension
- <sub>`geriat-176`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Medical aid in dying</b> (3)</summary>

**How to respond to a request for medical aid in dying?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Explore reasons and treat suffering / Start the legal eligibility process / Refer to a willing clinician
- *It depends on:* place of residence, terminal prognosis, capacity, depression, unmet symptoms, clinician conscience
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* State or provincial law: medical aid in dying; AAHPM: physician-assisted dying
- *Documents:* [AAHPM Position Statements](https://aahpm.org/about/position-statements)
- <sub>`geriat-048`, checked by an AI acting as a specialist</sub>

**Raise organ donation with a person in Canada who has chosen medical aid in dying?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Refer to the donation organization after approval / Discuss only when the person asks / Tissue donation with a home death
- *It depends on:* final eligibility decision made, cancer or infection, willing to die in hospital, voluntary choice, registration, provincial policy
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* The Transplantation Society: donation after medical aid in dying; Provincial policy: donation after medical assistance in dying
- *Documents:* [Ethical Implementation of Organ Donation Following Medical Assistance in Dying:…](https://doi.org/10.1097/tp.0000000000005812) (2026)
- <sub>`geriat-177`, checked by an AI acting as a specialist</sub>

**Which plan when a patient approved for aid in dying may soon lose swallowing or capacity?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Move the date earlier where lawful / Self-give by feeding tube or rectum / Clinician-given with advance consent in Canada / Comfort care, with sedation only for refractory symptoms
- *It depends on:* state or provincial law, able to self-give by tube or rectum, speed of decline, steady wish, waiting period left, symptom control
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* State or provincial law: medical aid in dying; Health Canada: medical assistance in dying
- <sub>`geriat-179`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Memory assessment</b> (1)</summary>

**Do this patient's memory assessment in primary care, or send to a memory clinic?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Complete in primary care / Electronic consult / Memory clinic / Urgent neurology
- *It depends on:* age under 65, fast decline, odd behavior or movement signs, unclear after first tests, interest in new drugs, waiting time
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Alzheimer's Association: dementia diagnostic evaluation
- *Documents:* [Alzheimer's Association clinical practice guideline for the Diagnostic Evaluation, Testing,…](https://doi.org/10.1002/alz.14333) (2025)
- <sub>`geriat-312`, draft</sub>

</details>

<details>
<summary><b>Mild cognitive impairment</b> (6)</summary>

**Screen an older adult with no complaints for memory problems at a yearly visit?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Brief validated memory test / Ask patient and family about change only / No screening
- *It depends on:* age, concern from family or staff, missed visits or medicine errors, schooling and language, wish to know, Medicare wellness visit
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* USPSTF: cognitive impairment screening in older adults; CMS: annual wellness visit
- *Documents:* [Screening for Cognitive Impairment in Older Adults: US Preventive Services Task Force…](https://doi.org/10.1001/jama.2020.0435) (2020)
- *Also faced in:* [Neurology and stroke](neurology-and-stroke.md)
- <sub>`geriat-180`, checked by an AI acting as a specialist</sub>

**Which risk factor plan should come first in mild cognitive impairment?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Structured exercise, diet and brain-training program / Exercise alone / Treat hearing loss or blood pressure first
- *It depends on:* activity level and falls, hearing loss, blood pressure, smoking and diabetes, loneliness, readiness to change
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CCCDTD: dementia risk reduction; Alzheimer's Association: diagnostic evaluation of suspected Alzheimer disease
- *Documents:* [Alzheimer's Association clinical practice guideline for the Diagnostic Evaluation, Testing,…](https://doi.org/10.1002/alz.14333) (2025); [Recommendations of the 5th Canadian Consensus Conference on the diagnosis and treatment of…](https://doi.org/10.1002/alz.12105) (2020)
- <sub>`geriat-181`, checked by an AI acting as a specialist</sub>

**Which tests for treatable causes of new mild memory loss?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Drug review, core blood tests and a brain scan / Add a sleep study or mood assessment / Stop the suspect drug and retest first
- *It depends on:* drugs that cloud thinking, alcohol use, mood, snoring or daytime sleepiness, speed of decline and nerve signs, results already on file
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Alzheimer's Association: diagnostic evaluation of suspected Alzheimer disease
- *Documents:* [Alzheimer's Association clinical practice guideline for the Diagnostic Evaluation, Testing,…](https://doi.org/10.1002/alz.14333) (2025)
- <sub>`geriat-182`, checked by an AI acting as a specialist</sub>

**Which memory test when language, hearing or little schooling could distort the score?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Test validated for that language and schooling / Fix hearing or vision first, then test / Refer for full neuropsychology testing
- *It depends on:* first language and interpreter, years of schooling, hearing and vision, hand or speech limits, relative's account of daily function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Alzheimer's Association: diagnostic evaluation of suspected Alzheimer disease
- *Documents:* [Alzheimer's Association clinical practice guideline for the Diagnostic Evaluation, Testing,…](https://doi.org/10.1002/alz.14333) (2025)
- <sub>`geriat-183`, checked by an AI acting as a specialist</sub>

**Try a cholinesterase inhibitor for mild cognitive impairment?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No drug, with exercise and risk factor care / Time-limited trial with a stop date / Refer for antibody treatment evaluation
- *It depends on:* confirmed Alzheimer changes, pulse and conduction disease, weight loss, fainting, patient wish to try a drug, daily function still intact
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN: mild cognitive impairment; FDA: donepezil label
- <sub>`geriat-184`, checked by an AI acting as a specialist</sub>

**When to recheck someone with mild cognitive impairment?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Recheck in about six months / Recheck yearly / Refer to a memory clinic now
- *It depends on:* speed of change, memory-type pattern, Alzheimer test results, interest in antibody treatment while still early, work or driving demands, living alone
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Alzheimer's Association: diagnostic evaluation of suspected Alzheimer disease
- *Documents:* [Alzheimer's Association clinical practice guideline for the Diagnostic Evaluation, Testing,…](https://doi.org/10.1002/alz.14333) (2025)
- <sub>`geriat-185`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Multiple medicines</b> (12)</summary>

**Is a new symptom a side effect of a current drug rather than a new illness?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Stop or lower the suspect drug / Investigate for new illness / Do both together
- *It depends on:* start date of each drug, dose changes, kidney function, known drug effects, symptom timing, severity
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGS: Beers Criteria
- *Documents:* [American Geriatrics Society 2023 updated AGS Beers Criteria® for potentially inappropriate…](https://doi.org/10.1111/jgs.18372) (2023)
- <sub>`geriat-049`, checked by an AI acting as a specialist</sub>

**Keep a bladder anticholinergic in someone who also takes a cholinesterase inhibitor?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop the bladder drug and time toilet trips / Switch to a beta-3 agonist / Stop the cholinesterase inhibitor if it caused the leakage
- *It depends on:* which drug came first, leakage before and after, memory trend, blood pressure, leftover urine, caregiver help with toileting
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGS: Beers Criteria
- *Documents:* [American Geriatrics Society 2023 updated AGS Beers Criteria® for potentially inappropriate…](https://doi.org/10.1111/jgs.18372) (2023); [Alternative Treatments to Selected Medications in the 2023 American Geriatrics Society Beers…](https://doi.org/10.1111/jgs.19500) (2025)
- <sub>`geriat-186`, checked by an AI acting as a specialist</sub>

**Restart a stopped drug when symptoms come back, or wait them out?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Restart at the lowest dose that worked / Return to the last step and taper slower / Treat without the drug and watch
- *It depends on:* drug stopped and speed of taper, days since last dose, new or old symptoms, danger signs, drug-free options, patient wish
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Canadian Medication Appropriateness and Deprescribing Network: deprescribing
- <sub>`geriat-187`, checked by an AI acting as a specialist</sub>

**Stop one blood pressure tablet in a very frail adult whose pressure is already low-normal?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop one tablet and recheck in weeks / Lower doses but keep all / Continue unchanged
- *It depends on:* standing and lying blood pressure, falls or dizziness, heart failure or atrial fibrillation reason, past stroke, kidney function, number of tablets
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ACC: high blood pressure in adults
- <sub>`geriat-188`, checked by an AI acting as a specialist</sub>

**Stop several drugs together or one at a time in a frail older adult?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* One at a time with review between / Several low-risk drugs together, slow taper for the rest / Pharmacist-led plan during a facility stay
- *It depends on:* withdrawal risk of each drug, harm happening now, follow-up visits possible, caregiver watching for change, facility or home, patient wishes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Canadian Medication Appropriateness and Deprescribing Network: deprescribing
- <sub>`geriat-189`, checked by an AI acting as a specialist</sub>

**Stop statins and other preventive drugs when life expectancy is under a year?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop statin and other long-term prevention drugs / Stop some and keep drugs that relieve symptoms / Continue all
- *It depends on:* life expectancy, time to benefit of each drug, recent vascular event, pill burden, swallowing, patient and family views
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: dyslipidemia management
- *Documents:* [20 things: A Choosing Wisely Guide (post-acute and long-term care)](https://paltmed.org/sites/default/files/2025-09/Choosing%20Wisely.pdf) (2025); [Palliative Pharmacotherapy for Cardiovascular Disease: A Scientific Statement From the…](https://doi.org/10.1161/hcq.0000000000000131) (2024)
- <sub>`geriat-069`, checked by an AI acting as a specialist</sub>

**Switch a stable, frail older adult from warfarin to a direct oral anticoagulant?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stay on warfarin / Switch / Stop anticoagulation
- *It depends on:* INR stability, bleeding history, kidney function, mechanical valve or mitral stenosis, interacting drugs, monitoring burden
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGS: Beers Criteria; ACC/AHA: atrial fibrillation
- *Documents:* [American Geriatrics Society 2023 updated AGS Beers Criteria® for potentially inappropriate…](https://doi.org/10.1111/jgs.18372) (2023); [Alternative Treatments to Selected Medications in the 2023 American Geriatrics Society Beers…](https://doi.org/10.1111/jgs.19500) (2025)
- <sub>`geriat-051`, checked by an AI acting as a specialist</sub>

**Taper a long-used benzodiazepine or sleeping tablet in an older adult who feels well on it?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Slow taper with sleep or anxiety therapy / Continue with regular review / Switch to a longer-acting drug, then taper / Refer for sedative use disorder
- *It depends on:* years of use and dose, falls or memory change, past withdrawal or seizures, original reason, other sedatives or opioids, willingness to try
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASAM: benzodiazepine tapering; Canadian Coalition for Seniors' Mental Health: benzodiazepine use disorder in older adults
- *Documents:* [Deprescribing benzodiazepine receptor agonists: Evidence-based clinical practice guideline](https://pmc.ncbi.nlm.nih.gov/articles/PMC5951648/) (2018); [Canadian Guidelines on Benzodiazepine Receptor Agonist Use Disorder Among Older Adults Title](https://doi.org/10.5770/cgj.23.419) (2020)
- <sub>`geriat-190`, checked by an AI acting as a specialist</sub>

**Which drug to change first when several drugs together cause anticholinergic side effects?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop the over-the-counter allergy or sleep aid / Change the bladder drug / Change the antidepressant / Keep all with a review date
- *It depends on:* memory change or confusion, bladder, allergy, sleep and mood drugs taken, dry mouth, retention or constipation, reason for each, withdrawal risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGS: Beers Criteria; PALTmed: Choosing Wisely
- *Documents:* [American Geriatrics Society 2023 updated AGS Beers Criteria® for potentially inappropriate…](https://doi.org/10.1111/jgs.18372) (2023); [Alternative Treatments to Selected Medications in the 2023 American Geriatrics Society Beers…](https://doi.org/10.1111/jgs.19500) (2025); [20 things: A Choosing Wisely Guide (post-acute and long-term care)](https://paltmed.org/sites/default/files/2025-09/Choosing%20Wisely.pdf) (2025)
- <sub>`geriat-191`, checked by an AI acting as a specialist</sub>

**Which medicines to stop first when a frail older adult takes ten or more?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop the most harmful first / Stop drugs without a reason / Stop long-term prevention drugs / Keep all with review date
- *It depends on:* life expectancy, time to benefit, harm potential, kidney function, pill burden, patient goals
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGS: Beers Criteria
- *Documents:* [American Geriatrics Society 2023 updated AGS Beers Criteria® for potentially inappropriate…](https://doi.org/10.1111/jgs.18372) (2023)
- <sub>`geriat-050`, checked by an AI acting as a specialist</sub>

**Which to lower first when an older adult on an opioid and a gabapentinoid turns drowsy?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hold doses and assess breathing now / Lower the gabapentinoid / Lower the opioid / Replace one with topical or non-drug pain care
- *It depends on:* breathing rate and arousal, eGFR, pain cause and benefit from each, recent dose rise, falls, other sedatives or alcohol
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGS: Beers Criteria; FDA: gabapentinoid breathing warning
- *Documents:* [American Geriatrics Society 2023 updated AGS Beers Criteria® for potentially inappropriate…](https://doi.org/10.1111/jgs.18372) (2023)
- <sub>`geriat-192`, checked by an AI acting as a specialist</sub>

**Which dosing aid when an older adult keeps missing or doubling tablets?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Simplify the schedule first / Pharmacy blister packs / Locked timed dispenser / Caregiver or nurse gives doses
- *It depends on:* memory, vision and hand function, number of dosing times, high-risk drugs taken, helper at home, pharmacy services and cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`geriat-193`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Nausea in serious illness</b> (2)</summary>

**What to advise an adult with advanced cancer who asks about cannabis for nausea, pain or appetite?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Standard drugs first and advise against cannabis as cancer treatment / Prescription cannabinoid for nausea that resists standard drugs / Guide product choice and watch for harm
- *It depends on:* symptom and drugs already tried, product type and strength, confusion or falls, heart disease, interacting drugs such as immunotherapy, local law
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: cannabis and cannabinoids in cancer
- *Documents:* [Cannabis and Cannabinoids in Adults With Cancer: ASCO Guideline](https://doi.org/10.1200/jco.23.02596) (2024)
- <sub>`geriat-194`, checked by an AI acting as a specialist</sub>

**Which antiemetic for nausea in advanced illness, based on the likely cause?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Metoclopramide or similar / Haloperidol or olanzapine / Steroid for brain or liver swelling / Treat constipation first
- *It depends on:* likely cause, bowel obstruction, QT interval, Parkinson disease, sedation, constipation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: palliative care
- <sub>`geriat-052`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Nursing home antibiotics</b> (1)</summary>

**Stop, change or finish the antibiotic at the two-to-three-day review?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop / Narrow or change the drug / Shorten to a set end date / Continue as planned
- *It depends on:* culture result, symptoms now, first criteria met, allergy or side effects, kidney function, days planned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: antibiotic stewardship in nursing homes
- <sub>`geriat-298`, draft</sub>

</details>

<details>
<summary><b>Nursing home care</b> (14)</summary>

**Send a resident to hospital after a fall with a possible head knock?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Send now / Repeated checks in place with a clear trigger / Comfort care in place under existing wishes
- *It depends on:* blood thinner use, change from usual alertness, vomiting or new weakness, pain on moving hip or neck, nurse cover for checks, transfer wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* PALTmed: acute change of condition; ACEP: mild traumatic brain injury
- *Documents:* [World guidelines for falls prevention and management for older adults: a global initiative](https://doi.org/10.1093/ageing/afac205) (2022)
- <sub>`geriat-195`, checked by an AI acting as a specialist</sub>

**Send an acutely ill nursing home resident to hospital, or treat in place?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat in place / Send to emergency department / Comfort care in place
- *It depends on:* vital signs, known wishes, reversible cause, nursing staff and lab access, intravenous treatment on site, family view
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* PALTmed: acute change of condition; CMS: nursing home requirements
- *Documents:* [20 things: A Choosing Wisely Guide (post-acute and long-term care)](https://paltmed.org/sites/default/files/2025-09/Choosing%20Wisely.pdf) (2025)
- <sub>`geriat-053`, checked by an AI acting as a specialist</sub>

**Call the on-call clinician tonight about a resident who has changed, or wait until morning?**

- *When:* Triage · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call now / Recheck in an hour or two, then decide / Monitor overnight and report at handover / Call 911
- *It depends on:* vital signs, new confusion or drowsiness, food and fluid today, pain, care wishes on file, staff worry compared with usual
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* PALTmed: acute change of condition
- <sub>`geriat-295`, draft</sub>

**Which residents should the nursing home clinician see first on today's rounds?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* See first / See later today / Nurse review today and clinician next round
- *It depends on:* overnight change, fall or fever, new admission, abnormal result waiting, hospital return this week, required visit overdue
- *AI:* ● recommends. Today: early research
- *Guidance to check:* PALTmed: attending physician role; CMS: nursing home physician visits
- <sub>`geriat-296`, draft</sub>

**Give antibiotics to a confused nursing home resident with a positive urine test but no urinary symptoms?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hold antibiotics, hydrate and look for other causes / Start antibiotics now / Watch closely and start antibiotics when fever or unstable signs appear
- *It depends on:* fever, new urinary symptoms, urinary catheter, vital signs, other causes of confusion, hydration
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: asymptomatic bacteriuria; PALTmed: acute change of condition
- *Documents:* [20 things: A Choosing Wisely Guide (post-acute and long-term care)](https://paltmed.org/sites/default/files/2025-09/Choosing%20Wisely.pdf) (2025); [Toolkit 3. Minimum Criteria for Common Infections Toolkit](https://www.ahrq.gov/nhguide/toolkits/determine-whether-to-treat/toolkit3-minimum-criteria.html); [Development of Minimum Criteria for the Initiation of Antibiotics in Residents of…](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/87DC87D48F553C9C0C4201EF5C944267/S019594170005949Xa.pdf/development-of-minimum-criteria-for-the-initiation-of-antibiotics-in-residents-of-long-termcare-facilities-results-of-a-consensus-conference.pdf) (2001)
- <sub>`geriat-070`, checked by an AI acting as a specialist</sub>

**Start antibiotics for a suspected chest infection in a nursing home resident, or watch first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start antibiotics now / Chest X-ray and viral tests with close checks / Send to hospital / Comfort care in place
- *It depends on:* temperature, breathing rate, oxygen level, new cough or sputum, chronic lung disease, new confusion, swallowing trouble
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AHRQ: nursing home antimicrobial stewardship; CDC: antibiotic stewardship in nursing homes
- *Documents:* [Toolkit 3. Minimum Criteria for Common Infections Toolkit](https://www.ahrq.gov/nhguide/toolkits/determine-whether-to-treat/toolkit3-minimum-criteria.html); [Development of Minimum Criteria for the Initiation of Antibiotics in Residents of…](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/87DC87D48F553C9C0C4201EF5C944267/S019594170005949Xa.pdf/development-of-minimum-criteria-for-the-initiation-of-antibiotics-in-residents-of-long-termcare-facilities-results-of-a-consensus-conference.pdf) (2001)
- <sub>`geriat-196`, checked by an AI acting as a specialist</sub>

**Start antibiotics for red skin or a weeping wound in a nursing home resident?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start antibiotics now / Mark, elevate or dress and recheck within a day / Treat swelling, eczema or contact rash instead / Send to hospital
- *It depends on:* new pus, warmth and tenderness, spread, fever, both legs affected, vital signs
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AHRQ: nursing home antimicrobial stewardship; CDC: antibiotic stewardship in nursing homes
- *Documents:* [Toolkit 3. Minimum Criteria for Common Infections Toolkit](https://www.ahrq.gov/nhguide/toolkits/determine-whether-to-treat/toolkit3-minimum-criteria.html); [Development of Minimum Criteria for the Initiation of Antibiotics in Residents of…](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/87DC87D48F553C9C0C4201EF5C944267/S019594170005949Xa.pdf/development-of-minimum-criteria-for-the-initiation-of-antibiotics-in-residents-of-long-termcare-facilities-results-of-a-consensus-conference.pdf) (2001)
- <sub>`geriat-197`, checked by an AI acting as a specialist</sub>

**Use bed rails, a low bed or a checking plan for a resident who climbs out of bed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Toileting and comfort plan with regular checks / Low bed with floor mat / Partial rail or grab bar for turning after a safety check
- *It depends on:* reason for getting up, memory and strength, entrapment risk, past falls, use of rails to turn, resident or family consent
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: bed rail safety; CMS: nursing home requirements
- *Documents:* [World guidelines for falls prevention and management for older adults: a global initiative](https://doi.org/10.1093/ageing/afac205) (2022)
- <sub>`geriat-198`, checked by an AI acting as a specialist</sub>

**Write a do-not-hospitalize order now, or decide at each illness, for this resident?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Write the order with a comfort exception / Decide at each illness with a call plan / Continue full transfer
- *It depends on:* known wishes, dementia or frailty stage, past benefit from hospital, symptoms the facility can treat, surrogate view, state form
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* PALTmed: Choosing Wisely; National POLST: portable medical orders
- *Documents:* [20 things: A Choosing Wisely Guide (post-acute and long-term care)](https://paltmed.org/sites/default/files/2025-09/Choosing%20Wisely.pdf) (2025)
- <sub>`geriat-199`, checked by an AI acting as a specialist</sub>

**Which way to give fluid to a dehydrated nursing home resident tonight?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Offer drinks on a schedule / Fluid under the skin / Fluid by vein on site or in hospital / Mouth care for comfort only
- *It depends on:* alertness and swallowing, blood pressure, sodium and kidney tests, heart failure, nurse cover overnight, known wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* PALTmed: acute change of condition
- <sub>`geriat-200`, checked by an AI acting as a specialist</sub>

**Lower a stable resident's antidepressant or anxiety drug at the required review?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Lower in steps and watch / Continue and record why lowering is unsuitable / Switch to a safer drug or talking therapy
- *It depends on:* past relapse on lowering, current symptoms, months stable, falls or low sodium, original reason, resident and family view
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: psychotropic drugs in nursing homes
- *Documents:* [42 CFR 483.45 Pharmacy services](https://www.law.cornell.edu/cfr/text/42/483.45)
- <sub>`geriat-201`, checked by an AI acting as a specialist</sub>

**Take out a urinary catheter found when a resident arrives from hospital?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove and scan the bladder after voiding / Keep for a listed reason with a review date / Call urology before removal
- *It depends on:* reason and date placed, past retention, deep sacral wound, end of life comfort, prostate disease, urology plan
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: catheter-associated urinary infection prevention; PALTmed: Choosing Wisely
- *Documents:* [20 things: A Choosing Wisely Guide (post-acute and long-term care)](https://paltmed.org/sites/default/files/2025-09/Choosing%20Wisely.pdf) (2025)
- <sub>`geriat-202`, checked by an AI acting as a specialist</sub>

**How long to keep up close checks after a resident hits their head and stays in the facility?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop at the set period / Extend for another day or more / Send for a head scan
- *It depends on:* blood thinner or aspirin, behavior compared with usual, headache or vomiting, care wishes on file, dementia hides symptoms, pattern of first checks
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* PALTmed: falls and fall risk
- <sub>`geriat-297`, draft</sub>

**Which hospital-started drug to question first when a resident is admitted?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop the acid drug / Taper the antipsychotic / Stop the sleeping tablet / Continue until the hospital team is reached
- *It depends on:* reason on the discharge list, planned stop date, bleeding or ulcer risk, delirium now settled, sleep before hospital, falls
- *AI:* ● recommends. Today: early research
- *Guidance to check:* PALTmed: Choosing Wisely; AGS: Beers Criteria
- *Documents:* [20 things: A Choosing Wisely Guide (post-acute and long-term care)](https://paltmed.org/sites/default/files/2025-09/Choosing%20Wisely.pdf) (2025); [American Geriatrics Society 2023 updated AGS Beers Criteria® for potentially inappropriate…](https://doi.org/10.1111/jgs.18372) (2023)
- <sub>`geriat-203`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Nursing home medicines</b> (5)</summary>

**Give, delay or cut mealtime insulin for a resident who may not finish the meal?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Give before the meal / Wait and give after eating / Give a reduced ordered dose / Hold and call the prescriber
- *It depends on:* glucose now, food eaten at recent meals, lows this week, insulin type, nausea or drowsiness, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: older adults in diabetes care; PALTmed: diabetes in long-term care
- <sub>`geriat-301`, draft</sub>

**Can this resident keep and take their own medicines?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Self-manage all / Self-manage inhalers or creams only / Nurse gives with a retest later
- *It depends on:* memory and sight, can name and time each drug, hand strength, locked storage, risk to roommates, high-risk drug
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: nursing home resident rights
- <sub>`geriat-302`, draft</sub>

**Crush a tablet, change its form or ask to stop it when a resident struggles to swallow?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Change to another form / Crush if the pharmacist agrees / Give whole with a spoon of puree / Ask to stop it
- *It depends on:* slow-release or coated, still needed, liquid or patch version, feeding tube, pill burden, swallow assessment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISMP: do-not-crush medicines
- <sub>`geriat-303`, draft</sub>

**Renew, schedule or end an as-needed calming drug after its first two weeks?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* End the order / Renew with a reason and end date / See the resident before any renewal
- *It depends on:* doses used, reason recorded, effect seen, falls or drowsiness, antipsychotic or not, non-drug steps tried
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: nursing home pharmacy services
- *Documents:* [42 CFR 483.45 Pharmacy services](https://www.law.cornell.edu/cfr/text/42/483.45)
- <sub>`geriat-299`, draft</sub>

**What next when the pharmacist's monthly drug review advice gets no reply?**

- *When:* Monitor · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Phone the prescriber today / Take it to the medical director / Repeat in the next report / Close with a recorded reason
- *It depends on:* possible harm if ignored, days waiting, drug involved, prescriber reached, resident's condition now, earlier refusal on file
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: nursing home pharmacy services
- *Documents:* [42 CFR 483.45 Pharmacy services](https://www.law.cornell.edu/cfr/text/42/483.45)
- <sub>`geriat-300`, draft</sub>

</details>

<details>
<summary><b>Nursing home safety</b> (1)</summary>

**Let a resident smoke alone outdoors, or only with staff present?**

- *When:* Prevent and screen · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Smoke alone after assessment / Staff present and supplies locked up / Apron and staff lighting / Offer nicotine replacement
- *It depends on:* memory and judgment, hand steadiness, oxygen use, burns in clothing, past unsafe events, can leave the area quickly
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: nursing home accident prevention
- <sub>`geriat-306`, draft</sub>

</details>

<details>
<summary><b>Nursing home tests</b> (1)</summary>

**Stop routine monthly blood tests and daily weights in a stable, frail resident?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop all routine checks / Keep only checks tied to a drug or disease / Lengthen the gap
- *It depends on:* illness or drug needing the check, result changed care lately, goals of care, heart or kidney failure, distress from needles
- *AI:* ● recommends. Today: early research
- *Guidance to check:* PALTmed: Choosing Wisely
- <sub>`geriat-304`, draft</sub>

</details>

<details>
<summary><b>Nursing home weight change</b> (1)</summary>

**Is this resident's sudden weight change real, fluid or a weighing error?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Reweigh tomorrow the same way / Check for fluid and call the clinician / Start a nutrition review
- *It depends on:* same scale and clothing, wheelchair weight taken off, swelling or diuretic change, food intake, reweigh result, staff who weighed
- *AI:* ■ acts. Today: early research
- *Guidance to check:* CMS: nursing home nutrition care
- <sub>`geriat-316`, draft</sub>

</details>

<details>
<summary><b>Opioid constipation</b> (2)</summary>

**Add a peripheral opioid blocker when laxatives fail for opioid constipation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Raise or combine laxatives / Enema or suppository for impaction / Naloxegol or naldemedine by mouth / Methylnaltrexone injection
- *It depends on:* laxatives tried, days since last stool, signs of bowel obstruction or bowel wall tumor, stool impaction on exam, swallowing, life expectancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: opioid-induced constipation; FDA: methylnaltrexone label
- <sub>`geriat-071`, checked by an AI acting as a specialist</sub>

**Step up, hold or switch laxatives tonight given the days since the last bowel movement?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Step up the laxative / Suppository or enema / Hold and examine for blockage / Same and recheck tomorrow
- *It depends on:* days since last stool, stool type, belly swelling or vomiting, hard stool low down, opioid change, drinks enough
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: palliative care
- <sub>`geriat-287`, draft</sub>

</details>

<details>
<summary><b>Pain in serious illness</b> (19)</summary>

**Order an ECG before or during methadone for a patient with serious illness?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* ECG before the first dose / ECG after the dose settles / Skip with a recorded reason / Choose another opioid
- *It depends on:* past heart rhythm problem, other drugs that lengthen QT, low potassium, dose level, time left and goals, fainting
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Pain Society: methadone safety
- <sub>`geriat-286`, draft</sub>

**Is worsening pain on high opioid doses disease growth or opioid toxicity?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Switch opioid and lower dose / Image for progression / Raise the dose
- *It depends on:* twitching, pain spreading or to light touch, confusion, dose rise, kidney function, new exam findings
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: adult cancer pain
- <sub>`geriat-054`, checked by an AI acting as a specialist</sub>

**Add extra opioid safeguards when a patient with serious illness is at risk of misuse or diversion?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Usual checks with storage teaching and naloxone / Small supplies with pill counts and urine tests / Shared care with an addiction team
- *It depends on:* past alcohol or drug use, others in the home who use drugs, mental illness, prescription record, life expectancy, safe storage
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* NCCN: adult cancer pain
- *Documents:* [Recommendations for Preventing Medication Diversion and Misuse in Hospice Care: A Modified…](https://doi.org/10.1016/j.jpainsymman.2021.06.004) (2021)
- <sub>`geriat-261`, draft</sub>

**Add an anti-inflammatory drug or a steroid for bone metastasis pain while awaiting radiation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Anti-inflammatory drug with stomach protection / Short dexamethasone course / Raise the opioid only / Brace or surgical review for fracture risk
- *It depends on:* kidney function, ulcer or bleeding risk, low platelets, diabetes or infection, cord compression signs, fracture risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASTRO: palliative radiation for bone metastases; NCCN: adult cancer pain
- *Documents:* [External Beam Radiation Therapy for Palliation of Symptomatic Bone Metastases: An ASTRO…](https://doi.org/10.1016/j.prro.2024.04.018) (2024)
- <sub>`geriat-204`, checked by an AI acting as a specialist</sub>

**Give naloxone to a drowsy patient on opioids who has serious illness?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hold opioid and watch closely / Small stepwise naloxone doses / Comfort care when death is expected
- *It depends on:* breathing rate, oxygen level, arousal, timing of last dose, expected dying, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: adult cancer pain; FDA: naloxone label
- <sub>`geriat-057`, checked by an AI acting as a specialist</sub>

**How to control a cancer pain crisis tonight?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat intravenous opioid doses with close checks / Patient-controlled pump / Add ketamine or a steroid with specialist help / Urgent imaging with pain relief running
- *It depends on:* opioid tolerance, leg weakness or bladder change, new fracture or bowel perforation, breathing rate and alertness, kidney function, goals of care
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: adult cancer pain
- <sub>`geriat-205`, checked by an AI acting as a specialist</sub>

**Switch to methadone when cancer pain stays severe on another opioid?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Methadone with specialist help / Another opioid / Add a nerve pain drug
- *It depends on:* QT interval, interacting drugs, nerve pain, life expectancy, daily monitoring, team experience
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: methadone label; NCCN: adult cancer pain
- <sub>`geriat-056`, checked by an AI acting as a specialist</sub>

**Which drug to add for nerve pain from cancer when an opioid is not enough?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Duloxetine / Gabapentin or pregabalin / Short steroid course for tumor pressure / Tricyclic drug
- *It depends on:* kidney and liver function, sedation or falls, depression, heart rhythm, tumor pressing on a nerve, interacting drugs such as tamoxifen
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: adult cancer pain
- <sub>`geriat-206`, checked by an AI acting as a specialist</sub>

**Which first opioid for moderate to severe cancer pain?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Low-dose morphine / Oxycodone or hydromorphone / Buprenorphine / Non-opioid drugs or radiation first
- *It depends on:* kidney function, swallowing and constipation, frailty or lung disease, interacting drugs, past opioid use or addiction, pain type
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: opioids for cancer pain; NCCN: adult cancer pain
- *Documents:* [Use of Opioids for Adults With Pain From Cancer or Cancer Treatment: ASCO Guideline](https://doi.org/10.1200/jco.22.02198) (2023)
- <sub>`geriat-207`, checked by an AI acting as a specialist</sub>

**Which opioid for cancer pain when the liver is failing?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Low-dose hydromorphone at longer gaps / Fentanyl / Limited acetaminophen first / Nerve block or radiation to spare opioids
- *It depends on:* confusion from liver disease, kidney function, bilirubin and clotting, constipation, opioid use so far, ascites or low weight
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: adult cancer pain; AASLD: palliative care in advanced liver disease
- *Documents:* [AASLD Practice Guidance: Palliative care and symptom-based management in decompensated…](https://doi.org/10.1002/hep.32378) (2022)
- <sub>`geriat-208`, checked by an AI acting as a specialist</sub>

**Which opioid for strong pain when kidney function is poor?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fentanyl when already opioid tolerant / Buprenorphine / Low-dose hydromorphone with watch / Methadone with specialist help
- *It depends on:* eGFR, dialysis, prior opioid use, swallowing, confusion or twitching, liver function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: opioids for cancer pain; NCCN: adult cancer pain
- *Documents:* [Use of Opioids for Adults With Pain From Cancer or Cancer Treatment: ASCO Guideline](https://doi.org/10.1200/jco.22.02198) (2023)
- <sub>`geriat-055`, checked by an AI acting as a specialist</sub>

**Which opioid plan for cancer pain in someone with opioid use disorder?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Buprenorphine in split doses / Keep methadone and add a short-acting opioid / Another opioid with small supplies and frequent visits
- *It depends on:* current methadone or buprenorphine treatment, recent use, life expectancy, home safety, naloxone in the home, addiction team access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: opioids for cancer pain
- *Documents:* [Use of Opioids for Adults With Pain From Cancer or Cancer Treatment: ASCO Guideline](https://doi.org/10.1200/jco.22.02198) (2023)
- <sub>`geriat-209`, checked by an AI acting as a specialist</sub>

**Offer palliative radiation when a patient may have only weeks to live?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* One short treatment soon / Drugs or a nerve block without radiation / Urgent treatment only for bleeding or spinal cord pressure
- *It depends on:* function score, expected weeks left, time radiation takes to help, symptom to relieve, pain control on drugs, travel burden
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASTRO: palliative radiation for bone metastases
- <sub>`geriat-263`, draft</sub>

**How large should the starting dose be when switching from one opioid to another?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Reduce well below the calculated dose / Use the calculated dose / Switch in steps
- *It depends on:* current daily dose, reason for switch, pain control, kidney and liver function, age, route
- *AI:* ● recommends. Today: early research
- *Guidance to check:* MASCC/ASCO/AAHPM: opioid conversion in cancer; NCCN: adult cancer pain
- *Documents:* [Opioid conversion in adults with cancer: MASCC-ASCO-AAHPM-HPNA-NICSO guideline](https://doi.org/10.1007/s00520-025-09286-z) (2025)
- <sub>`geriat-058`, checked by an AI acting as a specialist</sub>

**Patch, drops under the tongue or an under-skin pump when a patient can't swallow opioids?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Concentrated liquid under the tongue / Patch when tolerant and pain is stable / Under-skin or intravenous infusion / Injected doses as needed
- *It depends on:* current daily opioid dose, stable or changing pain, days left, fever or very thin body, kidney function, nurse support at home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* MASCC/ASCO/AAHPM: opioid conversion in cancer
- *Documents:* [Opioid conversion in adults with cancer: MASCC-ASCO-AAHPM-HPNA-NICSO guideline](https://doi.org/10.1007/s00520-025-09286-z) (2025)
- <sub>`geriat-210`, checked by an AI acting as a specialist</sub>

**Start an opioid as needed or on a schedule for new cancer pain?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* As-needed low dose with early review / Low scheduled dose plus as-needed doses / Scheduled non-opioid drug with as-needed opioid
- *It depends on:* opioid use so far, constant or on-and-off pain, frailty and kidney function, sleep apnea or sedatives, able to ask for doses, early review possible
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: opioids for cancer pain
- *Documents:* [Use of Opioids for Adults With Pain From Cancer or Cancer Treatment: ASCO Guideline](https://doi.org/10.1200/jco.22.02198) (2023)
- <sub>`geriat-211`, checked by an AI acting as a specialist</sub>

**How soon to give another dose when cancer pain is no better after the last one?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat now / Wait for the usual peak time / Raise the next dose / Call the prescriber
- *It depends on:* drug and route, minutes since the dose, pain score, sleepiness and breathing rate, kidney function, doses in the last day
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: adult cancer pain; ASCO: opioids for cancer pain
- <sub>`geriat-285`, draft</sub>

**Which change when cancer pain breaks through several times a day?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Raise the scheduled dose / Raise the breakthrough dose / Dose before the trigger / Image and treat the cause
- *It depends on:* doses used in a day, pain between flares, trigger such as movement, pain before the next dose, sedation, new fracture or cord signs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: opioids for cancer pain; NCCN: adult cancer pain
- *Documents:* [Use of Opioids for Adults With Pain From Cancer or Cancer Treatment: ASCO Guideline](https://doi.org/10.1200/jco.22.02198) (2023)
- <sub>`geriat-212`, checked by an AI acting as a specialist</sub>

**Which step when opioids go missing from a hospice patient's home?**

- *When:* Monitor · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Smaller supply in a lock box with counts / Change to a pump or patch / Move to an inpatient unit / Report and involve social work
- *It depends on:* pain still controlled, who has access, addiction or overdose risk in the home, amount missing, patient at risk of harm, state reporting rules
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: hospice drug control and disposal; State or provincial law: controlled drugs
- *Documents:* [Recommendations for Preventing Medication Diversion and Misuse in Hospice Care: A Modified…](https://doi.org/10.1016/j.jpainsymman.2021.06.004) (2021)
- <sub>`geriat-213`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Palliative care referrals</b> (2)</summary>

**Which new palliative care referral should the hospital team see first today?**

- *When:* Risk and prognosis · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* See within hours / See today / Advise the ward by phone and see tomorrow / Hand to clinic or home team
- *It depends on:* death expected within days, symptom out of control, decision due today, discharge planned, family in conflict, referral age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* National Consensus Project: clinical practice guidelines for quality palliative care
- <sub>`geriat-276`, draft</sub>

**Who gets a palliative care visit when a computer alert lists more patients than the team can see?**

- *When:* Risk and prognosis · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Specialist visit / Coach the ward team to start the talk / Clinic follow-up / No action this stay
- *It depends on:* predicted risk of death, unplanned admissions, symptoms recorded, goals already documented, treating team agrees, new or known diagnosis
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* CAPC: palliative care triggers
- *Documents:* [Default Palliative Care Consultation for Seriously Ill Hospitalized Patients: A Pragmatic…](https://doi.org/10.1001/jama.2023.25092) (2024)
- <sub>`geriat-277`, draft</sub>

</details>

<details>
<summary><b>Paying for long-term care</b> (1)</summary>

**Which public program for an older adult who needs nursing home level care: PACE, home waiver or nursing home?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* All-inclusive program (PACE) / Medicaid home care waiver / Medicaid nursing home cover
- *It depends on:* state and local programs, level of need, income and savings, safe at home with help, willing to change doctors, waiting list
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: PACE; CMS: home and community-based services
- <sub>`geriat-268`, draft</sub>

</details>

<details>
<summary><b>Persistent pain in older adults</b> (1)</summary>

**Which pain drug for osteoarthritis in an older adult with kidney, stomach or heart risk?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Topical anti-inflammatory with exercise / Scheduled acetaminophen / Short oral anti-inflammatory course with stomach protection / Duloxetine or joint injection
- *It depends on:* eGFR, ulcer or bleeding history, anticoagulant use, heart failure or high blood pressure, falls and sedation risk, joints affected
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGS: alternatives to Beers Criteria drugs; ACR (rheumatology): osteoarthritis
- *Documents:* [American Geriatrics Society 2023 updated AGS Beers Criteria® for potentially inappropriate…](https://doi.org/10.1111/jgs.18372) (2023); [Alternative Treatments to Selected Medications in the 2023 American Geriatrics Society Beers…](https://doi.org/10.1111/jgs.19500) (2025)
- <sub>`geriat-214`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pressure injury</b> (9)</summary>

**Choose a high-grade foam or an air mattress for an older adult at risk of pressure injury?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* High-grade foam mattress / Air mattress or overlay / Alternating-air system / Standard bed with turning plan while waiting
- *It depends on:* movement in bed, current skin damage, weight, time in bed, moisture and heat, nursing cover and power at home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NPIAP: pressure injury prevention and treatment
- *Documents:* [Prevention and Treatment of Pressure Ulcers/Injuries: The International Guideline, Fourth…](https://www.guidelinecentral.com/insights/june-2025-npiap-pressureulcersinjuries-guideline-timeline/) (2025)
- <sub>`geriat-215`, checked by an AI acting as a specialist</sub>

**Test for bone infection under a deep pressure injury that will not heal?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Bone biopsy with culture / MRI / Improve pressure relief and nutrition first
- *It depends on:* exposed bone, wound duration, inflammation markers, pressure relief, plan for flap surgery, goals
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NPIAP: pressure injury prevention and treatment
- *Documents:* [Executive Summary: State-of-the-Art Review: Evaluation and Management of Pelvic Osteomyelitis…](https://doi.org/10.1093/cid/ciae397) (2024)
- <sub>`geriat-059`, checked by an AI acting as a specialist</sub>

**Treat a new pressure wound near death as unavoidable, or look for neglect?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Record as unavoidable and give comfort care / Review the care plan and equipment / Report suspected neglect
- *It depends on:* expected days to live, care records of turning and skin checks, other injuries, blood flow, caregiver account, facility pattern
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* NPIAP: unavoidable pressure injury; State or provincial law: adult protective services
- <sub>`geriat-216`, checked by an AI acting as a specialist</sub>

**Add heel lifts and a preventive foam dressing for an inpatient at high risk of pressure injury?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Turning and skin care alone / Heel lifts plus foam dressing / Heel lifts, dressing and a pressure-relieving mattress
- *It depends on:* pressure risk score, hours on a stretcher or in surgery, movement in bed, low blood pressure, leg blood flow, skin redness now
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* NPIAP: pressure injury prevention and treatment
- *Documents:* [Prevention and Treatment of Pressure Ulcers/Injuries: The International Guideline, Fourth…](https://www.guidelinecentral.com/insights/june-2025-npiap-pressureulcersinjuries-guideline-timeline/) (2025)
- <sub>`geriat-262`, draft</sub>

**Add a high-protein supplement for a pressure wound that is slow to heal?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* High-protein supplement / Supplement with added arginine and zinc / Food-based plan with a dietitian / Eating for comfort only
- *It depends on:* current intake and weight, malnutrition screen, wound depth, eGFR, swallowing, life expectancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NPIAP: pressure injury prevention and treatment
- *Documents:* [Nutrition strategies for pressure injury management: Implementing the 2019 International…](https://doi.org/10.1002/ncp.10762) (2022)
- <sub>`geriat-217`, checked by an AI acting as a specialist</sub>

**Debride and try to heal a pressure injury, or aim for comfort near the end of life?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Healing plan with debridement / Comfort dressing and odor control / Debride only for infection
- *It depends on:* life expectancy, infection, odor and pain, nutrition, blood flow, patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NPIAP: pressure injury prevention and treatment
- <sub>`geriat-060`, checked by an AI acting as a specialist</sub>

**Leave a dry black heel scab alone or remove it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep it dry and lift the heel off the bed / Test leg blood flow before any removal / Remove it now for infection
- *It depends on:* scab dry and stuck or soft and draining, redness or pus, foot pulses, diabetes, fever, walking and goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NPIAP: pressure injury prevention and treatment
- <sub>`geriat-218`, checked by an AI acting as a specialist</sub>

**Start vacuum therapy on a deep, clean pressure wound?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Vacuum therapy / Moist absorbent dressing / Remove dead tissue first / Refer for flap surgery
- *It depends on:* dead tissue left, bone infection, bleeding risk or blood thinner, seal near the anus, healing on dressings, plan for flap surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NPIAP: pressure injury prevention and treatment; WOCN: pressure injury
- <sub>`geriat-219`, checked by an AI acting as a specialist</sub>

**Turn a bedbound adult every two hours, or less often at night on a good mattress?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep the two-hour schedule / Longer gaps with skin checks / Small tilts between full turns / Turn for comfort only near death
- *It depends on:* skin redness after lying, mattress type, ability to shift alone, pain and sleep, poor blood flow or low blood pressure, goals of care
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NPIAP: pressure injury prevention and treatment
- *Documents:* [Repositioning for Pressure Injury Prevention (International Guideline, Fourth Edition)](https://internationalguideline.com/repositioning) (2025)
- <sub>`geriat-220`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Psychosis in later life</b> (3)</summary>

**What to check first when an older adult begins to see things that are not there?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Same-day search for delirium and drug causes / Eye exam and reassurance / Refer for Lewy body dementia evaluation
- *It depends on:* insight that images are not real, eye disease, new drugs or alcohol, attention and alertness, slowness or tremor, fever
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: vision rehabilitation; APA: delirium prevention and treatment
- *Documents:* [The American Psychiatric Association Practice Guideline for the Prevention and Treatment of…](https://doi.org/10.1176/appi.ajp.25182013) (2025)
- <sub>`geriat-221`, checked by an AI acting as a specialist</sub>

**Are new beliefs of theft or an unfaithful spouse illness, or true?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Check the facts and screen for abuse / Memory and mood evaluation / Refer to geriatric psychiatry now
- *It depends on:* proof that it is happening, memory test, low mood, hearing loss, past psychiatric illness, risk to the accused person
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Canadian Coalition for Seniors' Mental Health: behavioral symptoms of dementia
- *Documents:* [The Canadian Coalition for Seniors' Mental Health Canadian Clinical Practice Guidelines for…](https://doi.org/10.5770/cgj.28.820) (2025)
- <sub>`geriat-222`, checked by an AI acting as a specialist</sub>

**Start an antipsychotic for late-life paranoia when tests show no dementia or delirium?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Low-dose antipsychotic with early review / Hearing, social and psychological support first / Refer before any drug
- *It depends on:* distress and danger, stroke and heart risk, Parkinson signs, QT interval, hearing loss and isolation, willingness to take tablets
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APA: schizophrenia; AGS: Beers Criteria
- *Documents:* [American Geriatrics Society 2023 updated AGS Beers Criteria® for potentially inappropriate…](https://doi.org/10.1111/jgs.18372) (2023)
- <sub>`geriat-223`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Seizures near life's end</b> (3)</summary>

**Which rescue plan for a seizure at home in a hospice patient?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Midazolam by nose or inside the cheek / Rectal or nasal diazepam / Nurse visit with an injected drug / Ambulance to hospital
- *It depends on:* seizure length, caregiver able to give a spray or rectal drug, breathing, known brain tumor, nurse travel time, wish to avoid hospital
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: midazolam nasal spray label
- <sub>`geriat-224`, checked by an AI acting as a specialist</sub>

**Which way to prevent seizures when a dying patient can no longer swallow pills?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Levetiracetam under the skin or by vein / Regular benzodiazepine under the tongue or skin / Rescue drug only / Phenobarbital by injection
- *It depends on:* last seizure, brain tumor, which drug is taken, days left, place of care, sedation accepted
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`geriat-225`, checked by an AI acting as a specialist</sub>

**Stop, taper or inject dexamethasone when a dying brain tumor patient cannot swallow?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and treat symptoms as they come / Taper over days / Continue once daily under the skin or by vein
- *It depends on:* days left, headache or vomiting when dose falls, weeks on steroid, seizures, restlessness or high sugar, patient and family goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`geriat-226`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Self-neglect and hoarding</b> (2)</summary>

**Which urgent step when an older adult's home has no heat, a gas risk or starving animals?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Call emergency services now / Same-day visit with protective services and utility company / Move to a relative or shelter tonight, animals to animal welfare
- *It depends on:* indoor temperature, gas smell or fire risk, confusion or weakness, children or others inside, door refusal, weather tonight
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* State or provincial law: adult protective services
- <sub>`geriat-227`, checked by an AI acting as a specialist</sub>

**Report, support or move a person living in squalor who refuses help?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Report to adult protective services / Regular visits with cleaning and meals / Short stay elsewhere during clean-up / Seek a court order
- *It depends on:* capacity for this choice, fire or infection danger, food and medicines, others in the home, state reporting duty, past wishes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* State or provincial law: adult protective services
- <sub>`geriat-228`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Serious illness planning</b> (8)</summary>

**Give a time range or best and worst cases when a patient asks how long is left?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Ask what they want to know first / Time range in days, weeks or months / Best, worst and most likely cases / Talk about function and not time
- *It depends on:* how much the patient wants to know, certainty of the outlook, function trend, decisions or events waiting, who should be present, language and culture
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: patient-clinician communication
- *Documents:* [Patient-Clinician Communication: ASCO Guideline Update](https://doi.org/10.1200/jco-26-00118) (2026)
- <sub>`geriat-229`, checked by an AI acting as a specialist</sub>

**Refer to specialist palliative care, or manage symptoms and goals in the current team?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Specialist referral now / Primary team with palliative skills / Refer at a set trigger
- *It depends on:* symptom burden, conflict over goals, prognosis, caregiver distress, illness type, clinic access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: palliative care; ATS/AAHPM: early palliative care in serious lung disease
- *Documents:* [Palliative Care for Patients With Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco.24.00542) (2024); [Palliative Care Early in the Care Continuum among Patients with Serious Respiratory Illness:…](https://doi.org/10.1164/rccm.202207-1262st) (2022)
- <sub>`geriat-062`, checked by an AI acting as a specialist</sub>

**Start a serious illness conversation now with this patient?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Talk this visit / Schedule a planned visit with family / Revisit after a trigger event
- *It depends on:* life expectancy estimate, function decline, recent admissions, illness type, patient readiness, upcoming treatment
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* NCP: quality palliative care; ASCO: palliative care
- <sub>`geriat-061`, checked by an AI acting as a specialist</sub>

**Complete a portable medical order form now, or only an advance directive?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Portable orders now with an advance directive / Advance directive and named agent only / Planned talk before any form
- *It depends on:* chance of dying within one to two years, frailty, treatment wishes clear and stable, capacity or legal agent, care facility, state or provincial form
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* National POLST: portable medical orders
- <sub>`geriat-230`, checked by an AI acting as a specialist</sub>

**Follow an old directive when the patient now asks for something different?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Follow the present wish of a capable patient / Treat now and review soon / Follow the directive with the surrogate / Ethics consultation
- *It depends on:* capacity for this choice, wording of the directive, steady or changing request, delirium or fear, surrogate's view, urgency
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* State or provincial law: advance directives and surrogates
- <sub>`geriat-231`, checked by an AI acting as a specialist</sub>

**Recommend against CPR for someone with advanced illness?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* No CPR with other treatment / Full treatment / Comfort-focused treatment only
- *It depends on:* likely outcome of CPR, current illness, frailty, known wishes, capacity, family understanding
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AHA: resuscitation ethics; NCP: quality palliative care
- *Documents:* [Part 3: Ethics: 2025 American Heart Association Guidelines for Cardiopulmonary Resuscitation…](https://doi.org/10.1161/cir.0000000000001371) (2025)
- <sub>`geriat-063`, checked by an AI acting as a specialist</sub>

**Which step makes sure portable medical orders reach the ambulance crew and hospital?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Send with the patient and call ahead / Upload to registry and chart / Confirm with the patient or agent that the form is current / Replace and void the old form
- *It depends on:* form signed and valid, where the original is kept, state registry, upcoming transfer, earlier form still in the chart, who the agent is
- *AI:* ● recommends. Today: early research
- *Guidance to check:* National POLST: form use and transfer
- <sub>`geriat-293`, draft</sub>

**Is it time to review this resident's portable medical orders?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Review this week / Review at the next care meeting / Leave as written
- *It depends on:* last review date, recent hospital stay, change in function, new agent, patient's words lately, moved to a new facility
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* National POLST: form review
- <sub>`geriat-294`, draft</sub>

</details>

<details>
<summary><b>Skin tears, dryness and itch</b> (4)</summary>

**Which cause to look for first when an older adult itches all over without a clear rash?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Moisturizer trial plus drug review / Blood count, kidney, liver and thyroid tests / Skin scraping for scabies / Skin biopsy for hidden blistering disease
- *It depends on:* dry skin, new drugs such as opioids or diuretics, itching contacts, night sweats or weight loss, kidney or liver disease, months of itch
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`geriat-232`, checked by an AI acting as a specialist</sub>

**Treat broken buttock skin as moisture damage, a pressure injury or a yeast rash?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Barrier cream and leakage control / Pressure relief and wound staging / Pressure relief plus moisture control / Antifungal cream
- *It depends on:* over bone or in the fold, edge shape and depth, urine or stool leakage, satellite spots, hours in one position, skin tone changes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NPIAP: pressure injury prevention and treatment
- <sub>`geriat-233`, checked by an AI acting as a specialist</sub>

**Lay the skin flap back, or only cover it, for a skin tear in an older adult?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lay the flap back under a non-stick dressing / Cover the raw area without moving the flap / Refer for surgical or wound clinic care
- *It depends on:* flap color and size, bleeding, time since injury, leg swelling and blood flow, blood thinner or steroid use, dirt or infection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Wounds Canada: skin tears
- <sub>`geriat-234`, checked by an AI acting as a specialist</sub>

**Which treatment next for an older adult's itch that lasts despite moisturizer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid, cooling or numbing cream for local itch / Non-sedating antihistamine for hives / Low-dose gabapentin for nerve or kidney itch / Light therapy
- *It depends on:* local or whole body itch, hives, nerve or kidney cause, eGFR, falls and sedation, ability to apply creams
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGS: alternatives to Beers Criteria drugs
- *Documents:* [Alternative Treatments to Selected Medications in the 2023 American Geriatrics Society Beers…](https://doi.org/10.1111/jgs.19500) (2025)
- <sub>`geriat-235`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Sleep trouble in older adults</b> (3)</summary>

**Give a sleeping drug tonight to a restless care home resident who cannot sleep?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Check for illness, pain and toilet needs, no drug / Quiet activity and recheck in an hour / One dose of a lower-risk sleep drug
- *It depends on:* new confusion, pain, full bladder or bowel, breathing disease, falls, opioids or sedatives already given
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGS: Beers Criteria; CMS: psychotropic drugs in nursing homes
- *Documents:* [American Geriatrics Society 2023 updated AGS Beers Criteria® for potentially inappropriate…](https://doi.org/10.1111/jgs.18372) (2023)
- <sub>`geriat-236`, checked by an AI acting as a specialist</sub>

**Suggest melatonin to an older adult who asks for something to sleep?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Behavioral sleep therapy without tablets / Short trial of melatonin with a quality seal / Short trial of doxepin, ramelteon or an orexin blocker
- *It depends on:* length of sleep trouble, antihistamine sleep aids in use, falls and memory, sleep apnea signs, alcohol, access to sleep therapy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGS: Beers Criteria alternatives
- *Documents:* [Alternative Treatments to Selected Medications in the 2023 American Geriatrics Society Beers…](https://doi.org/10.1111/jgs.19500) (2025)
- <sub>`geriat-237`, checked by an AI acting as a specialist</sub>

**Which plan for a person with dementia who is awake and walking all night?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Daytime light, activity and shorter naps / Treat a cause or move drug times / Add an orexin blocker / Night caregiver or overnight program
- *It depends on:* pain or need to urinate, time the dementia drug is taken, daytime naps and light, snoring or restless legs, falls, caregiver sleep
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASM: circadian rhythm sleep disorders; FDA: suvorexant label
- *Documents:* [Clinical Practice Guideline for the Treatment of Intrinsic Circadian Rhythm Sleep-Wake…](https://doi.org/10.5664/jcsm.5100) (2015)
- <sub>`geriat-238`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Stopping devices and life support</b> (3)</summary>

**How to stop repeated defibrillator shocks tonight in a dying patient at home?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Tape a magnet over the device and call the device team / Urgent home visit to reprogram / Transfer for reprogramming
- *It depends on:* agreement to stop shocks, device response to a magnet, pacemaker dependence, device team or company on call, distress, awake or not
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HRS: implanted heart devices near the end of life; AHA: palliative care in critical heart illness
- *Documents:* [Palliative and End-of-Life Care During Critical Cardiovascular Illness: A Scientific Statement…](https://doi.org/10.1161/cir.0000000000001334) (2025); [Palliative Care and Advanced Cardiovascular Disease in Adults: Not Just End-of-Life Care: A…](https://doi.org/10.1161/cir.0000000000001323) (2025)
- <sub>`geriat-239`, checked by an AI acting as a specialist</sub>

**Turn off a pacemaker when a patient near the end of life asks for it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Explain and leave it on / Turn it off with comfort drugs ready / Lower the rate or let the battery run down / Ethics consultation
- *It depends on:* full dependence on pacing, expected effect on symptoms, capacity, reason for the request, conscience of staff, comfort drugs ready
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* HRS: implanted heart devices near the end of life
- *Documents:* [Palliative Care and Advanced Cardiovascular Disease in Adults: Not Just End-of-Life Care: A…](https://doi.org/10.1161/cir.0000000000001323) (2025)
- <sub>`geriat-240`, checked by an AI acting as a specialist</sub>

**Sedate before mask ventilation is removed in motor neuron disease, or as distress appears?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Deep sedation before removal / Small opioid and sedative doses then adjust / Step down pressure slowly with drugs
- *It depends on:* hours a day on the mask, breathing time without it, awake and capable, current opioid and sedative use, place of care, patient's wish to be asleep
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAN: amyotrophic lateral sclerosis care
- <sub>`geriat-241`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Substance use in later life</b> (3)</summary>

**Advise an older adult who drinks most days to stop fully or cut down?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Cut to well below the general limit / Stop fully with a supervised plan / Treat as alcohol use disorder
- *It depends on:* drinks per day, falls or memory trouble, sedatives or blood thinner, liver disease, past withdrawal, reasons for drinking
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Canadian Coalition for Seniors' Mental Health: alcohol use disorder in older adults
- *Documents:* [Canadian Guidelines on Alcohol Use Disorder Among Older Adults](https://doi.org/10.5770/cgj.23.425) (2020)
- <sub>`geriat-242`, checked by an AI acting as a specialist</sub>

**Which drug for opioid use disorder in an older adult?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Buprenorphine / Methadone through a clinic / Slow-release morphine where permitted / Naltrexone after full withdrawal
- *It depends on:* QT interval, lung disease or sleep apnea, falls, chronic pain, kidney and liver function, clinic travel or care home rules
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Canadian Coalition for Seniors' Mental Health: opioid use disorder in older adults
- *Documents:* [Canadian Guidelines on Opioid Use Disorder Among Older Adults](https://doi.org/10.5770/cgj.23.420) (2020)
- <sub>`geriat-243`, checked by an AI acting as a specialist</sub>

**Continue, reduce or stop cannabis an older adult takes for pain or sleep?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop with a replacement plan / Lower the strength and avoid smoking / Continue with a set review date
- *It depends on:* falls and confusion, heart disease, driving, product strength and route, sedatives or warfarin, real benefit seen
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Canadian Coalition for Seniors' Mental Health: cannabis use disorder in older adults
- *Documents:* [Canadian Guidelines on Cannabis Use Disorder Among Older Adults](https://doi.org/10.5770/cgj.23.424) (2020)
- <sub>`geriat-244`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Suicide risk in later life</b> (3)</summary>

**Move guns out of the home of a bereaved older man with illness and low mood?**

- *When:* Prevent and screen · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Store guns outside the home / Lock guns with ammunition elsewhere / Same-day psychiatric evaluation / Ask for a court removal order
- *It depends on:* suicide thoughts or plan, recent loss or diagnosis, drinking, living alone, trusted person to hold guns, local transfer law
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* VA/DoD: suicide risk
- *Documents:* [Clinical Practice Guideline for Assessment and Management of Patients at Risk for Suicide:…](https://www.healthquality.va.gov/guidelines/MH/srb/VADoD-CPG-Suicide-Risk-Provider-Summary-2024_Final_508.pdf) (2024)
- <sub>`geriat-245`, checked by an AI acting as a specialist</sub>

**Is a care home resident who stops eating ill, depressed or choosing to die?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Medical, mouth and drug check now / Urgent mental health evaluation / Respect a capable refusal with comfort care
- *It depends on:* mouth pain or swallowing trouble, new drugs, mood and recent loss, capacity, infection or delirium, written wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* PALTmed: acute change of condition; State or provincial law: refusal of treatment
- <sub>`geriat-246`, checked by an AI acting as a specialist</sub>

**Is an ill older adult's wish for death a crisis, depression or a settled view?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Same-day suicide risk assessment / Treat depression and symptoms, then revisit / Goals talk with palliative care
- *It depends on:* plan or access to means, low mood and hopelessness, pain or breathlessness, feeling a burden, capacity, how long the wish has held
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* VA/DoD: suicide risk; NCP: quality palliative care
- *Documents:* [Clinical Practice Guideline for Assessment and Management of Patients at Risk for Suicide:…](https://www.healthquality.va.gov/guidelines/MH/srb/VADoD-CPG-Suicide-Risk-Provider-Summary-2024_Final_508.pdf) (2024)
- <sub>`geriat-247`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Unsteady gait</b> (2)</summary>

**Send an older adult who can't walk straight since today to the emergency department?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency department now / Same-day clinic exam / Stop a new drug and recheck tomorrow
- *It depends on:* time last well, arm or face weakness, double vision or slurred speech, new headache or recent head knock, blood thinner use, fever or new drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: acute ischemic stroke; SAEM: acute dizziness and vertigo
- <sub>`geriat-248`, checked by an AI acting as a specialist</sub>

**Which first test for a slowly worsening unsteady walk of unknown cause in an older adult?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Vitamin B12 and nerve tests / Neck or back spine MRI / Brain MRI / Therapy trial with recheck before scans
- *It depends on:* numb feet, stiff legs or brisk reflexes, small shuffling steps, bladder or memory change, neck or back pain, joint pain and vision
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: ataxia imaging appropriateness
- *Documents:* [ACR Appropriateness Criteria® Dizziness and Ataxia: 2023 Update](https://doi.org/10.1016/j.jacr.2024.02.018) (2024)
- <sub>`geriat-249`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Urinary incontinence</b> (6)</summary>

**Look for heart, sleep or sugar causes before a bladder drug for night-time urination?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Move fluids and the diuretic earlier and raise the legs / Sleep apnea test / Heart, kidney and glucose tests / Bladder drug trial
- *It depends on:* night urine volume, ankle swelling, snoring, evening diuretic, alcohol or fluid, glucose, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGS: alternatives to Beers Criteria drugs
- *Documents:* [Alternative Treatments to Selected Medications in the 2023 American Geriatrics Society Beers…](https://doi.org/10.1111/jgs.19500) (2025)
- <sub>`geriat-250`, checked by an AI acting as a specialist</sub>

**Scan the bladder for leftover urine before treating an older adult's leakage?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Bladder scan before any drug / Start toileting and pelvic floor training, scan before a drug / Refer to urology
- *It depends on:* weak stream or straining, prostate disease or prolapse, diabetes or spinal disease, anticholinergic or opioid use, constipation, past retention
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/SUFU: idiopathic overactive bladder
- *Documents:* [The AUA/SUFU Guideline on the Diagnosis and Treatment of Idiopathic Overactive Bladder](https://doi.org/10.1097/ju.0000000000003985) (2024)
- <sub>`geriat-251`, checked by an AI acting as a specialist</sub>

**Fix reversible causes first, or start bladder treatment, for new leakage in an older adult?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Fix the reversible cause and recheck / Start bladder training alongside / Urgent review for new nerve signs or retention
- *It depends on:* recent drug changes, delirium, full rectum, burning or fever, trouble reaching the toilet, high sugar or fluid intake
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CUA: overactive bladder; AUA/SUFU: idiopathic overactive bladder
- <sub>`geriat-252`, checked by an AI acting as a specialist</sub>

**Give vaginal estrogen to an older woman with urgency or leakage and vaginal dryness?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaginal estrogen with pelvic floor training / Pelvic floor training alone / Vaginal moisturizer / Beta-3 agonist
- *It depends on:* dryness or pain, past breast cancer and its drugs, unexplained bleeding, ability to apply it, prolapse, main type of leakage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/SUFU/AUGS: genitourinary syndrome of menopause; AGS: alternatives to Beers Criteria drugs
- *Documents:* [Alternative Treatments to Selected Medications in the 2023 American Geriatrics Society Beers…](https://doi.org/10.1111/jgs.19500) (2025)
- <sub>`geriat-253`, checked by an AI acting as a specialist</sub>

**Which treatment for urge incontinence in an older adult with memory problems?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Timed toileting / Beta-3 agonist / Pads and skin care without a drug / Nerve stimulation or botulinum toxin
- *It depends on:* cognition, anticholinergic or cholinesterase inhibitor use, blood pressure, retention, ability to use toilet, caregiver help
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/SUFU: idiopathic overactive bladder; AGS: Beers Criteria
- *Documents:* [American Geriatrics Society 2023 updated AGS Beers Criteria® for potentially inappropriate…](https://doi.org/10.1111/jgs.18372) (2023); [Alternative Treatments to Selected Medications in the 2023 American Geriatrics Society Beers…](https://doi.org/10.1111/jgs.19500) (2025)
- <sub>`geriat-064`, checked by an AI acting as a specialist</sub>

**Use prompted toilet trips or pads as the main plan for a nursing home resident who leaks?**

- *When:* Dose and deliver · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Prompted toilet trips after a short trial / Pads with scheduled changes and skin care / Trips by day and pads by night
- *It depends on:* response to a trial of prompts, ability to stand or transfer, awareness of need, skin damage, night staffing, resident preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: nursing home requirements
- <sub>`geriat-254`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Voluntarily stopping eating and drinking</b> (1)</summary>

**Support a patient who plans to stop eating and drinking to hasten death?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Treat suffering and revisit the plan / Hospice support with symptom drugs ready / Ethics or psychiatric review / Transfer to a willing team
- *It depends on:* capacity and steady wish, untreated depression or pain, prognosis, caregiver support, plan for thirst and delirium, facility policy
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* American Nurses Association: nutrition and hydration at the end of life
- <sub>`geriat-178`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Weight loss in older adults</b> (2)</summary>

**Advise a high-calorie drink, or richer food and shared meals, for an older adult losing weight?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Richer food, lifted diet limits and mealtime help / Supplement drink between meals / Dietitian plan with both / Comfort eating without weight goals
- *It depends on:* cause of the loss, usual intake, help at mealtimes, diet limits that could be lifted, diabetes or kidney disease, goals of care
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGS: Choosing Wisely; Choosing Wisely Canada: geriatrics
- *Documents:* [Choosing Wisely: 10 Things Physicians and Patients Should Question](https://healthinaging.org/choosing-wisely); [Geriatrics](https://choosingwiselycanada.org/geriatrics/) (2025)
- <sub>`geriat-255`, checked by an AI acting as a specialist</sub>

**Keep searching for a cause of weight loss, or stop, in a very frail older adult?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Only tests that would change comfort or care / Full search / Stop tests and plan comfort care
- *It depends on:* results so far, function trend, fitness for treatment if cancer is found, distress from tests, known wishes, family view
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* NCP: quality palliative care
- <sub>`geriat-256`, checked by an AI acting as a specialist</sub>

</details>

## Documents behind this page

161 of 314 decisions name a document. When one of these changes, the decisions that use it need another look.

<details>
<summary>See all 82 documents</summary>

| Document | From | Decisions | How far AI read it |
| :--- | :--- | ---: | :--- |
| [American Geriatrics Society 2023 updated AGS Beers Criteria® for potentially inappropriate medication use in older adults](https://doi.org/10.1111/jgs.18372) (2023) | AGS | 20 | AI opened the full text |
| [World guidelines for falls prevention and management for older adults: a global initiative](https://doi.org/10.1093/ageing/afac205) (2022) | World Falls Guidelines group | 11 | AI opened the full text |
| [Alternative Treatments to Selected Medications in the 2023 American Geriatrics Society Beers Criteria®](https://doi.org/10.1111/jgs.19500) (2025) | AGS | 10 | AI opened the full text |
| [20 things: A Choosing Wisely Guide (post-acute and long-term care)](https://paltmed.org/sites/default/files/2025-09/Choosing%20Wisely.pdf) (2025) | PALTmed | 9 | AI opened the full text |
| [Alzheimer's Association clinical practice guideline for the Diagnostic Evaluation, Testing, Counseling, and Disclosure of Suspected Alzheimer's Disease and Related Disorders (DETeCD-ADRD): Executive summary of recommendations for primary care](https://doi.org/10.1002/alz.14333) (2025) | Alzheimer's Association | 9 | AI opened the full text |
| [The American Psychiatric Association Practice Guideline for the Prevention and Treatment of Delirium](https://doi.org/10.1176/appi.ajp.25182013) (2025) | APA | 9 | AI saw it only in search results |
| [The Canadian Coalition for Seniors' Mental Health Canadian Clinical Practice Guidelines for Assessing and Managing Behavioural and Psychological Symptoms of Dementia (BPSD)](https://doi.org/10.5770/cgj.28.820) (2025) | Canadian Coalition for Seniors' Mental Health | 9 | AI opened the full text |
| [Management of Dyspnea in Advanced Cancer: ASCO Guideline](https://doi.org/10.1200/jco.20.03465) (2021) | ASCO | 5 | AI read the summary |
| [Use of Opioids for Adults With Pain From Cancer or Cancer Treatment: ASCO Guideline](https://doi.org/10.1200/jco.22.02198) (2023) | ASCO | 5 | AI read the summary |
| [Choosing Wisely: 10 Things Physicians and Patients Should Question](https://healthinaging.org/choosing-wisely) | AGS | 4 | AI saw it only in search results |
| [Management of Hip Fractures in Older Adults](https://guidelinecentral.com/guideline/9553) (2021) | AAOS | 4 | AI saw it only in search results |
| [Recommendations of the 5th Canadian Consensus Conference on the diagnosis and treatment of dementia](https://doi.org/10.1002/alz.12105) (2020) | Canadian Consensus Conference on Dementia | 4 | AI read the summary |
| [42 CFR 483.45 Pharmacy services](https://www.law.cornell.edu/cfr/text/42/483.45) | CMS | 3 | AI saw it only in search results |
| [Development of Minimum Criteria for the Initiation of Antibiotics in Residents of Long-Term-Care Facilities: Results of a Consensus Conference](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/87DC87D48F553C9C0C4201EF5C944267/S019594170005949Xa.pdf/development-of-minimum-criteria-for-the-initiation-of-antibiotics-in-residents-of-long-termcare-facilities-results-of-a-consensus-conference.pdf) (2001) | Consensus conference (Loeb and others) | 3 | AI saw it only in search results |
| [Society of Critical Care Medicine Clinical Practice Guidelines on Adult End-of-Life Care in the ICU](https://doi.org/10.1097/ccm.0000000000006856) (2025) | SCCM | 3 | AI saw it only in search results |
| [Toolkit 3. Minimum Criteria for Common Infections Toolkit](https://www.ahrq.gov/nhguide/toolkits/determine-whether-to-treat/toolkit3-minimum-criteria.html) | AHRQ | 3 | AI saw it only in search results |
| [AAHPM Position Statements](https://aahpm.org/about/position-statements) | AAHPM | 2 | AI saw it only in search results |
| [AASLD Practice Guidance: Palliative care and symptom-based management in decompensated cirrhosis](https://doi.org/10.1002/hep.32378) (2022) | AASLD | 2 | AI opened the full text |
| [Canadian Stroke Best Practice Recommendations: Vascular cognitive impairment, 7th edition practice guidelines update, 2024](https://doi.org/10.1002/alz.14324) (2025) | Canadian Stroke Best Practices | 2 | AI opened the full text |
| [Clinical Practice Guideline for Assessment and Management of Patients at Risk for Suicide: Provider Summary](https://www.healthquality.va.gov/guidelines/MH/srb/VADoD-CPG-Suicide-Risk-Provider-Summary-2024_Final_508.pdf) (2024) | VA/DoD | 2 | AI opened the full text |
| [Executive Summary: Topical Management of Malignant Cutaneous Wounds: Canadian Best Practice Recommendations for Health Care Professionals Developed by Nurses Specialized in Wound, Ostomy and Continence Canada (in collaboration with the Canadian Palliative Care Nursing Association)](https://doi.org/10.1097/won.0000000000001142) (2024) | NSWOCC | 2 | AI saw it only in search results |
| [Geriatrics](https://choosingwiselycanada.org/geriatrics/) (2025) | Choosing Wisely Canada and Canadian Geriatrics Society | 2 | AI saw it only in search results |
| [Guidance for Pediatric End-of-Life Care](https://doi.org/10.1542/peds.2022-057011) (2022) | AAP | 2 | AI read the summary |
| [Identification and management of sarcopenia in patients with multimorbidity: An EFIM critically appraised and adapted guideline](https://doi.org/10.1016/j.ejim.2026.107121) (2026) | European Federation of Internal Medicine | 2 | AI read the summary |
| [Operative and non-operative management of people with hip fracture: A modified-Delphi study to develop an international consensus](https://doi.org/10.1016/j.injury.2026.113620) (2026) | International Delphi panel | 2 | AI read the summary |
| [Opioid conversion in adults with cancer: MASCC-ASCO-AAHPM-HPNA-NICSO guideline](https://doi.org/10.1007/s00520-025-09286-z) (2025) | MASCC/ASCO/AAHPM/HPNA/NICSO | 2 | AI read the summary |
| [Palliative Care and Advanced Cardiovascular Disease in Adults: Not Just End-of-Life Care: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000001323) (2025) | AHA | 2 | AI read the summary |
| [Palliative Pharmacotherapy for Cardiovascular Disease: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/hcq.0000000000000131) (2024) | AHA | 2 | AI read the summary |
| [Palliative and End-of-Life Care During Critical Cardiovascular Illness: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000001334) (2025) | AHA | 2 | AI opened the full text |
| [Part 3: Ethics: 2025 American Heart Association Guidelines for Cardiopulmonary Resuscitation and Emergency Cardiovascular Care](https://doi.org/10.1161/cir.0000000000001371) (2025) | AHA | 2 | AI read the summary |
| [Patient-Clinician Communication: ASCO Guideline Update](https://doi.org/10.1200/jco-26-00118) (2026) | ASCO | 2 | AI read the summary |
| [Prevention and Treatment of Pressure Ulcers/Injuries: The International Guideline, Fourth Edition](https://www.guidelinecentral.com/insights/june-2025-npiap-pressureulcersinjuries-guideline-timeline/) (2025) | NPIAP/EPUAP/PPPIA | 2 | AI saw it only in search results |
| [Recommendations for Preventing Medication Diversion and Misuse in Hospice Care: A Modified Delphi Study](https://doi.org/10.1016/j.jpainsymman.2021.06.004) (2021) | Hospice expert panel | 2 | AI read the summary |
| [The Management of Major Depressive Disorder: Synopsis of the 2022 U.S. Department of Veterans Affairs and U.S. Department of Defense Clinical Practice Guideline](https://doi.org/10.7326/m22-1603) (2022) | VA/DoD | 2 | AI read the summary |
| [The recommendations of a consensus panel for the screening, diagnosis, and treatment of neurogenic orthostatic hypotension and associated supine hypertension](https://doi.org/10.1007/s00415-016-8375-x) (2017) | American Autonomic Society and National Parkinson Foundation panel | 2 | AI opened the full text |
| [13. Older Adults: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S311/173026/13-Older-Adults-Standards-of-Care-in-Diabetes-2027) (2027) | ADA | 1 | AI saw it only in search results |
| [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1161/cir.0000000000001193) (2024) | ACC/AHA/ACCP/HRS | 1 | AI opened the full text |
| [2027 American Society of Anesthesiologists Practice Advisory for Preoperative Assessment and Optimization](https://doi.org/10.1097/aln.0000000000006371) (2027) | ASA | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Dizziness and Ataxia: 2023 Update](https://doi.org/10.1016/j.jacr.2024.02.018) (2024) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Head Trauma: 2021 Update](https://doi.org/10.1016/j.jacr.2021.01.006) (2021) | ACR | 1 | AI read the summary |
| [Can We Make More Accurate Prognoses During Last Days of Life?](https://doi.org/10.1089/jpm.2023.0675) (2024) | Journal of Palliative Medicine authors | 1 | AI read the summary |
| [Canadian Clinical Guidelines on Social Isolation and Loneliness in Older Adults](https://doi.org/10.5770/cgj.27.772) (2024) | Canadian Coalition for Seniors' Mental Health | 1 | AI opened the full text |
| [Canadian Guidelines on Alcohol Use Disorder Among Older Adults](https://doi.org/10.5770/cgj.23.425) (2020) | Canadian Coalition for Seniors' Mental Health | 1 | AI read the summary |
| [Canadian Guidelines on Benzodiazepine Receptor Agonist Use Disorder Among Older Adults Title](https://doi.org/10.5770/cgj.23.419) (2020) | Canadian Coalition for Seniors' Mental Health | 1 | AI read the summary |
| [Canadian Guidelines on Cannabis Use Disorder Among Older Adults](https://doi.org/10.5770/cgj.23.424) (2020) | Canadian Coalition for Seniors' Mental Health | 1 | AI read the summary |
| [Canadian Guidelines on Opioid Use Disorder Among Older Adults](https://doi.org/10.5770/cgj.23.420) (2020) | Canadian Coalition for Seniors' Mental Health | 1 | AI read the summary |
| [Cancer Cachexia: ASCO Guideline Rapid Recommendation Update](https://doi.org/10.1200/jco.23.01280) (2023) | ASCO | 1 | AI read the summary |
| [Cannabis and Cannabinoids in Adults With Cancer: ASCO Guideline](https://doi.org/10.1200/jco.23.02596) (2024) | ASCO | 1 | AI read the summary |
| [Cataract in the Adult Eye Preferred Practice Pattern](https://doi.org/10.1016/j.ophtha.2021.10.006) (2022) | AAO | 1 | AI saw it only in search results |
| [Clinical Policy: Critical Issues in the Management of Adult Patients Presenting to the Emergency Department With Mild Traumatic Brain Injury: Approved by ACEP Board of Directors, February 1, 2023 Clinical Policy Endorsed by the Emergency Nurses Association (April 5, 2023)](https://doi.org/10.1016/j.annemergmed.2023.01.014) (2023) | ACEP | 1 | AI read the summary |
| [Clinical Practice Guideline for the Treatment of Intrinsic Circadian Rhythm Sleep-Wake Disorders: Advanced Sleep-Wake Phase Disorder (ASWPD), Delayed Sleep-Wake Phase Disorder (DSWPD), Non-24-Hour Sleep-Wake Rhythm Disorder (N24SWD), and Irregular Sleep-Wake Rhythm Disorder (ISWRD). An Update for 2015: An American Academy of Sleep Medicine Clinical Practice Guideline](https://doi.org/10.5664/jcsm.5100) (2015) | AASM | 1 | AI read the summary |
| [Clinical Practice Guideline: Age-Related Hearing Loss](https://doi.org/10.1002/ohn.750) (2024) | AAO-HNS | 1 | AI read the summary |
| [Default Palliative Care Consultation for Seriously Ill Hospitalized Patients: A Pragmatic Cluster Randomized Trial](https://doi.org/10.1001/jama.2023.25092) (2024) | JAMA trial | 1 | AI read the summary |
| [Deprescribing antipsychotics for behavioural and psychological symptoms of dementia and insomnia: Evidence-based clinical practice guideline](https://pmc.ncbi.nlm.nih.gov/articles/PMC5962971/) (2018) | Deprescribing guideline team, Canadian Family Physician | 1 | AI read the summary |
| [Deprescribing benzodiazepine receptor agonists: Evidence-based clinical practice guideline](https://pmc.ncbi.nlm.nih.gov/articles/PMC5951648/) (2018) | Deprescribing guideline team, Canadian Family Physician | 1 | AI read the summary |
| [Ethical Aspects of Artificially Administered Nutrition and Hydration: An ASPEN Position Paper](https://doi.org/10.1002/ncp.10633) (2021) | ASPEN | 1 | AI read the summary |
| [Ethical Implementation of Organ Donation Following Medical Assistance in Dying: Recommendations of the Ethics Committee of the Transplantation Society](https://doi.org/10.1097/tp.0000000000005812) (2026) | The Transplantation Society | 1 | AI read the summary |
| [Executive Summary: State-of-the-Art Review: Evaluation and Management of Pelvic Osteomyelitis in Stage IV Pressure Injuries: A Multidisciplinary Collaborative Approach](https://doi.org/10.1093/cid/ciae397) (2024) | Clinical Infectious Diseases authors | 1 | AI read the summary |
| [External Beam Radiation Therapy for Palliation of Symptomatic Bone Metastases: An ASTRO Clinical Practice Guideline](https://doi.org/10.1016/j.prro.2024.04.018) (2024) | ASTRO | 1 | AI read the summary |
| [FDA Approves First Non-Antipsychotic Drug to Treat Agitation Associated with Dementia](https://fda.gov/news-events/press-announcements/fda-approves-first-non-antipsychotic-drug-treat-agitation-associated-dementia) (2026) | FDA | 1 | AI saw it only in search results |
| [GRADE-Based Clinical Practice Guidelines for Emergency Department Delirium Risk Stratification, Screening, and Brain Imaging in Older Patients With Suspected Delirium](https://doi.org/10.1111/acem.70167) (2026) | Geriatric Emergency Department Guidelines group | 1 | AI read the summary |
| [Informed Consent in Decision-Making in Pediatric Practice](https://doi.org/10.1542/peds.2016-1485) (2016) | AAP | 1 | AI read the summary |
| [Interventions to Prevent Falls in Community-Dwelling Older Adults: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2024.8481) (2024) | USPSTF | 1 | AI read the summary |
| [MASCC multidisciplinary evidence-based recommendations for the management of malignant bowel obstruction in advanced cancer](https://doi.org/10.1007/s00520-022-06889-8) (2022) | MASCC | 1 | AI read the summary |
| [Management of Fatigue in Adult Survivors of Cancer: ASCO-Society for Integrative Oncology Guideline Update](https://doi.org/10.1200/jco.24.00541) (2024) | ASCO/SIO | 1 | AI read the summary |
| [Medicare Benefit Policy Manual transmittal R12589BP](https://www.cms.gov/files/document/r12589bp.pdf) (2024) | CMS | 1 | AI saw it only in search results |
| [Medicare Benefit Policy Manual transmittal R13664BP](https://www.cms.gov/files/document/r13664bp.pdf) | CMS | 1 | AI saw it only in search results |
| [Medicare and Medicaid Programs; Revisions to Requirements for Discharge Planning for Hospitals](https://www.federalregister.gov/documents/2019/09/30/2019-20732/medicare-and-medicaid-programs-revisions-to-requirements-for-discharge-planning-for-hospitals) (2019) | CMS | 1 | AI saw it only in search results |
| [Nottingham Hip Fracture Score: longitudinal and multi-assessment](https://doi.org/10.1093/bja/aes187) (2012) | British Journal of Anaesthesia authors | 1 | AI read the summary |
| [Nutrition strategies for pressure injury management: Implementing the 2019 International Clinical Practice Guideline](https://doi.org/10.1002/ncp.10762) (2022) | Nutrition in Clinical Practice authors | 1 | AI read the summary |
| [Palliative Care Early in the Care Continuum among Patients with Serious Respiratory Illness: An Official ATS/AAHPM/HPNA/SWHPN Policy Statement](https://doi.org/10.1164/rccm.202207-1262st) (2022) | ATS/AAHPM/HPNA/SWHPN | 1 | AI read the summary |
| [Palliative Care for Patients With Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco.24.00542) (2024) | ASCO | 1 | AI read the summary |
| [Palliative Sedation](https://aahpm.org/advocacy/where-we-stand/palliative-sedation/) (2014) | AAHPM | 1 | AI saw it only in search results |
| [Physical Therapy Management of Older Adults With Hip Fracture](https://doi.org/10.2519/jospt.2021.0301) (2021) | APTA | 1 | AI read the summary |
| [Physical and Occupational Therapist Evaluations for Fall Prevention in the Emergency Department: A Geriatric ED Guidelines 2.0 Systematic Review](https://doi.org/10.1111/acem.70201) (2026) | Geriatric ED Guidelines 2.0 | 1 | AI opened the full text |
| [Repositioning for Pressure Injury Prevention (International Guideline, Fourth Edition)](https://internationalguideline.com/repositioning) (2025) | NPIAP, EPUAP and PPPIA | 1 | AI saw it only in search results |
| [Salivary Gland Hypofunction and/or Xerostomia Induced by Nonsurgical Cancer Therapies: ISOO/MASCC/ASCO Guideline](https://doi.org/10.1200/jco.21.01208) (2021) | ISOO/MASCC/ASCO | 1 | AI read the summary |
| [Screening for Cognitive Impairment in Older Adults: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2020.0435) (2020) | USPSTF | 1 | AI read the summary |
| [Screening for Intimate Partner Violence and Caregiver Abuse of Older or Vulnerable Adults: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2025.9009) (2025) | USPSTF | 1 | AI read the summary |
| [The AUA/SUFU Guideline on the Diagnosis and Treatment of Idiopathic Overactive Bladder](https://doi.org/10.1097/ju.0000000000003985) (2024) | AUA/SUFU | 1 | AI read the summary |
| [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the Management of Fecal Incontinence](https://www.guidelinecentral.com/guideline/9290/) (2023) | ASCRS | 1 | AI saw it only in search results |
| [Update on medical management of acute hip fracture](https://www.ccjm.org/content/ccjom/88/4/237.full.pdf) (2021) | Cleveland Clinic Journal of Medicine authors | 1 | AI saw it only in search results |

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Offer a nerve block or implanted spinal pump when cancer pain defies opioids? ([Anesthesia and pain](anesthesia-and-pain.md))
- Turn off defibrillator shocks near the end of life? ([Cardiology](cardiology.md))
- Discharge home with services, or to a rehabilitation or nursing facility? ([Medication safety and care transitions](medication-safety-and-care-transitions.md))
- Choose dialysis or conservative care without dialysis in a frail older adult? ([Nephrology](nephrology.md))
- Does a monitoring MRI show swelling or microbleeds that require pausing an anti-amyloid antibody? ([Neurology and stroke](neurology-and-stroke.md))
- Order Alzheimer biomarkers in mild cognitive impairment, and which kind first? ([Neurology and stroke](neurology-and-stroke.md))
- Repeat drainage or place a tunneled drain for cancer fluid in the belly? ([Oncology](oncology.md))
- Reduce sulfonylurea or insulin in an older adult with a low A1c? ([Primary care and prevention](primary-care-and-prevention.md))
- Stop routine cancer screening in an older adult with limited life expectancy? ([Primary care and prevention](primary-care-and-prevention.md))
- Test hearing in an older adult who reports no hearing trouble? ([Primary care and prevention](primary-care-and-prevention.md))
- Give flu antivirals to every nursing home resident after two flu cases? ([Public health, travel and occupational medicine](public-health-travel-and-occupational-medicine.md))
