# Pediatrics and newborn care

[← Emergency medicine](emergency-medicine.md) · [All specialties](README.md) · [Geriatrics and palliative care →](geriatrics-and-palliative-care.md)

[Studies, code and data for this specialty](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/landscape/specialties/pediatrics-and-newborn-care.md)

**366 decisions across 120 clinical problems.** Open a problem to see its decisions, in order of care.

■ AI acts, a clinician checks samples: 2 · ● AI recommends, the clinician decides: 172 · ▲ AI informs, the clinician decides: 192

AI might help with 339 of these. The other 27 rest on human judgment.

> **Research only. No clinician has reviewed it. Never use it for patient care.** AI wrote it. Each decision says how far it has been checked.

<details>
<summary><b>Accidental tube removal</b> (1)</summary>

**Put the breathing tube back, or try CPAP, when a preterm baby's tube comes out by accident?**

- *When:* Dose and deliver · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Mask breaths and reinsert now / Try CPAP with a skilled person at the bedside / Call the airway team
- *It depends on:* breathing effort, oxygen need, heart rate, plans to remove it soon, days since last surgery, airway difficulty
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: Neonatal Resuscitation Program; Local policy
- <sub>`pediat-346`, draft</sub>

</details>

<details>
<summary><b>ADHD</b> (6)</summary>

