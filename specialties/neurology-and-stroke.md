# Neurology and stroke

[← Critical care](critical-care.md) · [All specialties](../README.md#explore-the-37-specialties) · [Psychiatry and addiction →](psychiatry-and-addiction.md)

[Who is working on this: hospitals, code and data](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/landscape/specialties/neurology-and-stroke.md)

**68 decisions across 33 clinical problems.** Open a problem to see its decisions, in order of care.

🟦 AI acts, clinician audits: 0 · 🟡 AI suggests, clinician confirms: 29 · 🔺 Clinician decides: 39

> Drafted and checked by AI agents. No clinician has reviewed this page. Don't use it for patient care.

<details>
<summary><b>Acute ischemic stroke</b> (8)</summary>

**🟡 Bypass the nearest stroke hospital for a thrombectomy center when a large clot is suspected?**

- *When:* Triage
- *Options:* Go to nearest stroke center / Bypass to thrombectomy center / Air transfer or mobile stroke unit
- *It depends on:* field severity score, time last known well, extra transport time, airway stability, prior disability, anticoagulant use
- *AI today:* Validated tools
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke
- <sub>`neurol-001`, reviewed by an AI specialist</sub>

**🟡 Add perfusion CT or MRI to select treatment when a stroke is found on waking or late?**

- *When:* Choose tests
- *Options:* MRI to look for recent onset / CT perfusion / Treat on CT and CT angiogram alone
- *It depends on:* time last known well, severity, noncontrast CT, vessel blockage, MRI access, prior disability
- *AI today:* Validated tools
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke
- <sub>`neurol-002`, reviewed by an AI specialist</sub>

**🔺 Activate the thrombectomy team on a possible large vessel blockage on CT angiogram?**

- *When:* Diagnose
- *Options:* Activate team now / Radiologist read first / No activation
- *It depends on:* occlusion site, stroke severity, time last known well, scan quality, prior disability
- *AI today:* Authorized product, such as Viz LVO
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke
- <sub>`neurol-003`, reviewed by an AI specialist</sub>

**🔺 Treat as stroke or as a mimic when deficits follow a seizure, migraine or low glucose?**

- *When:* Diagnose
- *Options:* Treat as stroke now / Urgent MRI first / Treat the mimic and observe
- *It depends on:* onset pattern, glucose, seizure witnessed, vessel imaging, diffusion MRI, inconsistent signs
- *AI today:* Early research
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke
- <sub>`neurol-004`, reviewed by an AI specialist</sub>

**🔺 Is early damage on CT too extensive for thrombectomy to help?**

- *When:* Judge risk and stage
- *Options:* Proceed to thrombectomy / Add perfusion or MRI / Medical care only
- *It depends on:* early ischemic change score, core volume, age, time last known well, prior disability, vessel site
- *AI today:* Authorized product, such as Rapid ASPECTS
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke
- <sub>`neurol-005`, reviewed by an AI specialist</sub>

**🔺 Give clot-dissolving treatment for a mild stroke that may not be disabling?**

- *When:* Choose treatment
- *Options:* Dual antiplatelet therapy / Thrombolysis / Observe and treat if worse
- *It depends on:* specific deficit, occupation, time last known well, vessel blockage, bleeding risk, patient preference
- *AI today:* Early research
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke
- <sub>`neurol-006`, reviewed by an AI specialist</sub>

**🔺 Give thrombolysis when the patient may have taken a direct oral anticoagulant recently?**

- *When:* Choose treatment
- *Options:* No thrombolysis and go to thrombectomy / Check level then decide / Thrombolysis after specialist review
- *It depends on:* time of last dose, drug-specific level, kidney function, severity, thrombectomy eligibility, reversal available
- *AI today:* Early research
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke; FDA: alteplase and tenecteplase labeling
- <sub>`neurol-007`, reviewed by an AI specialist</sub>

**🔺 Offer thrombectomy many hours after onset, based on salvageable tissue on perfusion scan?**

- *When:* Choose treatment
- *Options:* Thrombectomy / Transfer for thrombectomy / Medical care only
- *It depends on:* core volume, mismatch volume, severity, vessel site, prior disability, age
- *AI today:* Authorized product, such as Rapid CTP
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke
- <sub>`neurol-008`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Acute myelopathy</b> (1)</summary>

**🔺 Get an emergency spine MRI tonight for new leg weakness when back pain is absent?**

- *When:* Triage
- *Options:* Whole spine MRI tonight / MRI next day / Nerve and muscle workup first
- *It depends on:* sensory level, bladder function, speed of onset, reflexes, cancer or infection history, anticoagulant use
- *AI today:* Early research
- *Guidance to check:* ACR: myelopathy imaging appropriateness
- <sub>`neurol-009`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Acute vestibular syndrome</b> (1)</summary>

**🔺 Rely on bedside eye movement tests, or get an MRI, for sudden constant dizziness?**

- *When:* Triage
- *Options:* Treat as inner ear cause after trained bedside exam / MRI with vessel imaging / Admit and repeat MRI later
- *It depends on:* head impulse test, nystagmus direction, eye misalignment, ability to walk, new hearing loss, examiner training
- *AI today:* Validated tools
- *Guidance to check:* SAEM: acute dizziness and vertigo in the emergency department
- <sub>`neurol-054`, draft</sub>

</details>

<details>
<summary><b>Amyotrophic lateral sclerosis</b> (3)</summary>

**🔺 Diagnose amyotrophic lateral sclerosis now, or keep looking for a treatable mimic?**

- *When:* Diagnose
- *Options:* Give the diagnosis / Repeat needle study in weeks / Trial of immune globulin for a mimic
- *It depends on:* upper and lower motor signs, sensory loss, needle study, spine MRI, conduction block, family history
- *AI today:* Early research
- *Guidance to check:* AAN: amyotrophic lateral sclerosis care
- <sub>`neurol-010`, reviewed by an AI specialist</sub>

**🔺 Start noninvasive ventilation in amyotrophic lateral sclerosis?**

- *When:* Choose treatment
- *Options:* Start nighttime ventilation / Repeat breathing tests in weeks / Decline ventilation and plan symptom care
- *It depends on:* vital capacity, overnight oxygen and carbon dioxide, breathlessness lying flat, bulbar weakness, cognition, patient wishes
- *AI today:* Early research
- *Guidance to check:* AAN: amyotrophic lateral sclerosis care
- <sub>`neurol-055`, draft</sub>

**🔺 Plan a feeding tube before breathing weakness makes the procedure unsafe?**

- *When:* Hand over and follow up
- *Options:* Feeding tube soon / Diet changes and review / No tube and comfort feeding
- *It depends on:* vital capacity trend, weight loss, choking, meal time, ventilation use, patient wishes
- *AI today:* Early research
- *Guidance to check:* AAN: amyotrophic lateral sclerosis care
- <sub>`neurol-011`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Brain death</b> (1)</summary>

**🔺 Declare death by neurologic criteria now, or wait and add an ancillary test?**

- *When:* Judge risk and stage
- *Options:* Complete the clinical exam and apnea test / Wait and correct confounders / Do an ancillary blood flow study
- *It depends on:* cause of coma, temperature and blood pressure, sedative drug levels, brainstem reflexes, apnea test feasibility, age
- *AI today:* Human judgment
- *Guidance to check:* AAN: brain death determination in adults and children
- *Also faced in:* [Critical care](critical-care.md)
- <sub>`neurol-056`, draft</sub>

</details>

<details>
<summary><b>Carotid stenosis</b> (2)</summary>

**🔺 Refer for carotid surgery or stenting within days of a stroke or transient attack?**

- *When:* Choose treatment
- *Options:* Urgent surgery referral / Stenting referral / Medical therapy alone
- *It depends on:* degree of narrowing, infarct size, side of symptoms, age, surgical risk, days since event
- *AI today:* Validated tools
- *Guidance to check:* AHA/ASA: secondary stroke prevention; SVS: extracranial cerebrovascular disease
- <sub>`neurol-012`, reviewed by an AI specialist</sub>

**🔺 Add stenting or surgery to medical therapy for severe carotid narrowing without symptoms?**

- *When:* Choose treatment
- *Options:* Intensive medical therapy alone / Stenting plus medical therapy / Surgery plus medical therapy
- *It depends on:* degree of narrowing, age, life expectancy, procedural risk, plaque features, silent infarcts on imaging
- *AI today:* Early research
- *Guidance to check:* SVS: extracranial cerebrovascular disease; CMS: carotid artery stenting coverage
- <sub>`neurol-057`, draft</sub>

</details>

<details>
<summary><b>Cerebral venous thrombosis</b> (1)</summary>

**🔺 Start heparin for a brain vein clot when the CT already shows bleeding?**

- *When:* Choose treatment
- *Options:* Start heparin / Repeat CT then start / Endovascular treatment referral
- *It depends on:* bleed size, consciousness, pregnancy or postpartum, clot extent, planned surgery, platelet count
- *AI today:* Early research
- *Guidance to check:* AHA/ASA: cerebral venous thrombosis
- <sub>`neurol-013`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Coma after cardiac arrest</b> (1)</summary>

**🔺 Is there enough evidence to predict poor recovery in coma after cardiac arrest?**

- *When:* Judge risk and stage
- *Options:* Wait and re-examine / Add another test type / Discuss withdrawing life support
- *It depends on:* days since rewarming, sedation, pupil and corneal reflexes, EEG, evoked potentials, brain imaging
- *AI today:* Validated tools
- *Guidance to check:* NCS: neuroprognostication after cardiac arrest; AHA: post-cardiac arrest care
- <sub>`neurol-014`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Dementia</b> (4)</summary>

**🟡 Use a cognitive screening test in an older adult who has no memory complaints?**

- *When:* Prevent and screen
- *Options:* No screening / Brief cognitive test / Ask a relative for a structured history
- *It depends on:* age, family concern, functional change, hearing and vision, education, patient preference
- *AI today:* Early research
- *Guidance to check:* USPSTF: cognitive impairment screening in older adults; AAN: mild cognitive impairment
- <sub>`neurol-015`, reviewed by an AI specialist</sub>

**🟡 Order Alzheimer biomarkers in mild cognitive impairment, and which kind first?**

- *When:* Choose tests
- *Options:* Blood biomarker / Spinal fluid test / Amyloid PET / No biomarker
- *It depends on:* age, clinical pattern, treatment eligibility, kidney function, effect on plan, patient wish to know
- *AI today:* Validated tools
- *Guidance to check:* Alzheimer's Association: blood biomarkers in cognitive impairment; Alzheimer's Association: amyloid and tau PET appropriate use
- <sub>`neurol-016`, reviewed by an AI specialist</sub>

**🔺 Offer an anti-amyloid antibody in early Alzheimer disease?**

- *When:* Choose treatment
- *Options:* Offer treatment / Decline and explain / Treat symptoms only / Refer to memory center
- *It depends on:* amyloid confirmation, APOE4 status, microbleeds, anticoagulant use, dementia stage, infusion and MRI access
- *AI today:* Early research
- *Guidance to check:* FDA: anti-amyloid antibody labeling; CMS: anti-amyloid antibody coverage
- <sub>`neurol-017`, reviewed by an AI specialist</sub>

**🔺 Does a monitoring MRI show swelling or microbleeds that require pausing an anti-amyloid antibody?**

- *When:* Monitor
- *Options:* Continue with extra MRI / Pause and repeat MRI / Stop for good
- *It depends on:* swelling grade, number of microbleeds, symptoms, APOE4 status, infusion number, anticoagulant use
- *AI today:* Authorized product, such as icobrain aria
- *Guidance to check:* FDA: anti-amyloid antibody labeling
- <sub>`neurol-058`, draft</sub>

</details>

<details>
<summary><b>Duchenne muscular dystrophy</b> (1)</summary>

**🔺 Offer gene therapy to a boy with Duchenne muscular dystrophy?**

- *When:* Choose treatment
- *Options:* Steroid and standard care alone / Gene therapy with liver monitoring / Exon-skipping drug if the mutation fits
- *It depends on:* walking ability, age, liver function, antibody titre to the viral vector, mutation location, recent infection or vaccination
- *AI today:* Early research
- *Guidance to check:* FDA: delandistrogene moxeparvovec label
- *Also faced in:* [Genetics and rare disease](genetics-and-rare-disease.md), [Rehabilitation medicine](rehabilitation-medicine.md)
- <sub>`neurol-059`, draft</sub>

</details>

<details>
<summary><b>Encephalitis</b> (1)</summary>

**🔺 Is new confusion with seizures autoimmune rather than viral encephalitis?**

- *When:* Diagnose
- *Options:* Continue antiviral and retest / Send antibody panels / Add immune therapy now
- *It depends on:* speed of onset, fever, spinal fluid cells, herpes test in spinal fluid, MRI pattern, abnormal movements or psychosis
- *AI today:* Validated tools
- *Guidance to check:* IDSA: encephalitis
- <sub>`neurol-018`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Epilepsy</b> (8)</summary>

**🔺 Change valproate before a planned pregnancy when it is the drug controlling the seizures?**

- *When:* Prevent and screen
- *Options:* Switch drug before conception / Lower the dose / Continue after informed discussion
- *It depends on:* epilepsy type, past drug failures, seizure severity, valproate dose, pregnancy timing, contraception
- *AI today:* Early research
- *Guidance to check:* AAN: antiseizure medication in pregnancy; FDA: valproate pregnancy warnings
- <sub>`neurol-019`, reviewed by an AI specialist</sub>

**🟡 Order genetic testing in an infant or child with unexplained epilepsy?**

- *When:* Choose tests
- *Options:* Exome or genome sequencing / Epilepsy gene panel / Wait and watch development
- *It depends on:* age at onset, development, MRI result, drug response, family history, seizure type
- *AI today:* Early research
- *Guidance to check:* AES: genetic testing in unexplained epilepsy
- <sub>`neurol-020`, reviewed by an AI specialist</sub>

**🟡 Are the sharp waves on a routine EEG truly epileptic, or a normal variant?**

- *When:* Diagnose
- *Options:* Report as epileptic / Report as normal variant / Repeat sleep-deprived or longer EEG
- *It depends on:* waveform shape, sleep state, spatial field, clinical story, age, medicines
- *AI today:* Authorized product, such as autoSCORE
- *Guidance to check:* ACNS: EEG reporting; AAN: first unprovoked seizure in adults
- <sub>`neurol-021`, reviewed by an AI specialist</sub>

**🟡 Refer for video EEG when seizures may be functional rather than epileptic?**

- *When:* Diagnose
- *Options:* Video EEG monitoring / Continue antiseizure drugs / Psychological therapy referral
- *It depends on:* event description or video, eye closure, drug response, duration, routine EEG, injury or tongue biting
- *AI today:* Early research
- *Guidance to check:* AAN: functional seizures
- <sub>`neurol-022`, reviewed by an AI specialist</sub>

**🟡 Refer for epilepsy surgery evaluation after two antiseizure drugs have failed?**

- *When:* Choose treatment
- *Options:* Try another drug first / Refer to a comprehensive epilepsy center
- *It depends on:* number of adequate drug trials, seizure type and frequency, MRI lesion, EEG localisation, injuries, age
- *AI today:* Early research
- *Guidance to check:* AAN: epilepsy surgery; National Association of Epilepsy Centers: epilepsy center care
- <sub>`neurol-060`, draft</sub>

**🟡 Raise the lamotrigine dose during pregnancy as blood levels fall?**

- *When:* Dose and deliver
- *Options:* Raise dose now / Repeat level in weeks / Keep dose and plan postpartum review
- *It depends on:* pre-pregnancy level, current level, trimester, seizure change, side effects, other drugs
- *AI today:* Validated tools
- *Guidance to check:* AAN: antiseizure medication in pregnancy
- <sub>`neurol-023`, reviewed by an AI specialist</sub>

**🔺 Stop antiseizure drugs after several years without a seizure?**

- *When:* Monitor
- *Options:* Taper slowly / Continue / Repeat EEG then decide
- *It depends on:* years seizure-free, epilepsy type, EEG, MRI lesion, driving needs, past relapse
- *AI today:* Validated tools
- *Guidance to check:* AAN: antiseizure medication withdrawal
- <sub>`neurol-024`, reviewed by an AI specialist</sub>

**🔺 Clear a patient to drive after a seizure, or advise stopping?**

- *When:* Hand over and follow up
- *Options:* Advise no driving / Report to licensing agency / Support return to driving
- *It depends on:* state or provincial rules, seizure-free time, awareness during seizures, cause, medicine adherence, commercial license
- *AI today:* Human judgment
- *Guidance to check:* AAN: driving and seizures; Canadian Medical Association: medical fitness to drive
- <sub>`neurol-025`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>First seizure</b> (2)</summary>

**🟡 Admit after a first unprovoked seizure when the patient is back to normal?**

- *When:* Triage
- *Options:* Discharge with urgent neurology visit / Observe for hours / Admit
- *It depends on:* return to baseline, CT result, electrolytes and glucose, alcohol or drug use, home supervision, repeat seizures
- *AI today:* Early research
- *Guidance to check:* ACEP: seizures in the emergency department
- <sub>`neurol-026`, reviewed by an AI specialist</sub>

**🟡 Start an antiseizure drug after one unprovoked seizure?**

- *When:* Choose treatment
- *Options:* Start drug now / Wait for a second seizure / Repeat EEG then decide
- *It depends on:* EEG result, MRI lesion, seizure from sleep, driving or job needs, age, patient preference
- *AI today:* Validated tools
- *Guidance to check:* AAN: first unprovoked seizure in adults
- *Also faced in:* [Emergency medicine](emergency-medicine.md)
- <sub>`neurol-027`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Guillain-Barre syndrome</b> (2)</summary>

**🔺 Move to ICU before breathing fails in Guillain-Barre syndrome?**

- *When:* Triage
- *Options:* Ward with frequent breathing tests / Step-down unit / ICU now / Elective intubation
- *It depends on:* vital capacity trend, days from onset, neck and facial weakness, swallowing, autonomic instability, cough strength
- *AI today:* Validated tools
- *Guidance to check:* NCS: acute non-traumatic weakness
- <sub>`neurol-028`, reviewed by an AI specialist</sub>

**🟡 Treat Guillain-Barre syndrome with immune globulin or plasma exchange, or only watch?**

- *When:* Choose treatment
- *Options:* Immune globulin / Plasma exchange / Supportive care and monitoring
- *It depends on:* ability to walk, days since onset, speed of progression, kidney function and clot risk, autonomic instability, line access
- *AI today:* Early research
- *Guidance to check:* AAN: intravenous immune globulin in neuromuscular disorders; AAN: plasmapheresis in neurologic disorders
- <sub>`neurol-061`, draft</sub>

</details>

<details>
<summary><b>Headache</b> (1)</summary>

**🔺 Send a new headache for emergency brain imaging, or manage without a scan?**

- *When:* Triage
- *Options:* Emergency CT with vessel imaging / Outpatient MRI / No imaging
- *It depends on:* onset speed, age, neurologic exam, fever, cancer or immune suppression, pregnancy or postpartum
- *AI today:* Validated tools
- *Guidance to check:* ACEP: acute headache; ACR: headache imaging appropriateness
- <sub>`neurol-029`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Idiopathic intracranial hypertension</b> (1)</summary>

**🔺 Refer for urgent surgery when vision is failing in idiopathic intracranial hypertension?**

- *When:* Choose treatment
- *Options:* Acetazolamide and weight loss with close eye checks / Urgent shunt or optic nerve surgery referral / Venous sinus stent referral
- *It depends on:* visual field loss, optic disc swelling grade, speed of decline, opening pressure, venous sinus narrowing, pregnancy
- *AI today:* Early research
- *Guidance to check:* Local policy
- <sub>`neurol-062`, draft</sub>

</details>

<details>
<summary><b>Infantile spasms</b> (1)</summary>

**🔺 Use hormone therapy or vigabatrin first for infantile spasms?**

- *When:* Choose treatment
- *Options:* Corticotropin injection / High-dose oral steroid / Vigabatrin / Combined therapy
- *It depends on:* tuberous sclerosis, age, infection risk, blood pressure, days since onset, eye monitoring access
- *AI today:* Early research
- *Guidance to check:* AAN: infantile spasms treatment; Child Neurology Society: infantile spasms treatment
- <sub>`neurol-030`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Intracerebral hemorrhage</b> (4)</summary>

**🔺 Call a stroke alert for a possible small bleed flagged on head CT, or treat it as artifact?**

- *When:* Diagnose
- *Options:* Alert the stroke team now / Repeat or dual-energy CT / MRI to clarify / No action
- *It depends on:* density and location, scan motion, prior CT, anticoagulant use, new deficit, recent contrast
- *AI today:* Authorized product, such as Viz ICH
- *Guidance to check:* AHA/ASA: spontaneous intracerebral hemorrhage
- <sub>`neurol-031`, reviewed by an AI specialist</sub>

**🔺 Hold off on new treatment limits during the first days after a severe brain bleed?**

- *When:* Judge risk and stage
- *Options:* Full care for a set period then review / Follow existing directive / Limit care now
- *It depends on:* prior directives, hematoma size and site, age, consciousness, brainstem signs, family understanding
- *AI today:* Human judgment
- *Guidance to check:* AHA/ASA: spontaneous intracerebral hemorrhage
- <sub>`neurol-032`, reviewed by an AI specialist</sub>

**🟡 Reverse the anticoagulant in an acute brain bleed, and with which agent?**

- *When:* Choose treatment
- *Options:* Prothrombin complex concentrate with vitamin K / Idarucizumab / Protamine / No reversal
- *It depends on:* drug taken, time of last dose, INR, kidney function, recent clotting event, mechanical valve
- *AI today:* Early research
- *Guidance to check:* AHA/ASA: spontaneous intracerebral hemorrhage; NCS: antithrombotic reversal
- <sub>`neurol-033`, reviewed by an AI specialist</sub>

**🔺 Restart an anticoagulant after a brain bleed in a patient with atrial fibrillation?**

- *When:* Hand over and follow up
- *Options:* Restart after some weeks / No anticoagulant / Left atrial appendage closure referral
- *It depends on:* bleed location, amyloid angiopathy markers on MRI, stroke risk score, blood pressure control, weeks since bleed, mechanical valve
- *AI today:* Early research
- *Guidance to check:* AHA/ASA: spontaneous intracerebral hemorrhage
- <sub>`neurol-034`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Malignant stroke edema</b> (1)</summary>

**🔺 Call neurosurgery early for a large middle cerebral artery stroke before drowsiness appears?**

- *When:* Judge risk and stage
- *Options:* Early surgical consult / ICU with repeat CT / Transfer to neurosurgical center / Comfort-focused care
- *It depends on:* infarct volume, age, severity score, midline shift, hours since onset, prior wishes
- *AI today:* Validated tools
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke; NCS: large hemispheric infarction
- <sub>`neurol-035`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Migraine</b> (2)</summary>

**🟡 Start a CGRP-targeting drug for prevention before trying older oral drugs?**

- *When:* Choose treatment
- *Options:* CGRP-targeting drug first / Older oral drug first / Botulinum toxin for chronic migraine
- *It depends on:* headache days per month, other illnesses, pregnancy plans, past drug failures, insurance rules, blood pressure
- *AI today:* Early research
- *Guidance to check:* AHS: migraine prevention; VA/DoD: headache management
- <sub>`neurol-036`, reviewed by an AI specialist</sub>

**🟡 Which acute drug is safe for a severe migraine attack during pregnancy?**

- *When:* Choose treatment
- *Options:* Acetaminophen with antiemetic / Triptan / Nerve block
- *It depends on:* trimester, blood pressure, aura, vomiting, prior drug response, secondary headache signs
- *AI today:* Early research
- *Guidance to check:* ACOG: headaches in pregnancy and postpartum
- <sub>`neurol-037`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Multiple sclerosis</b> (5)</summary>

**🟡 Test for aquaporin-4 and MOG antibodies in a first attack of optic neuritis or myelitis?**

- *When:* Choose tests
- *Options:* Test both antibodies / Test only if atypical / Treat as multiple sclerosis without testing
- *It depends on:* lesion length, optic nerve pattern, age, brain MRI, severity of loss, vomiting or hiccups
- *AI today:* Early research
- *Guidance to check:* National MS Society: multiple sclerosis diagnosis
- <sub>`neurol-038`, reviewed by an AI specialist</sub>

**🔺 Diagnose multiple sclerosis after a first attack, or wait for more evidence?**

- *When:* Diagnose
- *Options:* Diagnose and offer treatment / Spinal fluid or optic nerve tests / Repeat MRI in months
- *It depends on:* lesion locations, enhancing lesions, spinal fluid bands, central vein sign, age, migraine or vascular disease
- *AI today:* Validated tools
- *Guidance to check:* National MS Society: multiple sclerosis diagnosis; AAN: disease-modifying therapy in multiple sclerosis
- <sub>`neurol-039`, reviewed by an AI specialist</sub>

**🔺 Start with a high-efficacy drug or a moderate one in newly diagnosed relapsing disease?**

- *When:* Choose treatment
- *Options:* High-efficacy drug first / Moderate drug with early MRI check / Defer treatment
- *It depends on:* lesion load, spinal lesions, age, infection risk, pregnancy plans, attack recovery
- *AI today:* Early research
- *Guidance to check:* AAN: disease-modifying therapy in multiple sclerosis
- <sub>`neurol-040`, reviewed by an AI specialist</sub>

**🟡 Switch drugs when a routine MRI shows new lesions but there were no attacks?**

- *When:* Monitor
- *Options:* Switch to stronger drug / Repeat MRI sooner / Continue current drug
- *It depends on:* number of new lesions, baseline scan date, adherence, drug class, disability change, infection risk
- *AI today:* Validated tools
- *Guidance to check:* AAN: disease-modifying therapy in multiple sclerosis
- <sub>`neurol-041`, reviewed by an AI specialist</sub>

**🟡 Continue natalizumab when the JC virus antibody test turns positive or its index rises?**

- *When:* Monitor
- *Options:* Continue with frequent MRI / Extend the dosing interval / Switch to another high-efficacy drug
- *It depends on:* JC virus antibody index, months on treatment, prior immunosuppressant use, disease activity, MRI surveillance result, dosing interval
- *AI today:* Validated tools
- *Guidance to check:* FDA: natalizumab label; AAN: disease-modifying therapy in multiple sclerosis
- <sub>`neurol-063`, draft</sub>

</details>

<details>
<summary><b>Myasthenia gravis</b> (1)</summary>

**🔺 Treat myasthenic crisis with plasma exchange or immune globulin first?**

- *When:* Choose treatment
- *Options:* Plasma exchange / Immune globulin
- *It depends on:* breathing trend, antibody type, kidney function, clotting history, line access, sepsis
- *AI today:* Early research
- *Guidance to check:* Myasthenia Gravis Foundation of America: myasthenia gravis management
- <sub>`neurol-042`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Parkinson disease</b> (4)</summary>

**🟡 Order a dopamine transporter scan when the cause of a tremor is unclear?**

- *When:* Choose tests
- *Options:* No scan and follow clinically / Dopamine transporter scan / Trial of levodopa
- *It depends on:* slowness on exam, tremor type, dopamine-blocking drugs, levodopa response, disease duration, effect on treatment
- *AI today:* Early research
- *Guidance to check:* FDA: ioflupane label
- <sub>`neurol-043`, reviewed by an AI specialist</sub>

**🟡 Is parkinsonism due to a drug or an atypical disorder rather than Parkinson disease?**

- *When:* Diagnose
- *Options:* Stop suspect drug and review / Treat as Parkinson disease / MRI and movement specialist referral
- *It depends on:* drug history, symmetry, early falls, blood pressure drop, levodopa response, eye movements
- *AI today:* Validated tools
- *Guidance to check:* Local policy
- <sub>`neurol-044`, reviewed by an AI specialist</sub>

**🔺 Refer for deep brain stimulation or an infusion therapy when Parkinson drugs wear off?**

- *When:* Choose treatment
- *Options:* Adjust oral drugs / Deep brain stimulation referral / Continuous levodopa or apomorphine infusion / Focused ultrasound referral
- *It depends on:* off time and dyskinesia, levodopa response, cognition, age, hallucinations, speech and balance problems
- *AI today:* Early research
- *Guidance to check:* CNS: deep brain stimulation for Parkinson disease; FDA: foscarbidopa and foslevodopa label
- <sub>`neurol-064`, draft</sub>

**🟡 How to give Parkinson drugs when a hospital patient cannot swallow?**

- *When:* Dose and deliver
- *Options:* Levodopa by feeding tube / Rotigotine patch / Speech therapy review and oral trial
- *It depends on:* usual regimen, time since last dose, feeding tube, confusion or hallucinations, expected fasting time, gut absorption
- *AI today:* Early research
- *Guidance to check:* Parkinson's Foundation: hospital care
- <sub>`neurol-045`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Patent foramen ovale stroke</b> (1)</summary>

**🔺 Close a patent foramen ovale after a stroke with no other cause?**

- *When:* Choose treatment
- *Options:* Device closure / Antiplatelet alone / Anticoagulant alone
- *It depends on:* age, shunt size, septal aneurysm, vascular risk factors, infarct pattern, atrial fibrillation search
- *AI today:* Validated tools
- *Guidance to check:* AAN: patent foramen ovale and stroke; AHA/ASA: secondary stroke prevention
- *Also faced in:* [Cardiology](cardiology.md)
- <sub>`neurol-046`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Pediatric concussion</b> (1)</summary>

**🟡 Clear a child to return to school and sport after a concussion?**

- *When:* Hand over and follow up
- *Options:* Stepwise return with symptom checks / Hold and refer to a concussion clinic / Full return now
- *It depends on:* current symptoms, symptoms on exertion, prior concussions, sport type, days since injury, school performance
- *AI today:* Early research
- *Guidance to check:* CDC: mild traumatic brain injury in children; AAN: sports concussion
- <sub>`neurol-065`, draft</sub>

</details>

<details>
<summary><b>Pediatric stroke</b> (1)</summary>

**🔺 Offer thrombectomy or thrombolysis to a child with an acute arterial stroke?**

- *When:* Choose treatment
- *Options:* Transfer to a pediatric stroke center / Thrombectomy / Thrombolysis / Antithrombotic and supportive care
- *It depends on:* age and size, vessel blocked, hours since onset, MRI confirmation, heart disease or arteriopathy, pediatric neurovascular team access
- *AI today:* Early research
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke; AHA/ASA: stroke in neonates and children
- <sub>`neurol-066`, draft</sub>

</details>

<details>
<summary><b>Peripheral neuropathy</b> (1)</summary>

**🟡 Order nerve conduction studies for numb feet, or stop at blood tests?**

- *When:* Choose tests
- *Options:* Blood tests only / Nerve conduction and needle study / Skin biopsy for small fibers
- *It depends on:* symmetry, weakness, speed of progression, diabetes, reflexes, alcohol or drug exposure
- *AI today:* Early research
- *Guidance to check:* AAN: distal symmetric polyneuropathy evaluation
- <sub>`neurol-047`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Secondary stroke prevention</b> (2)</summary>

**🟡 Use an implanted heart monitor after a stroke with no cause found?**

- *When:* Choose tests
- *Options:* Implanted loop recorder / Wearable patch for weeks / No further monitoring
- *It depends on:* age, infarct pattern, left atrial size, short-term monitor result, ability to take anticoagulants, patent foramen ovale
- *AI today:* Validated tools
- *Guidance to check:* AHA/ASA: secondary stroke prevention
- <sub>`neurol-048`, reviewed by an AI specialist</sub>

**🟡 When to start an anticoagulant after a stroke caused by atrial fibrillation?**

- *When:* Dose and deliver
- *Options:* Start within days / Delay about two weeks / Repeat scan before deciding
- *It depends on:* infarct size, bleeding on repeat CT, severity, kidney function, blood pressure, mechanical valve
- *AI today:* Early research
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke
- <sub>`neurol-049`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Spinal muscular atrophy</b> (1)</summary>

**🔺 Which treatment should an infant with spinal muscular atrophy found on newborn screening start?**

- *When:* Choose treatment
- *Options:* Gene replacement therapy / Nusinersen / Risdiplam
- *It depends on:* SMN2 copy number, age in days, symptoms present, antibody titre to the viral vector, liver function, family preference
- *AI today:* Early research
- *Guidance to check:* Cure SMA: treatment of infants identified by newborn screening; FDA: onasemnogene abeparvovec label
- *Also faced in:* [Genetics and rare disease](genetics-and-rare-disease.md), [Pediatrics and newborn care](pediatrics-and-newborn-care.md)
- <sub>`neurol-067`, draft</sub>

</details>

<details>
<summary><b>Status epilepticus</b> (2)</summary>

**🟡 Is a patient who stays confused after a convulsion still seizing on EEG?**

- *When:* Diagnose
- *Options:* Treat as ongoing seizure / Give a drug trial during EEG / Continue EEG and watch
- *It depends on:* time since convulsion, EEG pattern, sedatives given, subtle twitching, response to benzodiazepine, prior EEG
- *AI today:* Authorized product, such as Ceribell Clarity
- *Guidance to check:* NCS: status epilepticus; ACNS: critical care EEG
- <sub>`neurol-050`, reviewed by an AI specialist</sub>

**🟡 Which second drug should follow when a benzodiazepine fails to stop a seizure?**

- *When:* Choose treatment
- *Options:* Levetiracetam / Fosphenytoin / Valproate / Intubate and give anesthetic
- *It depends on:* current antiseizure drugs, liver disease, pregnancy potential, heart block, kidney function, age
- *AI today:* Early research
- *Guidance to check:* AES: convulsive status epilepticus; NCS: status epilepticus
- <sub>`neurol-051`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Stroke in sickle cell disease</b> (1)</summary>

**🟡 Start regular transfusions in a child with sickle cell disease and fast transcranial Doppler flow?**

- *When:* Prevent and screen
- *Options:* Start chronic transfusion / Repeat Doppler soon / Hydroxyurea where transfusion is not feasible
- *It depends on:* Doppler velocity, sickle genotype, repeat scan result, prior stroke, iron load, red cell antibodies
- *AI today:* Validated tools
- *Guidance to check:* NIH: sickle cell disease management; ASH: cerebrovascular disease in sickle cell disease
- <sub>`neurol-052`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Subarachnoid hemorrhage</b> (1)</summary>

**🔺 Treat new drowsiness days after aneurysm rupture as delayed brain ischemia?**

- *When:* Monitor
- *Options:* Raise blood pressure and get vessel imaging / CT for hydrocephalus or rebleed first / Angiography for vessel treatment
- *It depends on:* days since bleed, transcranial Doppler velocities, CT angiogram or perfusion, sodium and fever, hydrocephalus on CT, aneurysm secured
- *AI today:* Early research
- *Guidance to check:* AHA/ASA: aneurysmal subarachnoid hemorrhage; NCS: aneurysmal subarachnoid hemorrhage
- <sub>`neurol-068`, draft</sub>

</details>

<details>
<summary><b>Transient ischemic attack</b> (1)</summary>

**🟡 Use two antiplatelet drugs rather than one after a high-risk attack or minor stroke?**

- *When:* Choose treatment
- *Options:* Short dual antiplatelet course / Single antiplatelet / Anticoagulant
- *It depends on:* hours since onset, risk score, artery narrowing, bleeding history, atrial fibrillation, thrombolysis given
- *AI today:* Validated tools
- *Guidance to check:* AHA/ASA: secondary stroke prevention; ACEP: suspected transient ischemic attack
- <sub>`neurol-053`, reviewed by an AI specialist</sub>

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Discharge with rapid clinic follow-up or admit after stroke symptoms that fully resolved? ([Emergency medicine](emergency-medicine.md))
- Do a lumbar puncture in a young child after a febrile seizure? ([Emergency medicine](emergency-medicine.md))
- Do a lumbar puncture or CT angiogram after a normal early head CT? ([Emergency medicine](emergency-medicine.md))
- Get a head CT before lumbar puncture in suspected meningitis? ([Infectious disease](infectious-disease.md))
- Evacuate a large lobar or deep brain bleed by minimally invasive surgery? ([Neurosurgery and spine](neurosurgery-and-spine.md))
- Start high-dose steroids before testing for suspected giant cell arteritis? ([Rheumatology](rheumatology.md))
