# Infectious disease

[← Allergy and immunology](allergy-and-immunology.md) · [All specialties](../README.md#explore-the-37-specialties) · [Oncology →](oncology.md)

[Who is working on this: hospitals, code and data](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/landscape/specialties/infectious-disease.md)

**61 decisions across 47 clinical problems.** Open a problem to see its decisions, in order of care.

🟦 AI acts, clinician audits: 0 · 🟡 AI suggests, clinician confirms: 34 · 🔺 Clinician decides: 27

> Drafted and checked by AI agents. No clinician has reviewed this page. Don't use it for patient care.

<details>
<summary><b>Active tuberculosis</b> (4)</summary>

**🔺 Start tuberculosis treatment before the diagnosis is confirmed?**

- *When:* Choose treatment
- *Options:* start four-drug treatment / await culture / bronchoscopy or biopsy first
- *It depends on:* chest imaging, molecular test, sputum smear, severity, HIV status, exposure history
- *AI today:* Early research
- *Guidance to check:* ATS/CDC/ERS/IDSA: tuberculosis treatment
- <sub>`infect-001`, reviewed by an AI specialist</sub>

**🟡 Which regimen for lung tuberculosis: 4-month, 6-month or one for resistant disease?**

- *When:* Choose treatment
- *Options:* standard 6-month regimen / 4-month rifapentine-moxifloxacin regimen / 6-month all-oral regimen for rifampin resistance
- *It depends on:* rifampin resistance on molecular test, fluoroquinolone resistance, HIV status, pregnancy, cavities on imaging, age
- *AI today:* Early research
- *Guidance to check:* ATS/CDC/ERS/IDSA: tuberculosis treatment
- <sub>`infect-047`, draft</sub>

**🔺 Stop tuberculosis drugs when liver enzymes rise during treatment?**

- *When:* Monitor
- *Options:* continue and recheck / stop all liver-toxic drugs / switch to liver-sparing regimen / restart one at a time
- *It depends on:* enzyme level, symptoms, bilirubin, baseline liver disease, alcohol, disease severity
- *AI today:* Early research
- *Guidance to check:* ATS: hepatotoxicity of antituberculosis therapy; ATS/CDC/ERS/IDSA: tuberculosis treatment
- <sub>`infect-002`, reviewed by an AI specialist</sub>

**🔺 Release a tuberculosis patient from airborne isolation?**

- *When:* Hand over and follow up
- *Options:* end isolation / home isolation with public health support / remain in airborne room
- *It depends on:* smear or molecular results, days of effective treatment, clinical response, drug resistance, home contacts under 5
- *AI today:* Early research
- *Guidance to check:* CDC: tuberculosis infection control; NTCA: tuberculosis infectiousness and isolation
- <sub>`infect-003`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Acute febrile illness</b> (1)</summary>

**🔺 Is this emergency department adult with suspected acute infection bacterial, viral or neither?**

- *When:* Diagnose
- *Options:* start antibiotics / withhold antibiotics and observe / repeat assessment in hours
- *It depends on:* host-response test scores, symptom pattern, vital signs, white cell count, viral swab, immune status
- *AI today:* Authorized product, such as TriVerity
- *Guidance to check:* CDC: antibiotic stewardship
- <sub>`infect-048`, draft</sub>

</details>

<details>
<summary><b>Antibiotic narrowing</b> (1)</summary>

**🟡 Stop broad antibiotics at 48 hours when cultures are negative but the source is unclear?**

- *When:* Monitor
- *Options:* stop and observe / narrow to likely source / continue and search further
- *It depends on:* clinical trend, antibiotics before cultures, neutropenia, alternative diagnosis, procalcitonin trend, shock
- *AI today:* Early research
- *Guidance to check:* CDC: antibiotic stewardship; SCCM: Surviving Sepsis Campaign
- <sub>`infect-004`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Bacterial meningitis</b> (2)</summary>

**🔺 Get a head CT before lumbar puncture in suspected meningitis?**

- *When:* Choose tests
- *Options:* puncture now without CT / antibiotics then CT then puncture / defer puncture
- *It depends on:* focal deficit, reduced consciousness, new seizure, papilledema, immune suppression, bleeding risk
- *AI today:* Validated tools
- *Guidance to check:* IDSA: bacterial meningitis
- *Also faced in:* [Neurology and stroke](neurology-and-stroke.md)
- <sub>`infect-005`, reviewed by an AI specialist</sub>

**🟡 Give, continue or stop dexamethasone with antibiotics for suspected bacterial meningitis?**

- *When:* Choose treatment
- *Options:* give with first antibiotic dose / continue full course / stop once organism known
- *It depends on:* age, organism found, antibiotic doses already given, immune status, setting
- *AI today:* Early research
- *Guidance to check:* IDSA: bacterial meningitis; AAP: Red Book
- <sub>`infect-006`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Bacterial STI prevention</b> (1)</summary>

**🟡 Offer doxycycline after sex to prevent bacterial sexually transmitted infection?**

- *When:* Prevent and screen
- *Options:* offer with regular testing / do not offer / shared decision
- *It depends on:* sexual behavior, infection in past year, gender and anatomy, pregnancy, drug intolerance, resistance concern
- *AI today:* Early research
- *Guidance to check:* CDC: doxycycline postexposure prophylaxis for bacterial STI
- <sub>`infect-007`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Central line infection</b> (1)</summary>

**🔺 Remove the central line or try to save it when blood cultures are positive?**

- *When:* Choose treatment
- *Options:* remove now / keep with antibiotic lock therapy / exchange over a wire
- *It depends on:* organism, shock, line type, tunnel infection, other access options, persistent positive cultures
- *AI today:* Early research
- *Guidance to check:* IDSA: catheter-related infection
- <sub>`infect-008`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Clostridioides difficile infection</b> (3)</summary>

**🟡 Does a positive C. difficile gene test with a negative toxin test need treatment?**

- *When:* Diagnose
- *Options:* treat / observe as carrier / retest or look for another cause
- *It depends on:* stool frequency, laxative use, white cell count, recent antibiotics, prior episodes, colon dilation
- *AI today:* Early research
- *Guidance to check:* IDSA/SHEA: Clostridioides difficile infection; ACG: Clostridioides difficile infection
- <sub>`infect-009`, reviewed by an AI specialist</sub>

**🟡 Add microbiome therapy after repeat C. difficile infection?**

- *When:* Choose treatment
- *Options:* standard course only / extended or tapered course / add microbiome product after antibiotics
- *It depends on:* number of recurrences, age, immune status, ongoing antibiotics, severity, cost and access
- *AI today:* Early research
- *Guidance to check:* IDSA/SHEA: Clostridioides difficile infection; AGA: fecal microbiota-based therapies
- *Also faced in:* [Gastroenterology and liver](gastroenterology-and-liver.md)
- <sub>`infect-010`, reviewed by an AI specialist</sub>

**🟡 Which drug for a first episode of C. difficile infection?**

- *When:* Choose treatment
- *Options:* fidaxomicin / oral vancomycin / oral vancomycin plus IV metronidazole with surgical review
- *It depends on:* white cell count, creatinine, age, immune status, ongoing antibiotics, ileus or colon dilation
- *AI today:* Early research
- *Guidance to check:* IDSA/SHEA: Clostridioides difficile infection; ACG: Clostridioides difficile infection
- <sub>`infect-011`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Community-acquired pneumonia</b> (2)</summary>

**🟡 Add cover for resistant staph and Pseudomonas in pneumonia caught outside hospital?**

- *When:* Choose treatment
- *Options:* standard cover only / add broad cover and take cultures / add broad cover only if a rapid test is positive
- *It depends on:* prior culture results, recent hospital stay with IV antibiotics, severity, chronic lung disease, local resistance rates
- *AI today:* Validated tools
- *Guidance to check:* ATS/IDSA: community-acquired pneumonia
- <sub>`infect-012`, reviewed by an AI specialist</sub>

**🟡 Stop pneumonia antibiotics at day 3 to 5 or continue the course?**

- *When:* Monitor
- *Options:* stop at day 5 / stop at day 3 if stable and not severe / extend and re-image for a complication
- *It depends on:* days without fever, vital sign stability, severity at onset, organism found, empyema or abscess, immune status
- *AI today:* Validated tools
- *Guidance to check:* ATS: community-acquired pneumonia; CDC: antibiotic stewardship
- *Also faced in:* [Pulmonology and sleep](pulmonology-and-sleep.md)
- <sub>`infect-013`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Cryptococcal meningitis</b> (1)</summary>

**🔺 Repeat lumbar puncture or place a drain for raised pressure in cryptococcal meningitis?**

- *When:* Monitor
- *Options:* daily puncture / temporary lumbar drain / permanent shunt / observe
- *It depends on:* opening pressure, headache, vision or hearing change, consciousness, CT findings, days of daily punctures
- *AI today:* Early research
- *Guidance to check:* HHS: opportunistic infections in adults with HIV; IDSA: cryptococcal disease
- <sub>`infect-014`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Cytomegalovirus after transplant</b> (1)</summary>

**🔺 Treat a rising cytomegalovirus level after transplant, or lower immune suppression first?**

- *When:* Monitor
- *Options:* start antiviral / reduce immune suppression / recheck in a week / test for resistance
- *It depends on:* viral load trend, symptoms, donor and recipient status, white cell count, rejection risk, drug resistance
- *AI today:* Early research
- *Guidance to check:* AST: cytomegalovirus in solid organ transplant; ASTCT: cytomegalovirus after stem cell transplant
- <sub>`infect-015`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Diabetic foot bone infection</b> (1)</summary>

**🔺 Treat diabetic foot bone infection with antibiotics alone or remove bone?**

- *When:* Choose treatment
- *Options:* antibiotics alone / limited bone resection plus antibiotics / amputation / revascularize first
- *It depends on:* blood supply, extent on MRI, dead bone, soft tissue infection, patient goals, foot function
- *AI today:* Early research
- *Guidance to check:* IWGDF/IDSA: diabetes-related foot infection; ADA: foot care
- <sub>`infect-016`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Encephalitis</b> (1)</summary>

**🔺 Start acyclovir before spinal fluid results in suspected viral encephalitis?**

- *When:* Triage
- *Options:* start now and stop if the DNA test is negative / start and repeat the DNA test in days / wait for spinal fluid results
- *It depends on:* altered mental state, fever, seizure, temporal lobe change on MRI, spinal fluid cell count, kidney function
- *AI today:* Early research
- *Guidance to check:* IDSA: encephalitis
- <sub>`infect-049`, draft</sub>

</details>

<details>
<summary><b>Gonorrhea</b> (1)</summary>

**🟡 Which drug for gonorrhea when ceftriaxone cannot be used or has failed?**

- *When:* Choose treatment
- *Options:* gentamicin plus azithromycin / single-dose oral zoliflodacin / oral gepotidacin / repeat ceftriaxone at higher dose with culture
- *It depends on:* infection site such as throat or rectum, severe beta-lactam allergy, culture susceptibility, pregnancy, age and weight, prior treatment
- *AI today:* Early research
- *Guidance to check:* CDC: sexually transmitted infections treatment; FDA: zoliflodacin label
- <sub>`infect-050`, draft</sub>

</details>

<details>
<summary><b>Gram-negative bloodstream infection</b> (1)</summary>

**🟡 Give 7 or 14 days for gram-negative bloodstream infection?**

- *When:* Dose and deliver
- *Options:* 7 days / 14 days / individualize with imaging
- *It depends on:* source controlled, clinical response, organism, immune status, active drug from start
- *AI today:* Early research
- *Guidance to check:* IDSA: complicated urinary tract infection
- <sub>`infect-017`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>HIV diagnosis</b> (1)</summary>

**🟡 Does a reactive HIV screen with a negative confirmatory test mean very early infection?**

- *When:* Diagnose
- *Options:* send viral load now / repeat antibody testing later / treat as early HIV while waiting
- *It depends on:* recent exposure, symptoms, viral load test, use of prevention drugs, pregnancy
- *AI today:* Early research
- *Guidance to check:* CDC: laboratory testing for HIV infection
- <sub>`infect-018`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>HIV exposure</b> (1)</summary>

**🟡 Start emergency HIV prevention drugs after this sexual or needle exposure?**

- *When:* Triage
- *Options:* start now / start and stop if source is negative / no drugs
- *It depends on:* hours since exposure, exposure type, source HIV status and viral load, baseline HIV test, kidney function
- *AI today:* Early research
- *Guidance to check:* CDC: nonoccupational HIV postexposure prophylaxis; CDC: occupational HIV postexposure prophylaxis
- <sub>`infect-019`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>HIV in pregnancy</b> (2)</summary>

**🔺 Plan cesarean birth and intravenous zidovudine for HIV in late pregnancy?**

- *When:* Choose treatment
- *Options:* vaginal birth without zidovudine / vaginal birth with zidovudine / scheduled cesarean with zidovudine
- *It depends on:* viral load near delivery, treatment duration, adherence, ruptured membranes, patient preference
- *AI today:* Early research
- *Guidance to check:* HHS: perinatal HIV guidelines; ACOG: HIV in pregnancy
- <sub>`infect-020`, reviewed by an AI specialist</sub>

**🔺 Support breastfeeding for a parent with HIV and an undetectable viral load?**

- *When:* Hand over and follow up
- *Options:* formula or donor milk / breastfeed with monitoring and infant preventive drugs
- *It depends on:* sustained viral suppression, adherence, parent preference, infant preventive drug plan, access to viral load monitoring
- *AI today:* Human judgment
- *Guidance to check:* HHS: perinatal HIV guidelines; AAP: infant feeding with HIV
- <sub>`infect-051`, draft</sub>

</details>

<details>
<summary><b>HIV prevention</b> (1)</summary>

**🟡 Which HIV prevention option suits this person: daily pill, on-demand pill or injection?**

- *When:* Prevent and screen
- *Options:* daily oral drug / on-demand oral drug / long-acting injection / not indicated now
- *It depends on:* exposure type, kidney function, hepatitis B status, adherence, injection access, pregnancy plans
- *AI today:* Early research
- *Guidance to check:* USPSTF: HIV preexposure prophylaxis; CDC: HIV preexposure prophylaxis
- <sub>`infect-021`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>HIV treatment change</b> (1)</summary>

**🟡 Switch a suppressed patient from daily HIV pills to long-acting injections?**

- *When:* Choose treatment
- *Options:* stay on pills / switch to injections every 2 months / simplify to a different pill
- *It depends on:* duration of viral suppression, prior resistance or failure, hepatitis B status, body mass index, visit reliability, pregnancy plans
- *AI today:* Early research
- *Guidance to check:* HHS: antiretroviral guidelines; FDA: cabotegravir and rilpivirine label
- <sub>`infect-052`, draft</sub>

</details>

<details>
<summary><b>HIV treatment failure</b> (1)</summary>

**🟡 Change the HIV regimen for a detectable viral load, or work on adherence first?**

- *When:* Monitor
- *Options:* adherence support and repeat test / resistance test then decide / change regimen now
- *It depends on:* viral load level and trend, missed doses, resistance test, drug interactions, absorption, current regimen
- *AI today:* Validated tools
- *Guidance to check:* HHS: antiretroviral guidelines
- <sub>`infect-022`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Home intravenous antibiotics</b> (1)</summary>

**🔺 Discharge on home intravenous antibiotics, or use another plan?**

- *When:* Hand over and follow up
- *Options:* home infusion / oral regimen / long-acting injection in clinic / nursing facility or stay in hospital
- *It depends on:* oral option, line safety, home support, injection drug use, monitoring access, kidney function
- *AI today:* Early research
- *Guidance to check:* IDSA: outpatient parenteral antimicrobial therapy
- <sub>`infect-023`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Hospital outbreak</b> (1)</summary>

**🔺 Is this cluster of the same organism a true outbreak that needs action?**

- *When:* Diagnose
- *Options:* declare outbreak and investigate / screen contacts first / enhanced watching / treat as chance
- *It depends on:* baseline rate, shared ward or device, genome relatedness, testing changes, organism type, time window
- *AI today:* Early research
- *Guidance to check:* CDC: healthcare-associated infection outbreak investigation; SHEA: outbreak response
- <sub>`infect-024`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Hospital-acquired pneumonia</b> (1)</summary>

**🟡 Start antibiotics for suspected ventilator pneumonia, and how broad?**

- *When:* Choose treatment
- *Options:* one antipseudomonal drug / add resistant staph cover / two gram-negative drugs plus staph cover / culture and watch
- *It depends on:* oxygenation change, new infiltrate, sputum Gram stain, IV antibiotics in past 90 days, shock, unit resistance rates
- *AI today:* Early research
- *Guidance to check:* IDSA/ATS: hospital-acquired and ventilator-associated pneumonia
- <sub>`infect-053`, draft</sub>

</details>

<details>
<summary><b>Infective endocarditis</b> (1)</summary>

**🔺 Move to oral antibiotics partway through endocarditis treatment?**

- *When:* Dose and deliver
- *Options:* finish intravenously / supervised oral step-down / long-acting injection
- *It depends on:* organism, valve complications, days since cultures cleared, absorption, reliability of follow-up
- *AI today:* Early research
- *Guidance to check:* AHA: infective endocarditis
- <sub>`infect-025`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Intra-abdominal infection</b> (1)</summary>

**🟡 Stop antibiotics about 4 days after source control of an abdominal infection?**

- *When:* Monitor
- *Options:* stop at about 4 days / continue and re-image / continue for bloodstream infection
- *It depends on:* adequacy of source control, fever and white cell trend, bloodstream infection, immune status, residual collection on imaging
- *AI today:* Early research
- *Guidance to check:* IDSA: complicated intra-abdominal infection; SIS: intra-abdominal infection
- <sub>`infect-026`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Intravenous to oral switch</b> (1)</summary>

**🟡 Switch from intravenous to oral antibiotics today?**

- *When:* Dose and deliver
- *Options:* switch today / stay intravenous / switch after source control
- *It depends on:* gut absorption, organism susceptibility, source control, bioavailability of oral option, fever trend, infection site
- *AI today:* Early research
- *Guidance to check:* CDC: antibiotic stewardship; IDSA/SHEA: antibiotic stewardship programs
- *Also faced in:* [Medication safety and care transitions](medication-safety-and-care-transitions.md)
- <sub>`infect-027`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Invasive candidiasis</b> (1)</summary>

**🔺 Start empiric antifungal treatment for suspected Candida infection in the ICU?**

- *When:* Choose treatment
- *Options:* start echinocandin / send markers and wait / do not treat
- *It depends on:* persistent fever on antibiotics, abdominal surgery, feeding through a vein, Candida colonization, beta-glucan, shock
- *AI today:* Validated tools
- *Guidance to check:* IDSA: candidiasis
- *Also faced in:* [Critical care](critical-care.md)
- <sub>`infect-028`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Invasive mold infection</b> (1)</summary>

**🔺 Treat a lung nodule as invasive mold infection before tissue proof?**

- *When:* Diagnose
- *Options:* treat now / bronchoscopy first / biopsy / watch with repeat CT
- *It depends on:* neutropenia or transplant, CT pattern, galactomannan, bronchoscopy result, mold-active prophylaxis, bleeding risk
- *AI today:* Early research
- *Guidance to check:* IDSA: aspergillosis; NCCN: prevention and treatment of cancer-related infections
- <sub>`infect-029`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Isolation precautions</b> (1)</summary>

**🟡 Put this patient with fever and rash in airborne isolation before tests return?**

- *When:* Triage
- *Options:* airborne isolation now / contact and droplet precautions / standard precautions
- *It depends on:* rash pattern, vaccination history, known exposure, travel, immune status, room availability
- *AI today:* Early research
- *Guidance to check:* CDC: isolation precautions; CDC: measles infection control
- <sub>`infect-030`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Latent tuberculosis</b> (1)</summary>

**🟡 Give preventive treatment after a positive latent tuberculosis test?**

- *When:* Choose treatment
- *Options:* treat with a short rifamycin course / repeat or use the other test type / rule out active disease first / do not treat
- *It depends on:* exposure risk, prior BCG vaccine, age, immune suppression, chest X-ray, liver disease
- *AI today:* Validated tools
- *Guidance to check:* USPSTF: latent tuberculosis screening; CDC/NTCA: latent tuberculosis treatment
- <sub>`infect-031`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Malaria</b> (2)</summary>

**🔺 Order same-day malaria testing for fever after travel to an endemic area?**

- *When:* Triage
- *Options:* same-day smear and rapid test / repeat smears over 2 to 3 days / no malaria testing
- *It depends on:* travel destination and dates, preventive drug use, fever pattern, platelet count, pregnancy, confusion
- *AI today:* Early research
- *Guidance to check:* CDC: malaria diagnosis and treatment
- <sub>`infect-054`, draft</sub>

**🔺 Treat this malaria with IV artesunate or with oral tablets?**

- *When:* Choose treatment
- *Options:* oral combination tablets / IV artesunate then an oral course / oral drug now while IV drug is obtained
- *It depends on:* parasite percentage, consciousness, kidney function, species, vomiting, pregnancy
- *AI today:* Early research
- *Guidance to check:* CDC: malaria diagnosis and treatment; FDA: artesunate label
- <sub>`infect-055`, draft</sub>

</details>

<details>
<summary><b>Neutropenic fever</b> (1)</summary>

**🟡 Add antifungal cover when fever persists after 4 to 7 days of antibiotics in neutropenia?**

- *When:* Monitor
- *Options:* CT and markers then treat only if positive / start mold-active antifungal now / continue antibiotics alone
- *It depends on:* days of fever, expected neutropenia length, chest CT, fungal markers, mold-active prophylaxis, clinical stability
- *AI today:* Early research
- *Guidance to check:* IDSA: fever and neutropenia; NCCN: prevention and treatment of cancer-related infections
- <sub>`infect-056`, draft</sub>

</details>

<details>
<summary><b>Pelvic inflammatory disease</b> (1)</summary>

**🟡 Admit for intravenous treatment of pelvic inflammatory disease or treat at home?**

- *When:* Triage
- *Options:* outpatient treatment with early review / admit / urgent gynecology review
- *It depends on:* pregnancy, abscess on ultrasound, vomiting, fever severity, surgical emergency not excluded, failed oral treatment
- *AI today:* Early research
- *Guidance to check:* CDC: sexually transmitted infections treatment
- <sub>`infect-032`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Pneumocystis prevention</b> (1)</summary>

**🟡 Start Pneumocystis prevention for someone on long-term steroids or other immune suppression?**

- *When:* Prevent and screen
- *Options:* start sulfa-based drug / use alternative drug / no prevention
- *It depends on:* steroid dose and duration, second immune drug, lymphocyte count, transplant, sulfa allergy, kidney function
- *AI today:* Early research
- *Guidance to check:* NCCN: prevention and treatment of cancer-related infections; AST: Pneumocystis in solid organ transplant
- <sub>`infect-033`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Positive blood culture</b> (1)</summary>

**🟡 Is a skin-type staph in one blood culture bottle a contaminant?**

- *When:* Diagnose
- *Options:* treat as contaminant / repeat cultures before deciding / treat as true infection
- *It depends on:* number of positive sets, time to positivity, central line or implant, fever, repeat cultures
- *AI today:* Early research
- *Guidance to check:* IDSA: catheter-related infection; CDC: blood culture contamination prevention
- <sub>`infect-034`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Prosthetic joint infection</b> (1)</summary>

**🔺 Clean out and keep the infected joint replacement, or remove it?**

- *When:* Choose treatment
- *Options:* debride and retain / one-stage exchange / two-stage exchange / long-term suppression
- *It depends on:* symptom duration, implant stability, sinus tract, organism, soft tissue quality, surgical fitness
- *AI today:* Validated tools
- *Guidance to check:* IDSA: prosthetic joint infection; MSIS: periprosthetic joint infection
- <sub>`infect-035`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Resistant gram-negative infection</b> (2)</summary>

**🟡 Use a carbapenem when the organism makes an extended-spectrum beta-lactamase?**

- *When:* Choose treatment
- *Options:* carbapenem / non-carbapenem active drug / oral step-down once stable
- *It depends on:* infection site, severity, susceptibility report, carbapenem-resistance history, allergy, oral option available
- *AI today:* Early research
- *Guidance to check:* IDSA: antimicrobial-resistant gram-negative infections
- <sub>`infect-036`, reviewed by an AI specialist</sub>

**🟡 Which newer drug for carbapenem-resistant bacteria, given the resistance enzyme found?**

- *When:* Choose treatment
- *Options:* ceftazidime-avibactam or similar combination / aztreonam-avibactam for metallo-enzymes / cefiderocol / sulbactam-durlobactam for Acinetobacter
- *It depends on:* carbapenemase type, species, susceptibility results, infection site, kidney function, drug access
- *AI today:* Early research
- *Guidance to check:* IDSA: antimicrobial-resistant gram-negative infections; FDA: aztreonam-avibactam label
- <sub>`infect-037`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Resistant organism screening</b> (1)</summary>

**🟡 Screen this admission for Candida auris or carbapenem-resistant bacteria?**

- *When:* Prevent and screen
- *Options:* screen and isolate until results / screen without isolation / no screening
- *It depends on:* recent care abroad or in a long-term acute care facility, ventilator or tracheostomy, prior colonization, outbreak at sending facility, unit type
- *AI today:* Early research
- *Guidance to check:* CDC: Candida auris screening; CDC: multidrug-resistant organism containment
- <sub>`infect-057`, draft</sub>

</details>

<details>
<summary><b>Respiratory viral infection</b> (1)</summary>

**🟡 Start an antiviral for influenza or COVID-19 in this outpatient?**

- *When:* Choose treatment
- *Options:* start oral antiviral / no antiviral with safety-net advice / refer for IV antiviral
- *It depends on:* days since symptom onset, age, immune suppression, pregnancy, drug interactions, kidney function
- *AI today:* Early research
- *Guidance to check:* IDSA: influenza; IDSA: COVID-19 treatment
- <sub>`infect-058`, draft</sub>

</details>

<details>
<summary><b>Sepsis</b> (1)</summary>

**🔺 Is this emergency patient with a blood culture ordered at high risk of sepsis within 24 hours?**

- *When:* Judge risk and stage
- *Options:* antibiotics now and ICU review / rapid assessment then antibiotics within 3 hours / monitor without antibiotics
- *It depends on:* sepsis risk score, vital signs, lactate, white cell and platelet counts, likely source, immune status
- *AI today:* Authorized product, such as Sepsis ImmunoScore
- *Guidance to check:* SCCM: Surviving Sepsis Campaign
- <sub>`infect-059`, draft</sub>

</details>

<details>
<summary><b>Skin and soft tissue infection</b> (1)</summary>

**🟡 Add methicillin-resistant staph cover for cellulitis?**

- *When:* Choose treatment
- *Options:* strep-focused drug only / add resistant staph cover / drain and culture first
- *It depends on:* pus or abscess, prior resistant staph, injection drug use, systemic illness, failed first antibiotic
- *AI today:* Early research
- *Guidance to check:* IDSA: skin and soft tissue infections
- <sub>`infect-038`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Spinal epidural abscess</b> (1)</summary>

**🔺 Get an emergency whole-spine MRI for back pain with fever or raised markers?**

- *When:* Triage
- *Options:* MRI now / MRI within a day / observe with safety-net
- *It depends on:* fever, injection drug use, recent bacteremia, new weakness, bladder change, inflammatory markers
- *AI today:* Early research
- *Guidance to check:* ACR: low back pain imaging; IDSA: vertebral osteomyelitis
- <sub>`infect-039`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Staph aureus bloodstream infection</b> (3)</summary>

**🟡 Is an echo through the esophagus needed in Staph aureus bloodstream infection?**

- *When:* Choose tests
- *Options:* surface echo only / add esophageal echo / repeat echo in about a week
- *It depends on:* surface echo quality, prosthetic valve or pacemaker, days of positive cultures, community onset, embolic signs
- *AI today:* Validated tools
- *Guidance to check:* AHA: infective endocarditis; IDSA: Staphylococcus aureus bacteremia
- <sub>`infect-040`, reviewed by an AI specialist</sub>

**🔺 Is this Staph aureus bloodstream infection low risk enough for a 2-week course?**

- *When:* Judge risk and stage
- *Options:* 2-week course / 4 to 6 week course / whole-body imaging before deciding
- *It depends on:* follow-up culture clearance, echo result, implants or grafts, deep or spread focus, fever at 72 hours, dialysis
- *AI today:* Early research
- *Guidance to check:* IDSA: Staphylococcus aureus bacteremia
- <sub>`infect-041`, reviewed by an AI specialist</sub>

**🔺 Change or add drugs when Staph aureus blood cultures stay positive for days?**

- *When:* Monitor
- *Options:* find and drain a focus first / switch drug / add a second drug
- *It depends on:* days positive, undrained focus, drug levels, susceptibility, lung involvement, retained device
- *AI today:* Early research
- *Guidance to check:* IDSA: Staphylococcus aureus bacteremia
- <sub>`infect-042`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Starting HIV treatment</b> (2)</summary>

**🔺 Delay HIV treatment when tuberculosis or cryptococcal meningitis is present?**

- *When:* Choose treatment
- *Options:* start HIV drugs right away / start within weeks / delay until brain infection controlled
- *It depends on:* CD4 count, infection site, brain involvement, response to infection treatment, drug interactions
- *AI today:* Early research
- *Guidance to check:* HHS: opportunistic infections in adults with HIV; HHS: antiretroviral guidelines
- <sub>`infect-043`, reviewed by an AI specialist</sub>

**🟡 Which first HIV regimen to start on the day of diagnosis?**

- *When:* Choose treatment
- *Options:* integrase inhibitor based pill / boosted protease inhibitor regimen pending resistance test / two-drug regimen once results are known
- *It depends on:* prior cabotegravir prevention injections, hepatitis B status, pregnancy potential, kidney function, viral load, drug interactions
- *AI today:* Early research
- *Guidance to check:* HHS: antiretroviral guidelines
- <sub>`infect-060`, draft</sub>

</details>

<details>
<summary><b>Syphilis</b> (2)</summary>

**🔺 Do a lumbar puncture in syphilis with eye, ear or neurologic symptoms?**

- *When:* Judge risk and stage
- *Options:* puncture then treat / treat as neurologic syphilis without puncture / treat for stage only
- *It depends on:* cranial nerve signs, vision or hearing loss, HIV status, titer, stage, treatment delay
- *AI today:* Early research
- *Guidance to check:* CDC: sexually transmitted infections treatment
- <sub>`infect-044`, reviewed by an AI specialist</sub>

**🟡 Is a syphilis titer that has not fallen a treatment failure, reinfection or slow response?**

- *When:* Monitor
- *Options:* observe with repeat titers / retreat / lumbar puncture and retreat
- *It depends on:* titer change, months since treatment, stage treated, new exposure, HIV status, symptoms
- *AI today:* Early research
- *Guidance to check:* CDC: sexually transmitted infections treatment
- <sub>`infect-045`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Urinary tract infection</b> (1)</summary>

**🟡 Which first antibiotic for kidney infection or urinary infection with fever?**

- *When:* Choose treatment
- *Options:* narrow IV or oral agent / broader agent for resistance risk / carbapenem or newer agent for shock with resistance risk
- *It depends on:* sepsis or shock, resistance on prior urine cultures, recent antibiotic exposure, local resistance rates, allergy, kidney function
- *AI today:* Early research
- *Guidance to check:* IDSA: complicated urinary tract infection
- <sub>`infect-061`, draft</sub>

</details>

<details>
<summary><b>Vertebral osteomyelitis</b> (1)</summary>

**🔺 Hold antibiotics until a spine biopsy is taken in suspected vertebral infection?**

- *When:* Choose tests
- *Options:* hold until biopsy / start now / treat on blood cultures without biopsy
- *It depends on:* neurologic deficit, sepsis, blood culture result, biopsy delay, recent antibiotics
- *AI today:* Early research
- *Guidance to check:* IDSA: vertebral osteomyelitis
- <sub>`infect-046`, reviewed by an AI specialist</sub>

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Give an oral penicillin challenge without skin testing first? ([Allergy and immunology](allergy-and-immunology.md))
- Refer for early valve surgery during antibiotic treatment of endocarditis? ([Cardiology](cardiology.md))
- Remove the whole device system when a patient with a pacemaker has a bloodstream infection? ([Cardiology](cardiology.md))
- Do a lumbar puncture in a well-looking infant aged 22 to 60 days with fever? ([Emergency medicine](emergency-medicine.md))
- Start rabies prevention now or wait for animal observation or testing? ([Emergency medicine](emergency-medicine.md))
- Give antiviral prophylaxis before immune-suppressing drugs in current or past hepatitis B? ([Gastroenterology and liver](gastroenterology-and-liver.md))
- Start antiviral treatment or monitor in chronic hepatitis B? ([Gastroenterology and liver](gastroenterology-and-liver.md))
- Use a simplified treatment course or refer to a specialist for hepatitis C? ([Gastroenterology and liver](gastroenterology-and-liver.md))
- Explore in the operating room now or image first when necrotizing infection is suspected? ([General surgery and trauma](general-surgery-and-trauma.md))
- Change the vancomycin dose after the first levels? ([Medication safety and care transitions](medication-safety-and-care-transitions.md))
- Can this patient with low neutrophils and fever go home on oral antibiotics? ([Oncology](oncology.md))
- Give a full penicillin course, one injection or follow-up only to a baby exposed to syphilis? ([Pediatrics and newborn care](pediatrics-and-newborn-care.md))
- Treat bacteria in the urine of a patient without urinary symptoms? ([Primary care and prevention](primary-care-and-prevention.md))
- Withhold a live vaccine because of immune suppression or pregnancy? ([Primary care and prevention](primary-care-and-prevention.md))