**Order learning disorder testing when school results stay poor on ADHD medicine?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Request school testing now / Private neuropsychology testing / Adjust ADHD treatment and recheck next term
- *It depends on:* reading and math level, symptom control on ratings, hearing and vision, sleep, anxiety or depression, school's own testing offer
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SDBP: complex ADHD; AAP: ADHD
- *Documents:* [Society for Developmental and Behavioral Pediatrics Clinical Practice Guideline for the…](https://doi.org/10.1097/dbp.0000000000000770) (2020)
- <sub>`pediat-069`, checked by an AI acting as a specialist</sub>

**Start medicine or parent training first in a preschool child with ADHD?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Parent training first / Parent training plus a stimulant / Parent training plus guanfacine or another nonstimulant / Refer to a developmental specialist
- *It depends on:* age, severity, safety risk, response to parent training so far, sleep, tics or autism, weight, access to behavior therapy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: ADHD; SDBP: complex ADHD
- *Documents:* [Clinical Practice Guideline for the Diagnosis, Evaluation, and Treatment of…](https://doi.org/10.1542/peds.2019-2528) (2019); [Society for Developmental and Behavioral Pediatrics Clinical Practice Guideline for the…](https://doi.org/10.1097/dbp.0000000000000770) (2020)
- <sub>`pediat-001`, checked by an AI acting as a specialist</sub>

**Which form of stimulant should a school-age child with ADHD start?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Long-acting methylphenidate / Long-acting amphetamine / Short-acting doses to find the right level / Liquid, chewable or patch form
- *It depends on:* hours of the day needing cover, able to swallow capsules, weight and appetite, sleep onset, misuse or diversion at home, insurance cover and local supply
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: ADHD; FDA: ADHD drug labels
- *Documents:* [Clinical Practice Guideline for the Diagnosis, Evaluation, and Treatment of…](https://doi.org/10.1542/peds.2019-2528) (2019)
- <sub>`pediat-070`, checked by an AI acting as a specialist</sub>

**Add an afternoon dose, change product or add a second drug when a child's stimulant wears off early?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add a short-acting afternoon dose / Change to a longer-acting product / Add guanfacine or clonidine / Behavior plan for evenings without drug change
- *It depends on:* time benefit fades, homework and evening behavior, appetite and sleep, tics or anxiety, blood pressure and pulse, dose already reached
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: ADHD; FDA: ADHD drug labels
- *Documents:* [Clinical Practice Guideline for the Diagnosis, Evaluation, and Treatment of…](https://doi.org/10.1542/peds.2019-2528) (2019)
- <sub>`pediat-071`, checked by an AI acting as a specialist</sub>

**Change ADHD medicine when a child on a stimulant eats poorly or grows slowly?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add calories, keep dose and recheck growth / Adjust dose or timing, or plan a break / Switch stimulant type / Switch to a nonstimulant
- *It depends on:* growth trend, symptom control, dose timing, sleep, heart rate and blood pressure, mood
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: ADHD; FDA: ADHD drug labels
- *Documents:* [Clinical Practice Guideline for the Diagnosis, Evaluation, and Treatment of…](https://doi.org/10.1542/peds.2019-2528) (2019)
- <sub>`pediat-002`, checked by an AI acting as a specialist</sub>

**Try a period off ADHD medicine in a child who has done well for a year?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue and review at next visit / Planned trial off with teacher ratings / Lower the dose first
- *It depends on:* teacher and parent ratings, effect of missed doses, school year timing, driving age, growth, child's own wish
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: ADHD
- *Documents:* [Clinical Practice Guideline for the Diagnosis, Evaluation, and Treatment of…](https://doi.org/10.1542/peds.2019-2528) (2019)
- <sub>`pediat-072`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Anemia of prematurity</b> (4)</summary>

**Give erythropoietin or darbepoetin to a very preterm baby to avoid transfusions?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Iron alone / Iron plus darbepoetin or erythropoietin
- *It depends on:* gestation, birth weight, blood drawn so far, donor exposure, parents' views on transfusion, eye disease, iron status
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`pediat-073`, checked by an AI acting as a specialist</sub>

**Draw a very preterm baby's admission blood tests from the cord or from the baby?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Cord or placental blood / Baby's line or vein / Cord first, baby if sample fails
- *It depends on:* birth weight, cord clamping method, placental infection, tests needed, trained staff, cord blood banking plans
- *AI:* ■ acts. Today: early research
- *Guidance to check:* AAP: postnatal cord blood sampling
- *Documents:* [Postnatal Cord Blood Sampling: Clinical Report](https://doi.org/10.1542/peds.2025-071811) (2025)
- <sub>`pediat-074`, checked by an AI acting as a specialist</sub>

**Give platelets to a preterm baby with a low count but no bleeding?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch and recheck / Transfuse platelets / Matched platelets or immune globulin for mother's antibodies
- *It depends on:* platelet count and trend, gestation, brain bleed or recent bleeding, surgery or spinal tap planned, cause such as infection or mother's antibodies
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AABB/ICTMG: platelet transfusion
- *Documents:* [Platelet Transfusion: 2025 AABB and ICTMG International Clinical Practice Guidelines](https://doi.org/10.1001/jama.2025.7529) (2025)
- <sub>`pediat-075`, checked by an AI acting as a specialist</sub>

**Give red cells to a stable preterm baby at this hemoglobin?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No transfusion and recheck / Transfuse now / Reduce blood draws and check iron
- *It depends on:* hemoglobin, age in weeks, breathing support, oxygen need, pauses or poor growth, reticulocyte count, surgery planned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CPS: red cell transfusion in newborns
- <sub>`pediat-076`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Autism</b> (3)</summary>

**Order an EEG or brain MRI after a new autism diagnosis?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No EEG or scan / EEG with sleep / Brain MRI / Both with a neurology visit
- *It depends on:* staring or jerking spells, lost language or skills, abnormal neurologic exam, very large or small head, skin marks, need for sedation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: autism spectrum disorder
- *Documents:* [Identification, Evaluation, and Management of Children With Autism Spectrum Disorder](https://doi.org/10.1542/peds.2019-3447) (2020)
- <sub>`pediat-077`, checked by an AI acting as a specialist</sub>

**Diagnose autism in primary care now, or refer a child aged 18 to 72 months to a specialist?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Diagnose and start services / Specialist evaluation with services started / Start early intervention and recheck soon
- *It depends on:* caregiver concerns, observed social behavior, screening result, language level, hearing, other conditions
- *AI:* ● recommends. Today: authorized product, such as Canvas Dx
- *Guidance to check:* AAP: autism spectrum disorder
- *Documents:* [Identification, Evaluation, and Management of Children With Autism Spectrum Disorder](https://doi.org/10.1542/peds.2019-3447) (2020)
- *Also faced in:* [Psychiatry and addiction](psychiatry-and-addiction.md)
- <sub>`pediat-003`, checked by an AI acting as a specialist</sub>

**Which early therapy and how many hours a week for a young autistic child?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Play-based developmental behavioral program / Structured applied behavior analysis / Parent-coached program with speech and occupational therapy / Preschool-based services
- *It depends on:* age, language level, daily living skills, distressing or unsafe behavior, family time and goals, local services and insurance
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: autism spectrum disorder
- *Documents:* [Identification, Evaluation, and Management of Children With Autism Spectrum Disorder](https://doi.org/10.1542/peds.2019-3447) (2020)
- <sub>`pediat-078`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Baby exposed to infection</b> (8)</summary>

**Give immune globulin to a newborn whose mother has chickenpox around birth?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Varicella immune globulin now / General immune globulin when it can't be had / No product, watch and start acyclovir at first sign
- *It depends on:* days from rash to birth, gestation and birth weight, mother's immunity, days since contact, chickenpox or shingles, product supply
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: varicella zoster immune globulin; AAP: varicella-zoster virus infections
- *Documents:* [Updated recommendations for use of VariZIG--United States, 2013](https://pubmed.ncbi.nlm.nih.gov/23863705/) (2013)
- <sub>`pediat-079`, checked by an AI acting as a specialist</sub>

**Separate a newborn from a mother with suspected or proven lung tuberculosis?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Separate until not infectious, with expressed milk / Room together with mask and preventive drug for the baby / Stay together when infection is latent only
- *It depends on:* sputum result, days on treatment, drug resistance, mask use and adherence, baby's health, other sick people at home
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: tuberculosis; CDC: tuberculosis and pregnancy
- *Documents:* [Postpartum Tuberculosis: A Diagnostic and Therapeutic Challenge](https://doi.org/10.1155/2016/3793941) (2016)
- <sub>`pediat-080`, checked by an AI acting as a specialist</sub>

**Support breastfeeding when a mother with HIV on treatment wants to breastfeed?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Formula or donor milk / Supported breastfeeding with virus level checks and infant testing / Urgent specialist advice before deciding
- *It depends on:* mother's virus level through pregnancy, adherence and clinic contact, access to safe formula or donor milk, breast infection or cracked nipples, baby's preventive medicine, mother's informed wishes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* NIH: perinatal HIV infant feeding; AAP: infant feeding with HIV
- *Documents:* [Policy on Breastfeeding and HIV](https://health.ny.gov/diseases/aids/providers/testing/perinatal/breastfeeding_policy.htm); [What's New in the Guidelines (perinatal HIV guidelines, June 25, 2026)](https://clinicalinfo.hiv.gov/en/node/9453) (2026)
- <sub>`pediat-081`, checked by an AI acting as a specialist</sub>

**Look for tuberculosis caught in the womb before giving a newborn one preventive drug?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Chest X-ray, spinal tap and stomach samples first / Full tests plus treatment for disease now / Chest X-ray only when mother's disease is treated
- *It depends on:* mother's untreated or widespread disease, placenta exam, breathing or feeding trouble, liver and spleen size, chest X-ray, HIV exposure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: tuberculosis; CDC: tuberculosis and pregnancy
- *Documents:* [Postpartum Tuberculosis: A Diagnostic and Therapeutic Challenge](https://doi.org/10.1155/2016/3793941) (2016)
- <sub>`pediat-082`, checked by an AI acting as a specialist</sub>

**Test a baby exposed to hepatitis C at 2 to 6 months, or wait for an antibody test?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Virus test at 2 to 6 months / Virus test now if first seen at 7 to 17 months / Antibody test from 18 months
- *It depends on:* age now, mother's virus level in pregnancy, mother's HIV status, earlier test result, chance of return, liver signs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: hepatitis C testing of perinatally exposed children; AAP: perinatal hepatitis C
- *Documents:* [CDC Recommendations for Hepatitis C Testing Among Perinatally Exposed Infants and Children -…](https://www.cdc.gov/mmwr/volumes/72/rr/rr7204a1.htm) (2023)
- <sub>`pediat-083`, checked by an AI acting as a specialist</sub>

**Start valganciclovir in a newborn with signs of congenital cytomegalovirus disease?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Six months of valganciclovir / IV ganciclovir first, then by mouth / No drug, with hearing, eye and development checks
- *It depends on:* age in weeks, organs affected, hearing test, neutrophil count, gestation and kidney function, feeding by mouth
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: congenital cytomegalovirus infection
- *Documents:* [Care of the Infant With Congenital Cytomegalovirus Infection: Clinical Report](https://doi.org/10.1542/peds.2026-078595) (2026)
- <sub>`pediat-084`, checked by an AI acting as a specialist</sub>

**Treat a well newborn for toxoplasmosis when the mother was infected in pregnancy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Start a year of combined treatment / Repeat antibodies until the mother's fade, without drugs / Start now and stop if infection is ruled out
- *It depends on:* when the mother was infected, fluid test before birth, baby's own antibodies, eye exam, head imaging, spinal fluid
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: congenital toxoplasmosis
- <sub>`pediat-085`, checked by an AI acting as a specialist</sub>

**Which preventive HIV medicines for a newborn whose mother has HIV?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Zidovudine alone for a short course / Three-drug presumptive treatment / Two or three drugs with specialist advice while tests run
- *It depends on:* mother's virus level near birth, mother's treatment and adherence, HIV first found in labor or after birth, gestation, breastfeeding plan, drug resistance
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: perinatal HIV; AAP: HIV-exposed infants
- *Documents:* [What's New in the Guidelines (perinatal HIV guidelines, June 25, 2026)](https://clinicalinfo.hiv.gov/en/node/9453) (2026)
- *Also faced in:* [Infectious disease](infectious-disease.md)
- <sub>`pediat-086`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Blood sampling in tiny babies</b> (1)</summary>

**Draw this preterm baby's blood now, or group it with the next round of care?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Draw now / Group with next care / Cancel the test / Use a tiny-volume or skin sensor method
- *It depends on:* reason for the test, whether the result changes care today, blood taken so far, hemoglobin, sleep and handling, line access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: blood loss in preterm infants; Choosing Wisely: newborn intensive care tests
- <sub>`pediat-343`, draft</sub>

</details>

<details>
<summary><b>Brief unexplained infant event</b> (4)</summary>

**Admit or send home a baby after a brief, resolved episode of color change or not breathing?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home after brief observation and teaching / Observe with monitoring and limited tests / Admit
- *It depends on:* age under 60 days, preterm birth, event length, resuscitation by a trained person, repeat events, worrying history or exam
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AAP: brief resolved unexplained events
- *Documents:* [Changes in the Management of Children With Brief Resolved Unexplained Events (BRUEs)](https://doi.org/10.1542/peds.2019-0375) (2019)
- <sub>`pediat-058`, checked by an AI acting as a specialist</sub>

**Look for abuse after a baby's brief unexplained event?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Head imaging, bone X-rays and child protection call / Social work talk and repeat exam before discharge / No abuse tests when the cause is clear
- *It depends on:* bruises or mouth bleeding, story that changes, repeat events with one caregiver, head growth, vomiting or drowsiness, siblings' injuries
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: brief resolved unexplained events; AAP: suspected child physical abuse
- *Documents:* [Changes in the Management of Children With Brief Resolved Unexplained Events (BRUEs)](https://doi.org/10.1542/peds.2019-0375) (2019); [The evaluation of suspected child physical abuse](https://doi.org/10.1542/peds.2015-0356) (2015)
- <sub>`pediat-087`, checked by an AI acting as a specialist</sub>

**Which tests for a baby whose brief unexplained event is higher risk?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Observation, oxygen monitoring and ECG / Add whooping cough or virus test and blood tests / Add EEG or swallow study when the story points there
- *It depends on:* age under 60 days, preterm birth, repeat events, family sudden death, link to feeds, cough illness contact or abnormal exam
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: brief resolved unexplained events
- *Documents:* [Changes in the Management of Children With Brief Resolved Unexplained Events (BRUEs)](https://doi.org/10.1542/peds.2019-0375) (2019)
- <sub>`pediat-088`, checked by an AI acting as a specialist</sub>

**Send a baby home on a breathing monitor after a brief unexplained event?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No monitor of any kind, with rescue breathing and safe sleep teaching / Medical monitor for a set time with review / Longer hospital monitoring first
- *It depends on:* preterm birth, breathing pauses seen in hospital, home oxygen, repeat events, family sudden death, parents' anxiety
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: brief resolved unexplained events; AAP: sleep-related infant deaths
- *Documents:* [Changes in the Management of Children With Brief Resolved Unexplained Events (BRUEs)](https://doi.org/10.1542/peds.2019-0375) (2019); [Sleep-Related Infant Deaths: Updated 2022 Recommendations for Reducing Infant Deaths in the…](https://doi.org/10.1542/peds.2022-057990) (2022)
- <sub>`pediat-089`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cerebral palsy</b> (3)</summary>

**Which tests to find a cause when a child with cerebral palsy had no clear birth injury?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Brain MRI alone / Brain MRI plus exome or genome test / MRI, gene test and treatable metabolic tests / No further tests
- *It depends on:* preterm birth, earlier MRI result, worsening or fluctuating signs, family history or parents related, seizures, sedation risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN/Child Neurology Society: cerebral palsy; AAP: cerebral palsy
- *Documents:* [Providing a Primary Care Medical Home for Children and Youth With Cerebral Palsy](https://doi.org/10.1542/peds.2022-060055) (2022); [Genetic Evaluation of the Child With Intellectual Disability or Global Developmental Delay:…](https://doi.org/10.1542/peds.2025-072219) (2025)
- <sub>`pediat-090`, checked by an AI acting as a specialist</sub>

**Tell parents their high-risk infant likely has cerebral palsy now, or wait for clearer signs?**

- *When:* Diagnose · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Tell parents and start therapy / Repeat exam in weeks and start therapy / Routine follow-up
- *It depends on:* preterm birth or brain injury, spontaneous movement pattern, scored neurologic exam, MRI, hand preference, age
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AACPDM: early detection of cerebral palsy
- *Documents:* [Providing a Primary Care Medical Home for Children and Youth With Cerebral Palsy](https://doi.org/10.1542/peds.2022-060055) (2022)
- *Also faced in:* [Rehabilitation medicine](rehabilitation-medicine.md)
- <sub>`pediat-004`, checked by an AI acting as a specialist</sub>

**Place a feeding tube, or keep feeding by mouth, in a child with cerebral palsy who grows poorly?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Texture and calorie changes with therapy / Nose tube trial / Gastrostomy with safe tastes by mouth
- *It depends on:* weight trend on suitable chart, hours spent feeding, choking or chest infections, swallow study, family enjoyment of meals, anesthesia risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: cerebral palsy; AACPDM: feeding in cerebral palsy
- *Documents:* [Providing a Primary Care Medical Home for Children and Youth With Cerebral Palsy](https://doi.org/10.1542/peds.2022-060055) (2022)
- <sub>`pediat-091`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Child abuse</b> (8)</summary>

**Report medical neglect, or remove barriers first, when a sick child misses vital care?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Remove barriers with a written plan and date / Care team meeting with social work / Report to child protection now
- *It depends on:* harm so far or likely, benefit and burden of the treatment, family understood the plan, cost and transport, past offers of help, urgency
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: medical neglect
- *Documents:* [Recognizing and Responding to Medical Neglect: Clinical Report](https://doi.org/10.1542/peds.2026-079368) (2026)
- <sub>`pediat-092`, checked by an AI acting as a specialist</sub>

**Report this child's injury to child protection?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Report now / Urgent child abuse specialist review and report if concern stays / Document a fitting accidental cause without reporting
- *It depends on:* age and mobility, bruise site, history that fits or changes, delay in seeking care, earlier injuries, other children at home
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AAP: suspected child physical abuse
- *Documents:* [The evaluation of suspected child physical abuse](https://doi.org/10.1542/peds.2015-0356) (2015)
- <sub>`pediat-005`, checked by an AI acting as a specialist</sub>

**Call an eye doctor for a dilated exam in an infant with injuries that suggest abuse?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Dilated exam as soon as pupils can be dilated / Exam only if head scan or alertness is abnormal
- *It depends on:* bleeding or swelling on head scan, drowsiness or seizures, facial injury, age, pupils needed for nerve checks, hours since arrival
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: eye examination in child abuse
- *Documents:* [The Eye Examination in the Evaluation of Child Abuse](https://doi.org/10.1542/peds.2018-1411) (2018)
- *Also faced in:* [Ophthalmology](ophthalmology.md)
- <sub>`pediat-093`, checked by an AI acting as a specialist</sub>

**Examine and X-ray the brothers, sisters and housemates of an abused child?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Full exam of all plus skeletal survey in the youngest / Full exam only / Exam only when signs are reported
- *It depends on:* age under 2 years, twin, shared home or caregiver, bruises on exam, able to talk, access under legal authority
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: suspected child physical abuse; ACR: suspected physical abuse in children
- *Documents:* [The evaluation of suspected child physical abuse](https://doi.org/10.1542/peds.2015-0356) (2015)
- <sub>`pediat-094`, checked by an AI acting as a specialist</sub>

**Order a skeletal survey and head imaging in a baby with an unexplained bruise?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Skeletal survey plus bleeding tests / Skeletal survey, bleeding tests and head imaging / No imaging when a witnessed accident explains it
- *It depends on:* age, bruise site and number, development, medical cause, neurologic signs, witnessed event
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AAP: suspected child physical abuse; ACR: suspected physical abuse in children
- *Documents:* [Evaluation for Bleeding Disorders in Suspected Child Abuse](https://doi.org/10.1542/peds.2022-059276) (2022); [The evaluation of suspected child physical abuse](https://doi.org/10.1542/peds.2015-0356) (2015)
- <sub>`pediat-006`, checked by an AI acting as a specialist</sub>

**Order liver tests or belly CT in an abused child who has no belly signs?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Liver and pancreas blood tests / Belly CT with contrast / Serial exams only
- *It depends on:* liver enzyme result, bruises on belly, alertness masking pain, vomiting, falling blood count, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: suspected physical abuse in children; AAP: suspected child physical abuse
- *Documents:* [The evaluation of suspected child physical abuse](https://doi.org/10.1542/peds.2015-0356) (2015)
- <sub>`pediat-095`, checked by an AI acting as a specialist</sub>

**Repeat the skeletal survey after a first one is normal or unclear in suspected abuse?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat in about two weeks / Bone scan now / Targeted X-rays only / No repeat
- *It depends on:* age, doubtful areas on first films, other injuries found, strength of concern, days since injury, where the child is living
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: suspected physical abuse in children; AAP: suspected child physical abuse
- *Documents:* [The evaluation of suspected child physical abuse](https://doi.org/10.1542/peds.2015-0356) (2015); [Evaluating Young Children With Fractures for Child Abuse: Clinical Report](https://doi.org/10.1542/peds.2024-070074) (2025)
- <sub>`pediat-096`, checked by an AI acting as a specialist</sub>

**Keep a medically well child in hospital until home is judged safe?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep in hospital / Discharge to approved caregiver / Discharge home with safety plan
- *It depends on:* child protection plan, suspected person at home, siblings, test results pending, caregiver cooperation, legal authority
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: suspected child physical abuse
- *Documents:* [The evaluation of suspected child physical abuse](https://doi.org/10.1542/peds.2015-0356) (2015)
- <sub>`pediat-007`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Child belly pain and headaches</b> (3)</summary>

**Order brain MRI for a child with repeated headaches and a normal exam?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No scan and headache diary / Planned MRI / Same-day scan
- *It depends on:* waking or morning vomiting, worsening over weeks, balance or vision change, age, pattern typical of migraine, swollen optic nerve
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: headache in children
- <sub>`pediat-097`, checked by an AI acting as a specialist</sub>

**Order tests for a school-age child with months of belly pain and a normal exam?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No tests and treat as functional / Celiac, blood count and stool inflammation tests / Ultrasound / Specialist visit for endoscopy
- *It depends on:* weight loss or slowed growth, blood in stool or anemia, night waking, vomiting or fever, family bowel or celiac disease, pain site
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NASPGHAN: functional abdominal pain
- <sub>`pediat-098`, checked by an AI acting as a specialist</sub>

**Call repeated vomiting attacks in a child cyclic vomiting, or look for another cause?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat as cyclic vomiting / Urgent bowel X-ray study / Metabolic blood and urine tests in an attack / Brain MRI
- *It depends on:* green vomit, well between attacks, same timing each time, drowsiness or low sugar, headache or migraine family history, flank pain
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NASPGHAN: cyclic vomiting syndrome
- <sub>`pediat-099`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Child drug dosing</b> (4)</summary>

**Call the prescriber before giving a child's dose that looks far from the usual range?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Hold and call now / Reweigh the child and recalculate / Give after pharmacist confirms
- *It depends on:* weight and date measured, drug and route, usual range by reference, reason for the order, decimal or unit slip, urgency
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISMP: pediatric medication safety; Pediatric Pharmacy Association: weight-based dosing
- <sub>`pediat-361`, draft</sub>

**Dose a newborn by birth weight or by today's weight?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Keep birth weight for now / Use today's weight / Set a working weight and review date
- *It depends on:* age in days, weight change since birth, swelling, drug type, scale reliability, surgery or fluids
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISMP: pediatric medication safety; Pediatric Pharmacy Association: weight-based dosing
- <sub>`pediat-362`, draft</sub>

**Repeat a medicine a child vomited soon after taking it?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Repeat the full dose / Wait for the next dose / Call the pharmacist / Change the route
- *It depends on:* minutes since the dose, tablet or liquid seen, which drug, harm from a double dose, harm from a missed dose
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`pediat-363`, draft</sub>

**Which way to get a bad-tasting medicine into a child who spits it out?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Change flavor or technique / Switch form or drug / Teach pill swallowing / Give by tube or vein
- *It depends on:* age, drug and allowed mixing, need for every dose, texture or swallowing problems, other forms sold
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Pediatric Pharmacy Association: pediatric formulations; ISMP: pediatric medication safety
- <sub>`pediat-365`, draft</sub>

</details>

<details>
<summary><b>Child fits and spells</b> (4)</summary>

**Do a spinal tap or other tests after a young child's first seizure with fever?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No tests beyond finding the fever source / Observe for hours and re-examine / Spinal tap / Blood tests, EEG or brain imaging for complex features
- *It depends on:* age under 12 months, seizure length and whether one-sided or repeated, Hib and pneumococcal vaccines, antibiotics already taken, neck stiffness or drowsiness, back to normal now
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: febrile seizures
- <sub>`pediat-100`, checked by an AI acting as a specialist</sub>

**Order an EEG for a baby's jerks or a child's staring, or ask for a video first?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Home video and early recheck / Routine EEG / Same-day EEG and neurology
- *It depends on:* age, clusters on waking, lost skills, can be interrupted by touch, birth brain injury, sleep only
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAN/Child Neurology Society: infantile spasms
- <sub>`pediat-101`, checked by an AI acting as a specialist</sub>

**Order iron tests or an ECG for a toddler who holds the breath and passes out?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Reassure and teach / Iron tests / ECG / Iron tests plus ECG
- *It depends on:* clear trigger and crying, color change, spells during sleep or exercise, family sudden death, milk intake, stiffening length
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`pediat-102`, checked by an AI acting as a specialist</sub>

**Refer a teenager who fainted to cardiology, or reassure after an ECG?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reassure with fluid and salt advice / Exercise or home heart monitor / Cardiology before any sport
- *It depends on:* warning signs before fainting, during exercise, chest pain or palpitations, family sudden death, murmur, ECG findings
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/HRS: syncope
- *Documents:* [2017 ACC/AHA/HRS Guideline for the Evaluation and Management of Patients With Syncope:…](https://doi.org/10.1161/cir.0000000000000498) (2017)
- <sub>`pediat-103`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Child high blood pressure</b> (4)</summary>

**Send a child with very high blood pressure but few symptoms to emergency, or treat in clinic?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency department now / Same-day specialist call and tests / Repeat within days
- *It depends on:* repeat manual reading, headache or vision change, seizure or confusion, known kidney disease, new swelling or dark urine, drugs taken
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: high blood pressure in children
- *Documents:* [Clinical Practice Guideline for Screening and Management of High Blood Pressure in Children…](https://doi.org/10.1542/peds.2017-1904) (2017)
- <sub>`pediat-104`, checked by an AI acting as a specialist</sub>

**Confirm a child's high office blood pressure by 24-hour monitor or by more visits?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat by hand at later visits / 24-hour monitor / Start workup now
- *It depends on:* readings by cuff and visit, correct cuff size, percentile for age and height, obesity, kidney or heart disease, anxiety in clinic
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: high blood pressure in children
- *Documents:* [Clinical Practice Guideline for Screening and Management of High Blood Pressure in Children…](https://doi.org/10.1542/peds.2017-1904) (2017)
- <sub>`pediat-105`, checked by an AI acting as a specialist</sub>

**Which workup for a child with confirmed high blood pressure?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Basic blood and urine tests only / Add kidney ultrasound / Kidney artery imaging and hormone tests / Heart and aorta imaging
- *It depends on:* age under 6, weight and family history, stage, leg pulses, urine and kidney function, low potassium, medicines and stimulants
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: high blood pressure in children
- *Documents:* [Clinical Practice Guideline for Screening and Management of High Blood Pressure in Children…](https://doi.org/10.1542/peds.2017-1904) (2017)
- <sub>`pediat-106`, checked by an AI acting as a specialist</sub>

**Start a blood pressure drug, or lifestyle change first, in a child with confirmed high pressure?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Lifestyle change with a review date / Drug plus lifestyle change / Treat the cause first
- *It depends on:* stage, symptoms, thick heart muscle on echo, kidney disease or diabetes, months of lifestyle change, pregnancy possible
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: high blood pressure in children
- *Documents:* [Clinical Practice Guideline for Screening and Management of High Blood Pressure in Children…](https://doi.org/10.1542/peds.2017-1904) (2017)
- <sub>`pediat-107`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Child imaging without sedation</b> (1)</summary>

**Try feed-and-wrap or a quick scan before booking an infant's MRI with sedation?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Feed and wrap / Fast MRI or ultrasound / Book sedation / Wait for natural sleep
- *It depends on:* age and weight, scan length, urgency, question asked, breathing pauses, last feed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: MRI safety and pediatric sedation; AAP: monitoring of sedated children
- <sub>`pediat-374`, draft</sub>

</details>

<details>
<summary><b>Child leg pain and gait</b> (4)</summary>

**Reassure or test a child with leg pains at night?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Reassure with return advice / Blood count, inflammation tests and X-ray / Same-day referral
- *It depends on:* both legs or one spot, limp or morning stiffness, fever or weight loss, bruising or pallor, tender bone, wakes every night
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`pediat-108`, checked by an AI acting as a specialist</sub>

**Refer a child with in-toeing or flat feet, or reassure?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reassure without X-ray or inserts / Physical therapy or simple insert for pain / Orthopedic referral
- *It depends on:* age, pain, stiff or flexible foot, one side only, tripping that limits play, neurologic signs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP/POSNA Choosing Wisely: in-toeing and flat feet
- <sub>`pediat-109`, checked by an AI acting as a specialist</sub>

**Watch, X-ray or refer a young child with bow legs or knock knees?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Watch and re-measure / Standing leg X-ray plus vitamin D and phosphate tests / Orthopedic referral
- *It depends on:* age, one or both sides, getting worse, short stature, vitamin D intake, knee thrust on walking, weight
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`pediat-110`, checked by an AI acting as a specialist</sub>

**Watch, treat or investigate a child over three who still walks on tiptoe?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Watch and recheck / Stretching, brace or casts / Muscle enzyme and neurology referral / Orthopedic referral
- *It depends on:* ankle movement, always or sometimes, one or both sides, late walking or falls, muscle bulk and reflexes, autism features, family history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`pediat-184`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Child pressure injury</b> (1)</summary>

**Is this hospital child likely enough to get a pressure sore to change the bed or padding?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Standard turning / Special mattress and device padding / Wound nurse review today
- *It depends on:* movement, devices on skin, nutrition, blood flow and oxygen, swelling, hours in surgery
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* NPIAP: pressure injury prevention; Solutions for Patient Safety: pressure injury bundle
- <sub>`pediat-375`, draft</sub>

</details>

<details>
<summary><b>Child sexual abuse</b> (3)</summary>

**Reassure, refer or report when a young child shows sexual behavior but says nothing?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Advice and recheck / Specialist clinic or therapist referral / Report to child protection
- *It depends on:* age and stage, force or age gap between children, adult-like acts, distress, what was seen online, violence or change at home
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: sexual behaviors in children
- <sub>`pediat-111`, checked by an AI acting as a specialist</sub>

**Collect forensic samples and give HIV prevention after a child discloses sexual abuse?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Urgent specialist exam with samples and medicines / Scheduled specialist clinic exam / Infection tests alone
- *It depends on:* time since contact, type of contact, age and puberty, bleeding or injury, assailant risk, consent or assent
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: child sexual abuse; CDC: sexual assault and abuse of children
- <sub>`pediat-008`, checked by an AI acting as a specialist</sub>

**Report abuse when a young child tests positive for a sexually transmitted infection?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Confirm with a second test and report now / Report and refer to specialist clinic / Specialist review before reporting for germs spread without sex
- *It depends on:* which germ, age and possible spread at birth, test type and confirmation, symptoms, household infection, child's words
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: sexual assault and abuse of children; AAP: child sexual abuse
- <sub>`pediat-112`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Child with medical complexity</b> (5)</summary>

**Admit a child with complex needs who seems unlike their usual self, or look for a cause at home?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency assessment now / Same-day clinic with head-to-toe pain search / Home plan with a set check time
- *It depends on:* usual baseline, caregiver's worry, pain or crying, shunt, tubes and implants, breathing support change, seizures, constipation or urine infection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: children with medical complexity
- *Documents:* [Recognition and Management of Medical Complexity](https://doi.org/10.1542/peds.2016-3021) (2016)
- <sub>`pediat-113`, checked by an AI acting as a specialist</sub>

**Add reflux surgery when a child with brain impairment gets a feeding tube?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Gastrostomy alone / Gastrostomy plus reflux surgery / Tube into the small bowel
- *It depends on:* reflux or chest infections proven, response to acid drugs, trial of small bowel feeds, spine shape, anesthesia risk, life expectancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NASPGHAN: gastroesophageal reflux in children
- <sub>`pediat-114`, checked by an AI acting as a specialist</sub>

**Group several procedures under one anesthetic, or book them separately?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* One combined session / Most urgent first and the rest later / Separate visits without anesthesia
- *It depends on:* urgency of each, total anesthesia time, infection risk, surgeons' calendars, airway and heart risk, family burden
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: children with medical complexity; ASA: pediatric anesthesia
- <sub>`pediat-373`, draft</sub>

**Arrange more home nursing or care outside the home when parents can no longer cope?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* More home nursing and respite / Short planned stay / Alternative family home / Residential care
- *It depends on:* caregiver health and safety, nursing hours filled, child's wishes and comfort, other children, funding, family-type homes nearby
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: care options for children with medical complexity
- *Documents:* [Out-of-Home Placement for Children and Adolescents With Disabilities-Addendum: Care Options…](https://doi.org/10.1542/peds.2016-3216) (2016)
- <sub>`pediat-115`, checked by an AI acting as a specialist</sub>

**Who should lead care when a young person with medical complexity leaves pediatrics?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Family doctor leads with specialist support / Adult complex care clinic / Main adult specialist leads / Pediatric team stays until an adult team accepts
- *It depends on:* number of specialists, technology such as feeding tube or ventilator, decision-making ability and guardian, local adult services, insurance change at 18 to 26, stability now
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP/AAFP/ACP: transition to adult health care
- *Documents:* [Supporting the Health Care Transition From Adolescence to Adulthood in the Medical Home](https://doi.org/10.1542/peds.2018-2587) (2018)
- <sub>`pediat-333`, draft</sub>

</details>

<details>
<summary><b>Childhood asthma attack</b> (6)</summary>

**Admit a child whose asthma attack is only partly better after the first hour?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Further inhaled treatment and recheck / Admit to ward / Add IV magnesium and call intensive care
- *It depends on:* severity score, oxygen level, inhaled treatment need, past intensive care, steroid timing, home support
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* CPS: acute asthma exacerbation; NIH: asthma management
- <sub>`pediat-010`, checked by an AI acting as a specialist</sub>

**Refer a child with repeated asthma attacks to a specialist, or adjust care in the clinic?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Adjust treatment and teach in clinic / Specialist referral / Specialist referral plus home or school asthma program
- *It depends on:* past intensive care or ventilator, hospital stays and steroid courses in a year, reliever use, missed doses and technique, food allergy, smoke exposure or housing
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: asthma management; CPS: acute asthma exacerbation
- <sub>`pediat-318`, draft</sub>

**Give an oral steroid to a preschool child wheezing with a cold?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bronchodilator and recheck, no steroid / Oral steroid / Short inhaled steroid course at first sign of a cold
- *It depends on:* severity and oxygen level, need for admission, earlier wheeze without colds, eczema or allergy, steroid courses this year, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CPS: acute asthma exacerbation; NIH: asthma management
- *Documents:* [2020 Focused Updates to the Asthma Management Guidelines: A Report from the National Asthma…](https://doi.org/10.1016/j.jaci.2020.10.003) (2020)
- <sub>`pediat-116`, checked by an AI acting as a specialist</sub>

**Give dexamethasone or several days of prednisone for a child's asthma attack?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* One or two doses of dexamethasone / Prednisone for three to five days / Steroid by vein if vomiting or critical
- *It depends on:* severity, ward or intensive care, vomiting, likelihood of finishing the course, recent steroid courses, diabetes or chickenpox exposure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CPS: acute asthma exacerbation; AARC/PALISI: pediatric critical asthma
- *Documents:* [AARC and PALISI Clinical Practice Guideline: Pediatric Critical Asthma](https://doi.org/10.1089/respcare.12897) (2025)
- <sub>`pediat-117`, checked by an AI acting as a specialist</sub>

**Which reliever plan for a teenager with mild asthma after an attack?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* As-needed steroid-formoterol / As-needed steroid with albuterol / Daily steroid plus as-needed albuterol
- *It depends on:* attacks this year, daily medicine taken or not, symptom days, age, insurance cover, wish for one inhaler
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: as-needed inhaled steroids in asthma; NIH: asthma management
- *Documents:* [As-needed inhaled corticosteroids in asthma: an official American Thoracic Society Clinical…](https://doi.org/10.1093/ajrccm/aamag577) (2027)
- <sub>`pediat-118`, checked by an AI acting as a specialist</sub>

**Start or step up daily asthma medicine before a child goes home after an attack?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Restart current medicine and fix technique / Start a daily inhaled steroid / Step up to a steroid-formoterol inhaler
- *It depends on:* age, control in the past month, attacks this year, current medicine and doses missed, inhaler technique, cost and pharmacy access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: asthma management; CPS: acute asthma exacerbation
- *Documents:* [2020 Focused Updates to the Asthma Management Guidelines: A Report from the National Asthma…](https://doi.org/10.1016/j.jaci.2020.10.003) (2020)
- <sub>`pediat-119`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Childhood bronchiolitis</b> (6)</summary>

**Start high-flow oxygen on the ward for an infant with bronchiolitis whose breathing is harder?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stay on low-flow oxygen with suction and recheck / High-flow oxygen with a set review time / Move to intensive care for CPAP or ventilation
- *It depends on:* breathing effort and rate, oxygen level on low-flow oxygen, pauses in breathing, feeding and tiredness, age and preterm birth, ward staffing and intensive care access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CPS: bronchiolitis
- *Documents:* [Bronchiolitis: Recommendations for diagnosis, monitoring and management of children one to 24…](https://cps.ca/en/documents/position/bronchiolitis) (2021)
- *Also faced in:* [Emergency medicine](emergency-medicine.md)
- <sub>`pediat-120`, checked by an AI acting as a specialist</sub>

**Start oxygen for a level just above 90 percent in an infant with bronchiolitis?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* No oxygen and recheck / Low-flow oxygen now / Suction and reposition, then decide
- *It depends on:* steady level or brief dips, awake or asleep, breathing effort, feeding, heart or lung disease, altitude
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: bronchiolitis; CPS: bronchiolitis
- *Documents:* [Clinical practice guideline: the diagnosis, management, and prevention of bronchiolitis](https://doi.org/10.1542/peds.2014-2742) (2014); [Bronchiolitis: Recommendations for diagnosis, monitoring and management of children one to 24…](https://cps.ca/en/documents/position/bronchiolitis) (2021)
- <sub>`pediat-121`, checked by an AI acting as a specialist</sub>

**Try a bronchodilator or saline mist in a wheezing infant with bronchiolitis, or suction alone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Suction and supportive care alone / One bronchodilator trial with before-and-after check / Salty mist for a hospital stay
- *It depends on:* age, repeat wheeze or eczema, family asthma, breathing effort, expected days in hospital, response to suction
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CPS: bronchiolitis; AAP: bronchiolitis
- *Documents:* [Bronchiolitis: Recommendations for diagnosis, monitoring and management of children one to 24…](https://cps.ca/en/documents/position/bronchiolitis) (2021); [Clinical practice guideline: the diagnosis, management, and prevention of bronchiolitis](https://doi.org/10.1542/peds.2014-2742) (2014)
- <sub>`pediat-122`, checked by an AI acting as a specialist</sub>

**Give fluid by nose tube or by vein to an infant with bronchiolitis who can't feed enough?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Small frequent feeds and recheck / Nose tube feeds / Isotonic fluid by vein
- *It depends on:* breathing rate and effort, oxygen or high-flow support, wet diapers and hydration, vomiting, sodium level, difficulty placing a vein line
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: bronchiolitis; CPS: bronchiolitis
- *Documents:* [Clinical practice guideline: the diagnosis, management, and prevention of bronchiolitis](https://doi.org/10.1542/peds.2014-2742) (2014)
- <sub>`pediat-324`, draft</sub>

**Stop continuous oxygen monitoring in an infant recovering from bronchiolitis?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Switch to spot checks / Continue through one sleep and feed / Continue until discharge
- *It depends on:* on oxygen or room air, hours stable, breathing effort, age or preterm birth, heart or lung disease, past breathing pauses
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CPS: bronchiolitis; SHM: Choosing Wisely in pediatric hospital care
- *Documents:* [Bronchiolitis: Recommendations for diagnosis, monitoring and management of children one to 24…](https://cps.ca/en/documents/position/bronchiolitis) (2021)
- <sub>`pediat-123`, checked by an AI acting as a specialist</sub>

**Send an infant home on oxygen after bronchiolitis, or keep in hospital until weaned?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stay until off oxygen / Home on low-flow oxygen with early visit / Observe overnight, then decide
- *It depends on:* oxygen flow needed, day of illness, feeding, age or preterm birth, home equipment and next-day visit, altitude
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: bronchiolitis
- *Documents:* [Clinical practice guideline: the diagnosis, management, and prevention of bronchiolitis](https://doi.org/10.1542/peds.2014-2742) (2014)
- <sub>`pediat-124`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Childhood cancer warning signs</b> (2)</summary>

**Order a blood count today for a child with bone pain, bruising or pallor?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Blood count and smear today / Recheck in days / Emergency referral
- *It depends on:* night pain or limp, days of fever, liver or spleen or node size, bruise sites, infection contact, repeat visits
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`pediat-125`, checked by an AI acting as a specialist</sub>

**Give a steroid for wheeze or joint pain before leukemia or a chest mass is ruled out?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Blood count and chest X-ray first / Steroid now for life-threatening breathing / Oncology advice before any steroid
- *It depends on:* wheeze new or not responding, worse lying flat, swollen neck veins, large nodes, blood count and smear, chest X-ray
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`pediat-126`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Childhood constipation</b> (3)</summary>

**Treat as simple constipation or test for a hidden cause in a constipated child?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Treat without tests / Thyroid and celiac blood tests / Surgical referral for rectal biopsy / Spine MRI
- *It depends on:* first stool after 48 hours of life, start in first weeks, ribbon stools, poor growth, leg weakness or back skin mark, swollen belly
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NASPGHAN: functional constipation
- *Documents:* [European Society for Paediatric Gastroenterology, Hepatology and Nutrition/North American…](https://doi.org/10.1002/jpn3.70447) (2026); [American Gastroenterological Association-North American Society for Pediatric…](https://doi.org/10.1016/j.cgh.2026.03.003) (2026)
- <sub>`pediat-127`, checked by an AI acting as a specialist</sub>

**Clear a child's impacted stool by mouth at home, by enema, or in hospital?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* High-dose oral laxative at home / Enemas / Admit for nose tube clean-out
- *It depends on:* vomiting or swollen belly, leaking stool, days of impaction, past home failure, fear of enemas, kidney or heart disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NASPGHAN: functional constipation
- *Documents:* [European Society for Paediatric Gastroenterology, Hepatology and Nutrition/North American…](https://doi.org/10.1002/jpn3.70447) (2026)
- *Also faced in:* [Gastroenterology and liver](gastroenterology-and-liver.md)
- <sub>`pediat-128`, checked by an AI acting as a specialist</sub>

**Pause toilet training in a toddler who holds stool, or keep going?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Pause training and treat stool pain / Continue with footstool and rewards / Refer for behavioral help
- *It depends on:* painful stools, stool holding postures, age and readiness, soiling, preschool rules, family conflict
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: toilet training
- <sub>`pediat-129`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Childhood ear infection</b> (3)</summary>

**Give antibiotics now or watch for two to three days in a child with an ear infection?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Pain relief and watch / Delayed prescription to fill if no better / Antibiotics now
- *It depends on:* age, one or both ears, ear discharge, fever height, pain severity, follow-up access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: acute otitis media
- *Documents:* [The diagnosis and management of acute otitis media](https://doi.org/10.1542/peds.2012-3488) (2013)
- <sub>`pediat-011`, checked by an AI acting as a specialist</sub>

**Which antibiotic for an ear infection in a child labeled allergic to penicillin?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cephalosporin / Supervised amoxicillin test dose / Different drug class / Watchful wait where age allows
- *It depends on:* what the reaction was, years since, severe skin or breathing signs, cephalosporin taken safely, access to allergy testing
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: acute otitis media; AAAAI: drug allergy
- *Documents:* [The diagnosis and management of acute otitis media](https://doi.org/10.1542/peds.2012-3488) (2013)
- <sub>`pediat-130`, checked by an AI acting as a specialist</sub>

**Which antibiotic next when a child's ear infection isn't better after two or three days?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Recheck eardrum and continue / Amoxicillin-clavulanate / Ceftriaxone injections / Ear specialist samples the fluid
- *It depends on:* first drug and doses taken, eardrum still bulging, fever, past failures, vomiting, allergy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: acute otitis media
- *Documents:* [The diagnosis and management of acute otitis media](https://doi.org/10.1542/peds.2012-3488) (2013)
- <sub>`pediat-131`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Childhood fever without source</b> (2)</summary>

**Order blood tests in a well toddler with high fever and no clear source?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No blood tests and next-day review / Blood count and culture / Blood tests plus one antibiotic injection
- *It depends on:* pneumococcal and Hib vaccines, age, height and days of fever, urine result, looks well after fever medicine, viral signs or contacts
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACEP: fever in children under two
- <sub>`pediat-132`, checked by an AI acting as a specialist</sub>

**Which workup next for a child with daily fever for more than a week?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Fever diary and repeat exam / Blood tests, cultures and chest X-ray / Echo and inflammatory disease tests / Admit for scans and marrow test
- *It depends on:* proven temperatures at home, weight loss or joint pain, rash or red eyes, travel or animal contact, blood count, inflammatory markers
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`pediat-133`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Childhood head injury</b> (3)</summary>

**Order a head CT or observe a child after a blow to the head?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No scan and home advice / Observe for hours / Head CT / Rapid MRI if ready at once
- *It depends on:* age under 2 years, alertness, skull fracture signs, passed out or vomiting, injury force, story that fits the injury
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* CDC: pediatric mild traumatic brain injury; ACR: head trauma in children
- *Documents:* [Centers for Disease Control and Prevention Guideline on the Diagnosis and Management of Mild…](https://doi.org/10.1001/jamapediatrics.2018.2853) (2018)
- <sub>`pediat-012`, checked by an AI acting as a specialist</sub>

**Scan a child with a bleeding disorder or brain shunt after a small head knock?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Factor treatment first, then CT / CT now / Watch without CT / Rapid MRI
- *It depends on:* factor level or platelet count, hours since injury, headache or vomiting, shunt type, age, normal behavior
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* National Bleeding Disorders Foundation: head injury in bleeding disorders; CDC: pediatric mild traumatic brain injury
- <sub>`pediat-134`, checked by an AI acting as a specialist</sub>

**Admit a well child with a single skull fracture and no bleed, or send home?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with return advice / Observe for hours / Admit / Child protection team review before leaving
- *It depends on:* age, fracture depth and site, vomiting, alertness, injury that fits the story, home supervision and distance
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`pediat-135`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Childhood meningitis</b> (3)</summary>

**Give dexamethasone with the first antibiotic to a child with likely bacterial meningitis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give before or with first antibiotic / Antibiotics without steroid / Start, then stop if another germ grows
- *It depends on:* age, Hib and pneumococcal vaccines, antibiotic already given and when, spinal fluid stain, possible tuberculosis, shock
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: bacterial meningitis; AAP: Haemophilus influenzae infections
- *Documents:* [Practice guidelines for the management of bacterial meningitis](https://doi.org/10.1086/425368) (2004)
- <sub>`pediat-138`, checked by an AI acting as a specialist</sub>

**Start Lyme treatment for a child's facial palsy in tick season before tests return?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Doxycycline now / Lyme blood test, then decide / Spinal tap first when meningitis is possible / Steroid for Bell palsy
- *It depends on:* region and tick exposure, rash, headache or stiff neck, both sides affected, ear blisters or infection, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA/AAN/ACR: Lyme disease
- *Documents:* [Clinical Practice Guidelines by the Infectious Diseases Society of America (IDSA), American…](https://doi.org/10.1093/cid/ciaa1215) (2021)
- <sub>`pediat-136`, checked by an AI acting as a specialist</sub>

**Treat a child's meningitis in tick season as Lyme, viral or bacterial while tests are pending?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch without antibiotics / Doxycycline by mouth / Ceftriaxone by vein / Full bacterial cover
- *It depends on:* days of headache, facial or eye nerve palsy, share of mononuclear cells in spinal fluid, looks ill, rash, spinal fluid germ stain
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* IDSA/AAN/ACR: Lyme disease
- *Documents:* [Clinical Practice Guidelines by the Infectious Diseases Society of America (IDSA), American…](https://doi.org/10.1093/cid/ciaa1215) (2021)
- <sub>`pediat-137`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Childhood obesity</b> (1)</summary>

**Offer weight-loss medicine or surgery to an adolescent with obesity?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Intensive lifestyle program alone / Lifestyle program plus medicine / Lifestyle program plus surgery referral
- *It depends on:* age, severity by percentile, diabetes or liver disease, past lifestyle program, eating disorder, pregnancy plans, family thyroid C-cell cancer
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: obesity in children
- *Documents:* [Prevalence and Predictors of Guideline Concordant Pediatric Obesity Care: A Narrative Review](https://doi.org/10.1007/s13679-026-00712-9) (2026)
- *Also faced in:* [Nutrition and obesity medicine](nutrition-and-obesity-medicine.md)
- <sub>`pediat-014`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Childhood pneumonia</b> (7)</summary>

**Which scan for a child with pneumonia and possible fluid around the lung?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Chest ultrasound / Repeat X-ray and watch / CT with contrast
- *It depends on:* X-ray appearance, fever despite treatment, breathing effort, ultrasound skill on site, need for sedation, possible lung abscess
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA/PIDS: community-acquired pneumonia in children; ACR: pneumonia in the immunocompetent child
- *Documents:* [2026 Clinical Practice Guideline Update by the Infectious Diseases Society of America and the…](https://doi.org/10.1093/cid/ciag187) (2026)
- <sub>`pediat-139`, checked by an AI acting as a specialist</sub>

**Broaden antibiotics for aspiration in a child with severe neurologic disease and pneumonia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Same narrow drug as other children / Add cover for mouth germs / Broad cover including Pseudomonas / Airway clearance and watch without antibiotic
- *It depends on:* severity, witnessed choking or vomiting, past resistant germs, tracheostomy, recent hospital stay, dental health
- *AI:* ● recommends. Today: early research
- *Guidance to check:* US expert panel: pneumonia in children with neurologic impairment
- *Documents:* [Recommendations for Pneumonia in Hospitalized Children With Neurologic Impairment](https://doi.org/10.1542/peds.2024-067216) (2025)
- <sub>`pediat-140`, checked by an AI acting as a specialist</sub>

**Drain the fluid around a child's infected lung, or treat with antibiotics alone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotics and repeat ultrasound / Needle removal / Chest tube
- *It depends on:* amount of fluid, breathing effort and oxygen need, pockets on ultrasound, fever after two or three days, sepsis signs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA/PIDS: community-acquired pneumonia in children
- *Documents:* [2026 Clinical Practice Guideline Update by the Infectious Diseases Society of America and the…](https://doi.org/10.1093/cid/ciag188) (2026)
- <sub>`pediat-141`, checked by an AI acting as a specialist</sub>

**Give amoxicillin, or no antibiotic, to a preschool child with mild pneumonia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No antibiotic with recheck in two days / Amoxicillin / Flu medicine alone when flu is confirmed
- *It depends on:* age, runny nose or wheeze, fever height and length, local chest signs, flu or other virus test, follow-up access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CPS: uncomplicated pneumonia in children
- <sub>`pediat-142`, checked by an AI acting as a specialist</sub>

**Which way to clear thick or pocketed pus around a child's lung?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Chest tube plus tissue plasminogen activator / Chest tube plus tissue plasminogen activator and dornase / Keyhole chest surgery
- *It depends on:* pockets on ultrasound, bleeding risk, air leak, breathing support, surgeon and anesthesia on site, failed chest tube
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA/PIDS: community-acquired pneumonia in children; APSA: empyema in children
- *Documents:* [2026 Clinical Practice Guideline Update by the Infectious Diseases Society of America and the…](https://doi.org/10.1093/cid/ciag191) (2026)
- <sub>`pediat-143`, checked by an AI acting as a specialist</sub>

**How many days of antibiotic for a child getting better from pneumonia?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* About five days / Seven days / Ten days or more
- *It depends on:* days to fever settling, treated at home or in hospital, lung fluid or abscess, age, immune or chronic lung disease, germ found
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CPS: uncomplicated pneumonia in children
- <sub>`pediat-144`, checked by an AI acting as a specialist</sub>

**Add or switch to a macrolide when a child with pneumonia isn't better on amoxicillin?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Look for fluid or complication before changing / Switch to a macrolide / Add a macrolide / Use doxycycline instead
- *It depends on:* age, days on treatment, gradual onset or rash, mycoplasma circulating or test result, new fluid on X-ray, doses taken
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Mycoplasma pneumoniae infection; CPS: uncomplicated pneumonia in children
- <sub>`pediat-145`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Childhood sepsis</b> (5)</summary>

**Bring in tonight a well-looking child with a home central line and one fever?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hospital now for cultures and antibiotics / Hospital now for cultures, then observe / Nearest hospital for first dose, then transfer
- *It depends on:* temperature, chills after flushing line, reason for line, white cell count, past line infection, distance to hospital
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: intravascular catheter infection
- <sub>`pediat-146`, checked by an AI acting as a specialist</sub>

**Give antibiotics and fluid within the hour to a feverish child with a fast heart rate?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Rapid tests and review, then decide within hours / Antibiotics and fluid now / Treat as simple fever with return advice
- *It depends on:* alertness, skin blood flow, blood pressure, heart rate for age, immune problem or central line, lactate
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: Surviving Sepsis Campaign in children
- *Documents:* [Surviving Sepsis Campaign International Guidelines for the Management of Sepsis and Septic…](https://doi.org/10.1097/pcc.0000000000003927) (2026)
- <sub>`pediat-016`, checked by an AI acting as a specialist</sub>

**Give the home antibiotic first when a child without a working spleen has a fever?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home dose now, then straight to hospital / Home dose now and ambulance if ill / Straight to hospital when close by or no dose at home
- *It depends on:* looks ill or drowsy, minutes to hospital, antibiotic at home and allergy, vaccines, daily penicillin, reason for spleen loss
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CPS: children without a working spleen; AAP: immunocompromised children
- <sub>`pediat-147`, checked by an AI acting as a specialist</sub>

**Treat a child with fever, red skin and low blood pressure as toxic shock?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add clindamycin and remove the source / Add immune globulin as well / Treat as sepsis without a named source
- *It depends on:* tampon or infected wound, recent chickenpox or flu, vomiting or confusion, clotting and kidney tests, red eyes and swollen hands, new drug
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: streptococcal toxic shock syndrome; AAP: group A streptococcal infections
- <sub>`pediat-148`, checked by an AI acting as a specialist</sub>

**Stop, narrow or continue antibiotics when a child treated for sepsis has clean cultures?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop all / Narrow to the likely source / Complete a full course
- *It depends on:* hours of negative cultures, shock at start, viral test, source on exam or scan, immune problem, antibiotic before cultures
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: Surviving Sepsis Campaign in children
- *Documents:* [Surviving Sepsis Campaign International Guidelines for the Management of Sepsis and Septic…](https://doi.org/10.1097/pcc.0000000000003927) (2026)
- <sub>`pediat-149`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Childhood sore throat</b> (4)</summary>

**Swab a child under three with a sore throat for strep?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No swab / Rapid test / Rapid test with culture if negative
- *It depends on:* strep in household or daycare, fever, crusty nose or neck nodes, cough or runny nose, rash, rheumatic fever risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: group A streptococcal pharyngitis; CDC: group A strep
- *Documents:* [2025 Clinical Practice Guideline Update by the Infectious Diseases Society of America on Group…](https://doi.org/10.1093/cid/ciaf668) (2026)
- <sub>`pediat-150`, checked by an AI acting as a specialist</sub>

**Diagnose acute rheumatic fever in a child with joint pain weeks after a sore throat?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Echo and strep antibodies before anti-inflammatory drugs / Treat as rheumatic fever now / Treat as other arthritis with repeat echo
- *It depends on:* moving joint pain, new murmur or jerky movements, strep antibodies, inflammatory markers, community risk of rheumatic fever, tick exposure
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AHA: acute rheumatic fever
- *Documents:* [Revision of the Jones Criteria for the diagnosis of acute rheumatic fever in the era of…](https://doi.org/10.1161/cir.0000000000000205) (2015); [Correction to: Revision of the Jones Criteria for the Diagnosis of Acute Rheumatic Fever in…](https://doi.org/10.1161/cir.0000000000000889) (2020)
- *Also faced in:* [Cardiology](cardiology.md)
- <sub>`pediat-151`, checked by an AI acting as a specialist</sub>

**Treat another positive strep swab as new infection, or as carriage?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat as new infection / No antibiotic, treat the cold / Carriage-clearing course
- *It depends on:* cough or runny nose, symptoms against past episodes, response to earlier antibiotic, test when well, household rheumatic fever, doses missed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: group A streptococcal pharyngitis; CDC: group A strep
- <sub>`pediat-152`, checked by an AI acting as a specialist</sub>

**Use penicillin injections or tablets to stop rheumatic fever coming back in a child?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Injection every three to four weeks / Twice-daily penicillin tablets / Check the allergy label first / Sulfadiazine or a macrolide if truly allergic
- *It depends on:* heart valve damage and heart failure, missed doses, pain and fear, true penicillin allergy, bleeding or blood thinner, drug shortage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: rheumatic heart disease; AHA: penicillin reactions in rheumatic heart disease
- *Documents:* [Contemporary Diagnosis and Management of Rheumatic Heart Disease: Implications for Closing the…](https://doi.org/10.1161/cir.0000000000000921) (2020)
- <sub>`pediat-153`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Childhood urinary tract infection</b> (5)</summary>

**Order a kidney ultrasound after a young child's first urine infection with fever?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Ultrasound after recovery / Ultrasound now / No imaging unless it returns
- *It depends on:* age, prenatal scan result, response in two days, unusual germ, weak stream or belly mass, family kidney reflux
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: urinary tract infection; ACR: urinary tract infection in children
- *Documents:* [Clinical Practice Guideline for the Diagnosis and Treatment of Urinary Tract Infection in…](https://doi.org/10.1542/peds.2026-078565) (2026)
- <sub>`pediat-154`, checked by an AI acting as a specialist</sub>

**Test urine in a feverish young child with no clear source, and how to collect it?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No test now, recheck if fever lasts / Clean-catch or bag screen, catheter sample if positive / Catheter sample now
- *It depends on:* age, sex, circumcision, fever height and length, other source, past infection or kidney abnormality
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAP: urinary tract infection
- *Documents:* [Clinical Practice Guideline for the Diagnosis and Treatment of Urinary Tract Infection in…](https://doi.org/10.1542/peds.2026-078565) (2026)
- <sub>`pediat-017`, checked by an AI acting as a specialist</sub>

**Treat a child's positive urine culture when the urine shows no white cells?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* No antibiotic and watch / Repeat sample by catheter / Treat as infection
- *It depends on:* symptoms and fever, collection method, colony count and germs, age, catheter or bladder disease, antibiotic before sample
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: urinary tract infection
- *Documents:* [Urinary Tract Infection Diagnosis-A Companion to the American Academy of Pediatrics' 2026…](https://doi.org/10.1542/peds.2026-078566) (2026)
- <sub>`pediat-155`, checked by an AI acting as a specialist</sub>

**Treat a feverish child's urine infection at home by mouth, or in hospital by vein?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Tablets or liquid at home / One injection, then by mouth at home / Hospital treatment by vein
- *It depends on:* age in days or months, looks ill, keeping drink down, kidney abnormality, past resistant germ, follow-up access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: urinary tract infection
- *Documents:* [Clinical Practice Guideline for the Diagnosis and Treatment of Urinary Tract Infection in…](https://doi.org/10.1542/peds.2026-078565) (2026)
- <sub>`pediat-156`, checked by an AI acting as a specialist</sub>

**How long to treat a child's urine infection?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Three to five days / Five to seven days / Longer course
- *It depends on:* age, fever or bladder symptoms only, speed of improvement, bacteria in blood, kidney or bladder abnormality, germ sensitivity
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: urinary tract infection
- *Documents:* [Clinical Practice Guideline for the Diagnosis and Treatment of Urinary Tract Infection in…](https://doi.org/10.1542/peds.2026-078565) (2026)
- <sub>`pediat-157`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Childhood vaccination</b> (6)</summary>

**Give hepatitis B immune globulin with the vaccine when the mother is positive or untested?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaccine plus immune globulin within 12 hours / Vaccine now, immune globulin if the result is positive or still unknown by the deadline
- *It depends on:* mother's surface antigen result or pending, hours since birth, birth weight under 2 kilograms, mother's virus level and antiviral use, time until the result is due
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: perinatal hepatitis B prevention; AAP: hepatitis B
- *Also faced in:* [Public health, travel and occupational medicine](public-health-travel-and-occupational-medicine.md)
- <sub>`pediat-158`, checked by an AI acting as a specialist</sub>

**Give live rotavirus vaccine in the newborn unit, or wait until discharge?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Give in the unit with usual hygiene / Give on the day of discharge / Skip once past the age limit or when unsafe
- *It depends on:* age in weeks against the first-dose limit, planned discharge date, clinical stability, gut surgery or bowel disease, immune screen result, unit infection precautions
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: rotavirus vaccination; AAP: rotavirus
- <sub>`pediat-159`, checked by an AI acting as a specialist</sub>

**Give measles and chickenpox vaccines now or wait after immune globulin or steroids?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Wait the full interval / Give now in an outbreak and repeat later / Wait a month after high-dose steroids / Give now after low-dose or inhaled steroids
- *It depends on:* blood product type and dose, months since given, steroid dose and length, measles outbreak nearby, immune disease, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: vaccine timing and spacing; AAP: active immunization after immune globulin
- *Documents:* [CDC Yellow Book: Vaccination and Immunoprophylaxis, General Principles](https://www.cdc.gov/yellow-book/hcp/preparing-international-travelers/vaccination-and-immunoprophylaxis-general-principles.html) (2026)
- <sub>`pediat-160`, checked by an AI acting as a specialist</sub>

**Give the hepatitis B vaccine at birth when the mother tests negative?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give at birth / Delay to an agreed date / Decline after counseling with plan to revisit
- *It depends on:* mother's test and date, birth weight, household infection, reliable follow-up, parents' wishes, federal advice in force that day
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: immunization schedule; CDC: hepatitis B vaccination of infants
- *Documents:* [The 2026 Childhood Immunization Schedule](https://www.congress.gov/crs_external_products/R/PDF/R48982/R48982.2.pdf) (2026); [Newborn Hepatitis B Vaccination Drops, With Nina Masters, PhD, MPH](https://www.hcplive.com/view/newborn-hepatitis-b-vaccination-drops-with-nina-masters-phd-mph) (2026); [Hepatitis B Birth Dose Vaccination in the United States, January 2018-June 2026](https://evidence.nejm.org/doi/full/10.1056/EVIDpha2600326) (2026)
- *Also faced in:* [Public health, travel and occupational medicine](public-health-travel-and-occupational-medicine.md)
- <sub>`pediat-018`, checked by an AI acting as a specialist</sub>

**Keep or dismiss a family that refuses all vaccines for their child?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep and discuss at each visit / Keep with signed refusal and separate visit times / Dismiss with notice and emergency cover
- *It depends on:* reasons and openness, trust built, vulnerable patients in the waiting room, other clinics nearby, local outbreak, state rules
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: vaccine hesitancy; CPS: vaccine hesitancy
- <sub>`pediat-161`, checked by an AI acting as a specialist</sub>

**Give due vaccines today to a child with a cold or mild fever?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Give all today / Give some and book the rest / Delay until recovered
- *It depends on:* temperature, how ill the child looks, vaccine type, chance of returning, recent steroid or blood product, outbreak nearby
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: general best practice for immunization
- <sub>`pediat-370`, draft</sub>

</details>

<details>
<summary><b>Chronic lung disease of prematurity</b> (6)</summary>

**Order a heart echo for high lung pressure in a preterm baby still on oxygen near term?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Echo now / Echo only if spells or oxygen need worsen / Echo now, then cardiology and catheter study if abnormal
- *It depends on:* age and breathing support, low-oxygen spells, growth, small size at birth, earlier echo, planned surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ATS: pediatric pulmonary hypertension
- *Documents:* [Bronchopulmonary Dysplasia-Associated Pulmonary Hypertension: Screening and Management](https://doi.org/10.1542/neo.26-5-013) (2025)
- <sub>`pediat-162`, checked by an AI acting as a specialist</sub>

**Refer a preterm baby still on a ventilator near term to a specialist lung center?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep weaning here with a review date / Shared plan with remote specialist advice / Transfer for team care and a tracheostomy decision
- *It depends on:* age since due date, ventilator pressure and oxygen, high lung pressure on echo, failed attempts off support, growth and development, family distance and wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS: pediatric chronic home invasive ventilation
- <sub>`pediat-314`, draft</sub>

**Give inhaled steroid or bronchodilator to a baby with chronic lung disease of prematurity?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No inhaled medicine / Bronchodilator trial and keep only if it helps / Inhaled steroid trial with a stop date
- *It depends on:* wheeze or cough, response to a test dose, oxygen need, hospital visits, growth, floppy airway
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: post-prematurity respiratory disease
- <sub>`pediat-163`, checked by an AI acting as a specialist</sub>

**Give low-dose steroids to a preterm baby who can't come off the ventilator?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat infection or ductus first and reassess / Low-dose dexamethasone course / Hydrocortisone course / No steroid
- *It depends on:* age in weeks, oxygen and pressure need, predicted lung disease risk, infection, earlier steroid courses, parents' view of brain risk
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AAP: postnatal corticosteroids for bronchopulmonary dysplasia
- *Documents:* [Postnatal Corticosteroids to Prevent or Treat Chronic Lung Disease Following Preterm Birth](https://doi.org/10.1542/peds.2022-057530) (2022)
- <sub>`pediat-019`, checked by an AI acting as a specialist</sub>

**Try a diuretic in a preterm baby whose breathing support is stuck?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Limit fluid and reassess / Short diuretic trial with a stop date / Look for another cause such as open ductus or reflux
- *It depends on:* recent weight gain and swelling, breathing support, fluid intake, sodium and potassium, kidney function, bone health and hearing risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: post-prematurity respiratory disease
- <sub>`pediat-164`, checked by an AI acting as a specialist</sub>

**Send home on oxygen, or stay to wean, when a preterm baby still needs a little?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stay and wean in hospital / Home oxygen with clinic weaning / Room-air challenge or overnight recording first
- *It depends on:* oxygen reading in room air awake, asleep and feeding, lung pressure on echo, growth, home equipment and training, smokers at home, altitude
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: home oxygen for children
- *Documents:* [Home Oxygen Therapy for Children. An Official American Thoracic Society Clinical Practice…](https://doi.org/10.1164/rccm.201812-2276st) (2019)
- <sub>`pediat-165`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Clot prevention in hospital</b> (1)</summary>

**Give a hospital teenager preventive heparin, or compression and early walking?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Early walking and fluids / Leg compression / Preventive heparin / Preventive heparin plus leg compression
- *It depends on:* central line, hours out of bed, age and puberty, obesity or estrogen pill, infection or inflammatory illness, bleeding risk or surgery, past or family clot
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`pediat-320`, draft</sub>

</details>

<details>
<summary><b>Comfort for procedures</b> (1)</summary>

**Which comfort plan for a blood draw, line or dressing in a frightened child?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Numbing cream and distraction / Sugar solution or breastfeeding for a baby / Nitrous oxide or sedation / Postpone
- *It depends on:* age, past experience, pain expected, time available, autism or sensory needs, last meal
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: pain in infants and children; Society for Pediatric Sedation: procedural sedation
- <sub>`pediat-367`, draft</sub>

</details>

<details>
<summary><b>Concussion</b> (2)</summary>

**Return a teenager to full sport after a concussion?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Next step of graded return / Hold at current step / Refer to concussion specialist
- *It depends on:* symptoms at rest and with exertion, days since injury, tolerance of stepwise exercise, school function, earlier concussions, contact level of sport
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: pediatric mild traumatic brain injury; AAP: sport-related concussion
- *Documents:* [Centers for Disease Control and Prevention Guideline on the Diagnosis and Management of Mild…](https://doi.org/10.1001/jamapediatrics.2018.2853) (2018)
- <sub>`pediat-060`, checked by an AI acting as a specialist</sub>

**Which program for a teenager whose concussion symptoms last beyond four weeks?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Guided aerobic exercise / Neck, balance and vision therapy / Headache or mood treatment / Multispecialty concussion clinic
- *It depends on:* main symptom, neck pain, dizziness or eye tracking, mood and sleep, exercise tolerance, school days missed, red flags
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: pediatric mild traumatic brain injury
- *Documents:* [Centers for Disease Control and Prevention Guideline on the Diagnosis and Management of Mild…](https://doi.org/10.1001/jamapediatrics.2018.2853) (2018); [Living Guideline for Pediatric Concussion Care (summary on the ASHA site)](https://apps.asha.org/EvidenceMaps/Articles/ArticleSummary/2216f789-723b-47ae-9218-4075dc4e704f) (2024)
- *Also faced in:* [Neurology and stroke](neurology-and-stroke.md)
- <sub>`pediat-166`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Congenital heart disease</b> (3)</summary>

**Start prostaglandin before an echo in a blue or shocked newborn?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start now and call cardiology / Urgent echo first with drug ready / Treat infection or lung disease while echo is arranged
- *It depends on:* age in days, oxygen in arm and leg, response to oxygen, leg pulses, liver size, prenatal scan
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP/AHA: critical congenital heart disease
- *Also faced in:* [Cardiology](cardiology.md), [Heart, chest and vascular surgery](heart-chest-and-vascular-surgery.md)
- <sub>`pediat-020`, checked by an AI acting as a specialist</sub>

**Order an echo after an abnormal newborn oxygen screen?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat screen per protocol / Look for lung disease or infection / Echo now
- *It depends on:* hand and foot oxygen levels, hours of age, breathing signs, infection signs, murmur, altitude
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AAP: critical congenital heart disease screening
- *Documents:* [Newborn Screening for Critical Congenital Heart Disease: A New Algorithm and Other Updated…](https://doi.org/10.1542/peds.2024-069667) (2025)
- <sub>`pediat-021`, checked by an AI acting as a specialist</sub>

**Send a baby home between single-ventricle heart operations, or keep in hospital?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with daily oxygen and weight checks / Stay until the second operation / Repair a fixable cause first, then decide
- *It depends on:* heart function and valve leak on echo, narrowed aortic arch, oxygen level, weight gain and feeding route, rhythm problems, distance and caregiver skill
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: interstage home monitoring in single ventricle heart disease
- <sub>`pediat-321`, draft</sub>

</details>

<details>
<summary><b>Congenital hypothyroidism</b> (1)</summary>

**Start levothyroxine before confirming tests return in a newborn with an abnormal thyroid screen?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Draw confirming tests and start treatment today / Draw confirming tests and wait for results / Repeat the screen only
- *It depends on:* screen thyroid-stimulating hormone level, age in days, preterm birth or illness, confirming blood test drawn, mother's thyroid disease or drugs, days until results
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: congenital hypothyroidism
- *Also faced in:* [Endocrinology and diabetes](endocrinology-and-diabetes.md)
- <sub>`pediat-167`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Congenital syphilis</b> (4)</summary>

**Do a spinal tap and bone X-rays in a well-looking newborn exposed to syphilis?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Spinal tap, blood count and bone X-rays / Skip tests and give the full course / No tests when the mother was fully treated in time
- *It depends on:* baby's titer against the mother's, exam, mother's drug, days between treatment and birth, reinfection risk, full course already planned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: congenital syphilis; AAP: syphilis
- *Documents:* [Congenital Syphilis - STI Treatment Guidelines](https://www.cdc.gov/std/treatment-guidelines/congenital-syphilis.htm) (2021)
- <sub>`pediat-168`, checked by an AI acting as a specialist</sub>

**Give a full penicillin course, one injection or follow-up only to a baby exposed to syphilis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Evaluate plus full course / Single injection with follow-up / Repeat titers only
- *It depends on:* mother's treatment and timing, mother's and baby's titers, baby's exam, spinal fluid, bone X-ray, follow-up reliability
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: congenital syphilis; AAP: syphilis
- *Documents:* [Congenital Syphilis - STI Treatment Guidelines](https://www.cdc.gov/std/treatment-guidelines/congenital-syphilis.htm) (2021)
- *Also faced in:* [Infectious disease](infectious-disease.md)
- <sub>`pediat-022`, checked by an AI acting as a specialist</sub>

**Which drug for newborn syphilis when IV penicillin is in short supply?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Daily procaine penicillin injections / Single benzathine penicillin when tests are normal / IV ceftriaxone with specialist advice / Transfer to a hospital with stock
- *It depends on:* exam and spinal fluid result, evaluation complete, jaundice, preterm birth and muscle size, follow-up certain, stock of each penicillin
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: congenital syphilis
- *Documents:* [Congenital Syphilis - STI Treatment Guidelines](https://www.cdc.gov/std/treatment-guidelines/congenital-syphilis.htm) (2021)
- <sub>`pediat-169`, checked by an AI acting as a specialist</sub>

**Which next step when a treated baby's syphilis titer isn't falling after 6 months?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Repeat titer in two to three months / Spinal tap with specialist advice / Spinal tap plus another full penicillin course
- *It depends on:* titer trend, age, first spinal fluid result, penicillin course given, new signs, mother's reinfection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: congenital syphilis
- *Documents:* [Congenital Syphilis - STI Treatment Guidelines](https://www.cdc.gov/std/treatment-guidelines/congenital-syphilis.htm) (2021)
- <sub>`pediat-170`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Croup and noisy breathing</b> (2)</summary>

**Call the airway team before any throat exam in a drooling, upright child with noisy breathing?**

- *When:* Triage · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Keep calm, no throat exam, airway team now / Neck X-ray with airway doctor beside child / Treat as severe croup with airway team standing by
- *It depends on:* drooling and posture, speed of onset, fever and cough type, Hib vaccination, oxygen level, possible swallowed or inhaled object
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`pediat-171`, checked by an AI acting as a specialist</sub>

**Send home, observe or admit a child with croup after a steroid dose?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home after one steroid dose / Inhaled epinephrine and observe for hours / Admit after repeated epinephrine / Intensive care and airway team
- *It depends on:* noisy breathing at rest, chest pulling in, alertness and color, response to inhaled epinephrine, hours observed since it, age and distance from hospital
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* CPS: croup
- *Documents:* [Acute management of croup in the emergency department](https://cps.ca/en/documents/position/acute-management-of-croup) (2017)
- <sub>`pediat-172`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Dehydration</b> (6)</summary>

**Hold antibiotics in a child with bloody diarrhea until stool tests return?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stool tests and no antibiotic / Azithromycin now / Ceftriaxone and admit
- *It depends on:* high fever or looks septic, age under three months, travel, undercooked beef or farm visit, immune problem, belly swelling
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: infectious diarrhea
- *Documents:* [2017 Infectious Diseases Society of America Clinical Practice Guidelines for the Diagnosis and…](https://doi.org/10.1093/cid/cix669) (2017)
- <sub>`pediat-173`, checked by an AI acting as a specialist</sub>

**How fast to correct a high sodium in a dehydrated infant?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Feeds by mouth or tube with repeat tests / Fluid by vein over about two days / Shock volume first, then slow correction
- *It depends on:* sodium level, hours or days of illness, shock, kidney function, seizures or drowsiness, sodium change on repeat test
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`pediat-174`, checked by an AI acting as a specialist</sub>

**Use oral or IV fluid for a child dehydrated by vomiting and diarrhea?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Small frequent oral fluid / One anti-nausea dose, then oral fluid / Feeding tube fluid / IV fluid
- *It depends on:* alertness, blood flow to skin, sunken eyes or weight loss, vomiting, blood sugar and sodium, age
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* CPS: oral rehydration; IDSA: infectious diarrhea
- *Documents:* [2017 Infectious Diseases Society of America Clinical Practice Guidelines for the Diagnosis and…](https://doi.org/10.1093/cid/cix669) (2017)
- <sub>`pediat-023`, checked by an AI acting as a specialist</sub>

**Which maintenance fluid by vein for a sick child who can't drink?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Isotonic fluid with sugar at full rate / Isotonic fluid at reduced rate / Tailored fluid with specialist
- *It depends on:* age, sodium and sugar, lung or brain illness, recent surgery, heart or kidney or liver disease, ongoing losses
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: maintenance intravenous fluids in children
- *Documents:* [Clinical Practice Guideline: Maintenance Intravenous Fluids in Children](https://doi.org/10.1542/peds.2018-3083) (2018)
- *Also faced in:* [Medication safety and care transitions](medication-safety-and-care-transitions.md)
- <sub>`pediat-175`, checked by an AI acting as a specialist</sub>

**Admit a child with Shiga toxin E. coli, or follow blood tests at home?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Admit for fluid by vein / Daily or alternate-day tests at home / Transfer to a center with dialysis
- *It depends on:* day of illness, urine output, platelets and creatinine trend, age under five, distance and reliable return
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: infectious diarrhea; CDC: Shiga toxin-producing E. coli
- *Documents:* [2017 Infectious Diseases Society of America Clinical Practice Guidelines for the Diagnosis and…](https://doi.org/10.1093/cid/cix669) (2017)
- <sub>`pediat-176`, checked by an AI acting as a specialist</sub>

**Which change when a hospital child's sodium falls while on fluid by vein?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Same fluid at lower rate / Switch to isotonic fluid / Give more volume for true loss / Concentrated saline now
- *It depends on:* sodium level and speed of fall, seizure or drowsiness, current fluid and rate, weight change, urine output
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: maintenance intravenous fluids in children
- *Documents:* [Clinical Practice Guideline: Maintenance Intravenous Fluids in Children](https://doi.org/10.1542/peds.2018-3083) (2018)
- <sub>`pediat-177`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Delivery room preterm care</b> (3)</summary>

**Keep to a comfort care plan when a very preterm baby is born stronger than expected?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Keep to comfort care / Support breathing while talking again with parents / Start full intensive care with parents' agreement
- *It depends on:* parents' informed wishes, true gestation and weight, breathing and heart rate, steroids before birth, major birth defects, unit outcomes at this gestation
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: periviable birth; AAP: forgoing life-sustaining treatment
- <sub>`pediat-178`, checked by an AI acting as a specialist</sub>

**Use CPAP or a breathing tube first for a very preterm baby just after birth?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* CPAP and watch closely / Mask breaths, then CPAP / Intubate and give surfactant
- *It depends on:* gestation, breathing effort, heart rate, response to mask breaths, steroids before birth, oxygen need
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: surfactant replacement therapy; AHA/AAP: neonatal resuscitation
- *Documents:* [Surfactant replacement therapy for preterm and term neonates with respiratory distress](https://doi.org/10.1542/peds.2013-3443) (2014); [Part 5: Neonatal Resuscitation: 2025 American Heart Association and American Academy of…](https://doi.org/10.1161/cir.0000000000001367) (2025)
- <sub>`pediat-179`, checked by an AI acting as a specialist</sub>

**How much oxygen to start with when a baby born before 32 weeks needs breaths?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Start low and adjust to the target / Start mid-range and adjust / Start high and wean fast
- *It depends on:* gestation, heart rate, breathing effort, oxygen reading and minutes since birth, chest movement, cord clamping timing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/AAP: neonatal resuscitation
- *Documents:* [Part 5: Neonatal Resuscitation: 2025 American Heart Association and American Academy of…](https://doi.org/10.1161/cir.0000000000001367) (2025)
- <sub>`pediat-180`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Developmental delay</b> (4)</summary>

**Refer a toddler who isn't talking yet to early intervention now, or recheck later?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Refer plus hearing test / Recheck in weeks to months / Refer to developmental specialist
- *It depends on:* age, words and gestures, screening score, hearing test, lost skills, home languages
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAP: developmental surveillance and screening
- *Documents:* [Promoting Optimal Development: Identifying Infants and Young Children With Developmental…](https://doi.org/10.1542/peds.2019-3449) (2020)
- <sub>`pediat-024`, checked by an AI acting as a specialist</sub>

**Admit, refer urgently or refer routinely a young child who is losing skills?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Same-day hospital workup / Neurology visit within days with MRI, EEG and metabolic tests / Urgent autism evaluation plus neurology referral
- *It depends on:* speed of loss, movement or only language lost, seizures or jerks, drowsiness or vomiting, vision change, family history or parents related
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: developmental surveillance and screening; Child Neurology Society: global developmental delay
- *Documents:* [Promoting Optimal Development: Identifying Infants and Young Children With Developmental…](https://doi.org/10.1542/peds.2019-3449) (2020); [Genetic Evaluation of the Child With Intellectual Disability or Global Developmental Delay:…](https://doi.org/10.1542/peds.2025-072219) (2025)
- <sub>`pediat-181`, checked by an AI acting as a specialist</sub>

**Order a head scan or keep measuring an infant whose head is growing fast?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Measure parents and recheck in weeks / Ultrasound through the soft spot / Urgent MRI or CT
- *It depends on:* head growth curve, soft spot fullness, vomiting or irritability, downward gaze, development, parents' head sizes, bruising or injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`pediat-182`, checked by an AI acting as a specialist</sub>

**Diagnose fetal alcohol spectrum disorder when alcohol use in pregnancy is unknown?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Refer to a specialist diagnostic team / Gene testing first / Treat needs and record as possible exposure
- *It depends on:* facial features, growth, head size, learning and behavior testing, other genetic causes, history from relatives or records
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: fetal alcohol spectrum disorders; CDC: fetal alcohol spectrum disorders
- <sub>`pediat-183`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Difficult vein access</b> (1)</summary>

**Try again or call the access team after a failed needle in a child?**

- *When:* Dose and deliver · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* One more try by the best person / Call the access team with ultrasound / Use mouth, nose or bone route
- *It depends on:* veins seen or felt, age, weight, number of tries, how soon treatment is needed, other routes possible
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* INS: infusion therapy standards; Emergency Nurses Association: difficult intravenous access
- <sub>`pediat-366`, draft</sub>

</details>

<details>
<summary><b>Eating disorder</b> (1)</summary>

**Admit a teenager with anorexia for medical stabilization?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Weekly outpatient care with family-based treatment / Day program / Residential psychiatric care / Medical admission
- *It depends on:* heart rate and ECG, blood pressure lying and standing, percent median body mass, speed of weight loss, potassium and phosphate, refusal to eat, suicide risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SAHM: eating disorders; AAP: eating disorders
- *Documents:* [Medical Management of Restrictive Eating Disorders in Adolescents and Young Adults](https://doi.org/10.1016/j.jadohealth.2022.08.006) (2022)
- <sub>`pediat-025`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Expressed milk handling</b> (2)</summary>

**Use or discard expressed milk when the label, time or storage is unclear?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Use after a second check / Discard and use other own milk / Discard and offer donor milk
- *It depends on:* time pumped or thawed, fridge record, baby's weeks at birth, label details, other milk supply, part-used bottle
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: storage of human milk; Academy of Breastfeeding Medicine: milk storage
- <sub>`pediat-338`, draft</sub>

**Which steps follow when a baby is given another mother's milk by mistake?**

- *When:* Monitor · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Tell both families and review records / Test the source mother with consent / Ask infectious disease today / Observe only
- *It depends on:* volume taken, source mother's infection tests, her drugs, baby's age and illness, time since the feed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: breast milk given to the wrong child; AAP: human milk feeding
- <sub>`pediat-339`, draft</sub>

</details>

<details>
<summary><b>Extreme prematurity</b> (10)</summary>

**Give early low-dose hydrocortisone to an extremely preterm baby to protect the lungs?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No preventive steroid / Early low-dose hydrocortisone course
- *It depends on:* gestation, predicted lung disease risk, infection in the womb, indomethacin exposure, bowel perforation risk, steroids before birth
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AAP: postnatal corticosteroids for chronic lung disease; CPS: postnatal corticosteroids in preterm infants
- *Documents:* [Postnatal Corticosteroids to Prevent or Treat Chronic Lung Disease Following Preterm Birth](https://doi.org/10.1542/peds.2022-057530) (2022)
- <sub>`pediat-185`, checked by an AI acting as a specialist</sub>

**Book retinopathy eye exams for a preterm baby, and when is the first one due?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* First exam at the scheduled age in the unit / Exam before transfer or discharge with a booked follow-up / No exam when outside the screening range
- *It depends on:* gestation at birth, birth weight, age now in weeks, oxygen and breathing support course, planned transfer or discharge date, earlier exam findings
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: retinopathy of prematurity screening
- *Documents:* [Screening Examination of Premature Infants for Retinopathy of Prematurity](https://doi.org/10.1542/peds.2018-3061) (2018)
- <sub>`pediat-186`, checked by an AI acting as a specialist</sub>

**Repeat head ultrasound or order an MRI near term for a very preterm baby?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat ultrasound near term / Ultrasound plus MRI / No more scans
- *It depends on:* gestation at birth, earlier ultrasound findings, head growth, neurologic exam, need for transfer or sedation, parents' wishes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: neuroimaging of the preterm brain; CPS: imaging of the preterm brain
- *Documents:* [Routine Neuroimaging of the Preterm Brain](https://doi.org/10.1542/peds.2020-029082) (2020)
- <sub>`pediat-187`, checked by an AI acting as a specialist</sub>

**Book a specialist development clinic for a baby leaving intensive care, or routine checks?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Specialist clinic with set visits / Specialist clinic plus early intervention now / Routine visits with development screening
- *It depends on:* gestation and birth weight, brain scan findings, early movement exam, chronic lung disease or surgery, family support and distance, local clinic entry rules
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: hospital discharge of the high-risk neonate
- *Documents:* [High-Risk Infant Follow-Up After NICU Discharge: Current Care Models and Future Considerations](https://doi.org/10.1016/j.clp.2022.11.004) (2023)
- <sub>`pediat-316`, draft</sub>

**Give indomethacin on day one to an extremely preterm baby at high risk of a brain bleed?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No preventive drug, gentle handling and early head scan / Preventive indomethacin / Early echo and head scan first, then decide
- *It depends on:* gestation and weight, steroids before birth, born outside a specialist center, low platelets or bleeding, early hydrocortisone planned, unit brain bleed rate
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CPS: brain protection in preterm infants
- <sub>`pediat-317`, draft</sub>

**Continue intensive care or move to comfort care after a severe brain bleed in a preterm baby?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Continue full care / Time-limited trial with a set review date / Limit new treatments / Move to comfort care
- *It depends on:* bleed grade and side, brain tissue damage, gestation, other organ failure, breathing support, parents' values
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: forgoing life-sustaining treatment; AAP: palliative care for children
- <sub>`pediat-188`, checked by an AI acting as a specialist</sub>

**Offer intensive care or comfort care to a baby about to be born at 22 or 23 weeks?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Intensive care / Time-limited trial of intensive care / Comfort care
- *It depends on:* gestation, estimated weight, sex, twin or single, steroids before birth, parents' values
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AAP: periviable birth; ACOG: periviable birth
- <sub>`pediat-026`, checked by an AI acting as a specialist</sub>

**Which oxygen target range for an extremely preterm baby on oxygen?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Usual unit range with tight alarm limits / Higher range near term for eye or lung vessel disease / Automated oxygen control within the usual range
- *It depends on:* gestation, age since birth, eye disease stage, high lung pressure on echo, swings in oxygen level, alarm limits and staffing, skin tone affecting readings
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: oxygen targeting in extremely low birth weight infants
- *Documents:* [Oxygen Targeting in Extremely Low Birth Weight Infants](https://doi.org/10.1542/peds.2016-1576) (2016); [Oxygen saturation targets in neonatal care: A narrative review](https://doi.org/10.1016/j.earlhumdev.2024.106134) (2024)
- <sub>`pediat-328`, draft</sub>

**How many event-free days before a preterm baby with breathing pauses goes home?**

- *When:* Hand over and follow up · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Go home after a set event-free period / Restart the count and stay / Go home on a monitor
- *It depends on:* gestation at birth, age now, last event and whether help was needed, events only with feeds, time off caffeine, home distance and caregiver training
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: apnea of prematurity; CPS: discharge of the preterm infant
- *Documents:* [Apnea of Prematurity](https://doi.org/10.1542/peds.2015-3757) (2016)
- <sub>`pediat-189`, checked by an AI acting as a specialist</sub>

**Send a preterm baby home on nose tube feeds, or stay until all feeds are by mouth?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stay until feeding fully by mouth / Home with nose tube and close support / Stomach feeding tube when progress has stalled
- *It depends on:* age now, share of milk taken by mouth, breathing pauses, weight gain, caregiver training, home visits or video support
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: hospital discharge of the high-risk neonate; CPS: discharge of the preterm infant
- <sub>`pediat-332`, draft</sub>

</details>

<details>
<summary><b>Eye exams in preterm babies</b> (1)</summary>

**Do the due retinopathy eye exam today, or delay it in an unstable preterm baby?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Do it today with monitoring / Take retinal photos for remote review / Delay by set days and rebook
- *It depends on:* last exam findings, weeks since conception, breathing stability, last feed, days overdue, camera available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: retinopathy of prematurity screening
- <sub>`pediat-348`, draft</sub>

</details>

<details>
<summary><b>Faltering weight</b> (1)</summary>

**Order tests for a young child whose weight gain is faltering, or start with feeding changes?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Feeding plan and close weight checks without tests / Targeted tests guided by history and exam / Admit for observed feeding or severe malnutrition
- *It depends on:* weight-for-length or body mass index z score and speed of fall, diet and feeding history, vomiting or diarrhea or other organ signs, development, food insecurity or family stress, exam findings
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP/NASPGHAN: faltering weight
- *Documents:* [Clinical Practice Guideline for Diagnosis and Management of Faltering Weight](https://doi.org/10.1542/peds.2025-075764) (2026)
- <sub>`pediat-190`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Febrile young infant</b> (6)</summary>

**Do a spinal tap in a well-looking feverish baby aged 22 to 28 days with normal blood markers?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Spinal tap plus antibiotics and admission / Spinal tap, antibiotic dose and next-day visit / Admit and observe without spinal tap
- *It depends on:* age in days, inflammatory markers, urine result, preterm birth, herpes risk, access to follow-up
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AAP: febrile infants
- *Documents:* [Evaluation and Management of Well-Appearing Febrile Infants 8 to 60 Days Old](https://doi.org/10.1542/peds.2021-052228) (2021); [Evaluation and Management of Young Febrile Infants: An Overview of the New AAP Guideline](https://doi.org/10.1542/pir.2022-005624) (2023)
- <sub>`pediat-028`, checked by an AI acting as a specialist</sub>

**Do full infection tests when a baby under 22 days had a fever only at home?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Blood, urine and spinal fluid tests plus antibiotics and admission / Tests and hospital observation, antibiotics if abnormal / Repeat temperatures under observation first
- *It depends on:* age in days, how and where temperature was taken, wrapping, appearance, preterm birth, mother's infection or herpes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: febrile infants
- *Documents:* [Evaluation and Management of Well-Appearing Febrile Infants 8 to 60 Days Old](https://doi.org/10.1542/peds.2021-052228) (2021); [Evaluation and Management of Young Febrile Infants: An Overview of the New AAP Guideline](https://doi.org/10.1542/pir.2022-005624) (2023)
- <sub>`pediat-191`, checked by an AI acting as a specialist</sub>

**Skip blood tests in a well feverish baby aged 29 to 60 days who tests positive for a virus?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Full blood and urine tests as usual / Urine test alone with next-day visit / Urine test plus observation in hospital
- *It depends on:* age in days, which virus, urine result, height and length of fever, appearance, preterm birth
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: febrile infants
- *Documents:* [Evaluation and Management of Well-Appearing Febrile Infants 8 to 60 Days Old](https://doi.org/10.1542/peds.2021-052228) (2021)
- <sub>`pediat-192`, checked by an AI acting as a specialist</sub>

**Treat for meningitis when a young baby's spinal tap is bloody?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Meningitis-dose antibiotics until culture is final / Stop when well and cultures stay negative / Repeat the tap in a day or two
- *It depends on:* white to red cell ratio, Gram stain, glucose and protein, rapid virus and bacteria test, antibiotics before the tap, baby's condition
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: febrile infants
- *Documents:* [Evaluation and Management of Well-Appearing Febrile Infants 8 to 60 Days Old](https://doi.org/10.1542/peds.2021-052228) (2021)
- <sub>`pediat-193`, checked by an AI acting as a specialist</sub>

**Treat urine infection by mouth at home or by vein in a well feverish baby aged 29 to 60 days?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Oral antibiotic at home with next-day check / First dose by injection, then oral at home / Admit for IV antibiotics
- *It depends on:* exact age, inflammatory markers, vomiting, blood culture, prenatal kidney scan, next-day visit possible
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: febrile infants; AAP: urinary tract infection
- *Documents:* [Evaluation and Management of Well-Appearing Febrile Infants 8 to 60 Days Old](https://doi.org/10.1542/peds.2021-052228) (2021); [Clinical Practice Guideline for the Diagnosis and Treatment of Urinary Tract Infection in…](https://doi.org/10.1542/peds.2026-078565) (2026)
- <sub>`pediat-194`, checked by an AI acting as a specialist</sub>

**Stop antibiotics at 24 to 36 hours in a feverish baby with negative cultures?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and go home / Stop but watch in hospital / Continue to 48 hours / Complete a course for a found infection
- *It depends on:* hours of incubation, antibiotics before cultures, spinal fluid cells, herpes test, urine result, baby's condition
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: febrile infants
- *Documents:* [Evaluation and Management of Well-Appearing Febrile Infants 8 to 60 Days Old](https://doi.org/10.1542/peds.2021-052228) (2021)
- <sub>`pediat-195`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Fever care at home and ward</b> (1)</summary>

**Wake a sleeping child to check temperature or give fever medicine?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Let the child sleep / Check without waking / Wake for a full check / Seek urgent medical care now
- *It depends on:* age, immune weakness or central line, comfort and breathing, time since last dose, past behavior with fever, drinking, looks unwell or hard to rouse
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: fever and antipyretic use in children
- <sub>`pediat-364`, draft</sub>

</details>

<details>
<summary><b>Fluids in hospital</b> (1)</summary>

**Stop a child's fluids by vein now that drinking has started?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and keep the line capped / Halve the rate and review / Continue until the next check
- *It depends on:* amount drunk, wet diapers, vomiting, weight, blood salts, drugs that need the line
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: maintenance intravenous fluids in children
- <sub>`pediat-368`, draft</sub>

</details>

<details>
<summary><b>Formula and food help</b> (1)</summary>

**Does this child qualify for a special formula through insurance or WIC?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Send the medical form now / Gather missing proof first / Appeal / Use a covered equivalent
- *It depends on:* diagnosis, tests and trials so far, growth record, state rules, formula brand, age
- *AI:* ■ acts. Today: early research
- *Guidance to check:* USDA: WIC food packages; Local policy
- <sub>`pediat-371`, draft</sub>

</details>

<details>
<summary><b>Foster care health</b> (2)</summary>

**Go ahead with vaccines or treatment when the adult present is not the legal guardian?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Treat now as urgent / Get phone or agency consent first / Postpone nonurgent care
- *It depends on:* urgency, written authority or court order, type of care, state law, phone contact with guardian, teenager able to consent alone
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: consent by proxy
- *Documents:* [Consent by Proxy for Nonurgent Pediatric Care](https://doi.org/10.1542/peds.2016-3911) (2017)
- <sub>`pediat-196`, checked by an AI acting as a specialist</sub>

**Continue, simplify or stop several psychiatric drugs in a child new to foster care?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue until records arrive / Taper one drug at a time / Urgent child psychiatry review
- *It depends on:* diagnosis behind each drug, number and doses, weight and movement side effects, trauma history, who can consent, risk of sudden stopping
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AACAP: psychiatric drugs in state custody; AAP: foster care
- *Documents:* [Health Care Issues for Children and Adolescents in Foster Care and Kinship Care](https://doi.org/10.1542/peds.2015-2655) (2015)
- <sub>`pediat-197`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Gender incongruence</b> (2)</summary>

**Start testosterone or estrogen in a teenager with lasting gender incongruence?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Psychosocial support and review / Specialist team assessment with fertility talk / Start hormones where lawful
- *It depends on:* age and puberty stage, how long and how stable, mental health, understanding and fertility wishes, parents' consent, state law and payer rules, conflicting US society and federal positions
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Endocrine Society: gender-dysphoric persons; AAP: gender-diverse children and adolescents
- <sub>`pediat-198`, checked by an AI acting as a specialist</sub>

**Continue, transfer or taper a teenager's hormones when state law or coverage ends care?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Transfer to a lawful clinic / Supervised taper with mental health support / Continue where the law and payer allow
- *It depends on:* state law and end dates, federal Medicaid and CHIP rule, drug and months taken, risk of sudden stopping, mood and suicide risk, lawful care elsewhere
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Endocrine Society: gender-dysphoric persons; CMS: Medicaid and CHIP funding limits
- *Documents:* [HHS ends Medicaid and CHIP funding for sex-rejecting procedures on children (press release)](https://www.hhs.gov/press-room/hhs-ends-medicaid-chip-funding-sex-rejecting-procedures-children.html) (2026)
- <sub>`pediat-199`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Home nursing hours</b> (1)</summary>

**Does this child meet the rules for nursing hours at home, and how many?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Apply for nursing hours / Apply for a paid family caregiver program / Appeal with new records / Use respite care
- *It depends on:* breathing or feeding devices, overnight tasks, trained caregivers, recent admissions, state rules, parents' work and health
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: Medicaid EPSDT benefit; AAP: home health care for children
- <sub>`pediat-376`, draft</sub>

</details>

<details>
<summary><b>Inborn error of metabolism</b> (2)</summary>

**Send in a newborn tonight for an abnormal metabolic screening result?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency visit and specialist call / Same-day clinic with repeat test / Routine repeat test
- *It depends on:* marker and level, sleepiness, vomiting, feeding, age, sibling death
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACMG: newborn screening ACT sheets
- <sub>`pediat-032`, checked by an AI acting as a specialist</sub>

**Repeat a newborn screen taken too early, after a transfusion or in a very preterm baby?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat now / Repeat at a set later age / Repeat after the transfusion effect has passed / Accept the first sample
- *It depends on:* hours of age at sampling, transfusion before sampling, gestation and weight, IV nutrition, sample quality, state program rules
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CLSI: newborn screening in preterm and sick newborns
- *Also faced in:* [Pathology and laboratory](pathology-and-laboratory.md)
- <sub>`pediat-200`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Infant crying and spitting up</b> (4)</summary>

**Order an ultrasound today for a young baby with forceful milky vomiting?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Ultrasound today / Blood salts and transfer to a children's center / Smaller feeds and weight check next day
- *It depends on:* age in weeks, vomit color, weight trend, wet diapers, blood chloride and bicarbonate, recent macrolide
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: vomiting in infants
- *Documents:* [ACR Appropriateness Criteria® Vomiting in Infants](https://doi.org/10.1016/j.jacr.2020.09.002) (2020)
- <sub>`pediat-201`, checked by an AI acting as a specialist</sub>

**Reassure, try probiotic drops or change milk for a well baby with colic?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Reassure with a soothing and respite plan / Probiotic drops trial in a breastfed baby / Short cow's milk-free trial
- *It depends on:* hours of crying, weight gain, breast or formula fed, eczema or blood in stool, caregiver exhaustion, normal exam
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CPS: infantile colic
- <sub>`pediat-202`, checked by an AI acting as a specialist</sub>

**Start a milk-free diet for a well baby with blood-streaked stools?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Watch and keep feeding as before / Mother stops dairy for a few weeks / Special low-allergy formula / Stool tests and same-day visit when unwell
- *It depends on:* amount and length of bleeding, weight gain, breast or formula fed, anal tear, fever or diarrhea, mother's nutrition
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: food allergy
- *Also faced in:* [Allergy and immunology](allergy-and-immunology.md)
- <sub>`pediat-203`, checked by an AI acting as a specialist</sub>

**Put milk back after a few weeks' trial, or stay milk-free to the first birthday?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Put milk back at home within weeks / Stay milk-free, then retry late in the first year / Supervised food challenge after immediate reactions
- *It depends on:* clear improvement or not, type and speed of past reaction, blood in stool, age, growth, cost of special formula
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: food allergy
- <sub>`pediat-204`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Infant RSV prevention</b> (3)</summary>

**Give RSV antibody now, or wait, for a baby born out of season or still in the newborn unit?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Now or within a week of birth in season / Shortly before discharge / Just before the season starts / Early for an outbreak or uncertain follow-up
- *It depends on:* month and local virus activity, expected discharge date, age at season start, mother's vaccine date, unit outbreak, chance of return
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: respiratory syncytial virus prevention; CDC: RSV immunization of infants
- *Documents:* [RSV Immunization Guidance for Infants and Young Children](https://www.cdc.gov/rsv/hcp/vaccine-clinical-guidance/infants-young-children.html); [Nirsevimab Administration](https://www.aap.org/en/patient-care/respiratory-syncytial-virus-rsv-prevention/nirsevimab-administration/)
- <sub>`pediat-205`, checked by an AI acting as a specialist</sub>

**Give RSV antibody to a baby whose mother was vaccinated in pregnancy?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No antibody / Give long-acting antibody
- *It depends on:* days from mother's vaccine to birth, age and season, gestation at birth, heart or lung disease, immune problem, transfusion or bypass
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: respiratory syncytial virus prevention; CDC: RSV immunization of infants
- *Documents:* [Recommendations for the Prevention of Respiratory Syncytial Virus Disease in Infants and…](https://www.immunize.org/wp-content/uploads/official-guidance/AAP_RSV_Technical_Report_2026079049.pdf) (2026); [Respiratory syncytial virus (RSV) recommendations for targeted populations, 2026 through 2027](https://www.aafp.org/assets/image/upload/v1791920857/pdf_2026_through_2027_rsv_guidance.pdf) (2026)
- *Also faced in:* [Public health, travel and occupational medicine](public-health-travel-and-occupational-medicine.md)
- <sub>`pediat-033`, checked by an AI acting as a specialist</sub>

**Give RSV antibody to a child of 8 to 19 months entering a second season?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Nirsevimab before the season / Extra dose after bypass surgery / No antibody
- *It depends on:* birth before 32 weeks, chronic lung or heart disease, immune problem, cystic fibrosis, Native heritage, recent bypass surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: respiratory syncytial virus prevention; CDC: RSV immunization of infants
- *Documents:* [RSV Immunization Guidance for Infants and Young Children](https://www.cdc.gov/rsv/hcp/vaccine-clinical-guidance/infants-young-children.html); [Recommendations for the Prevention of Respiratory Syncytial Virus Disease in Infants and…](https://www.immunize.org/wp-content/uploads/official-guidance/AAP_RSV_Technical_Report_2026079049.pdf) (2026); [Respiratory syncytial virus (RSV) recommendations for targeted populations, 2026 through 2027](https://www.aafp.org/assets/image/upload/v1791920857/pdf_2026_through_2027_rsv_guidance.pdf) (2026)
- <sub>`pediat-206`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Infant whooping cough</b> (1)</summary>

**Admit and treat a young infant with suspected whooping cough before results return?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Test, start azithromycin and recheck next day / Admit with monitoring and azithromycin / Intensive care at a center with ECMO
- *It depends on:* age in weeks, pauses or color change with cough, white cell count, feeding, contact with a coughing person, vaccine in pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: pertussis treatment; AAP: pertussis
- <sub>`pediat-322`, draft</sub>

</details>

<details>
<summary><b>Infantile hemangioma</b> (6)</summary>

**Order a liver ultrasound for a baby with several skin hemangiomas?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Liver ultrasound now / Watch by exam without a scan / Ultrasound plus thyroid and heart tests
- *It depends on:* number of skin lesions, age under 6 months, liver size, heart failure signs, thyroid test, growth
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: infantile hemangiomas
- *Documents:* [Clinical Practice Guideline for the Management of Infantile Hemangiomas](https://doi.org/10.1542/peds.2018-3475) (2019)
- <sub>`pediat-207`, checked by an AI acting as a specialist</sub>

**Scan brain arteries and heart before propranolol for a large facial hemangioma?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Brain and neck MRI plus echo first / Start low dose with monitoring while scans are arranged / Treat without scans when small and single
- *It depends on:* size and segment pattern, eye or airway threat, blood pressure, leg pulses and murmur, chest wall defect, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: infantile hemangiomas; FDA: propranolol oral solution label
- *Documents:* [Clinical Practice Guideline for the Management of Infantile Hemangiomas](https://doi.org/10.1542/peds.2018-3475) (2019)
- <sub>`pediat-208`, checked by an AI acting as a specialist</sub>

**Scope the airway of a baby with a hemangioma over the beard area?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Airway specialist scope now / Start propranolol and scope soon / Watch closely when silent, with return advice
- *It depends on:* noisy breathing or hoarse cry, age in weeks, spread over chin and neck, feeding trouble, growth speed, oxygen level
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: infantile hemangiomas
- *Documents:* [Clinical Practice Guideline for the Management of Infantile Hemangiomas](https://doi.org/10.1542/peds.2018-3475) (2019)
- <sub>`pediat-209`, checked by an AI acting as a specialist</sub>

**Start propranolol for a baby's hemangioma, or watch it?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch with photos / Timolol drops on the skin / Oral propranolol with specialist
- *It depends on:* site near eye or airway, size and growth, ulceration, age in weeks, number of lesions, heart disease or wheeze
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: infantile hemangiomas
- *Documents:* [Clinical Practice Guideline for the Management of Infantile Hemangiomas](https://doi.org/10.1542/peds.2018-3475) (2019)
- *Also faced in:* [Dermatology](dermatology.md), [Plastic surgery and burns](plastic-surgery-and-burns.md)
- <sub>`pediat-062`, checked by an AI acting as a specialist</sub>

**Which treatment for a painful, ulcerated hemangioma in a baby?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Dressings, barrier cream and pain relief / Add oral propranolol / Add timolol drops for a small ulcer / Laser or surgery when drugs fail
- *It depends on:* site, size and depth, bleeding, infection signs, pain with feeding or stool, reasons to avoid beta blockers
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: infantile hemangiomas
- *Documents:* [Clinical Practice Guideline for the Management of Infantile Hemangiomas](https://doi.org/10.1542/peds.2018-3475) (2019)
- <sub>`pediat-210`, checked by an AI acting as a specialist</sub>

**Stop propranolol near the first birthday, or continue longer?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Taper and stop / Continue some months more / Stop at once for low sugar, wheeze or slow heart / Restart after regrowth
- *It depends on:* age, months treated, deep or segmental type, regrowth after a dose cut, side effects, remaining lesion
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: infantile hemangiomas; FDA: propranolol oral solution label
- *Documents:* [Clinical Practice Guideline for the Management of Infantile Hemangiomas](https://doi.org/10.1542/peds.2018-3475) (2019)
- <sub>`pediat-211`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Iron deficiency in children</b> (2)</summary>

**Start iron or test further when a toddler's screening hemoglobin is low?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Trial of iron and recheck / Iron tests first / Blood disorder workup
- *It depends on:* hemoglobin, red cell size, ferritin, cow's milk intake, lead level, thalassemia family history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: iron deficiency and iron deficiency anemia
- *Documents:* [Prevention, Screening, Diagnosis, and Treatment of Iron Deficiency and Iron Deficiency Anemia…](https://doi.org/10.1542/peds.2026-077414) (2026)
- <sub>`pediat-034`, checked by an AI acting as a specialist</sub>

**Which next step when a child's anemia has not improved after a month of oral iron?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Correct dosing and milk, then recheck / Test for celiac disease, blood loss and blood disorders / Intravenous iron / Hematology referral
- *It depends on:* doses really taken, milk intake, dose and timing, ferritin and inflammation, blood loss or heavy periods, celiac or gut disease, thalassemia
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: iron deficiency and iron deficiency anemia
- *Documents:* [Prevention, Screening, Diagnosis, and Treatment of Iron Deficiency and Iron Deficiency Anemia…](https://doi.org/10.1542/peds.2026-077414) (2026)
- <sub>`pediat-212`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Kawasaki disease</b> (4)</summary>

**Call it Kawasaki disease and treat when a child with long fever lacks the full set of signs?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Give immune globulin and aspirin / Repeat tests and echo / Look for another cause
- *It depends on:* days of fever, age under 6 months, eye and mouth signs, inflammatory markers, platelets, echo
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: Kawasaki disease; ACR/Vasculitis Foundation: Kawasaki disease
- *Documents:* [Update on Diagnosis and Management of Kawasaki Disease: A Scientific Statement From the…](https://doi.org/10.1161/cir.0000000000001295) (2024); [Diagnosis, Treatment, and Long-Term Management of Kawasaki Disease: A Scientific Statement for…](https://doi.org/10.1161/cir.0000000000000484) (2017)
- <sub>`pediat-035`, checked by an AI acting as a specialist</sub>

**Treat a child with rash, red eyes and shock for Kawasaki, post-COVID inflammation or toxic shock?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Immune globulin plus steroid / Immune globulin plus antibiotics with toxin cover / Immune globulin, steroid and antibiotics together while tests run
- *It depends on:* recent COVID-19, age, belly pain, heart function and troponin, platelets and lymphocytes, wound or tampon
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: multisystem inflammatory syndrome in children; CDC: multisystem inflammatory syndrome in children
- <sub>`pediat-213`, checked by an AI acting as a specialist</sub>

**Add a second medicine to immune globulin at the start for a child with Kawasaki disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Immune globulin and aspirin / Add a steroid / Add infliximab
- *It depends on:* age under six months, artery size on first echo, inflammatory markers, shock, infection or tuberculosis risk, days of fever
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AHA: Kawasaki disease; ACR/Vasculitis Foundation: Kawasaki disease
- *Documents:* [Update on Diagnosis and Management of Kawasaki Disease: A Scientific Statement From the…](https://doi.org/10.1161/cir.0000000000001295) (2024); [2021 American College of Rheumatology/Vasculitis Foundation Guideline for the Management of…](https://doi.org/10.1002/acr.24838) (2022)
- *Also faced in:* [Rheumatology](rheumatology.md)
- <sub>`pediat-214`, checked by an AI acting as a specialist</sub>

**Which next treatment when fever returns after immune globulin for Kawasaki disease?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Second immune globulin / Infliximab / Steroid / Anakinra or cyclosporine with specialist
- *It depends on:* hours since infusion ended, other fever source, artery change on echo, falling hemoglobin or blood group, first drugs used, macrophage activation signs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: Kawasaki disease; ACR/Vasculitis Foundation: Kawasaki disease
- *Documents:* [Diagnosis, Treatment, and Long-Term Management of Kawasaki Disease: A Scientific Statement for…](https://doi.org/10.1161/cir.0000000000000484) (2017); [Update on Diagnosis and Management of Kawasaki Disease: A Scientific Statement From the…](https://doi.org/10.1161/cir.0000000000001295) (2024); [2021 American College of Rheumatology/Vasculitis Foundation Guideline for the Management of…](https://doi.org/10.1002/acr.24838) (2022)
- *Also faced in:* [Rheumatology](rheumatology.md)
- <sub>`pediat-215`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Late preterm baby</b> (3)</summary>

**Do a car seat breathing test before a small or early baby goes home?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Test in the family's own seat / Skip the test and teach positioning and short trips / Car bed for a known airway problem
- *It depends on:* gestation, birth weight, low muscle tone, heart or airway problem, recent breathing pauses, length of trip
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: transport of preterm and low birth weight infants; CPS: car seat testing
- <sub>`pediat-216`, checked by an AI acting as a specialist</sub>

**Keep a baby born at 32 to 34 weeks in the local nursery, or move to a higher-level unit?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stay with agreed triggers for transfer / Stay with remote specialist support / Move now
- *It depends on:* gestation and weight, breathing support and oxygen need, blood sugar and temperature, nursery level and night staffing, suspected birth defect, distance and weather
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: levels of neonatal care
- *Documents:* [Levels of neonatal care](https://doi.org/10.1542/peds.2012-1999) (2012)
- <sub>`pediat-319`, draft</sub>

**Send home a baby born at 35 or 36 weeks after two days, or keep longer?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with a visit within two days / One or more extra days / Move to special care
- *It depends on:* gestation, full day of good feeds, weight loss, temperature in open crib, bilirubin and sugar trend, breathing pauses
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: late preterm infants
- <sub>`pediat-217`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Lead exposure</b> (3)</summary>

**Test a toddler's blood lead, by fingerstick or vein sample?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Fingerstick test at routine visit / Vein sample now / No test
- *It depends on:* age, home built before 1978 or under renovation, Medicaid enrollment, sibling with raised level, imported spices or cookware, earlier fingerstick result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: childhood lead poisoning prevention; AAP: lead exposure
- *Documents:* [Screening for Elevated Blood Lead Levels in Children and Pregnant Women: US Preventive…](https://doi.org/10.1001/jama.2019.3326) (2019); [Prevention of Childhood Lead Toxicity](https://doi.org/10.1542/peds.2016-1493) (2016)
- <sub>`pediat-063`, checked by an AI acting as a specialist</sub>

**Order belly X-ray and home inspection after a child's first raised vein lead level?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Diet and cleaning advice with timed retest / Home inspection and sibling tests / Belly X-ray plus urgent home inspection
- *It depends on:* vein lead level, eats paint or soil, home age and repairs, siblings, iron and calcium status, imported goods, water source
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: childhood lead poisoning prevention; AAP: lead exposure
- *Documents:* [Prevention of Childhood Lead Toxicity](https://doi.org/10.1542/peds.2016-1493) (2016)
- <sub>`pediat-218`, checked by an AI acting as a specialist</sub>

**Start chelation, or remove the source and retest, for a child with a raised blood lead level?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove source, treat iron lack and retest / Oral chelation with lead-safe housing / Admit for chelation
- *It depends on:* vein blood lead level, vomiting or drowsiness, age, iron status, lead flecks on belly X-ray, lead-safe housing to return to
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: childhood lead poisoning prevention; AAP: lead exposure
- *Documents:* [Prevention of Childhood Lead Toxicity](https://doi.org/10.1542/peds.2016-1493) (2016)
- *Also faced in:* [Public health, travel and occupational medicine](public-health-travel-and-occupational-medicine.md), [Toxicology and poisoning](toxicology-and-poisoning.md)
- <sub>`pediat-064`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Learning and school problems</b> (2)</summary>

**Order reading disorder testing now, or give extra reading help first, for a struggling young reader?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Formal testing now / Structured reading help with a set review date / Both together
- *It depends on:* age and grade, letter-sound skills, family history, hearing and vision, attention, response to help so far, home language
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: learning disabilities, dyslexia and vision
- <sub>`pediat-219`, checked by an AI acting as a specialist</sub>

**Which school plan to request for a child missing class because of a long illness?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* School health plan only / Disability accommodation plan / Special education evaluation / Short-term home teaching with a return date
- *It depends on:* days missed, effect on learning, medicines or care needed at school, stamina, anxiety about school, family's view of privacy
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: special education and disability law in schools
- <sub>`pediat-220`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Leaving hospital safely</b> (2)</summary>

**Let a newborn go home when the family has no suitable car seat?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Lend or supply a seat today / Delay until one arrives / Arrange other safe transport
- *It depends on:* travel plan, seat type and expiry, baby's weight, loan program hours, money, other medical needs
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* AAP: child passenger safety; NHTSA: child restraint use
- <sub>`pediat-353`, draft</sub>

**Who may take this child home when a different adult arrives at discharge?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Release after parent and identity checks / Hold and call the parent / Call social work or security
- *It depends on:* custody papers, parent contact, identity document, child protection involvement, child's response, adult fit to drive
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Joint Commission: infant and child abduction prevention; Local policy
- <sub>`pediat-354`, draft</sub>

</details>

<details>
<summary><b>Long tiredness in teens</b> (1)</summary>

**Which tests for a teenager tired for more than a month?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Sleep and mood plan without tests / Blood count, ferritin, thyroid and mononucleosis tests / Wider tests plus specialist referral
- *It depends on:* sleep hours and screens, mood, weight loss or fever, heavy periods, recent virus, enlarged nodes, medicines or drug use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: myalgic encephalomyelitis/chronic fatigue syndrome
- <sub>`pediat-221`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Measles exposure</b> (1)</summary>

**Give vaccine or immune globulin to a baby exposed to measles?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaccine / Immune globulin / Observe with quarantine advice
- *It depends on:* age in months, time since exposure, vaccine history, immune problem, mother's immunity, outbreak setting
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: measles postexposure prevention; AAP: measles
- *Documents:* [Health Alert Network CDCHAN-00534: Ongoing Measles Transmission in the United States](https://www.cdc.gov/han/php/notices/han00534.html) (2026)
- <sub>`pediat-036`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Missed child visits</b> (1)</summary>

**Text, call or visit the home when a baby has missed checkups?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Text and rebook / Phone call by a nurse / Home visit / Speak to child protection
- *It depends on:* number missed, baby's weight and health risks, vaccines due, past child protection contact, phone and transport, insurance lapse
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: preventive pediatric health care; AAP: medical neglect
- <sub>`pediat-356`, draft</sub>

</details>

<details>
<summary><b>Nasal pressure injury</b> (1)</summary>

**Change the nose mask or prongs when a baby's nasal skin is reddening?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Alternate mask and prongs / Refit with a skin barrier / Switch to high-flow if stable / Call the wound nurse
- *It depends on:* skin stage, fit and size, breathing support needed, hours on one device, barrier in use, weeks at birth
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NPIAP: device-related pressure injury; AWHONN: newborn skin care
- <sub>`pediat-347`, draft</sub>

</details>

<details>
<summary><b>Necrotizing enterocolitis</b> (7)</summary>

**Give probiotics to a very preterm baby to prevent bowel disease?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Do not give / Give only under a unit protocol with parental consent
- *It depends on:* gestation, birth weight, central line, product quality, donor milk supply, parental consent
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: probiotics in preterm infants; FDA: probiotic products in preterm infants
- *Documents:* [Use of Probiotics in Preterm Infants](https://doi.org/10.1542/peds.2021-051485) (2021); [After infant's death, FDA sends new warning about probiotics for premature babies](https://aol.com/infant-death-fda-sends-warning-001827772.html) (2023)
- *Also faced in:* [Nutrition and obesity medicine](nutrition-and-obesity-medicine.md)
- <sub>`pediat-037`, checked by an AI acting as a specialist</sub>

**Use donor milk or preterm formula when a very preterm baby's own mother's milk runs short?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Pasteurized donor milk with fortifier / Preterm formula / Donor milk until a set age, then formula
- *It depends on:* birth weight and gestation, age in weeks, mother's milk supply and lactation help, growth, donor milk supply and cost, parents' consent
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: donor human milk for the high-risk infant
- *Documents:* [Promoting Human Milk and Breastfeeding for the Very Low Birth Weight Infant: Clinical Report](https://doi.org/10.1542/peds.2025-073625) (2026)
- *Also faced in:* [Nutrition and obesity medicine](nutrition-and-obesity-medicine.md)
- <sub>`pediat-222`, checked by an AI acting as a specialist</sub>

**Call the surgeon now for a preterm baby with bowel disease who is getting worse?**

- *When:* Triage · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Surgeon to bedside now / Medical treatment with X-rays every few hours / Transfer to a surgical center now
- *It depends on:* free air on X-ray, fixed bowel loop, falling platelets, acid blood, red or hard belly wall, blood pressure support
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APSA: necrotizing enterocolitis
- <sub>`pediat-223`, checked by an AI acting as a specialist</sub>

**Stop feeds and start antibiotics in a preterm baby with a swollen belly or bloody stool?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Hold feeds and repeat imaging / Hold feeds, antibiotics and surgical call / Continue feeds with close exams
- *It depends on:* gestation, feeding history, belly exam, X-ray or ultrasound findings, breathing pauses, platelet count
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SIS: intra-abdominal infection
- <sub>`pediat-038`, checked by an AI acting as a specialist</sub>

**Order a contrast study when feeds fail weeks after necrotizing enterocolitis?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Contrast enema / Contrast enema plus upper study / Slow feeds and re-examine / Surgeon now if blocked
- *It depends on:* time since illness, repeated swelling or vomiting, blood in stool, stool output, surgery and stoma history, infection signs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`pediat-224`, checked by an AI acting as a specialist</sub>

**Hold milk feeds during a red cell transfusion in a preterm baby?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue feeds / Reduce feeds / Hold feeds around the transfusion
- *It depends on:* gestation and age, hemoglobin before transfusion, feed type and volume, belly exam, earlier bowel disease, blood sugar and line access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`pediat-225`, checked by an AI acting as a specialist</sub>

**How long to continue antibiotics and bowel rest after necrotizing enterocolitis?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Shorter course with early feeds / Standard longer course / Extend and look for abscess
- *It depends on:* disease stage, blood culture, belly exam, X-ray clearing, platelets and C-reactive protein, surgery done
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SIS: intra-abdominal infection
- <sub>`pediat-226`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Newborn blood clot</b> (1)</summary>

**Give a blood thinner, or watch, for a clot around a newborn's umbilical or central line?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat ultrasound without a drug / Anticoagulant with planned line removal / Clot-dissolving drug or surgery for a threatened limb or organ
- *It depends on:* clot site and size, limb or organ at risk, brain bleed, platelets, gestation, whether the line is still needed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH/ISTH: venous thromboembolism in pediatric patients
- *Documents:* [American Society of Hematology/International Society on Thrombosis and Haemostasis 2024…](https://doi.org/10.1182/bloodadvances.2024015328) (2025)
- <sub>`pediat-326`, draft</sub>

</details>

<details>
<summary><b>Newborn brain injury</b> (5)</summary>

**Cool a newborn with only mild brain signs after low oxygen at birth?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Normal temperature and repeat exams inside the window / Cool now / Transfer for brain wave monitoring and decide there
- *It depends on:* gestation, hours since birth, staged neurologic exam, cord blood acidity, brain wave trace, seizures
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: neonatal encephalopathy and hypothermia; CPS: hypothermia for newborns
- *Documents:* [Therapeutic Hypothermia for Neonatal Hypoxic-Ischemic Encephalopathy: Clinical Report](https://doi.org/10.1542/peds.2025-073627) (2026)
- <sub>`pediat-227`, checked by an AI acting as a specialist</sub>

**Continue or withdraw intensive care for a newborn with severe brain injury after cooling?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Continue full care / Wait for repeat exam and MRI / Limit new treatments / Move to comfort care
- *It depends on:* neurologic exam and drugs given, brain wave trace, MRI pattern and timing, days since birth, breathing drive, parents' values
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: forgoing life-sustaining treatment; AAP: neonatal encephalopathy and hypothermia
- *Documents:* [Therapeutic Hypothermia for Neonatal Hypoxic-Ischemic Encephalopathy: Clinical Report](https://doi.org/10.1542/peds.2025-073627) (2026)
- <sub>`pediat-228`, checked by an AI acting as a specialist</sub>

**Cool a baby born at 33 to 35 weeks with signs of brain injury from low oxygen?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Normal temperature and avoid fever / Cool only within a research protocol
- *It depends on:* exact gestation, weight, hours since birth, exam stage, bleeding or low sugar, blood pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: neonatal encephalopathy and hypothermia
- *Documents:* [Therapeutic Hypothermia for Neonatal Hypoxic-Ischemic Encephalopathy: Clinical Report](https://doi.org/10.1542/peds.2025-073627) (2026); [Whole-Body Hypothermia for Neonatal Encephalopathy in Preterm Infants 33 to 35 Weeks'…](https://doi.org/10.1001/jamapediatrics.2024.6613) (2025)
- <sub>`pediat-229`, checked by an AI acting as a specialist</sub>

**Start cooling when a term newborn with brain injury arrives more than six hours after birth?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Cool if under 24 hours, for a small expected benefit / Normal temperature and avoid fever
- *It depends on:* hours since birth, gestational age, exam stage, temperature so far, seizures, bleeding or high lung pressure, parents' informed view
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: neonatal encephalopathy and hypothermia
- *Documents:* [Therapeutic Hypothermia for Neonatal Hypoxic-Ischemic Encephalopathy: Clinical Report](https://doi.org/10.1542/peds.2025-073627) (2026)
- <sub>`pediat-230`, checked by an AI acting as a specialist</sub>

**Start whole-body cooling in a newborn with possible brain injury from low oxygen?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start cooling and transfer / Repeat neurologic exams inside the treatment window / Supportive care at normal temperature
- *It depends on:* gestation, hours since birth, cord blood acidity, Apgar scores, neurologic exam stage, seizures
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AAP: neonatal encephalopathy and hypothermia; AHA/AAP: neonatal resuscitation
- *Documents:* [Therapeutic Hypothermia for Neonatal Hypoxic-Ischemic Encephalopathy: Clinical Report](https://doi.org/10.1542/peds.2025-073627) (2026)
- <sub>`pediat-039`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Newborn diaphragm hernia</b> (2)</summary>

**Offer heart-lung bypass (ECMO) or comfort care to a newborn with a severe diaphragm hernia?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Ventilator and drug care with set limits / Heart-lung bypass as a bridge to repair / Comfort care
- *It depends on:* lung size on scans before birth, liver in the chest, best oxygen and carbon dioxide after birth, heart defect or gene condition, gestation and weight, parents' values
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* Canadian CDH Collaborative: congenital diaphragmatic hernia; ELSO: neonatal respiratory failure
- *Documents:* [Diagnosis and management of congenital diaphragmatic hernia: a clinical practice guideline](https://doi.org/10.1503/cmaj.170206) (2018); [Validation of a Prediction Rule for Mortality in Congenital Diaphragmatic Hernia](https://doi.org/10.1542/peds.2019-2379) (2020); [Development and Validation of Extracorporeal Membrane Oxygenation Mortality-Risk Models for…](https://doi.org/10.1097/MAT.0000000000000716) (2018)
- <sub>`pediat-315`, draft</sub>

**Which breathing support first for a newborn with a known diaphragm hernia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Breathing tube at birth without mask breaths, then gentle ventilation / Own breathing with close watch for mild disease / High-frequency ventilation when gentle settings fail
- *It depends on:* severity on scans before birth, breathing effort at birth, oxygen in the right hand, carbon dioxide, gestation, ventilator pressure needed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Canadian CDH Collaborative: congenital diaphragmatic hernia
- *Documents:* [Diagnosis and management of congenital diaphragmatic hernia: a clinical practice guideline](https://doi.org/10.1503/cmaj.170206) (2018)
- <sub>`pediat-323`, draft</sub>

</details>

<details>
<summary><b>Newborn exam findings</b> (4)</summary>

**Order a hip ultrasound for a baby born breech or with an uncertain hip exam?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No imaging and repeat exams at each visit / Hip ultrasound at about six weeks / Orthopedic referral now for an unstable hip
- *It depends on:* breech position late in pregnancy, hip clunk or unstable hip on exam, family history of hip dysplasia, sex, age in weeks, tight swaddling
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: developmental dysplasia of the hip; AAOS: developmental dysplasia of the hip
- *Documents:* [Detection and Nonoperative Management of Pediatric Developmental Dysplasia of the Hip in…](https://guidelinecentral.com/guideline/1675736) (2022)
- <sub>`pediat-231`, checked by an AI acting as a specialist</sub>

**X-ray, watch or refer a newborn who isn't moving one arm after a hard birth?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Gentle handling and recheck in two weeks / X-ray of collarbone and arm / Early nerve specialist referral / Urgent tests for bone infection
- *It depends on:* hand grip, crunch or lump over collarbone, breathing trouble, droopy eyelid, pain on touch, fever or swelling
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: neonatal brachial plexus palsy
- <sub>`pediat-232`, checked by an AI acting as a specialist</sub>

**Tell parents the sex now, or wait for tests, when a newborn's genitals are unclear?**

- *When:* Diagnose · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Wait, explain and call the specialist team today / Assign with the family after early hormone and chromosome results / Assign now when tests before birth fit the exam
- *It depends on:* gonads felt or not, opening and size, skin darkening, blood pressure and salts, prenatal gene result, parents' wishes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Endocrine Society: congenital adrenal hyperplasia; Pediatric Endocrine Society: differences of sex development
- <sub>`pediat-233`, checked by an AI acting as a specialist</sub>

**Watch or act at once on a boggy scalp swelling after a vacuum birth?**

- *When:* Risk and prognosis · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Head size and vital signs every hour / Intensive care with blood count, clotting and blood ready / Transfuse now, then scan when stable
- *It depends on:* swelling crossing bone lines, head size trend, heart rate and color, blood count, clotting, vitamin K given
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: vacuum delivery devices; ACOG: operative vaginal birth
- *Documents:* [Subgaleal hemorrhage in neonates: a comprehensive review and summary recommendations](https://doi.org/10.1038/s41372-024-02116-w) (2025)
- <sub>`pediat-234`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Newborn falls in hospital</b> (1)</summary>

**Scan the head or observe a newborn who was dropped in hospital?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Observe with timed checks / Head ultrasound or CT / Move to intensive care for monitoring
- *It depends on:* height and surface, swelling or bruising, tone and feeding, bleeding risk or vitamin K, weeks at birth, witnessed or not
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: safe sleep and skin-to-skin care in the newborn; Joint Commission: preventing newborn falls and drops
- <sub>`pediat-351`, draft</sub>

</details>

<details>
<summary><b>Newborn feeding and weight loss</b> (4)</summary>

**Admit a breastfed newborn with a high sodium and marked weight loss?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Supervised milk feeds with repeat sodium in hours / Admit for slow IV correction / Intensive care for seizures, shock or very high sodium
- *It depends on:* sodium level, percent weight loss, alertness, seizures, urine output, bilirubin and glucose
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ABM: supplementary feedings
- <sub>`pediat-235`, checked by an AI acting as a specialist</sub>

**Clip a tongue-tie in a breastfed newborn with painful or poor feeding?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lactation support and recheck / Simple clipping of the front tie / No procedure for lip or hidden back ties
- *It depends on:* latch and milk transfer on an observed feed, nipple pain or damage, weight trend, tongue movement rather than appearance, lactation support tried, bleeding disorder or vitamin K refused
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: ankyloglossia and breastfeeding
- *Documents:* [Identification and Management of Ankyloglossia and Its Effect on Breastfeeding in Infants:…](https://doi.org/10.1542/peds.2024-067605) (2024); [Clinical Consensus Statement: Ankyloglossia in Children](https://doi.org/10.1177/0194599820915457) (2020); [Policy on Management of the Frenulum in Pediatric Patients](https://www.aapd.org/media/Policies) (2026)
- *Also faced in:* [Dental and oral health](dental-and-oral-health.md)
- <sub>`pediat-236`, checked by an AI acting as a specialist</sub>

**Supplement a breastfed newborn who has lost 8 to 10 percent of birth weight?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Lactation help and weight next day / Mother's expressed milk after feeds / Donor milk after feeds / Small formula feeds for a short time
- *It depends on:* hours of age, cesarean or IV fluids in labor, wet and dirty diapers, latch and milk coming in, bilirubin or sodium, mother's wishes
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ABM: supplementary feedings; AAP: breastfeeding
- *Documents:* [Technical Report: Breastfeeding and the Use of Human Milk](https://doi.org/10.1542/peds.2022-057989) (2022); [Policy Statement: Breastfeeding and the Use of Human Milk](https://doi.org/10.1542/peds.2022-057988) (2022)
- *Also faced in:* [Nutrition and obesity medicine](nutrition-and-obesity-medicine.md)
- <sub>`pediat-237`, checked by an AI acting as a specialist</sub>

**See a newborn one, two or three days after leaving hospital?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Visit within a day or two / Visit within three days / Home nurse visit plus clinic later
- *It depends on:* hours of age at discharge, gestation, jaundice gap to treatment, weight loss, first-time breastfeeding, home support
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: hospital stay for healthy term newborns
- <sub>`pediat-238`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Newborn hearing loss</b> (4)</summary>

**Who chases a failed newborn hearing screen when no retest is on record?**

- *When:* Prevent and screen · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Call and book the retest / Ask the baby's doctor to do it at the next visit / Hand to the state hearing program
- *It depends on:* weeks since birth, one or both ears, contacts tried, language, moved area or changed doctor, risk factors
- *AI:* ● recommends. Today: early research
- *Guidance to check:* JCIH: early hearing detection and intervention; CDC: early hearing detection and intervention
- <sub>`pediat-355`, draft</sub>

**Test a newborn for cytomegalovirus after a failed hearing screen or other suspicious signs?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Urine test now / Saliva test now, positive result confirmed in urine / Repeat hearing screen first / No test
- *It depends on:* age under 21 days, repeat hearing screen result, small head or low weight, platelets and liver enzymes, mother's infection in pregnancy, state testing law
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: congenital cytomegalovirus infection; Joint Committee on Infant Hearing: early hearing detection and intervention
- *Documents:* [Care of the Infant With Congenital Cytomegalovirus Infection: Clinical Report](https://doi.org/10.1542/peds.2026-078595) (2026); [AAP Care of the Infant With Congenital Cytomegalovirus Infection Guideline Summary](https://www.guidelinecentral.com/guideline/5272474/) (2026)
- <sub>`pediat-040`, checked by an AI acting as a specialist</sub>

**Test for cytomegalovirus when hearing loss is found after 3 weeks of age?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Test the stored blood spot / Urine test now to rule it out if negative / Move on to gene tests and imaging
- *It depends on:* age, stored newborn blood spot kept or not, small head or other signs, brain imaging, state storage rules, hearing pattern
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: congenital cytomegalovirus infection; Joint Committee on Infant Hearing: early hearing detection and intervention
- *Documents:* [Care of the Infant With Congenital Cytomegalovirus Infection: Clinical Report](https://doi.org/10.1542/peds.2026-078595) (2026)
- <sub>`pediat-239`, checked by an AI acting as a specialist</sub>

**Book a full hearing test for a baby who passed the newborn screen but has risk factors?**

- *When:* Hand over and follow up · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Full test within three months for highest risk / Full test by nine months / Routine checks at well visits
- *It depends on:* family childhood deafness, long intensive care stay, cytomegalovirus, meningitis, hearing-toxic drugs, parent concern
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Joint Committee on Infant Hearing: early hearing detection and intervention
- <sub>`pediat-240`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Newborn herpes</b> (4)</summary>

**Start acyclovir in an ill or feverish newborn before herpes tests return?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Full herpes testing plus acyclovir / Herpes blood and skin tests with close observation / No herpes workup when another cause is clear
- *It depends on:* age in days, skin blisters, seizures, mother's genital lesions, liver enzymes, spinal fluid cells
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: herpes simplex virus infection in newborns
- <sub>`pediat-041`, checked by an AI acting as a specialist</sub>

**Test and treat a well newborn born through active genital herpes sores?**

- *When:* Triage · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Swabs and blood test at about one day, then decide / Full tests with spinal tap plus acyclovir now / Close observation until swab results
- *It depends on:* mother's first or repeat infection, mother's virus type and antibodies, hours since birth, preterm birth, time since waters broke, baby's skin and eyes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: herpes simplex virus infection in newborns
- <sub>`pediat-241`, checked by an AI acting as a specialist</sub>

**Give preventive acyclovir by mouth after a newborn finishes herpes treatment?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Six months of acyclovir with blood counts / Delay until the neutrophil count recovers / No prevention, treat outbreaks
- *It depends on:* type of herpes disease, neutrophil count, kidney function, feeding and vomiting, blood tests possible, earlier skin outbreaks
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: herpes simplex virus infection in newborns
- *Documents:* [UTMB Neonatology Manual](https://www.utmb.edu/pedi_ed/NeonatologyManual/InfectiousDiseases/InfectiousDiseases_print.html)
- <sub>`pediat-242`, checked by an AI acting as a specialist</sub>

**Stop acyclovir at two or three weeks, or extend it, in proven newborn herpes?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop at two weeks for skin disease only / Stop at three weeks after a clear repeat spinal tap / Extend until spinal fluid is clear
- *It depends on:* type of herpes disease, first spinal fluid result, repeat spinal fluid virus test near the end, liver enzymes, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: herpes simplex virus infection in newborns
- *Documents:* [UTMB Neonatology Manual](https://www.utmb.edu/pedi_ed/NeonatologyManual/InfectiousDiseases/InfectiousDiseases_print.html)
- <sub>`pediat-243`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Newborn jaundice</b> (7)</summary>

**Test a jaundiced newborn for G6PD deficiency?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Enzyme test now / Enzyme test now and again in months if normal during hemolysis / No test when another cause explains the rise
- *It depends on:* sudden or late rise, rise despite light therapy, family history or ancestry, antibody test result, recent transfusion or active hemolysis, need for higher-level care
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: hyperbilirubinemia in newborns
- *Documents:* [Clinical Practice Guideline Revision: Management of Hyperbilirubinemia in the Newborn Infant…](https://doi.org/10.1542/peds.2022-058859) (2022)
- <sub>`pediat-244`, checked by an AI acting as a specialist</sub>

**Escalate to intensive care and prepare exchange transfusion for very high bilirubin?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Intensify light therapy and recheck soon / Transfer plus IV fluids and prepare exchange / Exchange transfusion now
- *It depends on:* bilirubin, response to light therapy, drowsiness or arching, hemolysis, gestation, albumin
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AAP: hyperbilirubinemia in newborns
- *Documents:* [Clinical Practice Guideline Revision: Management of Hyperbilirubinemia in the Newborn Infant…](https://doi.org/10.1542/peds.2022-058859) (2022)
- <sub>`pediat-043`, checked by an AI acting as a specialist</sub>

**Give immune globulin to a newborn with blood group disease whose bilirubin keeps rising?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Intensive light therapy and recheck in hours / Add immune globulin / Prepare exchange transfusion, with or without immune globulin
- *It depends on:* positive antibody test, bilirubin against the exchange level, rate of rise under light therapy, hemoglobin, gestation, distance to an exchange center
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: hyperbilirubinemia in newborns
- *Documents:* [Clinical Practice Guideline Revision: Management of Hyperbilirubinemia in the Newborn Infant…](https://doi.org/10.1542/peds.2022-058859) (2022)
- <sub>`pediat-245`, checked by an AI acting as a specialist</sub>

**Start light therapy for this newborn's bilirubin level?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* No treatment and planned recheck / Home light therapy / Hospital light therapy
- *It depends on:* bilirubin, hours of age, gestation, blood group mismatch or hemolysis, albumin, rate of rise
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAP: hyperbilirubinemia in newborns
- *Documents:* [Clinical Practice Guideline Revision: Management of Hyperbilirubinemia in the Newborn Infant…](https://doi.org/10.1542/peds.2022-058859) (2022)
- <sub>`pediat-042`, checked by an AI acting as a specialist</sub>

**Treat at home or readmit a jaundiced baby already discharged who reaches the light therapy level?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home light therapy with daily blood tests / Readmit for intensive light therapy / Feeding help and repeat test in hours if just below the line
- *It depends on:* gestation, hemolysis or illness, level above the treatment line, feeding and weight, quality of home device, daily blood tests possible
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: hyperbilirubinemia in newborns; AAP: phototherapy in newborns
- *Documents:* [Clinical Practice Guideline Revision: Management of Hyperbilirubinemia in the Newborn Infant…](https://doi.org/10.1542/peds.2022-058859) (2022); [Phototherapy to Prevent Severe Neonatal Hyperbilirubinemia in the Newborn Infant 35 or More…](https://doi.org/10.1542/peds.2024-068026) (2024)
- <sub>`pediat-246`, checked by an AI acting as a specialist</sub>

**Stop light therapy now, or continue, in a newborn whose bilirubin is falling?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and test the next day / Continue another half to full day, then test / Stop with a repeat test within hours for hemolysis
- *It depends on:* drop below the starting treatment level, hours of age when started, gestation under 38 weeks, hemolysis, total hours treated, next-day blood test possible
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAP: hyperbilirubinemia in newborns
- *Documents:* [Clinical Practice Guideline Revision: Management of Hyperbilirubinemia in the Newborn Infant…](https://doi.org/10.1542/peds.2022-058859) (2022)
- <sub>`pediat-247`, checked by an AI acting as a specialist</sub>

**Recheck bilirubin within hours, next day or later when a jaundiced newborn is due to go home?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Delay discharge and recheck within hours / Next-day recheck / Recheck in two or three days / Clinical follow-up only
- *It depends on:* gap below treatment line, hours of age, gestation, feeding and weight, sibling treated, hemolysis risk
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAP: hyperbilirubinemia in newborns
- *Documents:* [Clinical Practice Guideline Revision: Management of Hyperbilirubinemia in the Newborn Infant…](https://doi.org/10.1542/peds.2022-058859) (2022)
- <sub>`pediat-044`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Newborn kidney and salts</b> (2)</summary>

**Add minerals or test further for a preterm baby with a raised alkaline phosphatase?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Add phosphate and calcium and recheck / Parathyroid and vitamin D tests first / Bone X-rays and gentle handling / Recheck in weeks
- *It depends on:* phosphate and calcium, alkaline phosphatase trend, birth weight, milk type and fortifier, diuretic or steroid use, fracture or tenderness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: calcium and vitamin D in preterm infants
- <sub>`pediat-248`, checked by an AI acting as a specialist</sub>

**Treat a high potassium in a tiny preterm baby now, or repeat the sample first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat from a line and stop potassium / Calcium plus insulin with glucose / Add inhaled albuterol or diuretic / Dialysis at a kidney center
- *It depends on:* potassium and rate of rise, squeezed or free-flowing sample, ECG change, urine output, gestation and hours since birth, blood sugar
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`pediat-249`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Newborn lines</b> (1)</summary>

**Use, pull back or replace a newborn's central line after this X-ray?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Use as placed / Pull back and repeat the film / Use short term as a peripheral line / Replace
- *It depends on:* tip position, arm or leg position on film, line type, drugs running, heart rhythm changes, other access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* INS: infusion therapy standards; AAP: umbilical catheter use
- <sub>`pediat-344`, draft</sub>

</details>

<details>
<summary><b>Newborn low blood pressure</b> (2)</summary>

**Treat a low blood pressure reading in a preterm baby who otherwise looks well?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch and recheck / Look for cause with echo and blood tests / Start treatment
- *It depends on:* gestation, hours since birth, skin color and refill, urine output, lactate, echo blood flow, cuff or line reading
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`pediat-250`, checked by an AI acting as a specialist</sub>

**Which first treatment for a preterm baby in shock?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Small fluid or blood volume / Dopamine / Epinephrine or norepinephrine / Hydrocortisone
- *It depends on:* cause such as bleeding, infection or open ductus, echo heart function, warm or cold skin, steroid exposure, lactate, vein access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`pediat-251`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Newborn low blood sugar</b> (4)</summary>

**Draw a full hormone sample when a newborn's low sugar lasts past 48 hours?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Sample during the next low, then treat / Sample plus glucagon test / Feed more often and recheck before sampling
- *It depends on:* glucose at the time, hours of age, glucose infusion rate needed, birth size or stress, small penis or midline defect, liver size
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Pediatric Endocrine Society: neonatal hypoglycemia
- *Documents:* [International Guidelines for the Diagnosis and Management of Hyperinsulinism](https://doi.org/10.1159/000531766) (2024)
- <sub>`pediat-252`, checked by an AI acting as a specialist</sub>

**Feed, add sugar gel or start IV glucose for a low sugar in a newborn at risk?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Feed and recheck / Feed plus sugar gel and recheck / IV glucose
- *It depends on:* glucose level, hours of age, symptoms, able to feed, mother's diabetes, birth size or preterm birth
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: neonatal hypoglycemia; Pediatric Endocrine Society: neonatal hypoglycemia
- <sub>`pediat-045`, checked by an AI acting as a specialist</sub>

**Start diazoxide in a newborn with lasting low sugar from too much insulin?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue feeds and IV glucose while it settles / Diazoxide with a diuretic after echo / Octreotide when diazoxide fails or is unsafe / Transfer for gene test, scan and possible surgery
- *It depends on:* hormone sample result, glucose infusion rate needed, birth size or stress, gestation, fluid overload or high lung pressure on echo, platelets
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Pediatric Endocrine Society: neonatal hypoglycemia; FDA: diazoxide label
- *Documents:* [International Guidelines for the Diagnosis and Management of Hyperinsulinism](https://doi.org/10.1159/000531766) (2024)
- <sub>`pediat-253`, checked by an AI acting as a specialist</sub>

**Send home a newborn after early low sugars, or do a fasting test first?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home after several normal sugars before feeds / Fasting test before going home / Stay for hormone and gene tests
- *It depends on:* hours of age, time since IV glucose stopped, sugars before feeds, treatment needed after 48 hours, family history, feeding ability
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Pediatric Endocrine Society: neonatal hypoglycemia; AAP: neonatal hypoglycemia
- <sub>`pediat-254`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Newborn opioid withdrawal</b> (6)</summary>

**Send drug tests on a newborn whose mother may have used drugs?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Talk with the mother and don't test / Test with the mother's agreement / Test urgently for unexplained serious signs
- *It depends on:* whether the result would change care, unexplained signs, mother's own account and clinic tests, consent, state reporting law, hours since birth
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: neonatal opioid withdrawal syndrome
- *Documents:* [Neonatal Opioid Withdrawal Syndrome (Clinical Report)](https://oregonperinatalcollaborative.org/wp-content/uploads/2025/10/AA-of-Peds_Neonatal_Opioid_Withdrawal_Syndrome.pdf)
- <sub>`pediat-255`, checked by an AI acting as a specialist</sub>

**Start medicine for a newborn withdrawing from opioids, or continue comfort care alone?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Comfort care and rooming in / Single as-needed opioid dose / Scheduled opioid treatment
- *It depends on:* feeding, sleep, consolability, opioid type exposure, other drug exposure, parent present
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAP: neonatal opioid withdrawal syndrome
- *Documents:* [Neonatal Opioid Withdrawal Syndrome (Clinical Report)](https://oregonperinatalcollaborative.org/wp-content/uploads/2025/10/AA-of-Peds_Neonatal_Opioid_Withdrawal_Syndrome.pdf)
- <sub>`pediat-046`, checked by an AI acting as a specialist</sub>

**Support breastfeeding when the mother is on methadone or has recently used opioids?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Support breastfeeding / Breastfeed with close shared follow-up / Discard expressed milk until recovery is stable / Donor milk or formula
- *It depends on:* weeks in treatment without relapse, date of last use, HIV status, cracked nipples with hepatitis C, other drugs or alcohol, mother's wishes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: neonatal opioid withdrawal syndrome; ABM: breastfeeding and substance use
- *Documents:* [Neonatal Opioid Withdrawal Syndrome (Clinical Report)](https://oregonperinatalcollaborative.org/wp-content/uploads/2025/10/AA-of-Peds_Neonatal_Opioid_Withdrawal_Syndrome.pdf)
- <sub>`pediat-256`, checked by an AI acting as a specialist</sub>

**Which first medicine for a newborn whose opioid withdrawal isn't settled by comfort care?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Morphine / Methadone / Buprenorphine
- *It depends on:* opioid type, other drug exposure, preterm birth, heart rhythm risk, alcohol content of the product, planned length of stay
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: neonatal opioid withdrawal syndrome
- *Documents:* [Neonatal Opioid Withdrawal Syndrome (Clinical Report)](https://oregonperinatalcollaborative.org/wp-content/uploads/2025/10/AA-of-Peds_Neonatal_Opioid_Withdrawal_Syndrome.pdf)
- <sub>`pediat-257`, checked by an AI acting as a specialist</sub>

**Add a second drug when an opioid alone doesn't control a newborn's withdrawal?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Improve comfort care and look for another cause / Raise the opioid dose / Add clonidine / Add phenobarbital
- *It depends on:* opioid dose reached, benzodiazepine or gabapentin exposure, seizures, blood pressure and heart rate, comfort care really in place, signs of infection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: neonatal opioid withdrawal syndrome
- *Documents:* [Neonatal Opioid Withdrawal Syndrome (Clinical Report)](https://oregonperinatalcollaborative.org/wp-content/uploads/2025/10/AA-of-Peds_Neonatal_Opioid_Withdrawal_Syndrome.pdf)
- <sub>`pediat-258`, checked by an AI acting as a specialist</sub>

**Send home an opioid-exposed newborn now, or keep observing?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Home with early visit and plan of safe care / Observe several more days / Home on a weaning medicine with structured clinic care
- *It depends on:* opioid type and half-life, hours since birth, time since last medicine, feeding and weight, plan of safe care, early visit booked
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: neonatal opioid withdrawal syndrome
- *Documents:* [Neonatal Opioid Withdrawal Syndrome (Clinical Report)](https://oregonperinatalcollaborative.org/wp-content/uploads/2025/10/AA-of-Peds_Neonatal_Opioid_Withdrawal_Syndrome.pdf)
- <sub>`pediat-259`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Newborn polycythemia</b> (1)</summary>

**Do a partial exchange for a newborn with thick blood, or give fluid and watch?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Feed and repeat the vein sample / Fluid by vein and repeat / Partial exchange with saline
- *It depends on:* hematocrit from a vein, jitteriness or fast breathing, blood sugar, hours of age, feeding and hydration, twin transfusion or mother's diabetes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`pediat-325`, draft</sub>

</details>

<details>
<summary><b>Newborn preventive care</b> (3)</summary>

**Accept oral drops or no treatment when parents refuse the newborn vitamin K injection?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Explore concerns and offer the injection again / Repeated oral doses with clear limits explained / Record refusal, teach bleeding signs and delay circumcision
- *It depends on:* reason for refusal, exclusive breastfeeding, mother's seizure or blood-thinning drugs, planned circumcision, liver or gut disease, ability to finish drops
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: vitamin K in newborns; CPS: vitamin K in newborns
- <sub>`pediat-260`, checked by an AI acting as a specialist</sub>

**Which step when parents refuse the newborn eye ointment?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Record refusal after discussion / Test the mother now and review / Explain the legal duty and escalate / Treat the newborn by injection if the mother has untreated gonorrhea
- *It depends on:* mother's gonorrhea and chlamydia tests, prenatal care, state law, type of birth, parents' reasons
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* USPSTF: eye ointment for newborns
- <sub>`pediat-352`, draft</sub>

**Send a well term newborn home one day after birth, or keep for a second day?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home at one day with a visit within two days / Stay a second day / Home with a nurse visit next day
- *It depends on:* feeding and weight, bilirubin and hemolysis risk, infection risk factors, hours of age at screening tests, first baby or social concerns, visit booked
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: hospital stay for healthy term newborns
- <sub>`pediat-334`, draft</sub>

</details>

<details>
<summary><b>Newborn pulmonary hypertension</b> (3)</summary>

**Transfer now for heart-lung bypass (ECMO) when a newborn's oxygen stays low?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Call and transfer early / Optimise ventilation and nitric oxide with set limits / Not a candidate, continue local care or comfort care
- *It depends on:* oxygenation index and trend, gestation and weight, brain bleed, reversible cause, blood pressure support, travel time
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ELSO: neonatal respiratory failure; AHA/ATS: pediatric pulmonary hypertension
- <sub>`pediat-261`, checked by an AI acting as a specialist</sub>

**Start nitric oxide before the echo in a term newborn with very low oxygen?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Expand lungs and get echo first / Start nitric oxide while echo is on its way / Start prostaglandin and call cardiology
- *It depends on:* oxygen in right hand and foot, chest X-ray, breathing support and lung expansion, leg pulses, prenatal heart scan, time to echo
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ATS: pediatric pulmonary hypertension; CPS: inhaled nitric oxide in newborns
- <sub>`pediat-262`, checked by an AI acting as a specialist</sub>

**Which next drug when nitric oxide isn't enough for a newborn with high lung pressure?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Sildenafil / Milrinone / Raise blood pressure first / Prostaglandin to relieve the right heart
- *It depends on:* right and left heart function on echo, blood pressure, lung expansion, liver and kidney function, direction of ductus flow, bleeding
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ATS: pediatric pulmonary hypertension
- <sub>`pediat-263`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Newborn research consent</b> (1)</summary>

**Enroll a sick newborn in a trial in the first hours after birth, and how to ask?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Short talk and consent now / Ask before birth, then confirm after / Enroll under an approved emergency consent exception where law allows, then ask parents promptly about continuing / Do not enroll and give standard care
- *It depends on:* trial entry rules met, hours left to start, parents' condition and presence, proven care given either way, talk before birth, ethics board rules
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* FDA: clinical investigations involving children; AAP: ethical conduct of drug studies in children
- <sub>`pediat-327`, draft</sub>

</details>

<details>
<summary><b>Newborn resuscitation</b> (5)</summary>

**Give saline, blood or no extra fluid to a pale newborn who isn't responding to resuscitation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No extra fluid and recheck other causes / Saline / Emergency red cells
- *It depends on:* known bleeding from placenta or cord, skin color and pulses, heart rate after epinephrine, gestation, uncrossmatched blood on hand, other cause such as collapsed lung
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/AAP: neonatal resuscitation
- *Documents:* [Part 5: Neonatal Resuscitation: 2025 American Heart Association and American Academy of…](https://doi.org/10.1161/cir.0000000000001367) (2025)
- <sub>`pediat-264`, checked by an AI acting as a specialist</sub>

**Suction the windpipe of a limp newborn born through thick meconium, or start breaths first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Start mask breaths without suction / Suction through a tube when breaths don't move the chest / Skin-to-skin if crying and active
- *It depends on:* breathing and tone, heart rate, chest movement with mask breaths, visible blockage, time since birth, staff airway skill
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/AAP: neonatal resuscitation
- *Documents:* [Part 5: Neonatal Resuscitation: 2025 American Heart Association and American Academy of…](https://doi.org/10.1161/cir.0000000000001367) (2025)
- <sub>`pediat-265`, checked by an AI acting as a specialist</sub>

**Which step next when mask breaths don't move a newborn's chest?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refit mask, reposition, clear airway and raise pressure / Laryngeal mask / Breathing tube
- *It depends on:* chest movement and heart rate, head position and mask leak, blocked airway, gestation and weight, jaw or airway defect, staff airway skill
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/AAP: neonatal resuscitation
- *Documents:* [Part 5: Neonatal Resuscitation: 2025 American Heart Association and American Academy of…](https://doi.org/10.1161/cir.0000000000001367) (2025)
- <sub>`pediat-266`, checked by an AI acting as a specialist</sub>

**Give epinephrine down the breathing tube, or wait for a line in the umbilical vein?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Umbilical vein or bone needle dose / Breathing tube dose while the line is placed / Improve breaths and compressions first
- *It depends on:* heart rate after effective breaths and compressions, time to get a line, tube position, team skill, gestation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/AAP: neonatal resuscitation
- *Documents:* [Part 5: Neonatal Resuscitation: 2025 American Heart Association and American Academy of…](https://doi.org/10.1161/cir.0000000000001367) (2025)
- <sub>`pediat-267`, checked by an AI acting as a specialist</sub>

**Stop resuscitation when a newborn still has no heartbeat after prolonged full effort?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Continue and recheck for reversible causes / Stop and give comfort care
- *It depends on:* minutes since birth, steps completed, gestation, reversible causes, access to cooling, family wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/AAP: neonatal resuscitation
- *Documents:* [Part 5: Neonatal Resuscitation: 2025 American Heart Association and American Academy of…](https://doi.org/10.1161/cir.0000000000001367) (2025)
- <sub>`pediat-047`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Newborn seizures</b> (4)</summary>

**Treat seizures flagged on a newborn's bedside EEG, or confirm on expert review first?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat now / Get urgent expert EEG read / Keep monitoring without medicine
- *It depends on:* EEG pattern and duration, visible movements, artifact, glucose and calcium, brain injury risk, drugs given
- *AI:* ▲ informs. Today: authorized product, such as Ceribell Clarity algorithm
- *Guidance to check:* ACNS: continuous EEG monitoring in neonates
- *Documents:* [Treatment of seizures in the neonate: Guidelines and consensus-based recommendations-Special…](https://doi.org/10.1111/epi.17745) (2023)
- <sub>`pediat-048`, checked by an AI acting as a specialist</sub>

**Try vitamin B6 in a newborn whose seizures resist two drugs?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Trial with brain wave monitoring / Send tests and treat at once / Continue standard drugs
- *It depends on:* brain wave pattern, response to drugs, family history or parents related, blood acidity, brain injury explaining seizures, breathing support ready
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ILAE: neonatal seizures
- *Documents:* [Treatment of seizures in the neonate: Guidelines and consensus-based recommendations-Special…](https://doi.org/10.1111/epi.17745) (2023)
- <sub>`pediat-268`, checked by an AI acting as a specialist</sub>

**Which second drug when phenobarbital doesn't stop a newborn's seizures?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Levetiracetam / Phenytoin or fosphenytoin / Midazolam or lidocaine with heart monitoring / Carbamazepine or another sodium channel blocker for a likely channel gene epilepsy
- *It depends on:* cause, heart disease, blood pressure, breathing support, family history of newborn seizures, liver function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ILAE: neonatal seizures
- *Documents:* [Treatment of seizures in the neonate: Guidelines and consensus-based recommendations-Special…](https://doi.org/10.1111/epi.17745) (2023)
- <sub>`pediat-269`, checked by an AI acting as a specialist</sub>

**Stop seizure medicine before a newborn goes home?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop before discharge / Go home on one drug with a stop date / Continue for epilepsy
- *It depends on:* cause short-lived or lasting, days since last seizure, proven or suspected epilepsy, neurologic exam, number of drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ILAE: neonatal seizures
- *Documents:* [Treatment of seizures in the neonate: Guidelines and consensus-based recommendations-Special…](https://doi.org/10.1111/epi.17745) (2023)
- <sub>`pediat-270`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Newborn sepsis</b> (11)</summary>

**Give preventive fluconazole to an extremely preterm baby with a central line?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No preventive drug / Fluconazole while the line is in
- *It depends on:* birth weight, gestation, unit candida rate, central line days, wide-spectrum antibiotic use, liver enzymes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: candidiasis
- *Documents:* [Clinical Practice Guideline for the Management of Candidiasis: 2016 Update by the Infectious…](https://doi.org/10.1093/cid/civ933) (2016)
- <sub>`pediat-271`, checked by an AI acting as a specialist</sub>

**Start antibiotics in a preterm baby in intensive care whose breathing pauses increase?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Adjust caffeine or breathing support and recheck in hours / Cultures only / Cultures plus antibiotics
- *It depends on:* heart rate pattern score, central line, temperature instability, feeding tolerance, blood count, recent vaccines, breathing support and caffeine
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* Local policy
- <sub>`pediat-050`, checked by an AI acting as a specialist</sub>

**Start antibiotics soon after birth in a baby of 35 weeks or more with infection risk factors?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Routine care / Blood culture and close checks / Blood culture plus antibiotics
- *It depends on:* gestation, mother's highest temperature, hours since waters broke, group B strep status, antibiotics in labor, baby's condition
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AAP: early-onset sepsis; AAP: group B streptococcal disease in infants
- *Documents:* [Management of Neonates Born at ≥35 0/7 Weeks' Gestation With Suspected or Proven Early-Onset…](https://doi.org/10.1542/peds.2018-2894) (2018); [Management of Infants at Risk for Group B Streptococcal Disease](https://doi.org/10.1542/peds.2019-1881) (2019)
- <sub>`pediat-049`, checked by an AI acting as a specialist</sub>

**Start antifungal treatment in a sick preterm baby before cultures return?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Take cultures and wait / Take cultures and start now / Change antibiotics only and recheck
- *It depends on:* birth weight, wide-spectrum antibiotics, central line, falling platelets, candida on skin or in urine, no response to antibiotics
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* IDSA: candidiasis
- <sub>`pediat-272`, checked by an AI acting as a specialist</sub>

**Do a spinal tap before antibiotics in a newborn with suspected late infection?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Tap with cultures, then antibiotics / Antibiotics now and tap once stable / No tap unless blood culture is positive
- *It depends on:* breathing and heart stability, platelets, seizures or drowsiness, blood culture result, antibiotics already given, gestation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`pediat-273`, checked by an AI acting as a specialist</sub>

**Act on a rising heart rate pattern score in a preterm baby who still looks well?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Examine now and recheck the score in hours / Blood culture and blood count, no antibiotic yet / Cultures plus antibiotics
- *It depends on:* score level and speed of rise, gestation and age, central line, breathing pauses or feed intolerance, recent surgery, vaccine or eye exam, blood count
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* Local policy
- <sub>`pediat-313`, draft</sub>

**Remove a newborn's central line, or treat through it, after a positive blood culture?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove now / Keep, treat and repeat cultures daily / Remove if cultures stay positive
- *It depends on:* germ found, repeat cultures, blood pressure, other vein access, line type, clot or heart valve infection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: catheter-related infection; IDSA: candidiasis
- *Documents:* [Clinical practice guidelines for the diagnosis and management of intravascular…](https://doi.org/10.1086/599376) (2009); [Clinical Practice Guideline for the Management of Candidiasis: 2016 Update by the Infectious…](https://doi.org/10.1093/cid/civ933) (2016)
- <sub>`pediat-274`, checked by an AI acting as a specialist</sub>

**Which first antibiotics for suspected late infection in a baby with a central line?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Anti-staphylococcal penicillin plus aminoglycoside / Vancomycin plus aminoglycoside / Add wider Gram-negative cover
- *It depends on:* age in days, gestation, line type and site, earlier resistant germs, unit resistance pattern, kidney function, meningitis or bowel signs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`pediat-275`, checked by an AI acting as a specialist</sub>

**Stop antibiotics in a preterm newborn once early blood cultures stay negative?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop / Continue a short while and review daily / Complete a treatment course
- *It depends on:* hours of negative culture, culture volume, breathing and blood pressure support, spinal fluid result, reason for preterm birth
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: early-onset sepsis
- *Documents:* [Management of Neonates Born at ≤34 6/7 Weeks' Gestation With Suspected or Proven Early-Onset…](https://doi.org/10.1542/peds.2018-2896) (2018)
- <sub>`pediat-051`, checked by an AI acting as a specialist</sub>

**Stop antibiotics when cultures are clean but C-reactive protein is still raised in a newborn?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop / Continue and repeat the exam and tests next day / Complete a set course
- *It depends on:* hours of negative culture, culture volume, antibiotics before culture, baby's condition, protein trend, other cause such as surgery or bowel disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: early-onset sepsis
- *Documents:* [Management of Neonates Born at ≤34 6/7 Weeks' Gestation With Suspected or Proven Early-Onset…](https://doi.org/10.1542/peds.2018-2896) (2018); [Management of Neonates Born at ≥35 0/7 Weeks' Gestation With Suspected or Proven Early-Onset…](https://doi.org/10.1542/peds.2018-2894) (2018)
- <sub>`pediat-276`, checked by an AI acting as a specialist</sub>

**Change a preterm baby's umbilical line to a longer-lasting line, or keep it?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Keep within the unit time limit / Replace with a longer-lasting central line / Remove and use a small vein line
- *It depends on:* days in place, tip position, weeks of IV nutrition left, milk feeds so far, blood sampling needs, clot or infection signs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: central line infection prevention in neonatal intensive care
- <sub>`pediat-331`, draft</sub>

</details>

<details>
<summary><b>Newborn surgical emergencies</b> (4)</summary>

**Order a contrast enema or rectal biopsy when a newborn passes no meconium by 48 hours?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Watch and re-examine within hours if well / Contrast enema / Rectal biopsy / Surgeon now if swollen or vomiting green
- *It depends on:* belly swelling, green vomiting, anus position, gestation, mother's magnesium or opioids, X-ray pattern, Down syndrome or family history
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: vomiting in infants; APSA: Hirschsprung disease
- <sub>`pediat-277`, checked by an AI acting as a specialist</sub>

**Pass a stomach tube and X-ray, or keep trying feeds, when a newborn drools and chokes?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Stop feeds, pass tube and X-ray now / Swallow assessment if tube passes / Transfer head up with suction if tube stops
- *It depends on:* drooling, choking or blue spells with feeds, extra fluid before birth, tube passes or stops, gas in stomach on X-ray, other birth defects
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`pediat-278`, checked by an AI acting as a specialist</sub>

**Treat as cystic fibrosis before the sweat test in a newborn with meconium blockage?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Start specialist care and enzymes while tests run / Repeat screen and gene test first / Wait for sweat test
- *It depends on:* newborn screen result, gene test, weight and age for sweat test, fatty stool, family history, bowel surgery done
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Cystic Fibrosis Foundation: cystic fibrosis diagnosis
- <sub>`pediat-279`, checked by an AI acting as a specialist</sub>

**What to do before transfer for a newborn with bowel outside the belly?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cover bowel, drain stomach, IV fluid and transfer now / Reposition bowel and call surgeon at once if dark / Protect sac and check heart and sugar first
- *It depends on:* sac present or not, bowel color and twist, temperature, blood sugar, breathing, gestation, heart defect signs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`pediat-280`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Newborn unit beds</b> (1)</summary>

**Which baby moves to step-down or a local hospital when newborn intensive care is full?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Move the most stable baby / Send back to the home hospital / Open an overflow bed / Divert new transfers
- *It depends on:* breathing support, recent events, feeding stage, pending operations, family distance, skills at the other unit
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: levels of neonatal care
- <sub>`pediat-349`, draft</sub>

</details>

<details>
<summary><b>Oxygen alarms in newborns</b> (1)</summary>

**Change the oxygen alarm limits for a newborn whose monitor keeps alarming?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Keep limits and refit the sensor / Adjust limits or delay by order / Treat the cause of the dips
- *It depends on:* weeks at birth, on oxygen or room air, target range ordered, true dips on the trace, sensor fit, nurse staffing
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Joint Commission: clinical alarm safety; AAP: oxygen targeting in extremely low birth weight infants
- <sub>`pediat-345`, draft</sub>

</details>

<details>
<summary><b>Parent mental health</b> (1)</summary>

**Who acts when a mother screens positive for depression at her baby's visit?**

- *When:* Risk and prognosis · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Same-day crisis assessment / Warm handoff to her doctor / Referral with a call in a week
- *It depends on:* answer to the self-harm item, score, support at home, current treatment, bond with the baby, her own doctor
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: perinatal depression in pediatric practice; ACOG: perinatal mental health screening
- <sub>`pediat-357`, draft</sub>

</details>

<details>
<summary><b>Parents refusing treatment</b> (2)</summary>

**Honor a mature teenager's refusal of life-saving treatment that parents support?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Respect refusal and plan comfort care / Time-limited trial with ethics help / Treat over objection with ethics and legal review
- *It depends on:* chance of cure, treatment already endured, understanding and depression, state law on minors, parents' view, time available
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: informed consent and refusal in pediatrics
- *Documents:* [Informed Consent in Decision-Making in Pediatric Practice](https://doi.org/10.1542/peds.2016-1485) (2016)
- <sub>`pediat-281`, checked by an AI acting as a specialist</sub>

**Seek a court order when parents refuse treatment that could save their child's life?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Keep negotiating with ethics support / Agree an alternative plan / Report and seek court order / Treat as emergency
- *It depends on:* chance of cure, urgency, burden of treatment, reasons for refusal, child's own view, acceptable alternatives
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: informed consent and refusal in pediatrics
- *Documents:* [Recognizing and Responding to Medical Neglect: Clinical Report](https://doi.org/10.1542/peds.2026-079368) (2026); [Informed Consent in Decision-Making in Pediatric Practice](https://doi.org/10.1542/peds.2016-1485) (2016)
- <sub>`pediat-052`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Patent ductus arteriosus</b> (3)</summary>

**Close an open ductus in a preterm baby or wait for it to close by itself?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch and repeat echo / Medicine to close it / Catheter closure / Surgical closure
- *It depends on:* gestation, age in days, duct size and heart strain on echo, ventilator need, kidney function, bleeding or gut disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: patent ductus arteriosus in preterm infants
- *Documents:* [Patent Ductus Arteriosus in Preterm Infants](https://doi.org/10.1542/peds.2025-071425) (2025)
- <sub>`pediat-053`, checked by an AI acting as a specialist</sub>

**Close the ductus by catheter or surgery, or keep watching, when medicine has failed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep watching with repeat echo / Second medicine course / Catheter closure / Surgical closure
- *It depends on:* weight and age, duct size and shape on echo, heart strain, ventilator need, kidney and bowel health, distance to a catheter center
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: patent ductus arteriosus in preterm infants; FDA: Amplatzer Piccolo Occluder label
- *Documents:* [Patent Ductus Arteriosus in Preterm Infants](https://doi.org/10.1542/peds.2025-071425) (2025); [FDA news in pediatrics: December 2025](https://www.contemporarypediatrics.com/view/fda-news-in-pediatrics-december-2025) (2026)
- <sub>`pediat-282`, checked by an AI acting as a specialist</sub>

**Which medicine to close an open ductus in a preterm baby: ibuprofen, acetaminophen or indomethacin?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ibuprofen / Acetaminophen / Indomethacin / No medicine and watch
- *It depends on:* age in days, kidney function and urine output, platelets and bleeding, bowel disease, recent hydrocortisone, liver enzymes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: patent ductus arteriosus in preterm infants; CPS: patent ductus arteriosus in preterm infants
- *Documents:* [Patent Ductus Arteriosus in Preterm Infants](https://doi.org/10.1542/peds.2025-071425) (2025)
- <sub>`pediat-283`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Preterm feeding</b> (2)</summary>

**Offer a preterm baby the first breast or bottle feed today, or stay with tube feeds?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Offer the breast / Offer a slow-flow bottle / Non-feeding sucking and tube feeds / Ask the feeding therapist
- *It depends on:* weeks since conception, breathing support, hunger cues, color or heart rate dips, weight gain, mother's wishes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: care of the preterm infant; ASHA: feeding in the newborn unit
- <sub>`pediat-336`, draft</sub>

**Measure stomach residuals before each feed, or only when the belly looks wrong?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Stop routine checks / Check only with belly signs / Keep routine checks for this baby
- *It depends on:* belly size and feel, vomiting, blood in stool, feed volume, weeks at birth, breathing support
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: preterm infant nutrition; Local policy
- <sub>`pediat-337`, draft</sub>

</details>

<details>
<summary><b>Respiratory distress syndrome</b> (9)</summary>

**Take the breathing tube out of an extremely preterm baby today, or wait?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Tube out to CPAP or nasal ventilation today / Improve caffeine, fluid and lungs, then retry in days / Short steroid course first, then tube out
- *It depends on:* gestation and weight now, oxygen and pressure need, carbon dioxide, breathing during a short trial, earlier failed attempts, caffeine or steroid given
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: noninvasive respiratory support in preterm infants
- *Documents:* [Automated prediction of extubation success in extremely preterm infants: the APEX multicenter…](https://doi.org/10.1038/s41390-022-02210-9) (2023)
- <sub>`pediat-312`, draft</sub>

**Give surfactant to a preterm baby whose oxygen need rises on CPAP?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue CPAP and recheck soon / Raise CPAP pressure and recheck / Give surfactant now, staying on CPAP if possible / Intubate, give surfactant and ventilate
- *It depends on:* gestation, inspired oxygen, work of breathing, chest X-ray or lung ultrasound, hours of age, staff skill
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* CPS: surfactant replacement therapy; AAP: surfactant replacement therapy
- *Documents:* [Surfactant replacement therapy for preterm and term neonates with respiratory distress](https://doi.org/10.1542/peds.2013-3443) (2014)
- <sub>`pediat-054`, checked by an AI acting as a specialist</sub>

**Needle, chest drain or watch for a collapsed lung in a newborn?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with close monitoring / Needle drainage / Chest drain
- *It depends on:* size and tension on light test, X-ray or ultrasound, blood pressure and heart rate, breathing support, gestation, oxygen need, transfer planned
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`pediat-284`, checked by an AI acting as a specialist</sub>

**Which next step when a preterm baby tires on CPAP?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fix mask fit and raise pressure / Mask or nasal ventilation / Intubate and ventilate
- *It depends on:* carbon dioxide and pH, oxygen need, pauses, mask fit and pressure, surfactant already given, collapsed lung or infection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: noninvasive respiratory support in preterm infants
- <sub>`pediat-285`, checked by an AI acting as a specialist</sub>

**Switch a preterm baby to high-frequency ventilation when carbon dioxide or pressures stay high?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Adjust volume-targeted breaths / Give or repeat surfactant and reassess / High-frequency ventilation
- *It depends on:* carbon dioxide and pH, tidal volume and pressure, oxygen need, air leak, tube position and leak, blood pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`pediat-286`, checked by an AI acting as a specialist</sub>

**Which way to give surfactant to a preterm baby who is breathing on CPAP?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Thin catheter during CPAP / Tube, surfactant, then tube out / Laryngeal mask in a larger baby / Tube and stay ventilated
- *It depends on:* gestation and weight, breathing effort, oxygen need, staff skill, comfort drugs needed, chance of staying off the ventilator
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CPS: surfactant replacement therapy; AAP: surfactant replacement therapy
- *Documents:* [Surfactant replacement therapy for preterm and term neonates with respiratory distress](https://doi.org/10.1542/peds.2013-3443) (2014)
- <sub>`pediat-287`, checked by an AI acting as a specialist</sub>

**Which comfort drugs before a planned breathing tube in a newborn?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No drugs in an emergency / Opioid plus atropine / Opioid, atropine and a muscle relaxant
- *It depends on:* urgency, vein access, gestation, blood pressure, airway expected to be difficult, plan to remove the tube soon after surfactant
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: premedication for nonemergency intubation in newborns
- <sub>`pediat-329`, draft</sub>

**Stop caffeine at 33 to 34 weeks, or continue it, in a preterm baby without recent pauses?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and watch in hospital / Continue a few more weeks / Go home on caffeine with follow-up
- *It depends on:* age now, last event, breathing support, feeding skill, heart rate, planned discharge date
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: apnea of prematurity; FDA: caffeine citrate label
- *Documents:* [Apnea of Prematurity](https://doi.org/10.1542/peds.2015-3757) (2016)
- <sub>`pediat-288`, checked by an AI acting as a specialist</sub>

**Stop CPAP in a stable preterm baby near 32 weeks, or continue for longer?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop now and watch / Lower the pressure, then stop / Continue for a set time to help lung growth
- *It depends on:* age now, oxygen need, CPAP pressure, breathing pauses, weight gain, nose injury
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: noninvasive respiratory support in preterm infants
- <sub>`pediat-330`, draft</sub>

</details>

<details>
<summary><b>Return to child care</b> (1)</summary>

**Send a child back to child care after pink eye, lice, diarrhea or a rash?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Return now / Return after a set point / Stay home and be seen
- *It depends on:* illness and days since onset, fever, diapered or not, drooling sores, treatment started, outbreak at the center, local rules
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: managing infectious diseases in child care and schools; CDC: exclusion guidance for schools and child care
- <sub>`pediat-372`, draft</sub>

</details>

<details>
<summary><b>Rooming-in</b> (1)</summary>

**Keep the newborn in the mother's room tonight, or care for the baby in the nursery?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stay with the mother and check often / Nursery between feeds / Helper stays awake in the room
- *It depends on:* mother's sedation or exhaustion, help in the room, feeding plan, baby's checks due, past drop or sleep event
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: safe sleep and skin-to-skin care in the newborn; AWHONN: newborn falls
- <sub>`pediat-350`, draft</sub>

</details>

<details>
<summary><b>Routine ward checks</b> (1)</summary>

**Let a stable child sleep without overnight vital signs?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Skip the night set / Look and count breaths only / Keep full checks
- *It depends on:* early warning score trend, time since admission, oxygen need, drugs that slow breathing, infant or older, nurse or parent concern
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: care of hospitalized children; Choosing Wisely: pediatric hospital medicine
- <sub>`pediat-369`, draft</sub>

</details>

<details>
<summary><b>Safe sleep and infant death</b> (2)</summary>

**Which sleep plan with a breastfeeding parent who intends to share a bed with the baby?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Separate flat surface in the same room / Bedside sleeper within reach / Room sharing plus a risk-lowering plan for falling asleep together
- *It depends on:* baby's age, preterm birth or low weight, smoking, alcohol or sedating drugs, sofa or soft bedding, parent's reasons
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: sleep-related infant deaths; ABM: bedsharing and breastfeeding
- *Documents:* [Sleep-Related Infant Deaths: Updated 2022 Recommendations for Reducing Infant Deaths in the…](https://doi.org/10.1542/peds.2022-057990) (2022)
- <sub>`pediat-289`, checked by an AI acting as a specialist</sub>

**Which checks for brothers and sisters after a baby dies suddenly in sleep?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Grief support and safe sleep review / Add ECG and heart referral / Hospital observation for a surviving twin / Add metabolic or gene tests
- *It depends on:* autopsy and scene findings, surviving twin, family fainting or young deaths, metabolic screen, signs of injury, next pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: sudden unexpected infant death
- <sub>`pediat-290`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Severely ill child</b> (3)</summary>

**Move a ward child to intensive care when the early warning score climbs?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bedside review and recheck within the hour / Move now / Extra nurse and treatment on ward
- *It depends on:* score and trend, breathing support, blood pressure, alertness, parent or nurse worry, usual baseline
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AAP/SCCM: pediatric intensive care admission
- <sub>`pediat-291`, checked by an AI acting as a specialist</sub>

**Choose a neck breathing tube, a home mask ventilator or comfort care for a child who can't come off support?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Tracheostomy and home ventilation / Long-term mask ventilation at home / Time-limited trial / Comfort care
- *It depends on:* underlying diagnosis and its likely course, burden of treatment, family values, child's distress, home nursing, trial results so far
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: palliative care for children; ATS: pediatric chronic home invasive ventilation
- <sub>`pediat-055`, checked by an AI acting as a specialist</sub>

**Write a no-resuscitation and symptom plan for a child with a life-limiting illness?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Full treatment for now / Selected treatments with symptom plan / Comfort care with no resuscitation
- *It depends on:* illness course, family and child's wishes, disagreement, school and ambulance rules, symptoms expected, state form
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: palliative care for children; AAP: do-not-resuscitate orders in children
- <sub>`pediat-292`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Sick-visit scheduling</b> (1)</summary>

**Which sick child gets one of the last clinic slots today?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* See today / Tomorrow with a call tonight / Video visit / Emergency department
- *It depends on:* age, fever and for how long, breathing, drinking and wet diapers, chronic illness, parent concern
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: pediatric telephone triage; Local policy
- <sub>`pediat-358`, draft</sub>

</details>

<details>
<summary><b>Skin infection in children</b> (3)</summary>

**Admit a child with peeling, painful red skin from staph, or treat at home?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with tablets and next-day visit / Ward with antibiotic by vein / Burn unit
- *It depends on:* age, area affected, lips or mouth sores, drinking and pain, new medicines, fever
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: Staphylococcus aureus infections
- <sub>`pediat-293`, checked by an AI acting as a specialist</sub>

**Which next step for a child's swollen, tender neck node?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch and recheck / Oral antibiotic for staph and strep / Ultrasound and drainage / Tests for cat scratch or mycobacteria
- *It depends on:* days and size, softening, tooth or scalp source, cat contact, weight loss or collarbone site, looks ill
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`pediat-294`, checked by an AI acting as a specialist</sub>

**Which next treatment when head lice survive a first store-bought product?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat correctly / Different cream or lotion / Ivermectin by mouth / Wet combing
- *It depends on:* live lice seen or only eggs, product use and repeat timing, age and weight, local resistance, household treated, cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: head lice
- *Documents:* [Head Lice](https://doi.org/10.1542/peds.2022-059282) (2022)
- <sub>`pediat-295`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Skin-to-skin holding</b> (1)</summary>

**Hold this ventilated preterm baby skin to skin today?**

- *When:* Monitor · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Hold now with two staff / Hold later after lines or tube are secured / Hand touch only today
- *It depends on:* weeks at birth and age in days, breathing tube security, lines in place, swings with handling, staff to help, parent's health
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: skin-to-skin care in the newborn unit
- <sub>`pediat-335`, draft</sub>

</details>

<details>
<summary><b>Sleep problems in children</b> (3)</summary>

**Order a video EEG for night-time screaming or thrashing, or reassure?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Reassure with safety advice / Home video and review / Video EEG / Sleep study
- *It depends on:* time of night, several events a night, same movements each time, recall, daytime spells, sleep loss or snoring, home video
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AASM: non-respiratory indications for polysomnography in children
- <sub>`pediat-296`, checked by an AI acting as a specialist</sub>

**Give iron to a child with restless sleep or leg discomfort and a low-normal ferritin?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Oral iron and recheck / Intravenous iron after oral failure / Sleep habits and medicine review alone
- *It depends on:* ferritin and recent infection, child's own words for discomfort, family history, sleep loss, medicines that worsen it, diet
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASM: restless legs syndrome
- *Documents:* [Treatment of restless legs syndrome and periodic limb movement disorder: an American Academy…](https://doi.org/10.5664/jcsm.11390) (2025)
- <sub>`pediat-297`, checked by an AI acting as a specialist</sub>

**Give melatonin or use a behavior plan for a healthy child who cannot fall asleep?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Behavior plan alone / Behavior plan plus short melatonin trial / Look for another sleep disorder first
- *It depends on:* age, bedtime routine and screens, anxiety or ADHD, snoring or leg discomfort, product quality, safe storage from siblings
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASM: behavioral insomnia in children; AASM: melatonin in children
- <sub>`pediat-298`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Sports clearance</b> (3)</summary>

**Clear a teenager for sport, or hold for heart tests, after the preseason exam?**

- *When:* Prevent and screen · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Clear / Clear for now with a planned test / Hold for ECG and echo / Hold and refer to cardiology
- *It depends on:* fainting or chest pain during exercise, family sudden death under 50, murmur or Marfan features, blood pressure, ECG if done, intensity of sport
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: preparticipation physical evaluation; AHA: cardiovascular screening of young athletes
- *Documents:* [Clinical Considerations for Competitive Sports Participation for Athletes With Cardiovascular…](https://doi.org/10.1161/cir.0000000000001297) (2025)
- <sub>`pediat-066`, checked by an AI acting as a specialist</sub>

**Clear a teenager with one kidney for contact sport?**

- *When:* Prevent and screen · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Clear with kidney guard advice / Clear for lower contact sport only / Kidney specialist view first
- *It depends on:* function of the remaining kidney, kidney position or shape, sport and position played, protective gear, family and teen values
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: preparticipation physical evaluation
- <sub>`pediat-299`, checked by an AI acting as a specialist</sub>

**Let a teenager with epilepsy swim, climb or ride in competition?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Clear with trained supervision / Clear for other sports only / Hold until seizures are controlled
- *It depends on:* months without seizures, warning before seizures, type of seizure, doses missed, one-to-one supervision, risk if seizure occurs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: preparticipation physical evaluation; Epilepsy Foundation: sports and safety
- <sub>`pediat-300`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Swallowed or inhaled object</b> (2)</summary>

**Watch or remove a coin stuck in a child's food pipe?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat X-ray in hours / Endoscopy within a day / Emergency removal
- *It depends on:* hours stuck, drooling or breathing signs, level in food pipe, past food pipe surgery, coin or battery on X-ray, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NASPGHAN: swallowed objects in children; ACR: swallowed or inhaled object in a child
- *Documents:* [ACR Appropriateness Criteria® Ingested or Aspirated Foreign Body-Child](https://doi.org/10.1016/j.jacr.2025.12.013) (2026)
- <sub>`pediat-301`, checked by an AI acting as a specialist</sub>

**Scan for artery damage after a button battery is removed from a child's food pipe?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT or MRI of vessels before feeding / Observe in hospital with repeat endoscopy / Home with strict bleeding advice
- *It depends on:* hours stuck, burn depth and level, direction of negative side, any bleeding, voice change, days since removal
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NASPGHAN: swallowed objects in children
- *Documents:* [Button battery ingestion clinical practice guidelines: An APSA Quality and Safety Committee…](https://doi.org/10.1016/j.jpedsurg.2026.163128) (2026)
- <sub>`pediat-302`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Teen confidentiality</b> (3)</summary>

**Treat a teenager for infection or give birth control without telling a parent?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Treat privately under state law / Treat and help the teen tell a parent / Refer to a confidential clinic / Get parent consent
- *It depends on:* state law and age, service asked for, understanding shown, abuse or coercion, insurance bill sent home, safe adult available
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: confidentiality in adolescent care; SAHM: confidentiality
- *Documents:* [Confidentiality in the Care of Adolescents: Policy Statement](https://doi.org/10.1542/peds.2024-066326) (2024)
- <sub>`pediat-303`, checked by an AI acting as a specialist</sub>

**Release or block sensitive notes and results in the online record parents can open?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Release to teen only / Block this item with a recorded reason / Release to both after teen agrees
- *It depends on:* who holds the login, teen's age and state law, type of result, risk at home, federal information sharing rules, teen's wish
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: health information technology and adolescent confidentiality
- *Documents:* [Principles for Health Information Technology to Support and Protect Adolescent…](https://doi.org/10.1542/peds.2025-075747) (2026)
- <sub>`pediat-304`, checked by an AI acting as a specialist</sub>

**Tell parents what a teenager disclosed in confidence?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Keep private and encourage sharing / Tell parents with the teen present / Break confidence and report
- *It depends on:* danger to self or others, age and maturity, sexual partner's age, state law, abuse concern, record portal access
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: confidentiality in adolescent care; SAHM: confidentiality
- *Documents:* [Confidentiality in the Care of Adolescents: Policy Statement](https://doi.org/10.1542/peds.2024-066326) (2024)
- <sub>`pediat-056`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Teen depression</b> (4)</summary>

**Send a teenager who screens positive for suicide risk to emergency care, or make a safety plan?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Safety plan, lethal means counseling and follow-up within days / Same-day mental health evaluation / Emergency department now
- *It depends on:* current thoughts with plan or intent, recent attempt or self-harm, access to guns or medicines, agitation or substance use, adult able to supervise, rapid mental health follow-up
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AAP: suicide and suicide risk in adolescents
- *Documents:* [Suicide and Suicide Risk in Adolescents](https://doi.org/10.1542/peds.2023-064800) (2024)
- <sub>`pediat-305`, checked by an AI acting as a specialist</sub>

**Start an antidepressant or talk therapy first for a depressed teenager?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Active support and recheck / Talk therapy / Antidepressant with close checks / Talk therapy plus antidepressant
- *It depends on:* severity score, suicidal thoughts, bipolar family history, past treatment, therapy access, anxiety
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: adolescent depression; FDA: antidepressant boxed warning
- *Documents:* [Guidelines for Adolescent Depression in Primary Care (GLAD-PC): Part II. Treatment and Ongoing…](https://doi.org/10.1542/peds.2017-4082) (2018)
- <sub>`pediat-057`, checked by an AI acting as a specialist</sub>

**Which antidepressant should a pediatrician start first in a depressed teenager?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fluoxetine / Escitalopram / Sertraline / Psychiatry advice before starting
- *It depends on:* age and approved use, anxiety, past or family response, bipolar signs, other drugs and heart rhythm risk, suicidal thoughts
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: adolescent depression; FDA: antidepressant drug labels
- *Documents:* [Guidelines for Adolescent Depression in Primary Care (GLAD-PC): Part II. Treatment and Ongoing…](https://doi.org/10.1542/peds.2017-4082) (2018)
- <sub>`pediat-306`, checked by an AI acting as a specialist</sub>

**Keep a depressed teenager in primary care, or hand over to psychiatry?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue in clinic with therapist / Shared care with psychiatry phone advice / Psychiatry takes over / Same-day crisis care
- *It depends on:* severity trend, suicidal thoughts or self-harm, response after weeks at full dose, psychosis or mania signs, substance use, wait time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: adolescent depression
- *Documents:* [Guidelines for Adolescent Depression in Primary Care (GLAD-PC): Part II. Treatment and Ongoing…](https://doi.org/10.1542/peds.2017-4082) (2018)
- <sub>`pediat-307`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Teen mental health boarding</b> (1)</summary>

**Where should a teenager in crisis wait when no psychiatric bed is free?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pediatric ward with a safety plan / Emergency department safe room / Home with intensive outpatient care / Distant unit
- *It depends on:* self-harm risk, medical needs, behavior, days waiting, safe rooms and sitters, home safety
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: boarding of youth with mental health emergencies; AACAP: psychiatric emergencies in youth
- <sub>`pediat-360`, draft</sub>

</details>

<details>
<summary><b>Teen sexual health visit</b> (2)</summary>

**Report a teenager's sexual relationship because of a partner's age or pressure?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* No report and private counseling / Call child protection line for advice / Report now with teen told first
- *It depends on:* both ages, state consent and reporting law, force, gifts or threats, partner in authority, teen's safety and trust
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: confidentiality in adolescent care; SAHM: confidentiality
- *Documents:* [Confidentiality in the Care of Adolescents: Policy Statement](https://doi.org/10.1542/peds.2024-066326) (2024)
- <sub>`pediat-308`, checked by an AI acting as a specialist</sub>

**Which next step after a teenager's positive pregnancy test in clinic?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency check for pain or bleeding / Neutral options talk and early referral / Prenatal visit / Abortion care referral where lawful
- *It depends on:* weeks pregnant, pain or bleeding, teen's wishes, state law on minors, abuse or coercion, trusted adult, medicines taken
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: options counseling for pregnant adolescents; ACOG: adolescent pregnancy
- <sub>`pediat-309`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Teen substance use</b> (2)</summary>

**Give brief advice or refer for treatment after a teenager's positive substance use screen?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Brief advice and follow-up / Motivational counseling in clinic / Refer to treatment program
- *It depends on:* substance and frequency, screening score, driving or riding while impaired, mental health, school function, wish for confidentiality
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAP: substance use screening and brief intervention
- <sub>`pediat-067`, checked by an AI acting as a specialist</sub>

**Offer buprenorphine to a teenager with opioid use disorder?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Start buprenorphine and give naloxone today / Specialist start within days, with naloxone now / Methadone program where allowed / Monthly naltrexone after withdrawal
- *It depends on:* age, fentanyl or other opioid, past overdose, withdrawal signs, pregnancy, consent law and family support
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: medication for adolescent opioid use disorder; ASAM: opioid use disorder
- *Documents:* [The ASAM National Practice Guideline for the Treatment of Opioid Use Disorder: 2020 Focused…](https://doi.org/10.1097/adm.0000000000000633) (2020); [Clinical Practice Guideline: Assessment and Treatment of Adolescents and Young Adults With…](https://doi.org/10.1016/j.jaac.2025.08.006) (2026)
- <sub>`pediat-068`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Ward room allocation</b> (1)</summary>

**Which child gets the last single room on the ward?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Give to the highest infection risk / Give to the weakest immune system / Pair children with the same virus
- *It depends on:* suspected virus or rash, immune weakness, diapers or coughing, end-of-life care, shared-room match by test result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: isolation precautions; AAP: infection prevention in pediatric settings
- <sub>`pediat-359`, draft</sub>

</details>

<details>
<summary><b>Warmth for newborns</b> (3)</summary>

**Rewarm and recheck a cool newborn, or look for infection?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Skin to skin and recheck / Radiant warmer and check sugar / Full assessment for infection now
- *It depends on:* size of the drop, baby's age, room and bath timing, feeding and tone, risk of infection at birth, blood sugar
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: early-onset sepsis; AWHONN: newborn thermoregulation
- <sub>`pediat-341`, draft</sub>

**Give the first bath now, or delay it?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Bathe now / Wait until the next day / Leave to the family at home
- *It depends on:* hours since birth, temperature, blood sugar, mother's HIV or hepatitis B status, first feed done, family wishes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AWHONN: newborn bathing; AAP: newborn skin care
- <sub>`pediat-342`, draft</sub>

**Move a preterm baby from incubator to open crib today?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Move today with timed checks / Lower incubator heat first / Wait and retry in days
- *It depends on:* weight and recent gain, temperature in a cooled incubator, breathing pauses, feeding progress, room temperature
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: care of the hospitalized preterm infant; AWHONN: newborn thermoregulation
- <sub>`pediat-340`, draft</sub>

</details>

<details>
<summary><b>Well-child screening and safety</b> (2)</summary>

**Advise locked storage, or removal, of guns kept in a child's home?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Lock, unload and give a free lock / Store outside the home / General leaflet for all
- *It depends on:* gun in home and how kept, child's age, depression or suicidal thoughts, other homes visited, parent openness, state storage law
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: firearm injury prevention
- *Documents:* [Implementation of a Secure Firearm Storage Program in Pediatric Primary Care: A Cluster…](https://doi.org/10.1001/jamapediatrics.2024.3274) (2024)
- <sub>`pediat-310`, checked by an AI acting as a specialist</sub>

**Order a cholesterol test in a healthy child at the preteen visit?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Nonfasting test for all / Test only with risk factors / No test now
- *It depends on:* family high cholesterol or early heart disease, unknown family history, obesity or diabetes, puberty timing, fasting, parents' view of uncertain benefit
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: lipid screening in childhood; USPSTF: lipid disorders in children
- *Documents:* [Screening for Lipid Disorders in Children and Adolescents: US Preventive Services Task Force…](https://doi.org/10.1001/jama.2023.11330) (2023)
- <sub>`pediat-311`, checked by an AI acting as a specialist</sub>

</details>

## Documents behind this page

207 of 366 decisions name a document. When one of these changes, the decisions that use it need another look.

<details>
<summary>See all 136 documents</summary>

| Document | From | Decisions | How far AI read it |
| :--- | :--- | ---: | :--- |
| [Clinical Practice Guideline Revision: Management of Hyperbilirubinemia in the Newborn Infant 35 or More Weeks of Gestation](https://doi.org/10.1542/peds.2022-058859) (2022) | AAP | 7 | AI saw it only in search results |
| [Part 5: Neonatal Resuscitation: 2025 American Heart Association and American Academy of Pediatrics Guidelines for Cardiopulmonary Resuscitation and Emergency Cardiovascular Care](https://doi.org/10.1161/cir.0000000000001367) (2025) | AHA/AAP | 7 | AI read the summary |
| [The evaluation of suspected child physical abuse](https://doi.org/10.1542/peds.2015-0356) (2015) | AAP | 7 | AI read the summary |
| [Clinical Practice Guideline for the Management of Infantile Hemangiomas](https://doi.org/10.1542/peds.2018-3475) (2019) | AAP | 6 | AI read the summary |
| [Evaluation and Management of Well-Appearing Febrile Infants 8 to 60 Days Old](https://doi.org/10.1542/peds.2021-052228) (2021) | AAP | 6 | AI read the summary |
| [Neonatal Opioid Withdrawal Syndrome (Clinical Report)](https://oregonperinatalcollaborative.org/wp-content/uploads/2025/10/AA-of-Peds_Neonatal_Opioid_Withdrawal_Syndrome.pdf) | AAP | 6 | AI opened the full text |
| [Clinical Practice Guideline for the Diagnosis and Treatment of Urinary Tract Infection in Children From 8 Days to 5 Years of Age](https://doi.org/10.1542/peds.2026-078565) (2026) | AAP | 5 | AI read the summary |
| [Clinical Practice Guideline for the Diagnosis, Evaluation, and Treatment of Attention-Deficit/Hyperactivity Disorder in Children and Adolescents](https://doi.org/10.1542/peds.2019-2528) (2019) | AAP | 5 | AI read the summary |
| [Therapeutic Hypothermia for Neonatal Hypoxic-Ischemic Encephalopathy: Clinical Report](https://doi.org/10.1542/peds.2025-073627) (2026) | AAP | 5 | AI read the summary |
| [Bronchiolitis: Recommendations for diagnosis, monitoring and management of children one to 24 months of age](https://cps.ca/en/documents/position/bronchiolitis) (2021) | CPS | 4 | AI saw it only in search results |
| [Changes in the Management of Children With Brief Resolved Unexplained Events (BRUEs)](https://doi.org/10.1542/peds.2019-0375) (2019) | Multicenter study of AAP guideline | 4 | AI read the summary |
| [Clinical Practice Guideline for Screening and Management of High Blood Pressure in Children and Adolescents](https://doi.org/10.1542/peds.2017-1904) (2017) | AAP | 4 | AI read the summary |
| [Clinical practice guideline: the diagnosis, management, and prevention of bronchiolitis](https://doi.org/10.1542/peds.2014-2742) (2014) | AAP | 4 | AI read the summary |
| [Congenital Syphilis - STI Treatment Guidelines](https://www.cdc.gov/std/treatment-guidelines/congenital-syphilis.htm) (2021) | CDC | 4 | AI opened the full text |
| [Treatment of seizures in the neonate: Guidelines and consensus-based recommendations-Special report from the ILAE Task Force on Neonatal Seizures](https://doi.org/10.1111/epi.17745) (2023) | ILAE | 4 | AI read the summary |
| [2017 Infectious Diseases Society of America Clinical Practice Guidelines for the Diagnosis and Management of Infectious Diarrhea](https://doi.org/10.1093/cid/cix669) (2017) | IDSA | 3 | AI read the summary |
| [Care of the Infant With Congenital Cytomegalovirus Infection: Clinical Report](https://doi.org/10.1542/peds.2026-078595) (2026) | AAP | 3 | AI read the summary |
| [Centers for Disease Control and Prevention Guideline on the Diagnosis and Management of Mild Traumatic Brain Injury Among Children](https://doi.org/10.1001/jamapediatrics.2018.2853) (2018) | CDC | 3 | AI saw it only in search results |
| [Confidentiality in the Care of Adolescents: Policy Statement](https://doi.org/10.1542/peds.2024-066326) (2024) | AAP | 3 | AI read the summary |
| [Guidelines for Adolescent Depression in Primary Care (GLAD-PC): Part II. Treatment and Ongoing Management](https://doi.org/10.1542/peds.2017-4082) (2018) | GLAD-PC Steering Group | 3 | AI read the summary |
| [Identification, Evaluation, and Management of Children With Autism Spectrum Disorder](https://doi.org/10.1542/peds.2019-3447) (2020) | AAP | 3 | AI read the summary |
| [Patent Ductus Arteriosus in Preterm Infants](https://doi.org/10.1542/peds.2025-071425) (2025) | AAP | 3 | AI read the summary |
| [Prevention of Childhood Lead Toxicity](https://doi.org/10.1542/peds.2016-1493) (2016) | AAP | 3 | AI read the summary |
| [Providing a Primary Care Medical Home for Children and Youth With Cerebral Palsy](https://doi.org/10.1542/peds.2022-060055) (2022) | AAP | 3 | AI read the summary |
| [Surfactant replacement therapy for preterm and term neonates with respiratory distress](https://doi.org/10.1542/peds.2013-3443) (2014) | AAP | 3 | AI read the summary |
| [The diagnosis and management of acute otitis media](https://doi.org/10.1542/peds.2012-3488) (2013) | AAP | 3 | AI read the summary |
| [Update on Diagnosis and Management of Kawasaki Disease: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000001295) (2024) | AHA | 3 | AI read the summary |
| [2020 Focused Updates to the Asthma Management Guidelines: A Report from the National Asthma Education and Prevention Program Coordinating Committee Expert Panel Working Group](https://doi.org/10.1016/j.jaci.2020.10.003) (2020) | NIH | 2 | AI read the summary |
| [2021 American College of Rheumatology/Vasculitis Foundation Guideline for the Management of Kawasaki Disease](https://doi.org/10.1002/acr.24838) (2022) | ACR-Rheum/Vasculitis Foundation | 2 | AI opened the full text |
| [Apnea of Prematurity](https://doi.org/10.1542/peds.2015-3757) (2016) | AAP | 2 | AI read the summary |
| [Clinical Practice Guideline for the Management of Candidiasis: 2016 Update by the Infectious Diseases Society of America](https://doi.org/10.1093/cid/civ933) (2016) | IDSA | 2 | AI read the summary |
| [Clinical Practice Guideline: Maintenance Intravenous Fluids in Children](https://doi.org/10.1542/peds.2018-3083) (2018) | AAP | 2 | AI read the summary |
| [Clinical Practice Guidelines by the Infectious Diseases Society of America (IDSA), American Academy of Neurology (AAN), and American College of Rheumatology (ACR): 2020 Guidelines for the Prevention, Diagnosis and Treatment of Lyme Disease](https://doi.org/10.1093/cid/ciaa1215) (2021) | IDSA/AAN/ACR | 2 | AI read the summary |
| [Diagnosis and management of congenital diaphragmatic hernia: a clinical practice guideline](https://doi.org/10.1503/cmaj.170206) (2018) | Canadian CDH Collaborative | 2 | AI read the summary |
| [Diagnosis, Treatment, and Long-Term Management of Kawasaki Disease: A Scientific Statement for Health Professionals From the American Heart Association](https://doi.org/10.1161/cir.0000000000000484) (2017) | AHA | 2 | AI read the summary |
| [European Society for Paediatric Gastroenterology, Hepatology and Nutrition/North American Society for Pediatric Gastroenterology, Hepatology and Nutrition guidelines for treatment of functional constipation in children aged 0-18 years](https://doi.org/10.1002/jpn3.70447) (2026) | ESPGHAN/NASPGHAN | 2 | AI read the summary |
| [Evaluation and Management of Young Febrile Infants: An Overview of the New AAP Guideline](https://doi.org/10.1542/pir.2022-005624) (2023) | Pediatr Rev overview of AAP guideline | 2 | AI read the summary |
| [Genetic Evaluation of the Child With Intellectual Disability or Global Developmental Delay: Clinical Report](https://doi.org/10.1542/peds.2025-072219) (2025) | AAP | 2 | AI read the summary |
| [Informed Consent in Decision-Making in Pediatric Practice](https://doi.org/10.1542/peds.2016-1485) (2016) | AAP | 2 | AI read the summary |
| [International Guidelines for the Diagnosis and Management of Hyperinsulinism](https://doi.org/10.1159/000531766) (2024) | International expert consensus | 2 | AI read the summary |
| [Management of Neonates Born at ≤34 6/7 Weeks' Gestation With Suspected or Proven Early-Onset Bacterial Sepsis](https://doi.org/10.1542/peds.2018-2896) (2018) | AAP | 2 | AI read the summary |
| [Management of Neonates Born at ≥35 0/7 Weeks' Gestation With Suspected or Proven Early-Onset Bacterial Sepsis](https://doi.org/10.1542/peds.2018-2894) (2018) | AAP | 2 | AI read the summary |
| [Postnatal Corticosteroids to Prevent or Treat Chronic Lung Disease Following Preterm Birth](https://doi.org/10.1542/peds.2022-057530) (2022) | AAP | 2 | AI read the summary |
| [Postpartum Tuberculosis: A Diagnostic and Therapeutic Challenge](https://doi.org/10.1155/2016/3793941) (2016) | Case report and review | 2 | AI saw it only in search results |
| [Prevention, Screening, Diagnosis, and Treatment of Iron Deficiency and Iron Deficiency Anemia in Infants, Children, and Adolescents: Clinical Report](https://doi.org/10.1542/peds.2026-077414) (2026) | AAP | 2 | AI read the summary |
| [Promoting Optimal Development: Identifying Infants and Young Children With Developmental Disorders Through Developmental Surveillance and Screening](https://doi.org/10.1542/peds.2019-3449) (2020) | AAP | 2 | AI read the summary |
| [RSV Immunization Guidance for Infants and Young Children](https://www.cdc.gov/rsv/hcp/vaccine-clinical-guidance/infants-young-children.html) | CDC | 2 | AI saw it only in search results |
| [Recognizing and Responding to Medical Neglect: Clinical Report](https://doi.org/10.1542/peds.2026-079368) (2026) | AAP | 2 | AI read the summary |
| [Recommendations for the Prevention of Respiratory Syncytial Virus Disease in Infants and Children: Technical Report](https://www.immunize.org/wp-content/uploads/official-guidance/AAP_RSV_Technical_Report_2026079049.pdf) (2026) | AAP | 2 | AI saw it only in search results |
| [Respiratory syncytial virus (RSV) recommendations for targeted populations, 2026 through 2027](https://www.aafp.org/assets/image/upload/v1791920857/pdf_2026_through_2027_rsv_guidance.pdf) (2026) | AAFP | 2 | AI saw it only in search results |
| [Sleep-Related Infant Deaths: Updated 2022 Recommendations for Reducing Infant Deaths in the Sleep Environment](https://doi.org/10.1542/peds.2022-057990) (2022) | AAP | 2 | AI read the summary |
| [Society for Developmental and Behavioral Pediatrics Clinical Practice Guideline for the Assessment and Treatment of Children and Adolescents with Complex Attention-Deficit/Hyperactivity Disorder](https://doi.org/10.1097/dbp.0000000000000770) (2020) | SDBP | 2 | AI read the summary |
| [Surviving Sepsis Campaign International Guidelines for the Management of Sepsis and Septic Shock in Children 2026](https://doi.org/10.1097/pcc.0000000000003927) (2026) | SCCM | 2 | AI read the summary |
| [UTMB Neonatology Manual](https://www.utmb.edu/pedi_ed/NeonatologyManual/InfectiousDiseases/InfectiousDiseases_print.html) | University of Texas Medical Branch | 2 | AI saw it only in search results |
| [What's New in the Guidelines (perinatal HIV guidelines, June 25, 2026)](https://clinicalinfo.hiv.gov/en/node/9453) (2026) | HHS | 2 | AI saw it only in search results |
| [2017 ACC/AHA/HRS Guideline for the Evaluation and Management of Patients With Syncope: Executive Summary: A Report of the American College of Cardiology/American Heart Association Task Force on Clinical Practice Guidelines and the Heart Rhythm Society](https://doi.org/10.1161/cir.0000000000000498) (2017) | ACC/AHA/HRS | 1 | AI saw it only in search results |
| [2025 Clinical Practice Guideline Update by the Infectious Diseases Society of America on Group A Streptococcal Pharyngitis: Risk Assessment Using Clinical Scoring Systems in Children and Adults](https://doi.org/10.1093/cid/ciaf668) (2026) | IDSA | 1 | AI read the summary |
| [2026 Clinical Practice Guideline Update by the Infectious Diseases Society of America and the Pediatric Infectious Diseases Society on The Management of Community-Acquired Pneumonia in Infants and Children Older than 3 Months of Age: The Use of Chest Ultrasound in Children with Parapneumonic Effusion](https://doi.org/10.1093/cid/ciag187) (2026) | IDSA/PIDS | 1 | AI read the summary |
| [2026 Clinical Practice Guideline Update by the Infectious Diseases Society of America and the Pediatric Infectious Diseases Society on The Management of Community-Acquired Pneumonia in Infants and Children Older than 3 Months of Age: The Use of Pleural Fluid Drainage versus Observation](https://doi.org/10.1093/cid/ciag188) (2026) | IDSA/PIDS | 1 | AI read the summary |
| [2026 Clinical Practice Guideline Update by the Infectious Diseases Society of America and the Pediatric Infectious Diseases Society on The Management of Community-acquired Pneumonia in Infants and Children Older than 3 Months of Age: The Use of tPa and DNase or tPa Alone for Fibrinolysis](https://doi.org/10.1093/cid/ciag191) (2026) | IDSA/PIDS | 1 | AI read the summary |
| [AAP Care of the Infant With Congenital Cytomegalovirus Infection Guideline Summary](https://www.guidelinecentral.com/guideline/5272474/) (2026) | Guideline Central, summary of AAP report | 1 | AI saw it only in search results |
| [AARC and PALISI Clinical Practice Guideline: Pediatric Critical Asthma](https://doi.org/10.1089/respcare.12897) (2025) | AARC/PALISI | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Ingested or Aspirated Foreign Body-Child](https://doi.org/10.1016/j.jacr.2025.12.013) (2026) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Vomiting in Infants](https://doi.org/10.1016/j.jacr.2020.09.002) (2020) | ACR | 1 | AI read the summary |
| [Acute management of croup in the emergency department](https://cps.ca/en/documents/position/acute-management-of-croup) (2017) | CPS | 1 | AI saw it only in search results |
| [After infant's death, FDA sends new warning about probiotics for premature babies](https://aol.com/infant-death-fda-sends-warning-001827772.html) (2023) | FDA (news report) | 1 | AI saw it only in search results |
| [American Gastroenterological Association-North American Society for Pediatric Gastroenterology, Hepatology and Nutrition Pediatric Functional Constipation Clinical Care Pathway](https://doi.org/10.1016/j.cgh.2026.03.003) (2026) | AGA/NASPGHAN | 1 | AI read the summary |
| [American Society of Hematology/International Society on Thrombosis and Haemostasis 2024 updated guidelines for treatment of venous thromboembolism in pediatric patients](https://doi.org/10.1182/bloodadvances.2024015328) (2025) | ASH/ISTH | 1 | AI opened the full text |
| [As-needed inhaled corticosteroids in asthma: an official American Thoracic Society Clinical Practice Guideline](https://doi.org/10.1093/ajrccm/aamag577) (2027) | ATS | 1 | AI read the summary |
| [Automated prediction of extubation success in extremely preterm infants: the APEX multicenter study](https://doi.org/10.1038/s41390-022-02210-9) (2023) | APEX multicenter study | 1 | AI read the summary |
| [Bronchopulmonary Dysplasia-Associated Pulmonary Hypertension: Screening and Management](https://doi.org/10.1542/neo.26-5-013) (2025) | NeoReviews | 1 | AI read the summary |
| [Button battery ingestion clinical practice guidelines: An APSA Quality and Safety Committee appraisal](https://doi.org/10.1016/j.jpedsurg.2026.163128) (2026) | APSA | 1 | AI saw it only in search results |
| [CDC Recommendations for Hepatitis C Testing Among Perinatally Exposed Infants and Children - United States, 2023](https://www.cdc.gov/mmwr/volumes/72/rr/rr7204a1.htm) (2023) | CDC | 1 | AI saw it only in search results |
| [CDC Yellow Book: Vaccination and Immunoprophylaxis, General Principles](https://www.cdc.gov/yellow-book/hcp/preparing-international-travelers/vaccination-and-immunoprophylaxis-general-principles.html) (2026) | CDC | 1 | AI saw it only in search results |
| [Clinical Consensus Statement: Ankyloglossia in Children](https://doi.org/10.1177/0194599820915457) (2020) | AAO-HNS | 1 | AI read the summary |
| [Clinical Considerations for Competitive Sports Participation for Athletes With Cardiovascular Abnormalities: A Scientific Statement From the American Heart Association and American College of Cardiology](https://doi.org/10.1161/cir.0000000000001297) (2025) | AHA/ACC | 1 | AI opened the full text |
| [Clinical Practice Guideline for Diagnosis and Management of Faltering Weight](https://doi.org/10.1542/peds.2025-075764) (2026) | AAP/NASPGHAN | 1 | AI read the summary |
| [Clinical Practice Guideline: Assessment and Treatment of Adolescents and Young Adults With Substance Use Disorders and Problematic Substance Use (Excluding Tobacco)](https://doi.org/10.1016/j.jaac.2025.08.006) (2026) | AACAP | 1 | AI read the summary |
| [Clinical practice guidelines for the diagnosis and management of intravascular catheter-related infection: 2009 Update by the Infectious Diseases Society of America](https://doi.org/10.1086/599376) (2009) | IDSA | 1 | AI read the summary |
| [Consent by Proxy for Nonurgent Pediatric Care](https://doi.org/10.1542/peds.2016-3911) (2017) | AAP | 1 | AI read the summary |
| [Contemporary Diagnosis and Management of Rheumatic Heart Disease: Implications for Closing the Gap: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000000921) (2020) | AHA | 1 | AI read the summary |
| [Correction to: Revision of the Jones Criteria for the Diagnosis of Acute Rheumatic Fever in the Era of Doppler Echocardiography: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000000889) (2020) | AHA | 1 | AI saw it only in search results |
| [Detection and Nonoperative Management of Pediatric Developmental Dysplasia of the Hip in Infants up to Six Months of Age](https://guidelinecentral.com/guideline/1675736) (2022) | AAOS | 1 | AI saw it only in search results |
| [Development and Validation of Extracorporeal Membrane Oxygenation Mortality-Risk Models for Congenital Diaphragmatic Hernia](https://doi.org/10.1097/MAT.0000000000000716) (2018) | ELSO registry study | 1 | AI read the summary |
| [Evaluating Young Children With Fractures for Child Abuse: Clinical Report](https://doi.org/10.1542/peds.2024-070074) (2025) | AAP | 1 | AI read the summary |
| [Evaluation for Bleeding Disorders in Suspected Child Abuse](https://doi.org/10.1542/peds.2022-059276) (2022) | AAP | 1 | AI read the summary |
| [FDA news in pediatrics: December 2025](https://www.contemporarypediatrics.com/view/fda-news-in-pediatrics-december-2025) (2026) | FDA (news report) | 1 | AI saw it only in search results |
| [HHS ends Medicaid and CHIP funding for sex-rejecting procedures on children (press release)](https://www.hhs.gov/press-room/hhs-ends-medicaid-chip-funding-sex-rejecting-procedures-children.html) (2026) | HHS/CMS | 1 | AI saw it only in search results |
| [Head Lice](https://doi.org/10.1542/peds.2022-059282) (2022) | AAP | 1 | AI read the summary |
| [Health Alert Network CDCHAN-00534: Ongoing Measles Transmission in the United States](https://www.cdc.gov/han/php/notices/han00534.html) (2026) | CDC | 1 | AI saw it only in search results |
| [Health Care Issues for Children and Adolescents in Foster Care and Kinship Care](https://doi.org/10.1542/peds.2015-2655) (2015) | AAP | 1 | AI read the summary |
| [Hepatitis B Birth Dose Vaccination in the United States, January 2018-June 2026](https://evidence.nejm.org/doi/full/10.1056/EVIDpha2600326) (2026) | NEJM Evidence | 1 | AI saw it only in search results |
| [High-Risk Infant Follow-Up After NICU Discharge: Current Care Models and Future Considerations](https://doi.org/10.1016/j.clp.2022.11.004) (2023) | Clin Perinatol review | 1 | AI read the summary |
| [Home Oxygen Therapy for Children. An Official American Thoracic Society Clinical Practice Guideline](https://doi.org/10.1164/rccm.201812-2276st) (2019) | ATS | 1 | AI read the summary |
| [Identification and Management of Ankyloglossia and Its Effect on Breastfeeding in Infants: Clinical Report](https://doi.org/10.1542/peds.2024-067605) (2024) | AAP | 1 | AI read the summary |
| [Implementation of a Secure Firearm Storage Program in Pediatric Primary Care: A Cluster Randomized Trial](https://doi.org/10.1001/jamapediatrics.2024.3274) (2024) | JAMA Pediatrics trial | 1 | AI read the summary |
| [Levels of neonatal care](https://doi.org/10.1542/peds.2012-1999) (2012) | AAP | 1 | AI read the summary |
| [Living Guideline for Pediatric Concussion Care (summary on the ASHA site)](https://apps.asha.org/EvidenceMaps/Articles/ArticleSummary/2216f789-723b-47ae-9218-4075dc4e704f) (2024) | Ontario Neurotrauma Foundation | 1 | AI saw it only in search results |
| [Management of Infants at Risk for Group B Streptococcal Disease](https://doi.org/10.1542/peds.2019-1881) (2019) | AAP | 1 | AI read the summary |
| [Medical Management of Restrictive Eating Disorders in Adolescents and Young Adults](https://doi.org/10.1016/j.jadohealth.2022.08.006) (2022) | SAHM | 1 | AI opened the full text |
| [Newborn Hepatitis B Vaccination Drops, With Nina Masters, PhD, MPH](https://www.hcplive.com/view/newborn-hepatitis-b-vaccination-drops-with-nina-masters-phd-mph) (2026) | HCPLive news | 1 | AI saw it only in search results |
| [Newborn Screening for Critical Congenital Heart Disease: A New Algorithm and Other Updated Recommendations: Clinical Report](https://doi.org/10.1542/peds.2024-069667) (2025) | AAP | 1 | AI read the summary |
| [Nirsevimab Administration](https://www.aap.org/en/patient-care/respiratory-syncytial-virus-rsv-prevention/nirsevimab-administration/) | AAP | 1 | AI saw it only in search results |
| [Out-of-Home Placement for Children and Adolescents With Disabilities-Addendum: Care Options for Children and Adolescents With Disabilities and Medical Complexity](https://doi.org/10.1542/peds.2016-3216) (2016) | AAP | 1 | AI read the summary |
| [Oxygen Targeting in Extremely Low Birth Weight Infants](https://doi.org/10.1542/peds.2016-1576) (2016) | AAP | 1 | AI read the summary |
| [Oxygen saturation targets in neonatal care: A narrative review](https://doi.org/10.1016/j.earlhumdev.2024.106134) (2024) | Early Hum Dev review | 1 | AI read the summary |
| [Phototherapy to Prevent Severe Neonatal Hyperbilirubinemia in the Newborn Infant 35 or More Weeks of Gestation: Technical Report](https://doi.org/10.1542/peds.2024-068026) (2024) | AAP | 1 | AI read the summary |
| [Platelet Transfusion: 2025 AABB and ICTMG International Clinical Practice Guidelines](https://doi.org/10.1001/jama.2025.7529) (2025) | AABB/ICTMG | 1 | AI read the summary |
| [Policy Statement: Breastfeeding and the Use of Human Milk](https://doi.org/10.1542/peds.2022-057988) (2022) | AAP | 1 | AI read the summary |
| [Policy on Breastfeeding and HIV](https://health.ny.gov/diseases/aids/providers/testing/perinatal/breastfeeding_policy.htm) | New York State Department of Health | 1 | AI saw it only in search results |
| [Policy on Management of the Frenulum in Pediatric Patients](https://www.aapd.org/media/Policies) (2026) | AAPD | 1 | AI saw it only in search results |
| [Postnatal Cord Blood Sampling: Clinical Report](https://doi.org/10.1542/peds.2025-071811) (2025) | AAP | 1 | AI read the summary |
| [Practice guidelines for the management of bacterial meningitis](https://doi.org/10.1086/425368) (2004) | IDSA | 1 | AI saw it only in search results |
| [Prevalence and Predictors of Guideline Concordant Pediatric Obesity Care: A Narrative Review](https://doi.org/10.1007/s13679-026-00712-9) (2026) | Review of AAP guideline | 1 | AI read the summary |
| [Principles for Health Information Technology to Support and Protect Adolescent Confidentiality: Policy Statement](https://doi.org/10.1542/peds.2025-075747) (2026) | AAP | 1 | AI read the summary |
| [Promoting Human Milk and Breastfeeding for the Very Low Birth Weight Infant: Clinical Report](https://doi.org/10.1542/peds.2025-073625) (2026) | AAP | 1 | AI read the summary |
| [Recognition and Management of Medical Complexity](https://doi.org/10.1542/peds.2016-3021) (2016) | AAP | 1 | AI read the summary |
| [Recommendations for Pneumonia in Hospitalized Children With Neurologic Impairment](https://doi.org/10.1542/peds.2024-067216) (2025) | US expert panel | 1 | AI read the summary |
| [Revision of the Jones Criteria for the diagnosis of acute rheumatic fever in the era of Doppler echocardiography: a scientific statement from the American Heart Association](https://doi.org/10.1161/cir.0000000000000205) (2015) | AHA | 1 | AI read the summary |
| [Routine Neuroimaging of the Preterm Brain](https://doi.org/10.1542/peds.2020-029082) (2020) | AAP | 1 | AI read the summary |
| [Screening Examination of Premature Infants for Retinopathy of Prematurity](https://doi.org/10.1542/peds.2018-3061) (2018) | AAP | 1 | AI read the summary |
| [Screening for Elevated Blood Lead Levels in Children and Pregnant Women: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2019.3326) (2019) | USPSTF | 1 | AI read the summary |
| [Screening for Lipid Disorders in Children and Adolescents: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2023.11330) (2023) | USPSTF | 1 | AI read the summary |
| [Subgaleal hemorrhage in neonates: a comprehensive review and summary recommendations](https://doi.org/10.1038/s41372-024-02116-w) (2025) | J Perinatol review | 1 | AI read the summary |
| [Suicide and Suicide Risk in Adolescents](https://doi.org/10.1542/peds.2023-064800) (2024) | AAP | 1 | AI read the summary |
| [Supporting the Health Care Transition From Adolescence to Adulthood in the Medical Home](https://doi.org/10.1542/peds.2018-2587) (2018) | AAP | 1 | AI read the summary |
| [Technical Report: Breastfeeding and the Use of Human Milk](https://doi.org/10.1542/peds.2022-057989) (2022) | AAP | 1 | AI read the summary |
| [The 2026 Childhood Immunization Schedule](https://www.congress.gov/crs_external_products/R/PDF/R48982/R48982.2.pdf) (2026) | CRS | 1 | AI saw it only in search results |
| [The ASAM National Practice Guideline for the Treatment of Opioid Use Disorder: 2020 Focused Update](https://doi.org/10.1097/adm.0000000000000633) (2020) | ASAM | 1 | AI saw it only in search results |
| [The Eye Examination in the Evaluation of Child Abuse](https://doi.org/10.1542/peds.2018-1411) (2018) | AAP | 1 | AI read the summary |
| [Treatment of restless legs syndrome and periodic limb movement disorder: an American Academy of Sleep Medicine clinical practice guideline](https://doi.org/10.5664/jcsm.11390) (2025) | AASM | 1 | AI read the summary |
| [Updated recommendations for use of VariZIG--United States, 2013](https://pubmed.ncbi.nlm.nih.gov/23863705/) (2013) | CDC | 1 | AI read the summary |
| [Urinary Tract Infection Diagnosis-A Companion to the American Academy of Pediatrics' 2026 Clinical Practice Guideline on the Diagnosis and Management of Urinary Tract Infection: Technical Report](https://doi.org/10.1542/peds.2026-078566) (2026) | AAP | 1 | AI read the summary |
| [Use of Probiotics in Preterm Infants](https://doi.org/10.1542/peds.2021-051485) (2021) | AAP | 1 | AI read the summary |
| [Validation of a Prediction Rule for Mortality in Congenital Diaphragmatic Hernia](https://doi.org/10.1542/peds.2019-2379) (2020) | Validation study (Pediatrics) | 1 | AI read the summary |
| [Whole-Body Hypothermia for Neonatal Encephalopathy in Preterm Infants 33 to 35 Weeks' Gestation: A Randomized Clinical Trial](https://doi.org/10.1001/jamapediatrics.2024.6613) (2025) | NICHD Neonatal Research Network | 1 | AI read the summary |

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Start systemic treatment for a child whose eczema stays bad on creams? ([Dermatology](dermatology.md))
- Treat a draining ear tube in a child with ear drops, oral antibiotics or both? ([Ear, nose and throat](ear-nose-and-throat.md))
- Admit or send home an infant with bronchiolitis who is feeding less than usual? ([Emergency medicine](emergency-medicine.md))
- Is a very fast heart rate in an infant sinus rhythm or supraventricular tachycardia? ([Emergency medicine](emergency-medicine.md))
- Start puberty suppression in an adolescent with gender incongruence in early puberty? ([Endocrinology and diabetes](endocrinology-and-diabetes.md))
- Remove a swallowed button battery or stuck food immediately, or wait? ([Gastroenterology and liver](gastroenterology-and-liver.md))
- Oral treatment at home, hospital washouts or a stoma for bowel infection in Hirschsprung disease? ([General surgery and trauma](general-surgery-and-trauma.md))
- Repair a newborn's diaphragm hernia now or wait until lungs and circulation settle? ([General surgery and trauma](general-surgery-and-trauma.md))
- Order exome or genome sequencing first, or a chromosome microarray and fragile X test? ([Genetics and rare disease](genetics-and-rare-disease.md))
- Which treatment should an infant with spinal muscular atrophy found on newborn screening start? ([Neurology and stroke](neurology-and-stroke.md))
- Plan birth at a heart center when the fetus has a heart defect? ([Obstetrics and gynecology](obstetrics-and-gynecology.md))
- Treat the mother with rhythm drugs or deliver for a lasting fast fetal heartbeat? ([Obstetrics and gynecology](obstetrics-and-gynecology.md))
- Wait before clamping the cord, milk it, or clamp at once in a very preterm birth? ([Obstetrics and gynecology](obstetrics-and-gynecology.md))
- Is plus disease present on this preterm baby's retinal exam? ([Ophthalmology](ophthalmology.md))
- Clear an athlete to return to contact sport after infectious mononucleosis? ([Orthopedics and sports medicine](orthopedics-and-sports-medicine.md))
- Let a suicidal teenager go home with family rather than admit? ([Psychiatry and addiction](psychiatry-and-addiction.md))
- Send for an emergency X-ray, with honey on the way, a child who may have swallowed a button battery? ([Toxicology and poisoning](toxicology-and-poisoning.md))
