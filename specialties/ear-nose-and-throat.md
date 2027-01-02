# Ear, nose and throat

[← Ophthalmology](ophthalmology.md) · [All specialties](README.md) · [Dental and oral health →](dental-and-oral-health.md)

[Studies, code and data for this specialty](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/landscape/specialties/ear-nose-and-throat.md)

**310 decisions across 57 clinical problems.** Open a problem to see its decisions, in order of care.

■ AI acts, a clinician checks samples: 3 · ● AI recommends, the clinician decides: 159 · ▲ AI informs, the clinician decides: 148

AI might help with 307 of these. The other 3 rest on human judgment.

> **Research only. No clinician has reviewed it. Never use it for patient care.** AI wrote it. Each decision says how far it has been checked.

<details>
<summary><b>Acute middle ear infection</b> (4)</summary>

**Admit a patient with an ear infection who becomes dizzy or suddenly loses hearing?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Admit for intravenous antibiotics, scan and ear drainage / Same-day specialist hearing test and drainage / Spinal tap and meningitis treatment now
- *It depends on:* headache or stiff neck, inner ear loss on tuning fork or test, jerking eye movements, swelling behind ear, suspected cholesteatoma, weak immunity
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-072`, checked by an AI acting as a specialist</sub>

**Call a child's eardrum bulging on this ear video and arrange a visit?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Arrange a visit to confirm and decide treatment / Repeat the recording / Examine in person for another cause
- *It depends on:* child at least 6 months old, bulging visible on video, ear tubes or past ear surgery, suspected foreign body, fever and ear pain, image quality
- *AI:* ● recommends. Today: authorized product, such as Tyto Insights for Eardrum Bulging Detection
- *Guidance to check:* AAP: acute otitis media
- *Documents:* [The diagnosis and management of acute otitis media](https://doi.org/10.1542/peds.2012-3488) (2013)
- <sub>`ear-001`, checked by an AI acting as a specialist</sub>

**Give a blood thinner for a brain vein clot caused by a child's mastoiditis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotics and drainage alone / Add heparin before or soon after surgery / Delay heparin and repeat the scan
- *It depends on:* clot size and spread, bleeding on scan, surgery planned within a day, drowsiness or vision loss, platelet count, clotting disorder
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: pediatric venous thromboembolism
- <sub>`ear-073`, checked by an AI acting as a specialist</sub>

**Operate now for acute mastoiditis, or give intravenous antibiotics with ear drainage first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Intravenous antibiotics plus eardrum drainage and tube / Add abscess drainage / Mastoidectomy now / Neurosurgical transfer
- *It depends on:* swelling behind the ear, abscess or bone loss on CT, facial weakness, headache or drowsiness, venous sinus clot, response at 24 to 48 hours
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-002`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Acute sinusitis</b> (5)</summary>

**Explore the nose now for invasive fungal sinusitis in a patient with weak immunity?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Biopsy and antifungal now / Emergency surgical removal plus antifungal / Repeat endoscopy within hours
- *It depends on:* neutrophil count, diabetic ketoacidosis or transplant, facial numbness, dark or pale nasal tissue, vision change, CT findings
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: aspergillosis; NCCN: prevention and treatment of cancer-related infections
- <sub>`ear-003`, checked by an AI acting as a specialist</sub>

**Look for a tooth cause of a one-sided cheek sinus infection?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Dental exam with cone-beam CT / Nasal scope and sinus CT first / Dental and sinus care planned together / Treat the sinus alone
- *It depends on:* foul one-sided drainage, recent upper dental work or implant, tooth pain, cheek sinus only on CT, failed antibiotics
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAE: maxillary sinusitis of endodontic origin
- <sub>`ear-074`, checked by an AI acting as a specialist</sub>

**Test immunity or allergy in an adult with four or more sinus infections a year?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Scope or CT during the next attack / Antibody levels with vaccine response / Allergy testing / Allergy and antibody tests together
- *It depends on:* symptom-free gaps between attacks, attack proven by scope or CT, pneumonia or ear infections too, asthma or allergy, immune-lowering drugs, migraine features
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: adult sinusitis
- *Documents:* [Clinical Practice Guideline: Adult Sinusitis Update](https://doi.org/10.1002/ohn.1344) (2025)
- <sub>`ear-075`, checked by an AI acting as a specialist</sub>

**Drain an orbital abscess from sinusitis in a child now, or try antibiotics first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Intravenous antibiotics with frequent eye checks / Endoscopic drainage now / Open drainage now / Neurosurgical care
- *It depends on:* vision and pupil, eye movement and bulging, abscess size and site on CT, age, brain symptoms, change over 24 to 48 hours
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: acute bacterial sinusitis in children; ACR: sinusitis imaging in children
- *Documents:* [Clinical practice guideline for the diagnosis and management of acute bacterial sinusitis in…](https://doi.org/10.1542/peds.2013-1071) (2013)
- <sub>`ear-004`, checked by an AI acting as a specialist</sub>

**Drain the sinuses the same day when infection has spread to the brain or forehead bone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Sinus and brain drainage together / Brain drainage first / Sinus drainage with antibiotics alone / Antibiotics with early repeat MRI
- *It depends on:* drowsiness or seizure, collection size on MRI, forehead swelling, clot in a brain vein, sinus involved, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-076`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Adult hearing loss</b> (13)</summary>

**Watch, patch or operate on an eardrum torn by a blow, blast or cotton swab?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep dry and recheck in weeks / Patch in clinic / CT and urgent ear surgery review / Antibiotic drops for a dirty wound
- *It depends on:* vertigo or jerking eye movements, inner ear loss on hearing test, facial weakness, clear fluid leak, hole size, dirty water exposure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-077`, checked by an AI acting as a specialist</sub>

**Order an MRI for hearing loss that is worse in one ear?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI of inner ear canals / Repeat hearing test in 6 months / Brainstem response test when MRI is unsafe
- *It depends on:* size of difference between ears, word score, one-sided tinnitus, noise history, balance or facial symptoms, MRI-unsafe implant
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CNS: vestibular schwannoma screening; ACR: hearing loss and vertigo imaging
- *Documents:* [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guidelines Update for…](https://doi.org/10.1227/neu.0000000000003426) (2026); [ACR Appropriateness Criteria® Hearing Loss and/or Vertigo](https://doi.org/10.1016/j.jacr.2018.09.020) (2018); [Clinical Practice Guideline: Age-Related Hearing Loss](https://doi.org/10.1002/ohn.750) (2024)
- <sub>`ear-005`, checked by an AI acting as a specialist</sub>

**Accept a hearing test that does not match how the person hears, or test further?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Repeat the hearing test with fresh instructions / Brainstem response and ear emission tests / Treat as sudden hearing loss while testing / Support and recheck when inner ear tests are normal
- *It depends on:* tone and speech results disagree, results change between visits, stress or injury claim, ear emissions present, sudden onset, nerve signs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-270`, draft</sub>

**Choose a cochlear implant, cross-over aid or bone conduction device for one-sided deafness in an adult?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cochlear implant / Cross-over hearing aid / Bone conduction device / No device with communication strategies
- *It depends on:* years of deafness, hearing in the better ear, hearing nerve present on MRI, bothersome tinnitus, word score in the poor ear, commitment to training
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* American Cochlear Implant Alliance: single-sided deafness; FDA: cochlear implant labeling
- *Documents:* [American Cochlear Implant Alliance Task Force Guidelines for Clinical Assessment and…](https://doi.org/10.1097/aud.0000000000001260) (2022); [Premarket approval letter P960058/S167, HiResolution Bionic Ear System](https://www.accessdata.fda.gov/cdrh_docs/pdf/P960058S167A.pdf) (2026)
- <sub>`ear-078`, checked by an AI acting as a specialist</sub>

**Go ahead with a cochlear implant in an adult over 80, or stay with hearing aids?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Implant under general anesthesia / Implant under local anesthesia with light sedation / Refit aids and add a remote microphone
- *It depends on:* word score in each ear with fitted aids, anesthesia risk, memory test result, balance and falls, support for training, personal goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO-HNS: age-related hearing loss; American Cochlear Implant Alliance: adult candidacy
- *Documents:* [Clinical Practice Guideline: Age-Related Hearing Loss](https://doi.org/10.1002/ohn.750) (2024); [American Cochlear Implant Alliance Task Force: Recommendations for Determining Cochlear…](https://doi.org/10.1002/lary.30879) (2024)
- <sub>`ear-079`, checked by an AI acting as a specialist</sub>

**Refer an adult who struggles with hearing aids for cochlear implant evaluation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer for implant evaluation / Refit or upgrade hearing aids / Remote microphone and hearing rehabilitation
- *It depends on:* word score in better ear, average tone threshold, aids well fitted, years of deafness, one-sided deafness, cognition and goals
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAO-HNS: age-related hearing loss; CMS: cochlear implantation
- *Documents:* [Clinical Practice Guideline: Age-Related Hearing Loss](https://doi.org/10.1002/ohn.750) (2024); [American Cochlear Implant Alliance Task Force: Recommendations for Determining Cochlear…](https://doi.org/10.1002/lary.30879) (2024)
- <sub>`ear-007`, checked by an AI acting as a specialist</sub>

**Repair a dry, long-standing hole in the eardrum, or leave it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep dry and watch / Eardrum repair surgery / Patch in clinic for a small hole / Hearing aid
- *It depends on:* hearing level in each ear, infections per year, wish to swim, hole size and edge, skin growing in, only hearing ear
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-080`, checked by an AI acting as a specialist</sub>

**Suggest over-the-counter hearing aids, prescription aids or neither?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Over-the-counter aids or hearing aid software on earbuds / Prescription aids fitted by audiologist / Medical exam first / Assistive listening device
- *It depends on:* adult age, perceived severity, one-sided loss, ear drainage or vertigo, sudden change, dexterity and cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: over-the-counter hearing aids; AAO-HNS: age-related hearing loss
- *Documents:* [Clinical Practice Guideline: Age-Related Hearing Loss](https://doi.org/10.1002/ohn.750) (2024)
- <sub>`ear-006`, checked by an AI acting as a specialist</sub>

**Treat hearing loss from otosclerosis with stapes surgery, a hearing aid or watching?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stapes surgery / Hearing aid / Repeat hearing tests without treatment / Cochlear implant evaluation when word scores are poor
- *It depends on:* air-bone gap on hearing test, inner ear hearing level, only hearing ear, Meniere disease or canal opening on CT, job needing balance or diving, fitness and preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-081`, checked by an AI acting as a specialist</sub>

**Which wax removal method for a blocked ear canal, or leave the wax alone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Softening drops with or without irrigation / Manual removal with instruments / Refer for microscope cleaning / Leave harmless wax alone
- *It depends on:* symptoms or eardrum hidden, eardrum hole or past ear surgery, blood thinner use, diabetes or weak immunity, narrow canal, able to report symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: earwax
- *Documents:* [Clinical Practice Guideline (Update): Earwax (Cerumen Impaction)](https://doi.org/10.1177/0194599816671491) (2017)
- <sub>`ear-082`, checked by an AI acting as a specialist</sub>

**Repeat the MRI when one-sided hearing loss worsens after a normal scan?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat MRI of inner ear canals / Repeat hearing test on a set date / Blood tests for autoimmune disease or syphilis / Treat as Meniere disease
- *It depends on:* contrast and quality of first scan, months since that scan, speed of change, new facial or balance symptoms, attacks that come and go, exam for other causes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-083`, checked by an AI acting as a specialist</sub>

**Which hearing checks for an adult on cisplatin or a long aminoglycoside course?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* High-pitch hearing test before each cycle or weekly / Test at start and end only / Bedside ear emission and balance checks / Test only if symptoms appear
- *It depends on:* baseline hearing test done, planned total dose, kidney function, other ear-toxic drugs, new ringing or unsteadiness, too ill for a booth test
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASHA: ototoxicity monitoring; AAA: ototoxicity monitoring
- *Documents:* [Audiological ototoxicity monitoring guidelines: a review of current evidence and appraisal of…](https://doi.org/10.1080/14992027.2023.2278018) (2024)
- <sub>`ear-084`, checked by an AI acting as a specialist</sub>

**Which step when a cochlear implant user's hearing suddenly drops?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Swap outside parts and reprogram / Device integrity test plus CT / Same-day care for device infection / Revision surgery
- *It depends on:* outside parts swapped, device integrity test, skin redness or swelling over implant, fever, recent head injury, facial twitching or pain
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-085`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>After neck surgery</b> (4)</summary>

**Take out the neck drain today, or leave it?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove today / Keep and recheck tomorrow / Test the fluid / Call the surgeon
- *It depends on:* output over the last day, color or milky fluid, swelling, suction holding, walking and eating
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: neck dissection; ERAS Society: head and neck surgery
- <sub>`ear-299`, draft</sub>

**Check calcium again tonight after whole thyroid removal, tomorrow, or only with symptoms?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Tonight / Tomorrow morning / Blood test after discharge / Calcium tablets and check if symptoms
- *It depends on:* hormone level after surgery, first calcium result, tingling, lymph nodes removed, going home today
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATA: low calcium after thyroid surgery; AAO-HNS: thyroidectomy
- <sub>`ear-300`, draft</sub>

**Start mouth feeding now after larynx removal, or keep the feeding tube longer?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start fluids now / Test for a leak first / Keep tube feeding and review
- *It depends on:* past radiation, flap used, fever or neck redness, days since surgery, saliva leak test, nutrition
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ERAS Society: head and neck surgery
- *Documents:* [Optimal Perioperative Care in Major Head and Neck Cancer Surgery With Free Flap…](https://doi.org/10.1001/jamaoto.2016.2981) (2017)
- <sub>`ear-301`, draft</sub>

**Is this patient likely enough to return to hospital after major neck surgery to add early home visits?**

- *When:* Hand over and follow up · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Standard clinic visit / Nurse call within days / Home nursing / Delay discharge
- *It depends on:* length of stay, new tracheostomy or feeding tube, lives alone, distance, wound problems, alcohol use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-309`, draft</sub>

</details>

<details>
<summary><b>After nose and ear surgery</b> (3)</summary>

**Restart CPAP straight after nose or sinus surgery, or wait?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Restart tonight / Restart at lower pressure with a mouth mask / Wait with overnight monitoring
- *It depends on:* sleep apnea severity, skull base opened, bleeding or packs, oxygen overnight, heart or lung disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASM: perioperative sleep apnea; AAO-HNS: sleep apnea
- <sub>`ear-294`, draft</sub>

**Clean out the nose this week after sinus surgery, later, or leave to rinses?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* This week / In two to three weeks / Rinses alone with a symptom check
- *It depends on:* crusting and blockage, polyps, pain with the last cleaning, rinse use, travel distance
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Rhinologic Society: care after sinus surgery
- <sub>`ear-295`, draft</sub>

**Clear this person to fly soon after ear or sinus surgery?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Clear now / Delay and recheck / Fly with preventive steps
- *It depends on:* operation type, days since surgery, packing in place, bleeding or leak risk, ability to clear the ears, flight length
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* Aerospace Medical Association: fitness to fly; AAO-HNS: barotrauma
- <sub>`ear-296`, draft</sub>

</details>

<details>
<summary><b>After tonsil surgery</b> (2)</summary>

**Send a child to hospital when a parent reports blood in the spit after tonsil surgery?**

- *When:* Hand over and follow up · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call an ambulance / Come to the emergency department now / Watch at home with a timed call back
- *It depends on:* streaks or fresh blood, still bleeding, day after surgery, pallor or repeated swallowing, distance from hospital
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO-HNS: tonsillectomy in children
- <sub>`ear-290`, draft</sub>

**Bring in a child who stops drinking after tonsil surgery, or coach by phone?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Adjust home pain plan and call back / Clinic or day unit fluids / Emergency department
- *It depends on:* urine in the last hours, age and weight, pain drugs really given, vomiting, parent confidence
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: tonsillectomy in children
- <sub>`ear-291`, draft</sub>

</details>

<details>
<summary><b>After voice surgery</b> (1)</summary>

**Which voice rest after vocal fold surgery: none, light use or full silence?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Full silence for a few days / Light use from the start / Supervised return with a voice therapist
- *It depends on:* size and site of the cut, job that needs the voice, work leave, past healing, ability to comply
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: hoarseness; ASHA: voice therapy
- <sub>`ear-298`, draft</sub>

</details>

<details>
<summary><b>Airway alert</b> (1)</summary>

**Who adds a difficult airway alert to this patient's chart, bracelet and letters?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Surgeon before leaving the operating room / Anesthesiologist / Ward nurse at admission / Joint review before adding one
- *It depends on:* reason for difficulty, neck breather or not, mask ventilation possible, last successful method, other hospitals used
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASA: difficult airway; AAO-HNS: airway alerts
- <sub>`ear-302`, draft</sub>

</details>

<details>
<summary><b>Airway obstruction</b> (11)</summary>

**Remove an object from a child's nose or ear now, or refer for removal under anesthesia?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove in clinic now / Emergency removal under anesthesia / Next-day specialist clinic
- *It depends on:* button battery or magnet, sharp or soft object, time in place, failed attempts, eardrum injury, cooperation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* National Capital Poison Center: button battery ingestion and injury
- *Documents:* [Battery Ingestion Triage and Treatment Guideline](https://www.poison.org:443/battery/guideline) (2018)
- <sub>`ear-008`, checked by an AI acting as a specialist</sub>

**Scope during exercise, or treat as asthma, in an athlete with noisy breathing?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Scope during exercise / Speech and breathing therapy trial / Exercise asthma test first / Both tests before more inhalers
- *It depends on:* noise on breathing in, peaks at full effort, relief within minutes of stopping, inhaler response, lung function result, throat tightness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CHEST: inducible laryngeal obstruction
- <sub>`ear-086`, checked by an AI acting as a specialist</sub>

**Scope the airway of an infant with noisy breathing, or watch growth at home?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Awake office scope / Operating room airway endoscopy / Watch with weight checks / Reflux treatment trial
- *It depends on:* age at onset, feeding and weight gain, blue or apnea spells, prior intubation, worse lying flat, skin hemangioma
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* International Pediatric Otolaryngology Group: laryngomalacia
- <sub>`ear-009`, checked by an AI acting as a specialist</sub>

**Take a child with a choking episode but normal X-ray for bronchoscopy?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Rigid bronchoscopy now / Low-dose chest CT first / Observe and re-examine
- *It depends on:* witnessed choking, one-sided wheeze or quiet breath sounds, food type, persistent cough, age, oxygen level
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: ingested or aspirated foreign body in children
- *Documents:* [ACR Appropriateness Criteria® Ingested or Aspirated Foreign Body-Child](https://doi.org/10.1016/j.jacr.2025.12.013) (2026)
- *Also faced in:* [Emergency medicine](emergency-medicine.md)
- <sub>`ear-010`, checked by an AI acting as a specialist</sub>

**Dilate, inject, resect or place a tracheostomy for narrowing below the vocal cords?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Scope dilation with steroid injection / Serial office steroid injections / Open resection or reconstruction / Tracheostomy
- *It depends on:* degree and length of narrowing, distance from vocal cords, cause such as intubation or vasculitis, months since last dilation, breathing limit, fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-060`, checked by an AI acting as a specialist</sub>

**Intubate an adult with epiglottitis now, or watch closely in intensive care?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Intensive care with antibiotics and repeat scope / Awake intubation in the operating room / Awake tracheostomy
- *It depends on:* noisy breathing or distress, drooling and sitting upright, swelling and abscess on scope, speed of onset, diabetes, oxygen level
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-087`, checked by an AI acting as a specialist</sub>

**Operate on a baby's floppy larynx, or keep watching?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Feeding changes with weight checks / Add reflux drug trial / Trim the floppy tissue / Tracheostomy or breathing support
- *It depends on:* weight gain, blue or apnea spells, chest pulling in, oxygen level, nerve or heart disease, second airway problem on scope
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* International Pediatric Otolaryngology Group: laryngomalacia
- <sub>`ear-088`, checked by an AI acting as a specialist</sub>

**Which airway plan for an adult with both vocal folds paralyzed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with rescue plan / Tracheostomy / Laser widening of the gap / Stitch one fold aside for now
- *It depends on:* noisy breathing at rest, cause and chance of recovery, weeks since thyroid surgery, aspiration, voice needs, fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-089`, checked by an AI acting as a specialist</sub>

**Which next step for a baby who keeps failing removal of the breathing tube?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid and another attempt / Balloon dilation or cricoid split / Tracheostomy / Early windpipe reconstruction
- *It depends on:* scope findings, weight, oxygen and pressure needs, number of failed attempts, nerve or heart disease, small jaw
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-090`, checked by an AI acting as a specialist</sub>

**Which treatment for a hemangioma narrowing a baby's windpipe?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Propranolol with monitoring / Propranolol plus steroid / Scope removal or steroid injection / Tracheostomy
- *It depends on:* degree of narrowing, noisy breathing at rest, beard-area skin marks, heart or brain artery defects, low blood sugar or wheeze risk, response in 48 hours
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: infantile hemangiomas
- *Documents:* [Clinical Practice Guideline for the Management of Infantile Hemangiomas](https://doi.org/10.1542/peds.2018-3475) (2019)
- <sub>`ear-091`, checked by an AI acting as a specialist</sub>

**Secure the airway in the operating room, at the bedside or by neck incision for upper airway swelling?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Medical treatment with close watch in intensive care / Awake scope intubation in operating room / Bedside intubation with surgeon ready / Awake tracheostomy, or emergency neck opening if oxygen cannot be kept up
- *It depends on:* likely cause, stridor and drooling, voice change, oxygen level, floor of mouth or tongue swelling, scope findings, speed of worsening
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: difficult airway management
- *Documents:* [2022 American Society of Anesthesiologists Practice Guidelines for Management of the Difficult…](https://doi.org/10.1097/aln.0000000000004002) (2022); [Canadian Airway Focus Group updated consensus-based recommendations for management of the…](https://doi.org/10.1007/s12630-021-02008-z) (2021)
- <sub>`ear-011`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Balance rehabilitation</b> (6)</summary>

**Which balance function tests, if any, for dizziness with a normal bedside exam?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Video head impulse and caloric tests / Full battery with rotary chair and evoked muscle potentials / No testing and treat by history / Hearing test only
- *It depends on:* episodic or constant symptoms, hearing difference between ears, positional test result, bouncing vision when walking, ototoxic drug exposure, planned ear surgery or injection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-061`, checked by an AI acting as a specialist</sub>

**Which tests for a child with repeated dizzy spells?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Hearing test plus symptom diary / Vestibular function tests / ECG first / Brain MRI
- *It depends on:* spell length, headache or family migraine, fainting with effort, hearing loss or implant, unsteady walk or odd eye movements, late walking
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-092`, checked by an AI acting as a specialist</sub>

**Name long-lasting dizziness as postural-perceptual dizziness, vestibular migraine or uncompensated loss?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Therapy plus antidepressant for postural-perceptual dizziness / Migraine prevention plan / Vestibular therapy for uncompensated loss / Further testing
- *It depends on:* 3 months of symptoms, worse upright or with visual motion, migraine features, vestibular test results, anxiety, triggering event
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-062`, checked by an AI acting as a specialist</sub>

**Refer for vestibular therapy after inner ear balance loss, or wait for natural recovery?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Supervised vestibular therapy / Home exercise program with review / Wait and recheck
- *It depends on:* weeks since onset, one or both sides affected, falls, ongoing use of vertigo-suppressing drugs, vision or foot sensation loss, daily activity limits
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APTA: vestibular rehabilitation for peripheral vestibular hypofunction
- *Documents:* [Vestibular Rehabilitation for Peripheral Vestibular Hypofunction: An Updated Clinical Practice…](https://doi.org/10.1097/npt.0000000000000382) (2022)
- <sub>`ear-063`, checked by an AI acting as a specialist</sub>

**Treat a lasting rocking feeling after a cruise or flight, or wait for it to settle?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Reassure and recheck in weeks / Visual-motion retraining at a specialist center / Migraine-type or antidepressant drug / Short low-dose sedative trial
- *It depends on:* days since travel, relief while riding in a car, migraine, anxiety or depression, age and falls, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-093`, checked by an AI acting as a specialist</sub>

**Which plan for lasting loss of balance function in both ears?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Supervised gaze and balance therapy with home safety plan / Gene, immune and brain tests for the cause / Refer to a vestibular implant trial
- *It depends on:* cause such as gentamicin, bouncing vision when walking, falls, hearing level, numb feet or poor sight, clumsy limbs on exam
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APTA: vestibular rehabilitation for peripheral vestibular hypofunction
- *Documents:* [Vestibular Rehabilitation for Peripheral Vestibular Hypofunction: An Updated Clinical Practice…](https://doi.org/10.1097/npt.0000000000000382) (2022)
- <sub>`ear-094`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Balance testing visit</b> (1)</summary>

**Go ahead with balance testing when the patient has taken sedating or dizziness drugs?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Go ahead and note the drug / Do only unaffected tests / Rebook after a safe pause agreed with the prescriber
- *It depends on:* which drug and when, safety of stopping it, reason for the test, travel distance, tests not affected
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAA: vestibular testing; AAO-HNS: vestibular testing
- <sub>`ear-281`, draft</sub>

</details>

<details>
<summary><b>Benign nose tumor</b> (2)</summary>

**Remove an inverted papilloma of the nose by scope alone, or add an open approach?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Scope removal with drilling of the attached bone / Scope plus open approach / Cancer operation and team review when biopsy shows cancer
- *It depends on:* where the tumor is attached, frontal sinus or eye socket reached, cancer found on biopsy, first operation or recurrence, bone change on CT, surgeon experience
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-265`, draft</sub>

**Block the feeding arteries before removing a teenage boy's bleeding nose tumor?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Embolize then operate within days / Operate without embolization for a small tumor / Transfer to a skull base center / Radiation when it cannot be removed
- *It depends on:* tumor spread on CT and MRI, feeding from inner carotid artery, skull base or eye involved, blood count, vision, catheter team on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-266`, draft</sub>

</details>

<details>
<summary><b>Bleeding neck and airway crisis</b> (4)</summary>

**Admit for artery imaging tonight after a small bleed that stopped in a radiated neck?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Admit with CT angiography now / Straight to catheter angiography / Hospice or home plan with crisis medicines
- *It depends on:* bleed amount, open wound or fistula, weeks since surgery or radiation, blood thinner use, tumor at the carotid on last scan, goals of care
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-095`, checked by an AI acting as a specialist</sub>

**Block, stent or not treat a carotid artery bleeding from a head and neck cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Press, secure airway and block the artery / Covered stent / Open tie-off when no catheter team / Comfort medicines and dark towels
- *It depends on:* bleeding now or stopped, patient's goals, blood pressure, flow from the other side of the brain, infected or exposed artery, cancer curable
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-096`, checked by an AI acting as a specialist</sub>

**Shrink the tumor by laser or place a tracheostomy when throat cancer narrows the airway?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove tumor bulk by scope / Awake tracheostomy / Early larynx removal / Steroid and close watch while treatment starts
- *It depends on:* stridor at rest, opening seen on scope, tumor site above or below cords, larynx removal planned, time until treatment starts, goals of care
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: difficult airway management; NCCN: head and neck cancers
- *Documents:* [Urgent and emergency tracheostomy in head and neck cancer: practical guide from the Brazilian…](https://doi.org/10.1016/j.bjorl.2026.101865) (2026)
- <sub>`ear-097`, checked by an AI acting as a specialist</sub>

**Treat a milky lymph leak after neck surgery by diet and drain, or go back to surgery?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Low-fat diet with pressure and drain / Stop oral food and add octreotide / Block the lymph duct by catheter / Reopen the neck and tie the duct
- *It depends on:* drain volume each day, days since surgery, fluid fat level, weight and salts, chest fluid, past radiation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-098`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Blocked nose</b> (5)</summary>

**Close a hole in the nasal septum, fit a button, or moisturize only?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Moisture and rinses / Silicone button / Surgical repair / Biopsy the edge first
- *It depends on:* size and position, cause found and quiet, current cocaine or decongestant use, vasculitis tests, crusting and bleeding, past nose surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* International consensus: nasal septal perforation
- *Documents:* [International consensus statement on nasal septal perforation](https://doi.org/10.4193/rhin26.027) (2026)
- <sub>`ear-099`, checked by an AI acting as a specialist</sub>

**Repair a collapsing nasal valve, use a dilator, or treat the lining first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Nasal dilator or strip / Valve repair surgery / Valve repair plus septum surgery / Steroid spray when rhinitis is present
- *It depends on:* side wall sucks in on breathing, relief when the cheek is pulled, past nose surgery, allergy or rhinitis, severity, sleep mask fit
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: nasal valve compromise
- *Documents:* [Clinical consensus statement: Diagnosis and management of nasal valve compromise](https://doi.org/10.1016/j.otohns.2010.04.019) (2010)
- <sub>`ear-100`, checked by an AI acting as a specialist</sub>

**Repair a newborn's blocked back-of-nose passage now, or support breathing first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Mouth airway and tube feeds then early scope repair / Repair in the first days / Delay repair past 6 months when one-sided / Tracheostomy
- *It depends on:* one or both sides, blue spells relieved by crying, heart or other birth defects, weight, bone or membrane on CT, feeding
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* International Pediatric Otolaryngology Group: choanal atresia
- *Documents:* [International Pediatric Otolaryngology Group (IPOG) consensus recommendations: Diagnosis,…](https://doi.org/10.1016/j.ijporl.2019.05.010) (2019)
- <sub>`ear-101`, checked by an AI acting as a specialist</sub>

**Stop an overused decongestant spray at once, or taper it?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop at once with a steroid spray / Taper one nostril at a time / Short steroid tablet course / Look for a blockage to fix
- *It depends on:* months and times a day used, blood pressure, pregnancy, glaucoma or heart disease, septum or polyp blockage, sleep loss
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: rhinitis
- *Documents:* [Rhinitis 2020: A practice parameter update](https://doi.org/10.1016/j.jaci.2020.07.007) (2020)
- *Also faced in:* [Allergy and immunology](allergy-and-immunology.md)
- <sub>`ear-102`, checked by an AI acting as a specialist</sub>

**Straighten a bent septum, or keep trying nasal sprays?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid spray trial / Septum surgery / Septum plus turbinate surgery / No treatment
- *It depends on:* bend matches the blocked side, weeks of steroid spray used, allergy, swollen turbinates or valve collapse, symptom score, patient wishes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: septoplasty
- <sub>`ear-103`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Child hearing test</b> (1)</summary>

**Test again awake, or book a sedated hearing test, when a child's result is unreliable?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat awake soon / Two-tester session / Test in natural sleep / Sedated brainstem test
- *It depends on:* age and attention, ear fluid, speech delay, risk factors, anesthetic planned for another reason
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAA: pediatric hearing assessment; ASHA: pediatric audiology
- <sub>`ear-279`, draft</sub>

</details>

<details>
<summary><b>Childhood hearing loss</b> (12)</summary>

**Advise a child with an enlarged inner ear channel to avoid contact sports?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Avoid collision sports / Allow sport with helmet and urgent hearing test after any drop / No limits with regular hearing tests
- *It depends on:* hearing left in each ear, past drops after head knocks, type of sport, implant in place, helmet use, child's and family's wishes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-104`, checked by an AI acting as a specialist</sub>

**Rescreen a newborn who failed the hearing screen, or go straight to diagnostic testing?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Outpatient rescreen / Diagnostic brainstem response test now / Test for cytomegalovirus plus rescreen
- *It depends on:* age in weeks, intensive care stay, failed one or both ears, malformed ear, cytomegalovirus or meningitis exposure, risk of loss to follow-up
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Joint Committee on Infant Hearing: early hearing detection; CDC: early hearing detection and intervention
- <sub>`ear-012`, checked by an AI acting as a specialist</sub>

**Send a child with a cochlear implant and fever or an ear infection to hospital?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency care with intravenous antibiotics and spinal tap / Same-day ear exam with fluid culture and antibiotic / Oral antibiotic with next-day review
- *It depends on:* headache or stiff neck, weeks since surgery, swelling over the implant, malformed inner ear or fluid leak, vaccine record, response to treatment
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: cochlear implants and infection prevention
- <sub>`ear-105`, checked by an AI acting as a specialist</sub>

**Which cause-finding tests for a child with newly confirmed sensorineural hearing loss?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Gene panel first / Cytomegalovirus testing first / MRI or CT of the inner ear / Gene panel plus ECG and eye exam
- *It depends on:* one or both ears, severity, newborn blood spot available, syndrome features, fainting or family sudden death, progression
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACMG: genetic evaluation of hearing loss; Joint Committee on Infant Hearing: early hearing detection
- *Documents:* [International Pediatric Otolaryngology Group (IPOG) consensus recommendations: Hearing loss in…](https://doi.org/10.1016/j.ijporl.2016.09.016) (2016)
- <sub>`ear-013`, checked by an AI acting as a specialist</sub>

**Delay a child's cochlear implant to complete pneumococcal vaccines?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Vaccinate and keep a surgery date at least 2 weeks later / Operate now and vaccinate at once / No delay when records are complete
- *It depends on:* age, vaccine product and doses so far, bone forming after meningitis, malformed inner ear, immune problem, surgery date
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: pneumococcal vaccination with cochlear implants; AAP: pneumococcal vaccination
- *Documents:* [Pneumococcal vaccine recommendations: cochlear implants](https://cdc.gov/pneumococcal/hcp/vaccine-recommendations/cochlear-implants.html)
- <sub>`ear-106`, checked by an AI acting as a specialist</sub>

**Fit a hearing aid, or watch, for mild or one-sided hearing loss in a young child?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hearing aid now / Watch with hearing and speech tests every few months / Remote microphone at home or school
- *It depends on:* thresholds in each ear, speech and language progress, risk of worsening such as cytomegalovirus, hearing nerve on MRI, classroom listening, family preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAA: pediatric amplification; Joint Committee on Infant Hearing: early hearing detection
- <sub>`ear-107`, checked by an AI acting as a specialist</sub>

**Give otoferlin gene therapy instead of a cochlear implant?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Gene therapy / Cochlear implant / Gene therapy one ear and implant the other / Hearing aids while deciding
- *It depends on:* two confirmed disease-causing otoferlin variants, hearing threshold, outer hair cell function, no implant in that ear, age, family view of new treatment
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: Otarmeni label
- *Documents:* [FDA Approves First-Ever Gene Therapy for Treatment of Genetic Hearing Loss](https://fda.gov/news-events/press-announcements/fda-approves-first-ever-gene-therapy-treatment-genetic-hearing-loss-under-national-priority-voucher)
- <sub>`ear-016`, checked by an AI acting as a specialist</sub>

**Implant early or keep testing a child who is deaf after bacterial meningitis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Implant both ears within weeks / Repeat hearing test and MRI every few weeks / Implant one ear now / Hearing aids when useful hearing returns
- *It depends on:* thresholds in both ears, scar or new bone in cochlea on MRI or CT, weeks since infection, trend on repeat tests, other brain injury, family goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: cochlear implant labeling; American Cochlear Implant Alliance: pediatric candidacy
- *Documents:* [Premarket approval P000025/S134, MED-EL Cochlear Implant System](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfPMA/pma.cfm?id=P000025S134) (2025); [Premarket approval letter P960058/S167, HiResolution Bionic Ear System](https://www.accessdata.fda.gov/cdrh_docs/pdf/P960058S167A.pdf) (2026); [American Cochlear Implant Alliance Task Force Guidelines for Determining Cochlear Implant…](https://doi.org/10.1097/aud.0000000000001087) (2022)
- <sub>`ear-108`, checked by an AI acting as a specialist</sub>

**Offer a cochlear implant to a child who is deaf in one ear?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cochlear implant / Cross-over or bone conduction device / Watch with classroom support
- *It depends on:* hearing nerve on MRI, age and years of deafness, cause such as cytomegalovirus, device label age limit, language and school progress, family commitment
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* American Cochlear Implant Alliance: children with single-sided deafness; FDA: cochlear implant labeling
- *Documents:* [American Cochlear Implant Alliance Task Force Guidelines for Clinical Assessment and…](https://doi.org/10.1097/aud.0000000000001204) (2022); [Premarket approval letter P960058/S167, HiResolution Bionic Ear System](https://www.accessdata.fda.gov/cdrh_docs/pdf/P960058S167A.pdf) (2026)
- <sub>`ear-109`, checked by an AI acting as a specialist</sub>

**Offer cochlear implants to a deaf infant now, or continue the hearing aid trial?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Implant both ears now / Implant one ear / Continue hearing aids with set review / Sign language without implant
- *It depends on:* age against each device's label, hearing thresholds in each ear, progress with aids, inner ear and nerve anatomy, otoferlin gene result, family language choice
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: cochlear implant labeling; American Cochlear Implant Alliance: pediatric candidacy
- *Documents:* [American Cochlear Implant Alliance Task Force Guidelines for Determining Cochlear Implant…](https://doi.org/10.1097/aud.0000000000001087) (2022); [Premarket approval P000025/S134, MED-EL Cochlear Implant System](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfPMA/pma.cfm?id=P000025S134) (2025)
- <sub>`ear-015`, checked by an AI acting as a specialist</sub>

**Start valganciclovir for a baby with congenital cytomegalovirus and isolated hearing loss?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start antiviral with blood monitoring / Hearing monitoring only / Refer to infectious disease first
- *It depends on:* age under 13 weeks, confirmed by 21 days, other organ or brain disease, neutrophil count, one or both ears, parents' view of uncertain benefit
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: congenital cytomegalovirus infection; CDC: congenital cytomegalovirus and hearing loss
- *Documents:* [Care of the Infant With Congenital Cytomegalovirus Infection: Clinical Report](https://doi.org/10.1542/peds.2026-078595) (2026)
- <sub>`ear-014`, checked by an AI acting as a specialist</sub>

**Try hearing aids, wait or implant in a child with auditory neuropathy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hearing aid trial / Wait with repeat tests and language support / Cochlear implant / Gene therapy evaluation for otoferlin variants
- *It depends on:* behavioral hearing thresholds, speech progress, premature birth or severe jaundice, otoferlin gene result, hearing nerve on MRI, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Joint Committee on Infant Hearing: early hearing detection; FDA: Otarmeni label
- *Documents:* [FDA Approves First-Ever Gene Therapy for Treatment of Genetic Hearing Loss](https://fda.gov/news-events/press-announcements/fda-approves-first-ever-gene-therapy-treatment-genetic-hearing-loss-under-national-priority-voucher); [American Cochlear Implant Alliance Task Force Guidelines for Determining Cochlear Implant…](https://doi.org/10.1097/aud.0000000000001087) (2022)
- <sub>`ear-110`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cholesteatoma</b> (5)</summary>

**Keep or remove the ear canal wall in cholesteatoma surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep the canal wall / Remove the canal wall / Remove the wall then rebuild or fill the cavity / Endoscope through the canal
- *It depends on:* spread on CT and at surgery, only hearing ear, small or large mastoid, reliable follow-up, past recurrence, child or adult
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-111`, checked by an AI acting as a specialist</sub>

**Operate for suspected cholesteatoma, or keep cleaning and watching the ear?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ear surgery after CT / Diffusion MRI first when unclear / Regular cleaning and watch / Ear tube for a shallow pocket
- *It depends on:* deep pocket or skin debris in eardrum, discharge despite treatment, bone loss on CT, hearing level, facial weakness or vertigo, only hearing ear
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: hearing loss and vertigo imaging
- *Documents:* [ACR Appropriateness Criteria® Hearing Loss and/or Vertigo](https://doi.org/10.1016/j.jacr.2018.09.020) (2018); [ESR Essentials: imaging of middle ear cholesteatoma-practice recommendations by the European…](https://doi.org/10.1007/s00330-024-11021-x) (2025)
- <sub>`ear-017`, checked by an AI acting as a specialist</sub>

**Operate within days when cholesteatoma causes facial weakness, spinning or sudden deafness?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgery within a day or two / Intravenous antibiotics then early surgery / Brain scan and neurosurgical care first
- *It depends on:* hours or days since onset, balance canal or facial nerve opening on CT, headache or fever, active infection, hearing in the other ear, fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-112`, checked by an AI acting as a specialist</sub>

**Remove a white pearl behind a young child's intact eardrum now, or watch it?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove through the ear canal / Remove with mastoid surgery / CT and short recheck before deciding
- *It depends on:* growth between visits, position and size, hearing level, bone loss on CT, age, past ear infections
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-113`, checked by an AI acting as a specialist</sub>

**Plan a second-look operation or a special MRI after cholesteatoma surgery?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Diffusion MRI at set intervals / Planned second operation / Clinic exam alone after canal wall removal
- *It depends on:* disease possibly left behind, canal wall kept, months since surgery, MRI-unsafe implant, child, hearing rebuild still needed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [ESR Essentials: imaging of middle ear cholesteatoma-practice recommendations by the European…](https://doi.org/10.1007/s00330-024-11021-x) (2025)
- <sub>`ear-114`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Chronic draining ear</b> (1)</summary>

**Which next step for an ear that keeps draining through a hole in the eardrum?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Same-day hospital referral with urgent imaging for headache, vertigo, facial weakness or fever / Clean the ear and use quinolone drops, changing by culture / CT to look for cholesteatoma / Eardrum repair with or without mastoid surgery
- *It depends on:* weeks of drainage, drops already used, culture result, skin growth or bone loss seen, headache or vertigo or facial weakness, fever or severe ear pain, diabetes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-264`, draft</sub>

</details>

<details>
<summary><b>Chronic sinusitis</b> (14)</summary>

**Biopsy a one-sided nasal mass in clinic, or image it first?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT plus MRI before biopsy / Office biopsy / Biopsy in operating room
- *It depends on:* one-sided blockage or bleeding, pulsing or skull base origin, teenage boy, wood dust exposure, nerve or eye signs, blood thinner use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: sinonasal disease; NCCN: head and neck cancers
- <sub>`ear-019`, checked by an AI acting as a specialist</sub>

**Confirm chronic sinusitis with endoscopy or CT before treating long-lasting sinus symptoms?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Nasal endoscopy now / CT now / Trial of rinses and steroid spray / Treat as migraine or rhinitis
- *It depends on:* 12 weeks of symptoms, discolored drainage, blockage, facial pain, smell loss, migraine or allergy features
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: adult sinusitis
- *Documents:* [Clinical Practice Guideline: Adult Sinusitis Update](https://doi.org/10.1002/ohn.1344) (2025)
- <sub>`ear-018`, checked by an AI acting as a specialist</sub>

**Test for vasculitis when sinusitis comes with crusts, bleeding or a collapsing nose?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* ANCA blood test plus urine and chest scan / Add a nasal biopsy / Urine drug screen plus ANCA test / Rinses with a set recheck
- *It depends on:* blood or protein in urine, cough or lung shadows, ear or eye inflammation, cocaine use, septal hole, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR (rheumatology): ANCA vasculitis
- <sub>`ear-115`, checked by an AI acting as a specialist</sub>

**Give antibiotics for chronic sinusitis, and as a short or long course?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No antibiotic / Short course guided by culture / Long low-dose macrolide course / Antibiotic rinse
- *It depends on:* pus seen on scope, culture result, polyps, QT interval and drug interactions, past surgery, IgE level
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: adult sinusitis; AAO-HNS: surgical management of chronic rhinosinusitis
- *Documents:* [Clinical Practice Guideline: Adult Sinusitis Update](https://doi.org/10.1002/ohn.1344) (2025); [Clinical Practice Guideline: Surgical Management of Chronic Rhinosinusitis](https://doi.org/10.1002/ohn.1287) (2025)
- <sub>`ear-116`, checked by an AI acting as a specialist</sub>

**Offer sinus surgery or more medical treatment for chronic sinusitis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Endoscopic sinus surgery / Continue rinses and steroids / Culture-guided antibiotic when pus is seen / Look for another diagnosis
- *It depends on:* symptom score, CT and scope findings, pus seen on exam, polyps or fungal disease, treatment already tried, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO-HNS: surgical management of chronic rhinosinusitis; AAO-HNS: adult sinusitis
- *Documents:* [Clinical Practice Guideline: Adult Sinusitis Update](https://doi.org/10.1002/ohn.1344) (2025); [Clinical Practice Guideline: Surgical Management of Chronic Rhinosinusitis](https://doi.org/10.1002/ohn.1287) (2025)
- <sub>`ear-020`, checked by an AI acting as a specialist</sub>

**Open the eyelid corner at the bedside for a tense eye after sinus surgery, or scan first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Open the eyelid corner now / Remove packs and give pressure-lowering drugs while the surgeon comes / Return to the operating room / CT first if vision is normal
- *It depends on:* vision and pupil, eye pressure and hardness, minutes since onset, nasal pack in place, blood thinner use, surgeon distance
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-117`, checked by an AI acting as a specialist</sub>

**Operate for a fungus ball found in one sinus, or watch it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Scope surgery to clear the sinus / Watch with a repeat scan / MRI or biopsy first to exclude tumor or invasion
- *It depends on:* symptoms, planned chemotherapy or transplant, bone loss on CT, nerve or eye signs, age and fitness, one-sided mass not yet excluded
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: surgical management of chronic rhinosinusitis
- *Documents:* [Clinical Practice Guideline: Surgical Management of Chronic Rhinosinusitis](https://doi.org/10.1002/ohn.1287) (2025)
- <sub>`ear-118`, checked by an AI acting as a specialist</sub>

**Prescribe a steroid tablet course for a flare of nasal polyps?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid rinse or high-delivery spray only / Short steroid tablet course / Go to surgery or a biologic
- *It depends on:* polyps seen on scope, steroid courses in the past year, diabetes, glaucoma, bone loss or mood illness, surgery date
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: adult sinusitis
- *Documents:* [Clinical Practice Guideline: Adult Sinusitis Update](https://doi.org/10.1002/ohn.1344) (2025)
- <sub>`ear-119`, checked by an AI acting as a specialist</sub>

**Remove the adenoids first, or operate on the sinuses, in a child with chronic sinusitis?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* More rinses and drug treatment / Adenoid removal / Adenoid removal plus sinus washout / Scope sinus surgery
- *It depends on:* age, adenoid size, cystic fibrosis or cilia disease, polyps, treatment already tried, asthma
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO-HNS: chronic sinusitis in children
- *Documents:* [Clinical consensus statement: pediatric chronic rhinosinusitis](https://doi.org/10.1177/0194599814549302) (2014)
- <sub>`ear-120`, checked by an AI acting as a specialist</sub>

**Scan, train or treat with steroids when smell loss lasts after a virus?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Smell training / Smell training plus steroid rinse / MRI of the head / Safety advice on gas and food with recheck
- *It depends on:* months since onset, onset with infection or head injury, polyps or blockage on scope, one-sided loss or nerve signs, tremor or memory change
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Clinical Olfactory Working Group: postinfectious smell loss
- *Documents:* [Ask the Experts: An International Consensus on Managing Post-Infectious Olfactory Dysfunction…](https://doi.org/10.1007/s40136-022-00435-0) (2022)
- <sub>`ear-121`, checked by an AI acting as a specialist</sub>

**Start a biologic for nasal polyps, or operate first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Surgery then steroid rinses / Start a biologic / Revision surgery plus biologic / Aspirin desensitization
- *It depends on:* past sinus surgery, smell loss, asthma or aspirin sensitivity, oral steroid courses, blood eosinophils, allergic fungal sinusitis
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI: chronic rhinosinusitis with nasal polyps; AAO-HNS: surgical management of chronic rhinosinusitis
- *Documents:* [Clinical Practice Guideline: Adult Sinusitis Update](https://doi.org/10.1002/ohn.1344) (2025); [Clinical Practice Guideline: Surgical Management of Chronic Rhinosinusitis](https://doi.org/10.1002/ohn.1287) (2025); [The Joint Task Force on Practice Parameters GRADE guidelines for the medical management of…](https://doi.org/10.1016/j.jaci.2022.10.026) (2023)
- <sub>`ear-021`, checked by an AI acting as a specialist</sub>

**Which biologic for nasal polyps that stay uncontrolled?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Dupilumab / Tezepelumab / Mepolizumab / Omalizumab
- *It depends on:* asthma or aspirin sensitivity, eczema, blood eosinophil count, IgE and weight, age 12 to 17, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI: chronic rhinosinusitis with nasal polyps; FDA: Tezspire label
- *Documents:* [The Joint Task Force on Practice Parameters GRADE guidelines for the medical management of…](https://doi.org/10.1016/j.jaci.2022.10.026) (2023); [FDA Approves Tezspire for Chronic Rhinosinusitis With Nasal Polyps](https://www.amgen.com/newsroom/press-releases/2025/10/fda-approves-tezspire-for-chronic-rhinosinusitis-with-nasal-polyps) (2025)
- <sub>`ear-122`, checked by an AI acting as a specialist</sub>

**Continue, switch or stop a biologic when nasal polyps are only partly better?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue to a full trial / Switch biologic / Add revision surgery / Stop
- *It depends on:* months on the drug, change in smell and polyp size, steroid courses since, asthma control, side effects or high eosinophils, missed doses
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI: chronic rhinosinusitis with nasal polyps
- *Documents:* [The Joint Task Force on Practice Parameters GRADE guidelines for the medical management of…](https://doi.org/10.1016/j.jaci.2022.10.026) (2023)
- <sub>`ear-123`, checked by an AI acting as a specialist</sub>

**Which drug after surgery for allergic fungal sinusitis to stop it coming back?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid rinse alone / Short steroid tablet course / Dupilumab / Antifungal tablets
- *It depends on:* early regrowth on scope, skull base or eye socket bone loss, asthma, IgE trend, diabetes or liver disease, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: Dupixent label
- <sub>`ear-124`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Chronic throat symptoms</b> (1)</summary>

**Scope the throat for a lump feeling, or reassure?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Office throat scope / Swallow X-ray or gullet scope / Reassure with recheck / Time-limited acid drug trial
- *It depends on:* one-sided pain, weight loss, food sticking, smoking and alcohol, neck lump or hoarseness, age and symptom length
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-125`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cochlear implant access</b> (1)</summary>

**Does this adult meet the insurer's hearing rules for a cochlear implant?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Submit now / Repeat aided testing / Appeal or use a trial / Return to hearing aids
- *It depends on:* sentence score with aids, hearing levels in both ears, aid trial done, plan rules, medical fitness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: cochlear implantation coverage; American Cochlear Implant Alliance: candidacy
- <sub>`ear-308`, draft</sub>

</details>

<details>
<summary><b>Deep neck infection</b> (5)</summary>

**Scope, scan or secure the airway first in an adult with fever, stiff neck and painful swallowing?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Throat scope at bedside then contrast CT / Contrast CT first when breathing is easy / Secure the airway in the operating room before CT
- *It depends on:* drooling or stridor, can lie flat, voice change, diabetes or injected drugs, fish bone or recent throat procedure, trismus
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: difficult airway management; ACR: neck mass and adenopathy
- <sub>`ear-126`, checked by an AI acting as a specialist</sub>

**Look for a hidden throat tract when a child has repeated abscesses low on the left neck?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Throat scope with sealing of the opening / X-ray swallow or CT after infection settles / Drainage alone with recheck / Open removal of the tract
- *It depends on:* number of abscesses, left side or near the thyroid, infected thyroid, skin opening, active infection now, past drainage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-268`, draft</sub>

**Drain a child's deep neck infection now, or give intravenous antibiotics for a day or two?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Intravenous antibiotics with close review / Incision and drainage now / Needle aspiration / Secure airway then drain
- *It depends on:* airway symptoms, abscess size and rim on CT, age under 1 year, spread to chest, vessel clot, response so far
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-022`, checked by an AI acting as a specialist</sub>

**Give a blood thinner for a clotted neck vein after throat infection?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotics alone with repeat scan / Antibiotics plus anticoagulant / Start anticoagulant only if the clot grows
- *It depends on:* clot reaching the brain or chest veins, lung abscesses, fever after days of antibiotics, platelet count, drainage planned, bleeding risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-127`, checked by an AI acting as a specialist</sub>

**Repeat the CT or return to surgery when a deep neck infection is no better at 48 hours?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat CT of neck and chest / Return to surgery now / Change antibiotics to match cultures and recheck
- *It depends on:* fever and white cell trend, drain output, breathing or swallowing change, chest pain, culture result, first drainage done or not
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-128`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Dizziness clinic</b> (1)</summary>

**Book this dizzy patient with physical therapy, audiology, ENT or neurology first?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Physical therapy / Audiology / ENT / Neurology
- *It depends on:* spells or constant, triggered by rolling over, hearing change, falls, headache, nerve signs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: positional vertigo; APTA: vestibular rehabilitation
- <sub>`ear-282`, draft</sub>

</details>

<details>
<summary><b>Ear pressure test</b> (1)</summary>

**Is a flat eardrum trace from fluid, a hole, wax or a poor seal?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Repeat with a better seal / Clear wax and retest / Treat as fluid and recheck / Refer for a hole
- *It depends on:* ear canal volume reading, view of the eardrum, wax, repeat trace, child moving, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASHA: acoustic immittance testing; AAO-HNS: otitis media with effusion
- <sub>`ear-280`, draft</sub>

</details>

<details>
<summary><b>Ear tubes</b> (1)</summary>

**Let a child with ear tubes swim without earplugs?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Swim freely / Plugs for deep or lake water / Avoid water while the ear drains
- *It depends on:* past drainage after swimming, lake or pool, diving depth, pain in water, child's own wish
- *AI:* ■ acts. Today: early research
- *Guidance to check:* AAO-HNS: ear tubes in children
- *Documents:* [Clinical Practice Guideline: Tympanostomy Tubes in Children (Update)](https://doi.org/10.1177/01945998211065662) (2022)
- <sub>`ear-297`, draft</sub>

</details>

<details>
<summary><b>ENT referral queue</b> (1)</summary>

**Which new referral should get the next urgent ENT clinic slot?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* This week / Within two weeks / Routine visit / Advice back to the referrer
- *It depends on:* neck lump or throat ulcer, noisy breathing, sudden hearing loss, smoking and age, weeks of symptoms, scan already done
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: neck mass and sudden hearing loss; Local policy
- <sub>`ear-274`, draft</sub>

</details>

<details>
<summary><b>Facial weakness</b> (8)</summary>

**Image the facial nerve when weakness is slow, partial, recurrent or not recovering?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI of the whole nerve including parotid / MRI plus CT of temporal bone / Repeat MRI or biopsy when the first scan is clear but weakness continues
- *It depends on:* gradual onset, no return at 3 months, single branch affected, parotid lump, past skin cancer, other nerve signs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: Bell's palsy; ACR: cranial neuropathy
- *Documents:* [Clinical practice guideline: Bell's palsy](https://doi.org/10.1177/0194599813505967) (2013); [ACR Appropriateness Criteria® Cranial Neuropathy: 2022 Update](https://doi.org/10.1016/j.jacr.2022.09.021) (2022)
- <sub>`ear-023`, checked by an AI acting as a specialist</sub>

**Send complete Bell's palsy for nerve testing and possible decompression surgery?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid and watch without testing / Nerve testing within 2 weeks / Decompression after severe nerve loss on testing
- *It depends on:* days since onset, no movement at all, percent nerve loss on testing, hearing in that ear, steroid already given, fitness for skull surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO-HNS: Bell's palsy
- *Documents:* [Clinical practice guideline: Bell's palsy](https://doi.org/10.1177/0194599813505967) (2013)
- <sub>`ear-129`, checked by an AI acting as a specialist</sub>

**Add an antiviral to steroids for new one-sided facial weakness?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid alone / Steroid plus antiviral / Test and treat for Lyme disease / Image for another cause
- *It depends on:* hours since onset, complete or partial, ear blisters or hearing loss, forehead spared, Lyme exposure, pregnancy or diabetes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: Bell's palsy; AAN: Bell's palsy
- *Documents:* [Clinical practice guideline: Bell's palsy](https://doi.org/10.1177/0194599813505967) (2013); [Evidence-based guideline update: steroids and antivirals for Bell palsy: report of the…](https://doi.org/10.1212/wnl.0b013e318275978c) (2012)
- <sub>`ear-024`, checked by an AI acting as a specialist</sub>

**Explore the facial nerve after a temporal bone fracture, or give steroids and watch?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid and watch / Serial nerve testing then decide / Surgical exploration when fit
- *It depends on:* onset at once or delayed, complete or partial, bone fragment at the nerve on CT, nerve test from day 3, hearing level, other injuries
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-130`, checked by an AI acting as a specialist</sub>

**Give steroids to a child with new Bell's palsy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Eye care and review without steroid / Short steroid course / Lyme test or treatment first / Blood count before any steroid
- *It depends on:* age, hours since onset, complete or partial, tick exposure, ear infection or blisters, bruising, pallor or high blood pressure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: Bell's palsy; AAN: Bell's palsy
- *Documents:* [Efficacy of Prednisolone for Bell Palsy in Children: A Randomized, Double-Blind,…](https://doi.org/10.1212/wnl.0000000000201164) (2022); [Clinical practice guideline: Bell's palsy](https://doi.org/10.1177/0194599813505967) (2013)
- <sub>`ear-131`, checked by an AI acting as a specialist</sub>

**Move a nerve or muscle for a face that has not recovered, or wait longer?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Wait with repeat nerve tests / Nerve transfer or graft before muscles waste / Muscle transfer / Static sling
- *It depends on:* months since injury, nerve cut or intact, muscle activity on testing, age and cancer outlook, planned radiation, eye safety
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-132`, checked by an AI acting as a specialist</sub>

**Go back to surgery when the face is weak on waking from ear surgery?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Wait a few hours for local anesthetic to wear off / Loosen packing and give steroid / Return for nerve exploration with a second surgeon
- *It depends on:* hours since surgery, local anesthetic near the nerve, complete or partial, nerve seen intact, tight packing, surgeon's certainty
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-133`, checked by an AI acting as a specialist</sub>

**Which treatment for facial tightness and unwanted movement months after facial palsy?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Facial retraining therapy / Botulinum toxin plus retraining / Selective nerve or muscle surgery
- *It depends on:* months since onset, still improving, which movements are linked, eye closing with smile, pain or tightness, past botulinum response
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-134`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Fluid behind the eardrum</b> (7)</summary>

**Look behind the nose with a scope when an adult has lasting fluid in one ear?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Nasal scope at this visit / Recheck in weeks after a cold / Scope plus MRI and biopsy
- *It depends on:* weeks present, recent cold or flight, East Asian, Southeast Asian or North African ancestry, family nasopharynx cancer, neck lump, nosebleed or nerve signs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-135`, checked by an AI acting as a specialist</sub>

**Add adenoid removal when a child needs ear tubes?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Tubes alone / Tubes plus adenoid removal / Adenoid removal with ear drainage and no tube
- *It depends on:* age under or over 4, first or repeat tubes, blocked nose or infected adenoid, open or hidden cleft palate, bleeding disorder, sleep apnea signs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: tympanostomy tubes in children; AAO-HNS: otitis media with effusion
- *Documents:* [Clinical Practice Guideline: Tympanostomy Tubes in Children (Update)](https://doi.org/10.1177/01945998211065662) (2022); [Clinical Practice Guideline: Otitis Media with Effusion (Update)](https://doi.org/10.1177/0194599815623467) (2016)
- <sub>`ear-136`, checked by an AI acting as a specialist</sub>

**Offer balloon widening of the eustachian tube to an adult with blocked ears?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat nose and jaw causes and watch / Balloon widening / Ear tube / Balloon plus ear tube
- *It depends on:* 3 months or more of symptoms, flat pressure test, hearing own breathing, nasal allergy or reflux treated, jaw joint pain, relief from past tubes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: balloon dilation of the eustachian tube
- *Documents:* [Clinical Consensus Statement: Balloon Dilation of the Eustachian Tube](https://doi.org/10.1177/0194599819848423) (2019)
- <sub>`ear-137`, checked by an AI acting as a specialist</sub>

**Place ear tubes or keep watching a child with persistent ear fluid or repeated ear infections?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with rechecks every 3 to 6 months / Ear tubes / Repeat hearing test then decide
- *It depends on:* months of fluid in both ears, infections in the past 6 and 12 months, fluid present today, hearing test result, at-risk condition such as Down syndrome, speech or balance problems
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: tympanostomy tubes in children; AAO-HNS: otitis media with effusion
- *Documents:* [Clinical Practice Guideline: Tympanostomy Tubes in Children (Update)](https://doi.org/10.1177/01945998211065662) (2022); [Clinical Practice Guideline: Otitis Media with Effusion (Update)](https://doi.org/10.1177/0194599815623467) (2016)
- <sub>`ear-025`, checked by an AI acting as a specialist</sub>

**Place tubes early in a child with Down syndrome or cleft palate and ear fluid?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Tubes now or with palate repair / Watch with hearing tests every 3 months / Hearing aid or bone conduction band
- *It depends on:* months of fluid, hearing test result, ear canal size, palate repair date, neck instability or heart disease, speech progress
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: tympanostomy tubes in children; AAO-HNS: otitis media with effusion
- *Documents:* [Clinical Practice Guideline: Tympanostomy Tubes in Children (Update)](https://doi.org/10.1177/01945998211065662) (2022); [Clinical Practice Guideline: Otitis Media with Effusion (Update)](https://doi.org/10.1177/0194599815623467) (2016)
- <sub>`ear-138`, checked by an AI acting as a specialist</sub>

**Treat a draining ear tube in a child with ear drops, oral antibiotics or both?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotic ear drops alone / Drops plus oral antibiotic / Suction, culture and change drops when drainage persists / Remove the tube
- *It depends on:* fever or child looks ill, skin infection around the ear, days of drainage, granulation at the tube, drops already tried, weak immunity
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: tympanostomy tubes in children
- *Documents:* [Clinical Practice Guideline: Tympanostomy Tubes in Children (Update)](https://doi.org/10.1177/01945998211065662) (2022)
- *Also faced in:* [Pediatrics and newborn care](pediatrics-and-newborn-care.md)
- <sub>`ear-139`, checked by an AI acting as a specialist</sub>

**Remove an ear tube that is still in place after 2 to 3 years, or keep waiting?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Recheck every 6 months / Remove in clinic / Remove under anesthesia with eardrum patch
- *It depends on:* years in place, drainage or granulation, short- or long-term tube type, fluid in the other ear, cleft palate or Down syndrome, anesthesia risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-140`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Fragile airway</b> (1)</summary>

**Move a patient with a fragile airway out of the ICU tonight?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Move now / Move to step-down / Stay and review in the morning
- *It depends on:* hours since surgery or tube removal, swelling trend, alertness, trained nurse and kit on the ward, surgeon on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO-HNS: tracheostomy care; SCCM: ICU admission and discharge
- <sub>`ear-303`, draft</sub>

</details>

<details>
<summary><b>Head and neck cancer</b> (28)</summary>

**Biopsy again when a throat or mouth ulcer looks like cancer but the sample is benign?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Deeper biopsy under anesthesia / Second pathologist review with special stains / CT or PET-CT to guide the next sample / Treat infection with a fixed recheck date
- *It depends on:* depth and size of sample, hard or growing ulcer, smoking and alcohol, neck nodes, past radiation, tuberculosis or fungus tests
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: head and neck cancers
- <sub>`ear-269`, draft</sub>

**Is cure likely enough to offer salvage surgery when throat or mouth cancer returns after radiation?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Salvage surgery with flap repair / Immunotherapy with or without chemotherapy / Second course of radiation when not removable / Comfort-focused care
- *It depends on:* months since first treatment, first cancer stage, returned in throat or neck or both, age and fitness, carotid artery or spine involved, distant spread, voice and swallowing the patient would accept
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: immunotherapy in recurrent head and neck cancer; NCCN: head and neck cancers
- *Documents:* [A pre-operative prognostic score for the selection of patients for salvage surgery after…](https://doi.org/10.1038/s41598-020-79759-0) (2021); [Immunotherapy and Biomarker Testing in Recurrent and Metastatic Head and Neck Cancers: ASCO…](https://doi.org/10.1200/jco.22.02328) (2023)
- <sub>`ear-252`, draft</sub>

**Is a late start to radiation after cancer surgery likely enough to book it and add a navigator now?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Refer after the pathology result / Book radiation and dental visits before surgery / Add a navigator who tracks each step weekly
- *It depends on:* cancer site and stage, insurance type, surgery and radiation at different hospitals, teeth needing removal, expected hospital stay, travel and help at home
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* NCCN: head and neck cancers
- *Documents:* [Development and Validation of Nomograms for Predicting Delayed Postoperative Radiotherapy…](https://doi.org/10.1001/jamaoto.2020.0222) (2020)
- <sub>`ear-253`, draft</sub>

**Is airway swelling likely enough to place a tracheostomy during mouth or throat cancer surgery?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Tracheostomy at the same operation / Keep the breathing tube overnight in intensive care / Remove the tube in the operating room and watch closely
- *It depends on:* tumor site and size, surgery on one or both sides of the neck, bulky flap, jaw cut or removed, past radiation, hard intubation, lung disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Prospective evaluation of the CASST score to guide elective tracheostomy following oral cancer…](https://doi.org/10.1016/j.ijom.2026.04.009) (2026)
- <sub>`ear-254`, draft</sub>

**Is a throat leak likely enough to add a flap when removing the larynx after radiation?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Close the throat without a flap / Lay a chest muscle flap over the closure / Use a free flap to cover or widen the throat
- *It depends on:* past radiation or chemoradiation, months since radiation, throat lining left to close, nutrition and albumin, thyroid level, diabetes or vessel disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Pharyngocutaneous Fistula After Total Laryngectomy: IFOS Consensus on Prevention, Diagnosis,…](https://doi.org/10.1002/hed.70436) (2026)
- <sub>`ear-255`, draft</sub>

**Is clot risk high enough to give heparin after head and neck cancer surgery, and for how long?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Compression devices and early walking / Heparin injections while in hospital / Continue injections after discharge
- *It depends on:* clot risk score, past clot, long surgery with a free flap, days in bed, bleeding or neck swelling since surgery, kidney function
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Local policy
- <sub>`ear-259`, draft</sub>

**Add chemotherapy, with or without immunotherapy, to radiation after cancer surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Radiation alone / Radiation plus cisplatin / Either one plus pembrolizumab already started before surgery / Observe
- *It depends on:* spread outside nodes, positive margin, pembrolizumab before surgery, kidney function and hearing, age and fitness, PD-L1 score
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: Keytruda label; NCCN: head and neck cancers
- *Documents:* [FDA Approves Perioperative Pembrolizumab for Resectable, Locally Advanced HNSCC](https://www.onclive.com/view/fda-approves-perioperative-pembrolizumab-for-resectable-locally-advanced-hnscc) (2025)
- <sub>`ear-031`, checked by an AI acting as a specialist</sub>

**Choose surgery or radiation-based treatment for HPV-related throat cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Robotic surgery with neck dissection / Radiation with chemotherapy / Radiation alone / Clinical trial
- *It depends on:* tumor and node stage, spread outside nodes on imaging, smoking history, robotic access, swallowing, fitness for cisplatin
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASTRO: HPV-positive oropharyngeal cancer; NCCN: head and neck cancers
- *Documents:* [Radiation Therapy for HPV-Positive Oropharyngeal Squamous Cell Carcinoma: An ASTRO Clinical…](https://www.astro.org/provider-resources/guidelines/clinical-practice-guidelines) (2024); [Transoral Robotic Surgery in the Multidisciplinary Care of Patients With Oropharyngeal…](https://doi.org/10.1200/op-25-00249) (2025); [Management of the Neck in Squamous Cell Carcinoma of the Oral Cavity and Oropharynx: ASCO…](https://doi.org/10.1200/jco.18.01921) (2019)
- <sub>`ear-027`, checked by an AI acting as a specialist</sub>

**Give pembrolizumab before and after surgery for operable advanced head and neck cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pembrolizumab before and after surgery / Surgery first with standard adjuvant treatment / Chemoradiation without surgery / Clinical trial
- *It depends on:* PD-L1 score, resectable stage, HPV status and site, autoimmune disease or transplant, urgency of surgery, fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: Keytruda label; NCCN: head and neck cancers
- *Documents:* [FDA Approves Perioperative Pembrolizumab for Resectable, Locally Advanced HNSCC](https://www.onclive.com/view/fda-approves-perioperative-pembrolizumab-for-resectable-locally-advanced-hnscc) (2025)
- <sub>`ear-029`, checked by an AI acting as a specialist</sub>

**Offer full treatment, short radiation or comfort care to a frail older adult with throat cancer?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Full-course radiation with or without drug / Short-course radiation for symptoms / Surgery alone when limited / Comfort-focused care
- *It depends on:* geriatric screen result, daily function before the cancer, pain or bleeding, cancer stage, help at home, what matters most to the patient
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: geriatric assessment in older adults with cancer; NCCN: head and neck cancers
- <sub>`ear-141`, checked by an AI acting as a specialist</sub>

**Operate again for a close or positive edge after mouth cancer removal?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove more tissue then decide on radiation / Radiation with cisplatin / Radiation alone / Close follow-up for a near but clear edge
- *It depends on:* distance to edge in millimeters, edge taken from specimen or wound bed, site can be found again, flap in place, other reasons for radiation, tumor depth
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: head and neck cancers
- <sub>`ear-142`, checked by an AI acting as a specialist</sub>

**Operate on a clinically clear neck in early mouth cancer, or watch it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Neck dissection / Sentinel node biopsy / Close ultrasound follow-up / Neck radiation when surgery is not possible
- *It depends on:* depth of invasion, tumor stage, ultrasound or CT nodes, tumor grade, reliable follow-up, fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: management of the neck in oral cavity cancer; NCCN: head and neck cancers
- *Documents:* [Management of the Neck in Squamous Cell Carcinoma of the Oral Cavity and Oropharynx: ASCO…](https://doi.org/10.1200/jco.18.01921) (2019)
- <sub>`ear-026`, checked by an AI acting as a specialist</sub>

**Remove the larynx, or try to preserve it, in advanced larynx cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Laryngectomy then radiation / Radiation with or without chemotherapy / Induction chemotherapy then decide / Partial laryngectomy
- *It depends on:* cartilage or tongue base invasion, current voice and swallowing, aspiration, kidney function and hearing, fitness, patient priorities
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: larynx preservation
- *Documents:* [Use of Larynx-Preservation Strategies in the Treatment of Laryngeal Cancer: American Society…](https://doi.org/10.1200/jco.2017.75.7385) (2018)
- *Also faced in:* [Oncology](oncology.md)
- <sub>`ear-028`, checked by an AI acting as a specialist</sub>

**Shave the jaw or remove a full segment when mouth cancer touches the bone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove the rim of the jaw only / Remove a full segment with bone flap / Remove a full segment with plate and soft tissue flap / Strip the bone lining when bone is clear
- *It depends on:* depth of bone invasion on CT or MRI, height of jaw and teeth left, past radiation, fitness for a long operation, leg vessels for a bone flap
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: head and neck cancers
- <sub>`ear-143`, checked by an AI acting as a specialist</sub>

**Spare or remove the eye when sinus or nasal cancer reaches the orbit?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove the orbit wall and spare the eye / Remove the eye with the tumor / Chemotherapy first then reassess / Radiation-based treatment
- *It depends on:* bone, lining or eye muscle invaded, vision in each eye, tumor cell type, response to first chemotherapy, chance of clear edges, patient's wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: head and neck cancers
- <sub>`ear-144`, checked by an AI acting as a specialist</sub>

**Treat early vocal cord cancer with laser surgery or radiation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Laser surgery through the mouth / Radiation / Open partial laryngectomy
- *It depends on:* front of cords involved, cord movement, depth of tumor, voice demands, view at laryngoscopy, prior neck radiation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: head and neck cancers; ASCO: larynx preservation
- *Documents:* [Use of Larynx-Preservation Strategies in the Treatment of Laryngeal Cancer: American Society…](https://doi.org/10.1200/jco.2017.75.7385) (2018)
- <sub>`ear-064`, checked by an AI acting as a specialist</sub>

**Treat one side of the neck or both in tonsil or tongue cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Same side only / Both sides / Same side treatment with sentinel node biopsy of the other side
- *It depends on:* distance of tumor from midline, soft palate or tongue base involved, number of nodes on the same side, tumor size, HPV status, swallowing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASTRO: HPV-positive oropharyngeal cancer; NCCN: head and neck cancers
- *Documents:* [Radiation Therapy for HPV-Positive Oropharyngeal Squamous Cell Carcinoma: An ASTRO Clinical…](https://www.astro.org/provider-resources/guidelines/clinical-practice-guidelines) (2024); [Management of the Neck in Squamous Cell Carcinoma of the Oral Cavity and Oropharynx: ASCO…](https://doi.org/10.1200/jco.18.01921) (2019)
- <sub>`ear-145`, checked by an AI acting as a specialist</sub>

**Use less than standard treatment for low-risk HPV throat cancer to spare swallowing?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Full standard treatment / Clinical trial of reduced treatment / Lower-dose radiation after surgery when pathology is low risk
- *It depends on:* smoking history, tumor and node stage, spread outside nodes, trial open nearby, treated by surgery first or not, patient's priorities
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASTRO: HPV-positive oropharyngeal cancer; NCCN: head and neck cancers
- *Documents:* [Radiation Therapy for HPV-Positive Oropharyngeal Squamous Cell Carcinoma: An ASTRO Clinical…](https://www.astro.org/provider-resources/guidelines/clinical-practice-guidelines) (2024)
- <sub>`ear-146`, checked by an AI acting as a specialist</sub>

**Which drug when metastatic head and neck cancer grows after platinum and immunotherapy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Amivantamab injection / Cetuximab with or without taxane / Single chemotherapy drug / Comfort-focused care
- *It depends on:* HPV-related throat cancer or not, past cetuximab, fitness, skin and infusion reaction risk, symptoms, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: Rybrevant Faspro label; NCCN: head and neck cancers
- *Documents:* [FDA grants accelerated approval to amivantamab and hyaluronidase-lpuj for recurrent or…](https://www.fda.gov/drugs/cancer-approvals/fda-grants-accelerated-approval-amivantamab-and-hyaluronidase-lpuj-recurrent-or-metastatic-head-and) (2026)
- <sub>`ear-030`, checked by an AI acting as a specialist</sub>

**Take this head and neck case to tumor board, or start on a standard plan?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Next meeting / Urgent discussion by phone / Standard plan and report back
- *It depends on:* stage, sites involved, past radiation, patient frailty, trial open, next meeting date
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American College of Surgeons Commission on Cancer: tumor boards; NCCN: head and neck cancers
- <sub>`ear-305`, draft</sub>

**Start radiation on time after head and neck cancer surgery when the wound has not healed?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start on schedule with wound care / Delay briefly for healing / Close with a flap first then start
- *It depends on:* weeks since surgery, size and site of open wound, exposed bone or carotid artery, spread outside nodes or positive edge, flap health, nutrition
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: head and neck cancers
- <sub>`ear-147`, checked by an AI acting as a specialist</sub>

**Which comes first before throat radiation: dental work, feeding tube or planning scans?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Dental work first / Feeding tube first / Planning scan first / Same week in parallel
- *It depends on:* days until planned start, bad teeth, weight loss and choking, mask fitting after extractions, airway tightness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASTRO: head and neck radiation; ISOO-MASCC-ASCO: jaw bone injury
- <sub>`ear-306`, draft</sub>

**Remove neck nodes still visible 12 weeks after chemoradiation, or scan again?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Neck surgery now / Repeat PET-CT in 4 to 8 weeks / Needle sample first / Usual follow-up when PET is clear
- *It depends on:* PET uptake compared with background, node size and shrinkage, HPV status, weeks since treatment, needle sample result, throat clear on scope
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: management of the neck in oral cavity and oropharynx cancer; ASCO: larynx preservation
- *Documents:* [Management of the Neck in Squamous Cell Carcinoma of the Oral Cavity and Oropharynx: ASCO…](https://doi.org/10.1200/jco.18.01921) (2019); [Use of Larynx-Preservation Strategies in the Treatment of Laryngeal Cancer: American Society…](https://doi.org/10.1200/jco.2017.75.7385) (2018)
- <sub>`ear-148`, checked by an AI acting as a specialist</sub>

**Reoperate for a throat-to-skin leak after larynx removal, or keep packing the wound?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Packing with tube feeding / Drain and vacuum dressing away from vessels / Flap repair / Urgent vessel cover when the carotid is exposed
- *It depends on:* days since surgery, wound close to carotid artery, past radiation, size of leak, infection or bleeding, nutrition
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Pharyngocutaneous Fistula After Total Laryngectomy: IFOS Consensus on Prevention, Diagnosis,…](https://doi.org/10.1002/hed.70436) (2026)
- <sub>`ear-149`, checked by an AI acting as a specialist</sub>

**Bring the dietitian visit forward when weight falls during throat radiation?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Same-day review / This week / Keep the weekly check / Admit for fluids and feeding
- *It depends on:* percent weight lost, meals managed, choking, mouth pain, weeks of treatment left, kidney tests
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: nutrition in cancer care; ASTRO: head and neck radiation
- <sub>`ear-307`, draft</sub>

**Act on a rising HPV DNA blood test when throat cancer follow-up looks clear?**

- *When:* Hand over and follow up · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Repeat the blood test in weeks / PET-CT plus throat scope now / Usual follow-up without acting on the test
- *It depends on:* two rising results or one, test level at diagnosis, months since treatment, last scan date, new symptoms, other HPV disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: head and neck cancers
- <sub>`ear-150`, checked by an AI acting as a specialist</sub>

**Order routine scans after head and neck cancer when there are no symptoms?**

- *When:* Hand over and follow up · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Exam and scope only / Neck and chest imaging at set times / Yearly low-dose chest CT when smoking history qualifies
- *It depends on:* months since treatment, first scan after treatment clear or not, site hard to see on scope, smoking history, HPV status, distress about scans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: head and neck cancers; American Cancer Society: head and neck cancer survivorship
- *Documents:* [American Cancer Society Head and Neck Cancer Survivorship Care Guideline](https://acsjournals.onlinelibrary.wiley.com/doi/full/10.3322/caac.21343) (2016)
- <sub>`ear-151`, checked by an AI acting as a specialist</sub>

**Scan, scope or biopsy for new pain or swelling after head and neck radiation?**

- *When:* Hand over and follow up · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* PET-CT / Exam and scope with short recheck / Biopsy under anesthesia / Treat as radiation bone injury
- *It depends on:* months since radiation, 3-month PET result, exposed bone or ulcer, HPV DNA blood test, smoking, airway or swallowing change
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: head and neck cancers; American Cancer Society: head and neck cancer survivorship
- *Documents:* [American Cancer Society Head and Neck Cancer Survivorship Care Guideline](https://acsjournals.onlinelibrary.wiley.com/doi/full/10.3322/caac.21343) (2016)
- <sub>`ear-032`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Head and scalp skin cancer</b> (2)</summary>

**How much ear and bone to remove when skin cancer grows into the ear canal?**

- *When:* Choose treatment · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Remove canal skin and cartilage only / Remove the outer temporal bone with parotid gland / Radiation-based treatment / Drug treatment or comfort care when too advanced
- *It depends on:* bone or middle ear invaded on CT and MRI, facial nerve weakness, parotid or neck nodes, hearing in other ear, fitness, past radiation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: squamous cell skin cancer
- <sub>`ear-152`, checked by an AI acting as a specialist</sub>

**Which first treatment when face or scalp squamous cancer reaches the parotid or neck nodes?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Parotid and neck surgery then radiation, with or without cemiplimab after / Cemiplimab first then surgery / Radiation alone when unfit / Cemiplimab alone when not removable
- *It depends on:* facial nerve working, number and size of nodes, skull base or skin involved, transplant or autoimmune disease, age and fitness, tumor removable
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: squamous cell skin cancer; FDA: cemiplimab label
- *Documents:* [Nonsurgical skin cancer care: new approvals, news report](https://www.hcplive.com/view/nonsurgical-skin-cancer-care-new-approvals-todd-schlesinger-md) (2026)
- <sub>`ear-153`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hearing aid care</b> (3)</summary>

**Turn down, fine-tune or keep settings when a new hearing aid user says it is too loud?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Keep and coach / Lower loud sounds only / Lower overall then step up / Refit the ear piece
- *It depends on:* weeks of use, hours worn a day, which sounds bother, measured output in the ear, fit and whistling
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAA: adult hearing aid fitting; ASHA: hearing aids
- <sub>`ear-283`, draft</sub>

**Repair, lend or replace a hearing aid that stops working?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Clean and change parts here / Send for repair with a loaner / Replace / Retest hearing first
- *It depends on:* age of the aid, warranty, hearing change, only working ear, job or safety needs, cost
- *AI:* ■ acts. Today: early research
- *Guidance to check:* AAA: hearing aid care
- <sub>`ear-310`, draft</sub>

**Call in a hearing aid user who stopped coming, or leave it to them?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Phone call / Remote adjustment visit / Ask family or care home / Leave on routine reminders
- *It depends on:* hours of use logged, lives alone, memory problems, repairs due, last hearing test date
- *AI:* ■ acts. Today: early research
- *Guidance to check:* AAA: adult hearing care follow-up
- <sub>`ear-284`, draft</sub>

</details>

<details>
<summary><b>Hoarse voice</b> (9)</summary>

**Biopsy, laser or watch a white patch on the vocal fold?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Biopsy with full removal in the operating room / Office biopsy plus laser / Recheck by scope in weeks / Treat irritation first then rescope
- *It depends on:* smoking and alcohol, red or ulcerated area, vibration on strobe exam, past dysplasia, growth, voice needs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-154`, checked by an AI acting as a specialist</sub>

**Look at the vocal folds now, or wait for hoarseness to settle?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Laryngoscopy now / Wait and recheck by 4 weeks / Emergency airway review
- *It depends on:* weeks of hoarseness, smoking and alcohol, neck mass, recent surgery or intubation, breathing trouble, singer or teacher
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO-HNS: hoarseness
- *Documents:* [Clinical Practice Guideline: Hoarseness (Dysphonia) (Update)](https://doi.org/10.1177/0194599817751030) (2018)
- <sub>`ear-033`, checked by an AI acting as a specialist</sub>

**Is cancer likely enough after vocal fold dysplasia to treat again, or is regular scoping enough?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Scope at set intervals with help to stop smoking / Repeat laser or surgical removal / Radiation for severe disease that keeps returning
- *It depends on:* grade of dysplasia, edges clear or not, still smoking, number of recurrences, both folds involved, voice needs, earlier biopsies
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-256`, draft</sub>

**Add bevacizumab to surgery for a child with fast-growing airway papillomas?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgery alone plus HPV vaccine / Bevacizumab infusion plus surgery when needed / Bevacizumab injected at surgery / Tracheostomy as last resort
- *It depends on:* surgeries a year, spread to windpipe or lungs, HPV type, airway emergencies, urine protein and blood pressure, growth
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* RRP Foundation: bevacizumab for respiratory papillomatosis
- *Documents:* [A Clinical Consensus Statement on Pulmonary Recurrent Respiratory Papillomatosis](https://doi.org/10.1002/lary.32463) (2025); [A Consensus Statement on the Administration of Systemic Bevacizumab in Patients with Recurrent…](https://doi.org/10.1002/lary.31670) (2024)
- <sub>`ear-155`, checked by an AI acting as a specialist</sub>

**Add zopapogene immunotherapy to surgery for recurrent respiratory papillomatosis in an adult?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Zopapogene plus surgery when needed / Surgery when needed with or without local drug injection / Bevacizumab infusion
- *It depends on:* surgeries per year, airway narrowing, lung spread, HPV type, pregnancy or immune suppression, past bevacizumab
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: Papzimeos label; RRP Foundation: adults with respiratory papillomatosis
- *Documents:* [Recurrent Respiratory Papillomatosis Foundation Position Statement on the Management of Adults…](https://doi.org/10.1002/lary.70379) (2026); [A Consensus Statement on the Administration of Systemic Bevacizumab in Patients with Recurrent…](https://doi.org/10.1002/lary.31670) (2024)
- <sub>`ear-035`, checked by an AI acting as a specialist</sub>

**Inject a paralyzed vocal fold early, or wait for recovery?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Voice therapy and watch / Temporary injection / Permanent implant / Nerve graft
- *It depends on:* cause and nerve intact, aspiration or weak cough, voice demands, months since onset, nerve test, life expectancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: hoarseness
- *Documents:* [Clinical Practice Guideline: Hoarseness (Dysphonia) (Update)](https://doi.org/10.1177/0194599817751030) (2018)
- <sub>`ear-034`, checked by an AI acting as a specialist</sub>

**Inject botulinum toxin for a spasming voice box, or try voice therapy first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Botulinum toxin injection / Voice therapy trial / Botulinum toxin plus voice therapy / Neurology review first
- *It depends on:* breaks or breathy type, tremor or other dystonia, response to therapy, swallowing trouble, voice demands, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: hoarseness
- *Documents:* [Clinical Practice Guideline: Hoarseness (Dysphonia) (Update)](https://doi.org/10.1177/0194599817751030) (2018)
- <sub>`ear-156`, checked by an AI acting as a specialist</sub>

**Operate on a vocal fold nodule, polyp or cyst, or try voice therapy first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Voice therapy / Surgery followed by therapy / Office steroid injection / Watch
- *It depends on:* lesion type on scope, voice demands, therapy completed, smoking, child or adult, one-sided or changing lesion
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: hoarseness
- *Documents:* [Clinical Practice Guideline: Hoarseness (Dysphonia) (Update)](https://doi.org/10.1177/0194599817751030) (2018)
- <sub>`ear-157`, checked by an AI acting as a specialist</sub>

**Start, test or stop acid medicine for hoarseness blamed on reflux?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* No acid medicine until the larynx is seen / Time-limited trial / Reflux testing off medicine / Stop and start voice therapy
- *It depends on:* larynx already seen, heartburn, response so far, voice misuse or smoking, long-term drug risks
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: hoarseness; AGA: extraesophageal reflux
- *Documents:* [Clinical Practice Guideline: Hoarseness (Dysphonia) (Update)](https://doi.org/10.1177/0194599817751030) (2018); [ACG Clinical Guideline for the Diagnosis and Management of Gastroesophageal Reflux Disease](https://doi.org/10.14309/ajg.0000000000001538) (2022)
- <sub>`ear-158`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>HPV throat cancer prevention</b> (3)</summary>

**Offer the HPV vaccine to someone already treated for HPV throat cancer?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaccinate within the licensed ages / Do not vaccinate / Finish an incomplete series
- *It depends on:* age, doses already given, new partners likely, weak immunity, treatment finished, patient knows it does not treat cancer
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: HPV vaccination
- <sub>`ear-159`, checked by an AI acting as a specialist</sub>

**Test the partner of someone with HPV throat cancer, or reassure and offer usual checks?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Reassure and keep usual cervical screening / Offer vaccine within the licensed ages / Throat and neck exam for symptoms
- *It depends on:* partner's symptoms or neck lump, cervical screening due, vaccine history and age, weak immunity, smoking, worry about the relationship
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: HPV and oropharyngeal cancer
- <sub>`ear-160`, checked by an AI acting as a specialist</sub>

**Which HPV vaccine schedule for this person, including unvaccinated adults up to 45?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Single dose / Two-dose series / Three-dose series / Shared decision after age 26
- *It depends on:* age at first dose, immune suppression, doses already given, new partner likely, current federal and pediatric society schedules, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: HPV vaccination; AAP: HPV vaccination
- <sub>`ear-036`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Jaw radiation injury</b> (2)</summary>

**Add hyperbaric oxygen when treating dead jaw bone after radiation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drugs and surgery without hyperbaric oxygen / Add hyperbaric oxygen around surgery / Clinical trial
- *It depends on:* stage of bone loss, planned jaw surgery, past response to drugs, lung disease or ear problems, cancer return excluded, travel to a chamber
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: osteoradionecrosis of the jaw
- *Documents:* [Prevention and Management of Osteoradionecrosis in Patients With Head and Neck Cancer Treated…](https://doi.org/10.1200/jco.23.02750) (2024)
- <sub>`ear-161`, checked by an AI acting as a specialist</sub>

**Treat exposed dead jaw bone after radiation with drugs, limited surgery or resection?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Mouth rinses, antibiotics and pentoxifylline with vitamin E / Limited removal of dead bone / Jaw resection with free flap
- *It depends on:* area of exposed bone, fracture or skin fistula, pain and infection, cancer recurrence excluded, radiation dose to jaw, smoking
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: osteoradionecrosis of the jaw
- *Documents:* [Prevention and Management of Osteoradionecrosis in Patients With Head and Neck Cancer Treated…](https://doi.org/10.1200/jco.23.02750) (2024)
- <sub>`ear-065`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Laryngeal and neck trauma</b> (1)</summary>

**Scope, scan or take the airway first when a blow to the throat leaves a hoarse voice?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Flexible scope then CT of the larynx / Awake tracheostomy in the operating room / Admit for humid air and repeat scope
- *It depends on:* stridor or worsening breathing, air under the skin, loss of Adam's apple outline, blood in spit, neck spine cleared, hours since injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: trauma care; ASA: difficult airway management
- <sub>`ear-163`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Life after throat cancer</b> (11)</summary>

**Which first step when the voice valve falls out after larynx removal?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Put a soft catheter in the hole to hold it open / Chest X-ray and airway scope for a missing valve / Fit a new valve now
- *It depends on:* valve found or missing, cough or breathing trouble, hours since it fell out, hole still open, skill of staff on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-164`, checked by an AI acting as a specialist</sub>

**Send for same-day mental health care when a throat cancer survivor voices despair?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency care now and never left alone when there is a plan / Same-day assessment and safety plan / Mental health visit within days plus pain and thyroid care when no suicidal thoughts
- *It depends on:* suicidal thoughts or plan, access to guns or medicines, alcohol use, pain control, living alone, loss of speech or eating
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: anxiety and depression in adults with cancer; VA/DoD: suicide risk
- *Documents:* [Management of Anxiety and Depression in Adult Survivors of Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco.23.00293) (2023)
- <sub>`ear-171`, checked by an AI acting as a specialist</sub>

**Save or remove a larynx whose cartilage is dying after radiation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotics and steroid with close airway watch / Tracheostomy and feeding tube to rest the larynx / Add hyperbaric oxygen / Remove the larynx
- *It depends on:* cancer return excluded by deep biopsy, stridor, aspiration pneumonia, fistula or exposed cartilage, voice left, response to antibiotics
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-162`, checked by an AI acting as a specialist</sub>

**Which next step for a jaw that will not open after head and neck cancer treatment?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Guided stretching exercises / Jaw-stretching device / Add a nerve pain drug or botulinum toxin for spasm / Surgical release
- *It depends on:* opening between teeth in millimeters, cancer return excluded, exposed jaw bone, months since treatment, pain or muscle spasm, eating and dental care
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Cancer Society: head and neck cancer survivorship
- *Documents:* [American Cancer Society Head and Neck Cancer Survivorship Care Guideline](https://acsjournals.onlinelibrary.wiley.com/doi/full/10.3322/caac.21343) (2016)
- <sub>`ear-165`, checked by an AI acting as a specialist</sub>

**Which treatment for face, neck or throat swelling after head and neck cancer treatment?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Massage and compression with a trained therapist / Home pump garment / Therapy for throat swelling with scope follow-up / Specialist surgery for lasting swelling
- *It depends on:* cancer return excluded, new clot excluded, outside or inside the throat, airway or swallowing effect, wound healed, hand skill
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Cancer Society: head and neck cancer survivorship
- *Documents:* [American Cancer Society Head and Neck Cancer Survivorship Care Guideline](https://acsjournals.onlinelibrary.wiley.com/doi/full/10.3322/caac.21343) (2016)
- <sub>`ear-166`, checked by an AI acting as a specialist</sub>

**Which treatment for lasting dry mouth after head and neck radiation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Saliva substitute, gum or lozenges / Pilocarpine or cevimeline / Acupuncture or skin nerve stimulation
- *It depends on:* any saliva left on chewing, asthma or glaucoma or heart rhythm disease, other drying medicines, tooth decay, night symptoms, months since radiation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO/MASCC: dry mouth from cancer treatment
- *Documents:* [Salivary Gland Hypofunction and/or Xerostomia Induced by Nonsurgical Cancer Therapies:…](https://doi.org/10.1200/jco.21.01208) (2021)
- <sub>`ear-167`, checked by an AI acting as a specialist</sub>

**Change the voice valve again or fix the hole when drinks leak after larynx removal?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* New valve of the right length / Treat yeast and reflux with a resistant valve / Valve with wider rim / Remove the valve and let the hole shrink or repair it
- *It depends on:* leak through or around the valve, weeks since last change, yeast on the valve, pneumonia, cancer return excluded, past radiation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASHA: head and neck cancer
- <sub>`ear-168`, checked by an AI acting as a specialist</sub>

**Start levothyroxine for a raised TSH after neck radiation, or repeat the test?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start levothyroxine / Repeat tests in 6 to 12 weeks / Keep routine yearly testing
- *It depends on:* TSH level, free thyroxine, tiredness or poor wound healing, age and heart disease, months since radiation, half of thyroid removed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Cancer Society: head and neck cancer survivorship
- *Documents:* [American Cancer Society Head and Neck Cancer Survivorship Care Guideline](https://acsjournals.onlinelibrary.wiley.com/doi/full/10.3322/caac.21343) (2016)
- <sub>`ear-169`, checked by an AI acting as a specialist</sub>

**Which next step when swallowing worsens years after throat radiation?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Swallow study with therapy / Stretch a narrowing under anesthesia / Feeding tube with oral tastes / Larynx removal for repeated severe pneumonia
- *It depends on:* weight loss, pneumonia in the past year, narrowing on X-ray study, tongue or voice cord weakness, cancer return excluded, will to keep eating
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* American Cancer Society: head and neck cancer survivorship
- *Documents:* [American Cancer Society Head and Neck Cancer Survivorship Care Guideline](https://acsjournals.onlinelibrary.wiley.com/doi/full/10.3322/caac.21343) (2016)
- <sub>`ear-170`, checked by an AI acting as a specialist</sub>

**Send a patient home after larynx removal, or wait until stoma and feeding care are safe?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Home with nurse visits and early recheck / Stay for more training / Rehabilitation or nursing facility
- *It depends on:* wound or throat leak signs, patient or helper can suction and clean the stoma, tube feeding set up, suction and humidifier delivered, emergency plan for a neck breather, distance to hospital
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-272`, draft</sub>

**Hand follow-up to the family doctor years after head and neck cancer, or keep specialist visits?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep yearly specialist visits / Share visits with a written care plan / Family doctor alone with fast return route
- *It depends on:* years free of cancer, smoking and alcohol, swallowing or jaw problems, thyroid test due, dental care, family doctor confident with neck exams
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Cancer Society: head and neck cancer survivorship
- *Documents:* [American Cancer Society Head and Neck Cancer Survivorship Care Guideline](https://acsjournals.onlinelibrary.wiley.com/doi/full/10.3322/caac.21343) (2016)
- <sub>`ear-273`, draft</sub>

</details>

<details>
<summary><b>Nasal injury</b> (2)</summary>

**Drain a swollen septum after nasal injury now, or recheck later?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Drain now and pack / Recheck within 24 hours / CT for wider fracture or fluid leak
- *It depends on:* boggy swelling on both sides, blockage, pain and fever, hours since injury, child, clear fluid from nose
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-037`, checked by an AI acting as a specialist</sub>

**Set a broken nose now, in the next two weeks, or later as full surgery?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* No treatment / Recheck in 3 to 5 days then set / Set now / Full nose surgery months later
- *It depends on:* days since injury, swelling hiding the shape, new deformity, blocked breathing, open wound, child still growing
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-172`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Nasopharyngeal cancer</b> (2)</summary>

**Screen a healthy relative of someone with nasopharyngeal cancer?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Prompt nasal scope and imaging or biopsy for a neck lump or one-sided ear symptom, whatever the blood result / No symptoms: Epstein-Barr virus blood test with nasal scope if positive / No symptoms: nasal scope at set intervals / No symptoms: no screening, with advice on warning signs
- *It depends on:* number of close relatives affected, family from southern China or Southeast Asia or North Africa, age and sex, neck lump or one-sided blocked ear, Epstein-Barr virus blood result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-262`, draft</sub>

**Operate, radiate again or use drugs first when nasopharyngeal cancer returns in the same place?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Scope or open removal / Repeat radiation / Chemotherapy with immunotherapy / Comfort-focused care
- *It depends on:* tumor size and distance from carotid artery, months since first radiation, neck nodes, distant spread, dead bone or brain injury from radiation, fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: recurrent nasopharyngeal carcinoma; NCCN: head and neck cancers
- *Documents:* [Treatment of Recurrent and/or Metastatic Nasopharyngeal Carcinoma: CSCO and ASCO Joint…](https://doi.org/10.1200/JCO-26-02650) (2026)
- <sub>`ear-261`, draft</sub>

</details>

<details>
<summary><b>Neck mass</b> (12)</summary>

**Send an adult's new neck lump for urgent cancer workup, or treat as infection?**

- *When:* Triage · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Contrast CT plus throat scope and needle biopsy / Short antibiotic course with set recheck / Observe with return date
- *It depends on:* present 2 weeks or more, over 1.5 cm, firm or fixed, tobacco and alcohol, throat or voice symptoms, recent infection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: adult neck mass
- *Documents:* [Neck Mass in Adults: Guideline for Evaluation Provides Framework for Timely Diagnosis (press…](https://www.entnet.org/resource/aao-hnsf-updated-cpg-neck-mass-press-release-fact-sheet/) (2017)
- <sub>`ear-038`, checked by an AI acting as a specialist</sub>

**Biopsy, scan or watch an enlarged neck node in a child?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Watch with ultrasound / Test and treat infection / Excise whole node / Urgent oncology referral
- *It depends on:* size and weeks present, above collarbone, fever or weight loss, tenderness, cat or tuberculosis exposure, chest X-ray
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: neck mass and adenopathy
- *Documents:* [ACR Appropriateness Criteria® Neck Mass-Adenopathy](https://doi.org/10.1016/j.jacr.2019.02.025) (2019)
- <sub>`ear-039`, checked by an AI acting as a specialist</sub>

**How far to search the throat when a neck node holds squamous cancer but scope and CT are clear?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* PET-CT before any biopsy / Exam under anesthesia with biopsies and same-side tonsil removal / Add robotic tongue base removal / Treat without further search
- *It depends on:* PET-CT result, HPV or Epstein-Barr virus result, side and level of node, tonsils still present, fitness for anesthesia, robotic surgery within reach
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: unknown primary cancer of the head and neck; NCCN: head and neck cancers
- *Documents:* [Diagnosis and Management of Squamous Cell Carcinoma of Unknown Primary in the Head and Neck:…](https://doi.org/10.1200/jco.20.00275) (2020)
- <sub>`ear-173`, checked by an AI acting as a specialist</sub>

**Sample a suspicious adult neck lump by fine needle, core needle or removing the whole node?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Fine needle under ultrasound / Core needle under ultrasound / Remove the whole node after unclear needle samples / Open biopsy with neck surgery ready if cancer is found
- *It depends on:* squamous cancer or lymphoma suspected, pulsating or vascular lump, solid or cystic on ultrasound, result of first needle sample, closeness to major vessels, blood thinner use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: adult neck mass; ASCO: unknown primary cancer of the head and neck
- *Documents:* [Neck Mass in Adults: Guideline for Evaluation Provides Framework for Timely Diagnosis (press…](https://www.entnet.org/resource/aao-hnsf-updated-cpg-neck-mass-press-release-fact-sheet/) (2017); [Diagnosis and Management of Squamous Cell Carcinoma of Unknown Primary in the Head and Neck:…](https://doi.org/10.1200/jco.20.00275) (2020)
- <sub>`ear-174`, checked by an AI acting as a specialist</sub>

**Which workup first for a firm node above the collarbone in an adult?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT of neck, chest, abdomen and pelvis plus needle or core sample / Core or whole-node biopsy first for suspected lymphoma / PET-CT before choosing a biopsy site
- *It depends on:* left or right side, weight loss or night sweats, smoking, abdominal or breast or pelvic symptoms, past cancer, ultrasound features
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: neck mass and adenopathy; NCCN: occult primary
- *Documents:* [ACR Appropriateness Criteria® Neck Mass-Adenopathy](https://doi.org/10.1016/j.jacr.2019.02.025) (2019)
- <sub>`ear-175`, checked by an AI acting as a specialist</sub>

**Trust a benign needle result from a cystic neck lump in an adult, or keep looking for cancer?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Repeat needle sample of the solid wall with HPV test / PET-CT and throat scope / Remove the cyst whole and examine it during surgery / Accept as a benign cyst with set recheck
- *It depends on:* age over 40, smoking and alcohol, wall thickness or solid part, neck level, throat symptoms, HPV test on the fluid
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: adult neck mass
- *Documents:* [Neck Mass in Adults: Guideline for Evaluation Provides Framework for Timely Diagnosis (press…](https://www.entnet.org/resource/aao-hnsf-updated-cpg-neck-mass-press-release-fact-sheet/) (2017)
- <sub>`ear-176`, checked by an AI acting as a specialist</sub>

**Operate on, radiate or watch a carotid body tumor or other neck paraganglioma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with yearly then spaced MRI / Surgery with vascular backup / Radiation
- *It depends on:* size and growth, age and fitness, swallowing and voice nerves working on each side, tumors on both sides, gene test result, hormone release in blood or urine
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: neuroendocrine and adrenal tumors
- <sub>`ear-177`, checked by an AI acting as a specialist</sub>

**Remove a thyroglossal duct cyst now, after infection settles, or not at all?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove the cyst with the middle of the hyoid bone / Antibiotics with or without needle drainage and operate later / Needle sample of a solid part first / Watch a small quiet cyst
- *It depends on:* infected today, airway or tongue base swelling, normal thyroid gland seen on ultrasound, solid part or calcium in the cyst, age, number of infections
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-178`, checked by an AI acting as a specialist</sub>

**Remove, treat with drugs or watch a child's neck node from nontuberculous mycobacteria?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove the whole node / Watch with rechecks / Macrolide-based drug combination / Scrape out the node when the nerve is at risk
- *It depends on:* tuberculosis excluded, thinning or purple skin, closeness to facial nerve branches, weeks present, culture result, family view of scar and time to heal
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: nontuberculous mycobacteria
- <sub>`ear-179`, checked by an AI acting as a specialist</sub>

**Treat a neck node cancer with no source found by neck surgery, radiation or both?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Neck surgery then decide on radiation / Radiation alone / Chemoradiation
- *It depends on:* number and size of nodes, spread outside a node, one or both sides, virus test result, fitness for cisplatin, swallowing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: unknown primary cancer of the head and neck; NCCN: head and neck cancers
- *Documents:* [Diagnosis and Management of Squamous Cell Carcinoma of Unknown Primary in the Head and Neck:…](https://doi.org/10.1200/jco.20.00275) (2020)
- <sub>`ear-180`, checked by an AI acting as a specialist</sub>

**Inject, operate, use sirolimus or watch a lymphatic malformation in a young child's neck?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with rechecks / Injection to shrink the cysts / Surgical removal / Sirolimus with blood tests
- *It depends on:* noisy breathing or feeding trouble, large or tiny cysts on MRI, tongue or floor of mouth involved, infections or bleeding, age, nerves at risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-267`, draft</sub>

**Who chases a neck lump biopsy result when referrer and ENT each think the other has it?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Ordering clinician / ENT clinic nurse / Cancer navigator / Laboratory calls both teams
- *It depends on:* days since sample, who ordered it, result status, patient contact, next visit booked
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: neck mass in adults; AHRQ: closing the loop on tests
- <sub>`ear-304`, draft</sub>

</details>

<details>
<summary><b>Newborn hearing follow-up</b> (2)</summary>

**Which baby gets the next full hearing test slot after a failed newborn screen?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Next slot / Within weeks / Repeat screen first / Partner clinic nearer home
- *It depends on:* age in weeks, one or both ears failed, infection or family risk, distance, slot length for natural sleep
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: early hearing detection and intervention; JCIH: newborn hearing follow-up
- <sub>`ear-277`, draft</sub>

**Who traces a baby who never returned after a failed newborn hearing screen?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* State program / Family doctor at the next visit / Birth hospital / Home visiting nurse
- *It depends on:* age, number of contact tries, phone or address change, next well-child visit, state program access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: early hearing detection and intervention; JCIH: loss to follow-up
- <sub>`ear-278`, draft</sub>

</details>

<details>
<summary><b>Nose scope in clinic</b> (1)</summary>

**Numb and shrink the nose lining before this scope, or pass it without?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* No spray / Decongestant only / Numbing and decongestant / Smaller scope
- *It depends on:* anxiety, narrow nose, high blood pressure or heart disease, allergy, voice or swallow test planned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: nasal endoscopy and laryngoscopy
- <sub>`ear-293`, draft</sub>

</details>

<details>
<summary><b>Nosebleed</b> (9)</summary>

**Test for hereditary telangiectasia in someone with repeated nosebleeds from both sides?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Gene test plus lung vessel screening / Refer to a specialist center first / Careful nose and mouth exam then recheck
- *It depends on:* relatives with nosebleeds, red spots on lips or tongue or fingers, age at onset, low iron, past stroke or brain abscess, known family gene change
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: nosebleed; Cure HHT: hereditary hemorrhagic telangiectasia
- *Documents:* [Clinical Practice Guideline: Nosebleed (Epistaxis)](https://doi.org/10.1177/0194599819890327) (2020); [Second International Guidelines for the Diagnosis and Management of Hereditary Hemorrhagic…](https://doi.org/10.7326/m20-1443) (2020)
- <sub>`ear-181`, checked by an AI acting as a specialist</sub>

**Continue, hold or reverse a blood thinner during a hard-to-stop nosebleed?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue and control locally / Hold the next doses with a restart date / Reverse now
- *It depends on:* life-threatening bleeding or not, drug and last dose, reason such as new stent or mechanical valve, INR or kidney function, response to pressure and packing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO-HNS: nosebleed
- *Documents:* [Clinical Practice Guideline: Nosebleed (Epistaxis)](https://doi.org/10.1177/0194599819890327) (2020)
- <sub>`ear-182`, checked by an AI acting as a specialist</sub>

**Give preventive antibiotics while a nasal pack is in place?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No antibiotic / Short course until the pack is out / Take the pack out early instead
- *It depends on:* pack dissolvable or not, hours it will stay, weak immunity, artificial heart valve, antibiotic allergy, fever or rash
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: nosebleed
- *Documents:* [Clinical Practice Guideline: Nosebleed (Epistaxis)](https://doi.org/10.1177/0194599819890327) (2020)
- <sub>`ear-183`, checked by an AI acting as a specialist</sub>

**Which nasal packing, dissolvable or removable, when a nosebleed cannot be cauterized?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Dissolvable packing / Removable sponge or balloon pack / Back-of-nose pack in a monitored bed / Artery closure or embolization instead
- *It depends on:* blood thinner use, bleeding disorder or telangiectasia, bleeding from front or back of nose, amount and airway risk, blood pressure and heart rate, able to return for pack removal
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO-HNS: nosebleed
- *Documents:* [Clinical Practice Guideline: Nosebleed (Epistaxis)](https://doi.org/10.1177/0194599819890327) (2020)
- <sub>`ear-040`, checked by an AI acting as a specialist</sub>

**Tie off the artery or embolize when packing fails to stop a nosebleed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Scope surgery to close the artery / Embolization / Repack in a monitored bed as a bridge
- *It depends on:* bleeding despite packing, blood loss and blood pressure, fitness for anesthesia, carotid or stroke disease, bleeding from the upper front artery, surgeon or radiologist available tonight
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO-HNS: nosebleed
- *Documents:* [Clinical Practice Guideline: Nosebleed (Epistaxis)](https://doi.org/10.1177/0194599819890327) (2020)
- <sub>`ear-184`, checked by an AI acting as a specialist</sub>

**Treat a child's repeated front-of-nose bleeds with ointment, cautery or neither?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Moisturizing ointment and humidity / Silver nitrate cautery of the vessel / Clotting tests first / Watch with first-aid teaching
- *It depends on:* visible vessel, how often and how long, bleeding in the family or elsewhere, nose picking or allergy, age and cooperation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: nosebleed
- *Documents:* [Clinical Practice Guideline: Nosebleed (Epistaxis)](https://doi.org/10.1177/0194599819890327) (2020)
- <sub>`ear-185`, checked by an AI acting as a specialist</sub>

**Which next step when hereditary telangiectasia nosebleeds persist despite nasal moisture?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Tranexamic acid tablets / Laser or injection treatment in the nose / Bevacizumab infusion or pomalidomide / Surgical closure of the nostril
- *It depends on:* bleeding score, iron infusion or transfusion need, past clot, high-output heart failure from liver vessels, pregnancy plans, high blood pressure or urine protein
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Cure HHT: hereditary hemorrhagic telangiectasia
- *Documents:* [Second International Guidelines for the Diagnosis and Management of Hereditary Hemorrhagic…](https://doi.org/10.7326/m20-1443) (2020); [Consensus on Sclerotherapy for Patients With Hereditary Hemorrhagic Telangiectasia-Related…](https://doi.org/10.1001/jamaoto.2025.2296) (2025)
- <sub>`ear-186`, checked by an AI acting as a specialist</sub>

**Take the nasal pack out today, or keep it in longer?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove now / Deflate part way and watch / Keep and set a removal time
- *It depends on:* hours in place, type of pack, blood thinner status, oozing now, fever or pain, back-up if it bleeds
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: epistaxis
- <sub>`ear-292`, draft</sub>

**Admit a patient who has a pack for a back-of-nose bleed, or send them home?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Monitored hospital bed / Ordinary ward bed / Artery treatment now instead of a long stay / Home with next-day recheck
- *It depends on:* pack type and side, oxygen level, sleep apnea or lung disease, heart disease, blood count, help at home
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO-HNS: nosebleed
- *Documents:* [Clinical Practice Guideline: Nosebleed (Epistaxis)](https://doi.org/10.1177/0194599819890327) (2020)
- <sub>`ear-187`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Outer ear infection</b> (7)</summary>

**Drain a blood swelling of the outer ear here now, or refer?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Needle drainage with pressure dressing / Cut and drain with stitched bolster / Specialist drainage within a day / Observe a tiny bruise
- *It depends on:* hours or days since injury, size and firmness, infection signs, blood thinner use, return to contact sport, unexplained injury in a child
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-188`, checked by an AI acting as a specialist</sub>

**Treat a red, swollen ear after cartilage piercing at home, or admit and drain?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Oral antibiotic covering Pseudomonas with next-day check / Drain, culture and intravenous antibiotics / Treat as skin infection when the lobe is involved
- *It depends on:* fluid pocket, earlobe spared, fever, earring still in, diabetes or weak immunity, age and pregnancy for drug choice
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Surgery as a Last Resort for Persistent Auricular Perichondritis](https://doi.org/10.1177/01455613211038343) (2024)
- <sub>`ear-189`, checked by an AI acting as a specialist</sub>

**Investigate persistent outer ear infection as skull base infection?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT or MRI plus culture and biopsy now / Clean and recheck within days / Admit and start intravenous antibiotics
- *It depends on:* diabetes or immune suppression, older age, severe night pain, granulation tissue, facial weakness, inflammatory markers
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO-HNS: acute otitis externa
- *Documents:* [Clinical practice guideline: acute otitis externa](https://doi.org/10.1177/0194599813517083) (2014)
- <sub>`ear-041`, checked by an AI acting as a specialist</sub>

**Add an oral antibiotic to ear drops for an outer ear infection?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drops alone / Drops plus oral antibiotic / Hospital care for suspected deep infection
- *It depends on:* diabetes or weak immunity, past radiation to the area, redness beyond the canal, fever, severe night pain, drops able to enter
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: acute otitis externa
- *Documents:* [Clinical practice guideline: acute otitis externa](https://doi.org/10.1177/0194599813517083) (2014)
- <sub>`ear-190`, checked by an AI acting as a specialist</sub>

**Treat an itchy ear that failed antibiotic drops as fungus, eczema or allergy to the drops?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Clean the ear and use antifungal treatment / Stop drops and use steroid treatment / Culture and recheck / Biopsy when it does not heal
- *It depends on:* black or white debris, weeks of antibiotic drops, rash on outer ear, hearing aid or earbud use, eardrum hole, diabetes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: acute otitis externa
- *Documents:* [Clinical practice guideline: acute otitis externa](https://doi.org/10.1177/0194599813517083) (2014)
- <sub>`ear-191`, checked by an AI acting as a specialist</sub>

**Which drops for an outer ear infection when the eardrum may have a hole?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Quinolone drops safe for the middle ear / Acid or aminoglycoside drops when drum is intact / Clean the ear and place a wick, then drops
- *It depends on:* ear tube or hole seen or suspected, canal too swollen to see, past drop allergy, fungal debris, pain level, cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: acute otitis externa
- *Documents:* [Clinical practice guideline: acute otitis externa](https://doi.org/10.1177/0194599813517083) (2014)
- <sub>`ear-192`, checked by an AI acting as a specialist</sub>

**Stop antibiotics for skull base ear infection, or continue?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop with planned rechecks / Continue the same drug / New biopsy and change drug / Surgery to remove dead tissue
- *It depends on:* weeks of treatment, night pain gone, inflammatory markers, PET or gallium scan result, facial or other nerve signs, diabetes control
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Optimizing Necrotizing Otitis Externa Management: The Role of PET-CT in Antibiotic Stewardship](https://doi.org/10.1097/mao.0000000000004777) (2026)
- <sub>`ear-193`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Salivary gland disease</b> (12)</summary>

**Biopsy, scan or go straight to surgery for a lump in the parotid gland?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Ultrasound-guided needle biopsy plus MRI or CT / Core biopsy when needle sample is unclear / Parotid surgery without biopsy
- *It depends on:* facial weakness, pain or fixed mass, size and growth rate, past skin cancer of face or scalp, ultrasound features, child or adult
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: salivary gland cancer; NCCN: head and neck cancers
- *Documents:* [Management of Salivary Gland Malignancy: ASCO Guideline](https://doi.org/10.1200/jco.21.00449) (2021)
- <sub>`ear-066`, checked by an AI acting as a specialist</sub>

**Which test first for a lump in a child's parotid gland?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Ultrasound first / MRI after ultrasound / Needle or core sample / Treat as infantile hemangioma without biopsy
- *It depends on:* age under 1 year, reddish skin or soft lump, growth rate, pain or fever, firm fixed mass or facial weakness, cat or tuberculosis exposure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: neck mass and adenopathy
- *Documents:* [ACR Appropriateness Criteria® Neck Mass-Adenopathy](https://doi.org/10.1016/j.jacr.2019.02.025) (2019)
- <sub>`ear-194`, checked by an AI acting as a specialist</sub>

**Drain a floor-of-mouth cyst, remove its gland or inject it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch a small cyst / Open and pack the cyst / Remove the sublingual gland / Sclerosing injection
- *It depends on:* limited to mouth or reaching the neck, first or repeat cyst, airway or feeding trouble, age of child, vascular malformation excluded by MRI
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-195`, checked by an AI acting as a specialist</sub>

**Drain an acutely infected parotid gland, or continue antibiotics and fluids?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotics, fluids, massage and sour sweets / Needle drainage under ultrasound / Open drainage along the nerve / Remove a duct stone
- *It depends on:* pus collection on ultrasound or CT, response at 48 hours, sepsis, age and dehydration, stone or tumor blocking the duct, facial weakness or airway swelling
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-196`, checked by an AI acting as a specialist</sub>

**Give radiation after surgery for a salivary gland cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No radiation with follow-up / Radiation to the tumor bed / Radiation to tumor bed and neck / Radiation with chemotherapy in a trial
- *It depends on:* tumor grade and cell type, edges clear or not, nerve invasion, positive nodes, tumor stage, past radiation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: salivary gland malignancy; NCCN: head and neck cancers
- *Documents:* [Management of Salivary Gland Malignancy: ASCO Guideline](https://doi.org/10.1200/jco.21.00449) (2021)
- <sub>`ear-197`, checked by an AI acting as a specialist</sub>

**How much of the parotid gland to remove for a benign mixed tumor?**

- *When:* Choose treatment · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Remove tumor with a cuff of normal gland / Remove the surface lobe / Remove deep and surface lobes / Watch with imaging when unfit
- *It depends on:* surface or deep lobe, size, needle sample certainty, first operation or recurrence, closeness to facial nerve, age and fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-198`, checked by an AI acting as a specialist</sub>

**Remove a salivary stone by scope, by open duct surgery or by taking out the gland?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fluids, massage and sour sweets / Scope removal with basket or laser / Scope plus open duct surgery / Gland removal
- *It depends on:* stone size, stone in duct or deep in gland, which gland, stone felt in the mouth, repeated infections, number of stones
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-067`, checked by an AI acting as a specialist</sub>

**Remove or watch a Warthin tumor of the parotid gland?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with yearly exam or ultrasound / Remove with nerve monitoring / Repeat needle sample when doubtful / Heat ablation
- *It depends on:* needle sample certainty, growth or pain, cosmetic concern, both sides, smoking, fitness for anesthesia
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-199`, checked by an AI acting as a specialist</sub>

**Save or cut the facial nerve when a parotid cancer is stuck to it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Peel tumor off a working nerve then radiate / Remove the involved branch and graft it / Remove the main nerve with graft and eye protection
- *It depends on:* face movement before surgery, nerve wrapped or only touched, tumor grade and type, radiation planned, nerve graft possible, patient's wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: salivary gland malignancy
- *Documents:* [Management of Salivary Gland Malignancy: ASCO Guideline](https://doi.org/10.1200/jco.21.00449) (2021)
- <sub>`ear-200`, checked by an AI acting as a specialist</sub>

**Treat troublesome drooling in neurologic disease with tablets, gland injections or surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Anticholinergic drug / Botulinum toxin gland injection / Duct or gland surgery / Oral motor therapy and positioning
- *It depends on:* saliva aspiration or pneumonia, severity and skin breakdown, side effects of drying drugs, age, thick secretions, prior treatments
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: Xeomin label; AACPDM: sialorrhea
- <sub>`ear-068`, checked by an AI acting as a specialist</sub>

**Which plan for a child whose parotid gland swells again and again?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Massage, fluids and warm packs / Duct scope with washout / Tests for Sjogren disease and weak immunity / Antibiotics only for pus or fever
- *It depends on:* episodes per year, one or both sides, dry eyes or joint pain, vaccine and HIV status, immune test results, school missed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-201`, checked by an AI acting as a specialist</sub>

**Which treatment for facial sweating while eating after parotid surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reassure without treatment / Antiperspirant on the skin / Botulinum toxin injection / Anticholinergic cream
- *It depends on:* area and bother, skin irritation, glaucoma or trouble passing urine, earlier response, months since surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-202`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Sleep apnea surgery</b> (7)</summary>

**Order a sleep study before tonsillectomy for a child who snores?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Sleep study first / Proceed without sleep study / Overnight oximetry when no study available
- *It depends on:* age under 2, obesity, Down syndrome or facial difference, neuromuscular or sickle cell disease, tonsil size, symptoms and exam disagree
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: tonsillectomy in children; AAP: childhood obstructive sleep apnea
- *Documents:* [Clinical Practice Guideline: Tonsillectomy in Children (Update)](https://doi.org/10.1177/0194599818801757) (2019)
- <sub>`ear-042`, checked by an AI acting as a specialist</sub>

**Offer a tongue nerve stimulator to a teenager with Down syndrome?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* CPAP with more desensitizing / Nerve stimulator / Tongue-base surgery / Tracheostomy for severe untreated disease
- *It depends on:* age 13 to 18, apnea severity, tonsils already removed, mask failure despite support, collapse pattern on sleep scope, consent and device care at home
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: hypoglossal nerve stimulator labeling
- *Documents:* [Inspire Upper Airway Stimulation System, PMA supplement P130008/S090 summary](https://www.accessdata.fda.gov/cdrh_docs/pdf13/P130008S090B.pdf)
- <sub>`ear-203`, checked by an AI acting as a specialist</sub>

**Offer tonsil and adenoid removal or watchful waiting to a child with mild sleep apnea?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Tonsil and adenoid removal / Watchful waiting with recheck in 6 months / Steroid nose spray trial / Weight management first
- *It depends on:* sleep study severity, daytime behavior or attention problems, tonsil size, obesity, poor growth or bedwetting, family preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: tonsillectomy in children; AAP: childhood obstructive sleep apnea
- *Documents:* [Clinical Practice Guideline: Tonsillectomy in Children (Update)](https://doi.org/10.1177/0194599818801757) (2019)
- <sub>`ear-204`, checked by an AI acting as a specialist</sub>

**Which operation, if any, for an adult with sleep apnea who cannot use CPAP?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Tongue nerve stimulator / Palate or tonsil surgery / Jaw advancement / Oral device or weight-loss drug instead
- *It depends on:* apnea severity, body mass index, collapse pattern on sedated endoscopy, tonsil size, jaw structure, MRI needs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASM: surgical referral for obstructive sleep apnea; FDA: hypoglossal nerve stimulator labeling
- *Documents:* [International Surgical Sleep Society Position Statement: Hypoglossal Nerve Stimulation for…](https://doi.org/10.1002/ohn.70517) (2026); [Inspire Upper Airway Stimulation System, PMA supplement P130008/S090 summary](https://www.accessdata.fda.gov/cdrh_docs/pdf13/P130008S090B.pdf); [Genio System 2.1 premarket approval P240024](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P240024) (2025); [aura6000 system premarket approval P250013](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P250013) (2026)
- <sub>`ear-043`, checked by an AI acting as a specialist</sub>

**Which tongue nerve stimulator for an adult who qualifies: one-sided or two-sided?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* One-sided stimulator / Two-sided stimulator with outside activator / Other treatment when no device label fits
- *It depends on:* apnea severity, body mass index, full circular collapse on sleep scope, central apneas, future MRI needs, willing to wear an outside part each night
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: hypoglossal nerve stimulator labeling; International Surgical Sleep Society: nerve stimulation
- *Documents:* [International Surgical Sleep Society Position Statement: Hypoglossal Nerve Stimulation for…](https://doi.org/10.1002/ohn.70517) (2026); [Inspire Upper Airway Stimulation System, PMA supplement P130008/S090 summary](https://www.accessdata.fda.gov/cdrh_docs/pdf13/P130008S090B.pdf); [Genio System 2.1 premarket approval P240024](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P240024) (2025); [aura6000 system premarket approval P250013](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P250013) (2026)
- <sub>`ear-205`, checked by an AI acting as a specialist</sub>

**Keep a child in hospital overnight after tonsillectomy for sleep apnea?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Same-day discharge / Overnight monitored ward / Intensive care bed
- *It depends on:* age under 3, apnea severity, lowest oxygen level, obesity or other disease, recovery room breathing events, distance from hospital
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO-HNS: tonsillectomy in children; ASA: perioperative care in obstructive sleep apnea
- *Documents:* [Clinical Practice Guideline: Tonsillectomy in Children (Update)](https://doi.org/10.1177/0194599818801757) (2019)
- *Also faced in:* [Anesthesia and pain](anesthesia-and-pain.md)
- <sub>`ear-044`, checked by an AI acting as a specialist</sub>

**Send an adult home the same day after airway surgery for sleep apnea?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home the same day / Overnight monitored bed / Intensive care bed
- *It depends on:* apnea severity, oxygen dips in recovery, opioid need, nasal packing, CPAP usable tonight, heart or lung disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: perioperative care in obstructive sleep apnea
- <sub>`ear-206`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Spinal fluid leak from nose</b> (3)</summary>

**Give a vaccine or preventive antibiotics while spinal fluid leaks from the nose?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pneumococcal vaccine without antibiotics / Vaccine plus short antibiotic cover around repair / Admit and treat as meningitis
- *It depends on:* past pneumococcal vaccines, cause and days of leak, fever or stiff neck, antibiotic allergy, repair date, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: pneumococcal vaccination
- <sub>`ear-207`, checked by an AI acting as a specialist</sub>

**Confirm a suspected spinal fluid leak with a drip test, a scan or both?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Beta-2 transferrin test of the fluid / Fluid test plus thin-slice CT / Add MRI for a brain bulge or raised pressure / CT with dye in the spinal fluid
- *It depends on:* one-sided clear drip on bending, recent sinus surgery or head injury, enough fluid to collect, past meningitis, headache or vision change
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: sinonasal disease; International consensus: spontaneous spinal fluid leak
- *Documents:* [International Consensus Statement: Spontaneous Cerebrospinal Fluid Rhinorrhea](https://doi.org/10.1002/alr.22704) (2021)
- <sub>`ear-208`, checked by an AI acting as a specialist</sub>

**Repair a spinal fluid leak from the nose now, or wait for it to seal?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Rest with head raised and watch / Scope repair / Spinal drain with watching / Open skull repair
- *It depends on:* cause known or spontaneous, days since it began, meningitis, air or brain bulge in the skull, signs of raised brain pressure, fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* International consensus: spontaneous spinal fluid leak
- *Documents:* [International Consensus Statement: Spontaneous Cerebrospinal Fluid Rhinorrhea](https://doi.org/10.1002/alr.22704) (2021)
- <sub>`ear-209`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Sudden hearing loss</b> (7)</summary>

**Arrange a same-day hearing test for sudden one-sided hearing loss blamed on wax or a cold?**

- *When:* Triage · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Hearing test and otolaryngology today / Emergency stroke assessment / Clear wax and recheck now / Routine referral
- *It depends on:* hours or days since onset, tuning fork result, ear canal and eardrum exam, vertigo, neurologic signs, trauma
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO-HNS: sudden hearing loss
- *Documents:* [Clinical Practice Guideline: Sudden Hearing Loss (Update)](https://doi.org/10.1177/0194599819859885) (2019)
- <sub>`ear-045`, checked by an AI acting as a specialist</sub>

**Order an MRI, a brainstem response test or CT to find the cause of sudden inner ear hearing loss?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI of inner ear canals / Brainstem response test when MRI is not possible / Contrast CT of temporal bones when MRI is not possible
- *It depends on:* MRI-unsafe implant, nerve or brain signs, kidney function for contrast, hearing level high enough for a response test, claustrophobia, past brain imaging
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: sudden hearing loss; CNS: vestibular schwannoma screening
- *Documents:* [Clinical Practice Guideline: Sudden Hearing Loss (Update)](https://doi.org/10.1177/0194599819859885) (2019); [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guidelines Update for…](https://doi.org/10.1227/neu.0000000000003426) (2026)
- <sub>`ear-210`, checked by an AI acting as a specialist</sub>

**Is hearing recovery unlikely enough to move to a hearing device after sudden hearing loss?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat hearing tests to 6 months first / Trial of a hearing aid or cross-over aid now / Cochlear implant evaluation now
- *It depends on:* severity at onset, vertigo at onset, weeks since onset, change on repeat tests, hearing in the other ear, bothersome tinnitus, work needs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: sudden hearing loss
- *Documents:* [Clinical Practice Guideline: Sudden Hearing Loss (Update)](https://doi.org/10.1177/0194599819859885) (2019)
- <sub>`ear-258`, draft</sub>

**Add hyperbaric oxygen to steroids for sudden hearing loss?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroids alone / Oxygen with steroids within 2 weeks of onset / Oxygen with steroids as rescue within a month
- *It depends on:* days since onset, severity of loss, lung disease or collapsed lung, ear pressure problems, claustrophobia, travel and cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: sudden hearing loss; UHMS: hyperbaric oxygen indications
- *Documents:* [Clinical Practice Guideline: Sudden Hearing Loss (Update)](https://doi.org/10.1177/0194599819859885) (2019)
- <sub>`ear-211`, checked by an AI acting as a specialist</sub>

**Give steroids by mouth, by ear injection or not at all for sudden hearing loss?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Oral steroid / Injection through the eardrum / Both together / No steroid with repeat hearing test
- *It depends on:* days since onset, severity, diabetes or psychosis, only hearing ear, vertigo, other cause found
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: sudden hearing loss
- *Documents:* [Clinical Practice Guideline: Sudden Hearing Loss (Update)](https://doi.org/10.1177/0194599819859885) (2019); [Intratympanic corticosteroids for sudden sensorineural hearing loss](https://doi.org/10.1002/14651858.cd008080.pub2) (2022)
- <sub>`ear-046`, checked by an AI acting as a specialist</sub>

**Start steroids at once for fast hearing loss in both ears, before autoimmune and infection tests return?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Steroid now with same-day blood tests and MRI / Tests and spinal tap first / Treat proven syphilis or meningitis / Ear injections when steroid tablets are unsafe
- *It depends on:* days or weeks of decline, headache or stiff neck, red painful eyes, lupus or vasculitis signs, syphilis risk, known cancer or diabetes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-212`, checked by an AI acting as a specialist</sub>

**Offer rescue steroid ear injections when sudden hearing loss has not recovered after 2 to 6 weeks?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid ear injections / Injections plus hyperbaric oxygen within a month of onset / No more drugs and start hearing rehabilitation
- *It depends on:* weeks since onset, change on repeat hearing test, first treatment given, eardrum hole or infection, hearing in the other ear, patient's goals
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: sudden hearing loss
- *Documents:* [Clinical Practice Guideline: Sudden Hearing Loss (Update)](https://doi.org/10.1177/0194599819859885) (2019); [Intratympanic corticosteroids for sudden sensorineural hearing loss](https://doi.org/10.1002/14651858.cd008080.pub2) (2022)
- <sub>`ear-213`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Surgery waiting list</b> (2)</summary>

**Which child should move up the list for tonsil or ear tube surgery?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Move up / Keep place / Recheck need in clinic / Offer another hospital
- *It depends on:* sleep study severity, missed school, hearing and speech delay, infections while waiting, months waited
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: tonsillectomy and ear tubes in children; Local policy
- <sub>`ear-275`, draft</sub>

**Which order for an ENT list with an airway case, small children and a long cancer operation?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Airway case first / Children first / Cancer case first / Use a second room
- *It depends on:* airway stability, children's fasting times, ICU bed ready, laser or scope kit, expected length
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-276`, draft</sub>

</details>

<details>
<summary><b>Swallowing problems</b> (9)</summary>

**Choose a scope swallow test or an X-ray swallow study for suspected aspiration?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Scope swallow test at bedside / X-ray swallow study / Both tests / Bedside screen with diet change only
- *It depends on:* silent aspiration suspected, able to travel and sit upright, suspected esophageal or sphincter cause, voice or vocal fold weakness, tracheostomy or ventilator, radiation exposure concern
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASHA: adult dysphagia
- <sub>`ear-069`, checked by an AI acting as a specialist</sub>

**Look for a cleft in the larynx when a child coughs on thin liquids?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Feeding therapy with recheck / Airway exam with probing under anesthesia / Exam plus injection at the same time / Repeat swallow study first
- *It depends on:* aspiration on swallow study, repeated pneumonia, noisy breathing, nerve or muscle disease, past windpipe or gullet repair, response to thickening
- *AI:* ● recommends. Today: early research
- *Guidance to check:* International Pediatric Otolaryngology Group: aspiration in children
- *Documents:* [International pediatric otolaryngology group (IPOG) consensus on approach to aspiration](https://doi.org/10.1016/j.ijporl.2023.111810) (2024)
- <sub>`ear-214`, checked by an AI acting as a specialist</sub>

**Dilate, inject or cut a tight upper swallowing muscle when there is no pouch?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Swallowing therapy / Balloon dilation / Botulinum toxin injection / Cutting the muscle by scope or open surgery
- *It depends on:* X-ray or pressure test findings, cause such as stroke or radiation, weak throat squeeze, reflux, fitness, effect of a past dilation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-215`, checked by an AI acting as a specialist</sub>

**Keep eating by mouth despite proven aspiration, or switch to tube feeding?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Eat by mouth with accepted risk / Modified diet plus swallowing therapy / Short-term nasal tube with set review / Gastrostomy tube
- *It depends on:* patient's stated wishes, expected course of the disease, pneumonia episodes, swallow study findings, cough strength and mouth care, capacity
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASHA: adult dysphagia
- <sub>`ear-070`, checked by an AI acting as a specialist</sub>

**Separate the airway from the food passage for aspiration that nothing else controls?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Best mouth care and tube feeding / Salivary gland surgery or injection / Laryngeal separation / Removal of the larynx
- *It depends on:* pneumonia admissions, voice still useful, chance of recovery, tracheostomy already present, expected survival, patient or family wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-216`, checked by an AI acting as a specialist</sub>

**Thicken feeds for a baby who aspirates, and with what?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Slower nipple and side-lying position / Cereal thickener / Gum thickener if old enough / Tube feeding for now
- *It depends on:* born early and current age, past bowel infection, swallow study result, weight gain, breast milk or formula, constipation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: gum thickener safety warning in infants
- *Documents:* [International pediatric otolaryngology group (IPOG) consensus on approach to aspiration](https://doi.org/10.1016/j.ijporl.2023.111810) (2024)
- <sub>`ear-217`, checked by an AI acting as a specialist</sub>

**Treat a throat pouch by scope, open surgery or not at all?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Rigid scope division / Flexible scope division / Open pouch removal with muscle cut / Observe with diet change
- *It depends on:* pouch size on swallow study, weight loss, aspiration pneumonia, neck extension and jaw opening, fitness for anesthesia, prior repair
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-071`, checked by an AI acting as a specialist</sub>

**Inject botulinum toxin for an adult who has never been able to burp?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Injection under anesthesia / Injection in the office / Swallow or pressure tests first / Diet advice without injection
- *It depends on:* gurgling and bloating after meals, age at onset, trouble swallowing or weight loss, reflux, job relying on voice, past injection result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-263`, draft</sub>

**Place a feeding tube before head and neck radiation, or only if needed?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Swallowing therapy and tube only if needed / Tube before radiation / Nasal tube for short-term need
- *It depends on:* weight loss so far, tube or aspiration already present, planned dose to throat muscles, chemotherapy, tumor site and stage, home support
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: head and neck cancers; American Cancer Society: head and neck cancer survivorship
- *Documents:* [American Cancer Society Head and Neck Cancer Survivorship Care Guideline](https://acsjournals.onlinelibrary.wiley.com/doi/full/10.3322/caac.21343) (2016)
- <sub>`ear-047`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Thyroid surgery</b> (12)</summary>

**Which first step for noisy breathing without neck swelling just after thyroid surgery?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bedside throat scope with airway team ready / Put the breathing tube back / Calcium by vein when levels are low / Open the wound if any swelling appears
- *It depends on:* oxygen level and effort, both nerve signals at end of surgery, calcium level, neck soft or tight, hard intubation, time since tube removed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAES: thyroid surgery; ASA: difficult airway management
- <sub>`ear-218`, checked by an AI acting as a specialist</sub>

**Look at the voice cords before thyroid surgery in everyone or only some patients?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Clinic scope / Ultrasound of the cords with scope if unclear / No scope when voice is normal and risk is low
- *It depends on:* hoarse voice, past neck or chest surgery, cancer near the nerve, spread outside the thyroid, large goiter, second operation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: voice outcomes after thyroid surgery; AAES: thyroid surgery
- <sub>`ear-219`, checked by an AI acting as a specialist</sub>

**Is low calcium likely enough after whole thyroid removal to start calcium before it falls?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Calcium for every patient / Calcium with active vitamin D only when parathyroid hormone is low / No tablets with calcium blood tests
- *It depends on:* parathyroid hormone after surgery, glands seen or reimplanted, neck nodes removed, Graves disease, past stomach bypass, vitamin D level, distance from hospital
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAES: thyroid surgery
- <sub>`ear-260`, draft</sub>

**Leave a thin layer of cancer on the only working voice nerve, or remove the nerve?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Shave and leave a thin layer then treat with iodine or radiation / Remove the nerve with planned tracheostomy / Targeted drug first
- *It depends on:* other cord already paralyzed, nerve wrapped or only touched, tumor type and iodine uptake, distant spread, view on tracheostomy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAES: thyroid surgery; ATA: differentiated thyroid cancer
- *Documents:* [2025 American Thyroid Association Management Guidelines for Adult Patients with Differentiated…](https://doi.org/10.1177/10507256251363120) (2025)
- <sub>`ear-220`, checked by an AI acting as a specialist</sub>

**Remove central neck nodes at first surgery for papillary thyroid cancer when none look involved?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Leave the nodes alone / Remove same-side central nodes / Remove both sides / Sample a node during surgery then decide
- *It depends on:* tumor size, spread outside the thyroid, nodes at the side of the neck, age, voice cord movement, surgeon's complication rate
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATA: differentiated thyroid cancer; AAES: thyroid surgery
- *Documents:* [2025 American Thyroid Association Management Guidelines for Adult Patients with Differentiated…](https://doi.org/10.1177/10507256251363120) (2025)
- <sub>`ear-221`, checked by an AI acting as a specialist</sub>

**Remove half or all of the thyroid for a low-risk cancer up to 4 cm?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lobectomy / Total thyroidectomy / Active surveillance or ablation for very small tumors
- *It depends on:* tumor size, spread outside thyroid or to nodes, nodules in other lobe, vocal fold movement, radiation history, view on lifelong tablets
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATA: differentiated thyroid cancer
- *Documents:* [2025 American Thyroid Association Management Guidelines for Adult Patients with Differentiated…](https://doi.org/10.1177/10507256251363120) (2025); [Executive Summary of the 2025 American Thyroid Association Management Guidelines for Adult…](https://doi.org/10.1177/10507256251390877) (2025)
- <sub>`ear-048`, checked by an AI acting as a specialist</sub>

**Remove the rest of the thyroid when pathology after half removal shows cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Follow with ultrasound and blood tests / Remove the other lobe / Radioiodine to the remaining lobe when surgery is unsafe
- *It depends on:* tumor size and subtype, blood vessel invasion, nodes positive, nodules in other lobe, voice cord movement on the first side, radioiodine wanted
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATA: differentiated thyroid cancer
- *Documents:* [2025 American Thyroid Association Management Guidelines for Adult Patients with Differentiated…](https://doi.org/10.1177/10507256251363120) (2025)
- <sub>`ear-222`, checked by an AI acting as a specialist</sub>

**Shave or cut out part of the windpipe when thyroid cancer grows into it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Shave tumor off the surface / Remove a window or sleeve of windpipe / Targeted drug first then surgery / Radiation or stent when unfit
- *It depends on:* depth of invasion on scope and CT, length and ring share involved, coughing blood, tumor type, distant spread, targeted drug option
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATA: differentiated thyroid cancer; NCCN: thyroid carcinoma
- *Documents:* [2025 American Thyroid Association Management Guidelines for Adult Patients with Differentiated…](https://doi.org/10.1177/10507256251363120) (2025)
- <sub>`ear-223`, checked by an AI acting as a specialist</sub>

**Leave or reimplant a parathyroid gland that looks dark during thyroid surgery?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Leave in place and recheck / Nick the capsule to relieve pressure / Confirm by frozen section and reimplant in muscle
- *It depends on:* blood supply on dye or cut test, number of glands seen working, cancer near the gland, gland removed by accident, planned central node removal
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAES: thyroid surgery
- <sub>`ear-224`, checked by an AI acting as a specialist</sub>

**Remove a goiter behind the breastbone through the neck, or plan to open the chest?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Neck approach with chest surgeon ready / Planned breastbone split / Video-assisted chest approach / Watch when unfit and symptom-free
- *It depends on:* depth below the aortic arch on CT, front or back of chest, cancer suspected, second operation, windpipe narrowing, link to neck gland
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAES: thyroid surgery
- <sub>`ear-225`, checked by an AI acting as a specialist</sub>

**Stop after the first side when the voice nerve signal is lost during thyroid removal?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and return after the cord recovers / Go on when the signal returns / Go on for urgent cancer with airway plan
- *It depends on:* signal checked on vagus nerve, signal back after 20 minutes, benign disease or cancer, airway pressing now, other cord working before surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAES: thyroid surgery; AAO-HNS: voice outcomes after thyroid surgery
- <sub>`ear-226`, checked by an AI acting as a specialist</sub>

**Send a patient home the same day after thyroid surgery, or keep overnight?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home after hours of observation / Overnight stay / Longer stay for low calcium or airway worry
- *It depends on:* half or whole gland removed, blood thinner use, calcium and parathyroid hormone after surgery, distance from hospital, adult at home, hard dissection or drain
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATA: ambulatory thyroid surgery
- *Documents:* [The American Thyroid Association Multidisciplinary Consensus Statement on Ambulatory Thyroid…](https://doi.org/10.1177/10507256261442596) (2026)
- <sub>`ear-227`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Tinnitus</b> (5)</summary>

**Arrange same-day mental health care for a person distressed by tinnitus?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency mental health review now / Safety plan and therapy referral within days / Tinnitus education and routine follow-up
- *It depends on:* suicidal thoughts or plan, access to means, nights without sleep, depression or past attempts, sudden onset or worsening, support at home
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO-HNS: tinnitus
- *Documents:* [Clinical Practice Guideline: Tinnitus Update](https://doi.org/10.1002/ohn.70417) (2026)
- <sub>`ear-228`, checked by an AI acting as a specialist</sub>

**Order an MRI for steady ringing in only one ear?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI of inner ear canals / Hearing test alone with set repeat / Brainstem response test when MRI is unsafe
- *It depends on:* hearing difference between ears, nerve or balance signs, months present, pulsing sound, MRI-unsafe implant, earlier scan
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: tinnitus; ACR: tinnitus
- *Documents:* [Clinical Practice Guideline: Tinnitus Update](https://doi.org/10.1002/ohn.70417) (2026); [ACR Appropriateness Criteria® Tinnitus: 2023 Update](https://doi.org/10.1016/j.jacr.2023.08.017) (2023); [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guidelines Update for…](https://doi.org/10.1227/neu.0000000000003426) (2026)
- <sub>`ear-229`, checked by an AI acting as a specialist</sub>

**Which scan for tinnitus that pulses with the heartbeat?**

- *When:* Choose tests · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* CT angiography of head and neck / MRI with artery and vein imaging / Temporal bone CT for a mass behind the eardrum / Catheter angiography for a suspected fistula
- *It depends on:* sound stops with neck pressure, mass seen behind the eardrum, headache or vision change with obesity, bruit heard by the examiner, one-sided, hearing test result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: tinnitus; AAO-HNS: tinnitus
- *Documents:* [ACR Appropriateness Criteria® Tinnitus: 2023 Update](https://doi.org/10.1016/j.jacr.2023.08.017) (2023); [Clinical Practice Guideline: Tinnitus Update](https://doi.org/10.1002/ohn.70417) (2026)
- <sub>`ear-230`, checked by an AI acting as a specialist</sub>

**Which treatment for tinnitus that has been bothersome for 6 months or more?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cognitive behavioral therapy / Hearing aids or sound enrichment / Bimodal neuromodulation device / Implant evaluation for severe hearing loss
- *It depends on:* hearing loss, distress or self-harm risk, sleep, pulsing or one-sided sound, jaw or neck trigger, past treatments
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: tinnitus
- *Documents:* [Clinical Practice Guideline: Tinnitus Update](https://doi.org/10.1002/ohn.70417) (2026)
- <sub>`ear-049`, checked by an AI acting as a specialist</sub>

**Stop a sedative, antidepressant or supplement being taken only for tinnitus?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop a supplement now / Slow taper with behavioral therapy / Continue for a separate proven condition
- *It depends on:* benefit the patient notices, length of use, withdrawal risk, separate anxiety, depression or sleep disorder, age and falls, other sedating drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: tinnitus
- *Documents:* [Clinical Practice Guideline: Tinnitus Update](https://doi.org/10.1002/ohn.70417) (2026)
- <sub>`ear-231`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Tonsil disease</b> (10)</summary>

**Return to surgery or observe a patient who bleeds days after tonsillectomy?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Operating room now / Admit and observe / Tranexamic acid and local control as a bridge / Transfer to a hospital with a surgeon
- *It depends on:* active bleeding or clot, blood volume lost, days since surgery, child's size, low blood pressure, bleeding disorder
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-050`, checked by an AI acting as a specialist</sub>

**Order clotting tests before a child's tonsil removal?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No tests when the history is clear / Clotting and von Willebrand tests / Blood specialist review first
- *It depends on:* easy bruising or long bleeds, bleeding after teeth or circumcision, family bleeding history, heavy periods, medicines, planned opioid-free pain drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Society of Pediatric Hematology/Oncology: Choosing Wisely
- <sub>`ear-232`, checked by an AI acting as a specialist</sub>

**Choose partial or full tonsil removal for a child?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Partial removal / Full removal / Partial removal plus adenoids / Full removal plus adenoids
- *It depends on:* sleep apnea or infections as the reason, age, obesity or Down syndrome, bleeding risk, family view on regrowth
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-233`, checked by an AI acting as a specialist</sub>

**Drain a suspected peritonsillar abscess, or treat with antibiotics and recheck?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Needle aspiration / Incision and drainage / Antibiotics with recheck in 24 hours / CT for deeper spread
- *It depends on:* jaw stiffness, muffled voice, uvula shift, ultrasound or CT finding, airway distress, age and cooperation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Also faced in:* [Emergency medicine](emergency-medicine.md)
- <sub>`ear-052`, checked by an AI acting as a specialist</sub>

**Give a steroid, or secure the airway, when mono makes the tonsils block breathing?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid in a monitored bed / Nose airway plus steroid / Intubation in the operating room / Fluids and close watch without a steroid
- *It depends on:* noisy breathing at rest, oxygen level, drooling, able to lie flat, abscess on exam or CT, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-234`, checked by an AI acting as a specialist</sub>

**Offer tonsil removal to an adult with repeated tonsillitis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch and treat each attack / Tonsil removal / Record attacks for 6 months then decide
- *It depends on:* documented attacks a year, days off work, strep test results, past abscess, bleeding risk drugs, fitness for two weeks of recovery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-235`, checked by an AI acting as a specialist</sub>

**Offer tonsillectomy to a child with repeated throat infections, or watch?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watchful waiting / Tonsillectomy / Reassess after further documented episodes
- *It depends on:* documented episodes per year, fever and strep results, years affected, antibiotic allergies, prior neck abscess, bleeding disorder
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAO-HNS: tonsillectomy in children
- *Documents:* [Clinical Practice Guideline: Tonsillectomy in Children (Update)](https://doi.org/10.1177/0194599818801757) (2019)
- <sub>`ear-051`, checked by an AI acting as a specialist</sub>

**Remove one enlarged tonsil to look for cancer, or watch it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Recheck in 4 to 6 weeks / Tonsil removal for full biopsy / Office biopsy of a visible lesion / Neck scan first
- *It depends on:* adult or child, ulcer or firm feel, neck lump, growth over weeks, night sweats or weight loss, smoking or weak immunity
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-236`, checked by an AI acting as a specialist</sub>

**Remove the tonsils after a peritonsillar abscess: now, later or not at all?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No tonsil removal / Planned removal weeks later / Removal in the same admission
- *It depends on:* number of past abscesses, repeated tonsillitis, failed drainage, age, snoring or sleep apnea, bleeding disorder
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: tonsillectomy in children
- *Documents:* [Clinical Practice Guideline: Tonsillectomy in Children (Update)](https://doi.org/10.1177/0194599818801757) (2019)
- <sub>`ear-237`, checked by an AI acting as a specialist</sub>

**Which pain plan after tonsillectomy for a child?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Acetaminophen plus ibuprofen / Acetaminophen alone / Add short rescue opioid with safety teaching
- *It depends on:* age under 12, sleep apnea, obesity, kidney disease, bleeding history, swallowing fluids
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: opioid prescribing after common operations; FDA: codeine and tramadol labels
- *Documents:* [Clinical Practice Guideline: Tonsillectomy in Children (Update)](https://doi.org/10.1177/0194599818801757) (2019)
- <sub>`ear-053`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Tracheostomy</b> (7)</summary>

**Fit a speaking valve on a tracheostomy now, or later?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Valve trial with cuff down / Smaller tube first / Scope the upper airway first / Other speech aid for now
- *It depends on:* cuff can be fully deflated, air passes above the tube, secretions, alertness, ventilator settings, vocal fold movement
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: tracheostomy care
- *Documents:* [Clinical consensus statement: tracheostomy care](https://doi.org/10.1177/0194599812460376) (2013)
- <sub>`ear-238`, checked by an AI acting as a specialist</sub>

**Place a tracheostomy for a blocked airway in incurable throat cancer, or focus on comfort?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Tracheostomy / Tumor debulking or radiation / Comfort care with symptom drugs / Time-limited trial
- *It depends on:* patient's stated wishes, expected survival, breathing distress, remaining treatment options, care available at home, capacity
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASCO: palliative care
- <sub>`ear-054`, checked by an AI acting as a specialist</sub>

**Change the first tracheostomy tube at the bedside today, or wait?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Change at the bedside with a backup plan / Wait for the tract to mature / Change in the operating room or over a scope
- *It depends on:* days since placement, surgical or puncture opening, ventilator pressures, neck size, bleeding risk, child with stay stitches
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO-HNS: tracheostomy care
- *Documents:* [Clinical consensus statement: tracheostomy care](https://doi.org/10.1177/0194599812460376) (2013)
- <sub>`ear-239`, checked by an AI acting as a specialist</sub>

**Put back a tracheostomy tube that fell out, or intubate through the mouth?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Oxygen to face and neck then oral intubation / Replace the tube over a guide or scope / Smaller tube through the stoma
- *It depends on:* days since placement, oxygen level, larynx still present and passable, stay stitches or puncture technique, child, neck size
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO-HNS: tracheostomy care
- *Documents:* [Clinical consensus statement: tracheostomy care](https://doi.org/10.1177/0194599812460376) (2013)
- *Also faced in:* [Emergency medicine](emergency-medicine.md)
- <sub>`ear-240`, checked by an AI acting as a specialist</sub>

**Go to the operating room for a small bleed from a tracheostomy, or observe?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bedside scope now / Operating room with vascular or chest surgeon / Inflate cuff and transfer / Local wound care
- *It depends on:* days since placement, bleed volume, pulsing tube, low tube position, cuff pressure, blood thinner use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO-HNS: tracheostomy care
- *Documents:* [Clinical consensus statement: tracheostomy care](https://doi.org/10.1177/0194599812460376) (2013)
- <sub>`ear-055`, checked by an AI acting as a specialist</sub>

**Remove the tracheostomy tube now, or wait?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove tube / Downsize or cap first / Airway endoscopy first / Keep tube
- *It depends on:* reason for tube resolved, cough strength, secretions, capping tolerance, vocal fold movement on scope, need for ventilator
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO-HNS: tracheostomy care; ATS: care of the child with a chronic tracheostomy
- *Documents:* [Clinical consensus statement: tracheostomy care](https://doi.org/10.1177/0194599812460376) (2013); [International Pediatric Otolaryngology Group (IPOG) management recommendations: Pediatric…](https://doi.org/10.1016/j.ijporl.2020.110565) (2021)
- <sub>`ear-056`, checked by an AI acting as a specialist</sub>

**Send a child home with a new tracheostomy, or wait until more support is ready?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Home with nursing and equipment / Stay for more training / Step-down or rehabilitation hospital
- *It depends on:* two trained caregivers, night nursing in place, spare tubes and suction and monitor, ventilator need, stable tube changes, distance to hospital
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS: care of the child with a chronic tracheostomy; AAO-HNS: tracheostomy care
- *Documents:* [Clinical consensus statement: tracheostomy care](https://doi.org/10.1177/0194599812460376) (2013)
- <sub>`ear-241`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Tracheostomy ward care</b> (5)</summary>

**Who gets the next bed on the tracheostomy-trained ward?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* This patient now / Stay in step-down / Regular ward with trained nurse support
- *It depends on:* age of the tracheostomy, blocked upper airway, suction needs, ability to call for help, staff skill elsewhere
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO-HNS: tracheostomy care; Global Tracheostomy Collaborative: ward safety
- <sub>`ear-285`, draft</sub>

**Suction this tracheostomy now, or leave it and check again?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Suction now / Encourage cough and recheck / Clean the inner tube first / Call for help
- *It depends on:* sounds and visible mucus, oxygen level, breathing effort, cough strength, last suction
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AARC: artificial airway suctioning; AAO-HNS: tracheostomy care
- <sub>`ear-286`, draft</sub>

**Which humidity for a neck breather: heated mist, a filter cap or a cloth cover?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Heated humidity / Filter cap / Cloth cover with saline drops / Mix by day and night
- *It depends on:* mucus thickness, oxygen need, blocked tubes before, moving around, days since surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AARC: humidification; AAO-HNS: tracheostomy care
- <sub>`ear-287`, draft</sub>

**Let the tracheostomy cuff down today, or keep it inflated?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Keep it up / Deflate for supervised periods / Leave it down and watch
- *It depends on:* ventilator need, saliva leaking past, cough strength, alertness, bleeding, air passing around the tube
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: tracheostomy care; ASHA: tracheostomy and swallowing
- <sub>`ear-288`, draft</sub>

**Which interval for cleaning the inner tube in this patient today?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Each shift / More often with set checks / Swap to a spare each time
- *It depends on:* mucus amount and thickness, dried blood, humidity in use, past blockage, tube size
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: tracheostomy care
- <sub>`ear-289`, draft</sub>

</details>

<details>
<summary><b>Vertigo</b> (9)</summary>

**Explore the ear now for a suspected inner ear fluid leak after injury, diving or straining?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bed rest with head raised and frequent hearing tests / Ear exploration and patch now / Temporal bone CT first / Steroid with close review
- *It depends on:* event and hours since, hearing falling on repeat tests, vertigo with pressure or straining, air in the inner ear on CT, past stapes surgery, only hearing ear
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-242`, checked by an AI acting as a specialist</sub>

**Is repeated spinning with ear symptoms Meniere disease, vestibular migraine or another cause?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Start a Meniere plan / Start a migraine prevention trial / Hearing test during the next attack plus MRI / Urgent stroke review
- *It depends on:* attack length, low-tone hearing loss recorded near an attack, ringing or fullness in one ear, migraine features, attacks set off by position, nerve signs or stroke risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO-HNS: Meniere's disease
- *Documents:* [Clinical Practice Guideline: Ménière's Disease](https://doi.org/10.1177/0194599820909438) (2020)
- <sub>`ear-271`, draft</sub>

**Give a steroid course for new vestibular neuritis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Short steroid course within 3 days / Early balance exercises without steroid / Vomiting and vertigo drugs for a few days only
- *It depends on:* hours since onset, stroke excluded by trained exam or MRI, ability to walk, diabetes, infection or stomach ulcer, hearing loss
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SAEM: acute dizziness and vertigo in the emergency department
- *Documents:* [Guidelines for reasonable and appropriate care in the emergency department 3 (GRACE-3): Acute…](https://doi.org/10.1111/acem.14728) (2023)
- <sub>`ear-243`, checked by an AI acting as a specialist</sub>

**Offer canal plugging surgery for proven positional vertigo that maneuvers never control?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* More maneuvers with a home program / Canal plugging surgery / Vestibular therapy and watch
- *It depends on:* same canal shown on repeat tests, number of maneuvers, normal brain MRI, hearing in each ear, injury or falls, effect on work
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-244`, checked by an AI acting as a specialist</sub>

**Operate for a symptomatic opening over the superior balance canal, or manage without surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Avoid triggers and watch / Canal plugging or resurfacing / Ear tube for pressure-triggered symptoms / Treat overlapping migraine first
- *It depends on:* canal gap on thin-slice CT, evoked muscle potential result, sound- or pressure-triggered vertigo, hearing own voice or eye movements, other ear affected, only hearing ear
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ear-245`, checked by an AI acting as a specialist</sub>

**Step up treatment for Meniere disease when attacks continue despite diet and tablets?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid ear injection / Gentamicin ear injection / Sac surgery / Labyrinth or nerve surgery
- *It depends on:* attack frequency, usable hearing, both ears affected, drop attacks, migraine overlap, balance in other ear
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO-HNS: Meniere's disease
- *Documents:* [Clinical Practice Guideline: Ménière's Disease](https://doi.org/10.1177/0194599820909438) (2020); [Intratympanic methylprednisolone versus gentamicin in patients with unilateral Ménière's…](https://doi.org/10.1016/s0140-6736%2816%2931461-1) (2016)
- <sub>`ear-058`, checked by an AI acting as a specialist</sub>

**Treat brief positional vertigo with a repositioning maneuver now, or test further?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repositioning maneuver now / Watch with review within a month / Vestibular therapy / Brain imaging for atypical signs
- *It depends on:* positional test result, which canal, neck or spine limits, atypical nystagmus, falls risk, hearing or nerve signs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: benign paroxysmal positional vertigo; SAEM: acute dizziness and vertigo in the emergency department
- *Documents:* [Clinical Practice Guideline: Benign Paroxysmal Positional Vertigo (Update)](https://doi.org/10.1177/0194599816689667) (2017); [Guidelines for reasonable and appropriate care in the emergency department 3 (GRACE-3): Acute…](https://doi.org/10.1111/acem.14728) (2023)
- <sub>`ear-057`, checked by an AI acting as a specialist</sub>

**Which treatment for Meniere disease in the only hearing ear or in both ears?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Diet and tablets with attack-only relief drugs / Steroid ear injections / Sac surgery / Migraine prevention trial
- *It depends on:* hearing in each ear, attack frequency and drop attacks, balance function in each ear, migraine features, past gentamicin, implant candidacy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO-HNS: Meniere's disease
- *Documents:* [Clinical Practice Guideline: Ménière's Disease](https://doi.org/10.1177/0194599820909438) (2020)
- <sub>`ear-246`, checked by an AI acting as a specialist</sub>

**Which next step when positional vertigo persists after repeated maneuvers?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat the same maneuver / Different maneuver for side or top canal / Brain MRI / Balance tests plus vestibular therapy
- *It depends on:* eye movement direction on repeat test, canal treated so far, pure downward or non-tiring eye movements, neck limits, hearing change, recent head injury
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: benign paroxysmal positional vertigo
- *Documents:* [Clinical Practice Guideline: Benign Paroxysmal Positional Vertigo (Update)](https://doi.org/10.1177/0194599816689667) (2017)
- <sub>`ear-247`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Vestibular schwannoma</b> (6)</summary>

**Is hearing likely to fade soon enough to treat a small vestibular schwannoma now?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Keep watching with MRI and hearing tests / Radiosurgery now / Hearing-sparing surgery now
- *It depends on:* word score and tone level now, change on yearly tests, tumor growth, tumor reaching the end of the canal, hearing in the other ear, age, patient priorities
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CNS: vestibular schwannoma hearing preservation
- *Documents:* [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guideline on Hearing…](https://doi.org/10.1227/neu.0000000000003551) (2026)
- <sub>`ear-257`, draft</sub>

**Remove a large vestibular schwannoma fully, or leave part and radiate it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Full removal / Planned partial removal then radiosurgery / Partial removal then MRI watch / Drain brain fluid first
- *It depends on:* brainstem pressure, fluid build-up in the brain, tumor stuck to the facial nerve, useful hearing, age and fitness, cystic tumor
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CNS: vestibular schwannoma surgery; ISRS: large vestibular schwannoma
- *Documents:* [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guideline on Surgical…](https://doi.org/10.1227/neu.0000000000003473) (2026); [Large vestibular schwannoma treated using a cranial nerve sparing approach with planned…](https://doi.org/10.1007/s11060-025-04990-6) (2025)
- <sub>`ear-248`, checked by an AI acting as a specialist</sub>

**Try brigatinib when tumors of NF2-related schwannomatosis keep growing?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Brigatinib off label or in a trial / Bevacizumab / Surgery on the threatening tumor / Watch with MRI and hearing tests
- *It depends on:* which tumors grow (meningioma, hearing nerve or other), past bevacizumab, age 12 or over, lung disease and blood pressure, pregnancy plans, trial access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CNS: vestibular schwannoma drug therapy
- *Documents:* [Brigatinib in NF2-Related Schwannomatosis with Progressive Tumors](https://doi.org/10.1056/nejmoa2400985) (2024); [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guidelines on Emerging…](https://doi.org/10.1093/neuros/nyx516) (2018)
- <sub>`ear-249`, checked by an AI acting as a specialist</sub>

**Watch, radiate or remove a newly found vestibular schwannoma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* MRI surveillance / Radiosurgery / Surgery
- *It depends on:* tumor size, growth on repeat MRI, useful hearing, brainstem compression, age, inherited schwannoma syndrome
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CNS: vestibular schwannoma
- *Documents:* [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guideline on Hearing…](https://doi.org/10.1227/neu.0000000000003551) (2026); [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guideline on Surgical…](https://doi.org/10.1227/neu.0000000000003473) (2026); [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guideline on the Role…](https://doi.org/10.1227/neu.0000000000003416) (2026)
- *Also faced in:* [Neurosurgery and spine](neurosurgery-and-spine.md)
- <sub>`ear-059`, checked by an AI acting as a specialist</sub>

**Treat again or wait when a vestibular schwannoma looks bigger after radiosurgery?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat MRI in months / Surgery / Second radiosurgery / Steroid for swelling
- *It depends on:* months since radiation, amount of growth on repeat MRI, brainstem pressure, new facial or face-numbness signs, brain fluid build-up, fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CNS: vestibular schwannoma surgery; CNS: vestibular schwannoma radiosurgery
- *Documents:* [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guideline on Surgical…](https://doi.org/10.1227/neu.0000000000003473) (2026); [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guideline on the Role…](https://doi.org/10.1227/neu.0000000000003416) (2026)
- <sub>`ear-250`, checked by an AI acting as a specialist</sub>

**Which MRI interval for a watched vestibular schwannoma, and when can scans stop?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI at 6 months then yearly / Longer gaps after years without growth / Stop scans in later life
- *It depends on:* years stable, tumor size and place, cystic part, growth so far, age and life expectancy, inherited schwannoma syndrome
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CNS: vestibular schwannoma imaging
- *Documents:* [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guidelines Update for…](https://doi.org/10.1227/neu.0000000000003419) (2026); [British Skull Base Society Consensus on Vestibular Schwannoma Surveillance](https://doi.org/10.1055/s-0044-1792035) (2025)
- <sub>`ear-251`, checked by an AI acting as a specialist</sub>

</details>

## Documents behind this page

161 of 310 decisions name a document. When one of these changes, the decisions that use it need another look.

<details>
<summary>See all 103 documents</summary>

| Document | From | Decisions | How far AI read it |
| :--- | :--- | ---: | :--- |
| [American Cancer Society Head and Neck Cancer Survivorship Care Guideline](https://acsjournals.onlinelibrary.wiley.com/doi/full/10.3322/caac.21343) (2016) | American Cancer Society | 8 | AI saw it only in search results |
| [Clinical Practice Guideline: Nosebleed (Epistaxis)](https://doi.org/10.1177/0194599819890327) (2020) | American Academy of Otolaryngology-Head and Neck Surgery | 7 | AI read the summary |
| [Clinical Practice Guideline: Adult Sinusitis Update](https://doi.org/10.1002/ohn.1344) (2025) | American Academy of Otolaryngology-Head and Neck Surgery | 6 | AI read the summary |
| [Clinical Practice Guideline: Sudden Hearing Loss (Update)](https://doi.org/10.1177/0194599819859885) (2019) | AAO-HNS | 6 | AI read the summary |
| [Clinical Practice Guideline: Tonsillectomy in Children (Update)](https://doi.org/10.1177/0194599818801757) (2019) | American Academy of Otolaryngology-Head and Neck Surgery | 6 | AI read the summary |
| [Clinical consensus statement: tracheostomy care](https://doi.org/10.1177/0194599812460376) (2013) | American Academy of Otolaryngology-Head and Neck Surgery | 6 | AI read the summary |
| [2025 American Thyroid Association Management Guidelines for Adult Patients with Differentiated Thyroid Cancer](https://doi.org/10.1177/10507256251363120) (2025) | ATA | 5 | AI read the summary |
| [Clinical Practice Guideline: Hoarseness (Dysphonia) (Update)](https://doi.org/10.1177/0194599817751030) (2018) | American Academy of Otolaryngology-Head and Neck Surgery | 5 | AI read the summary |
| [Clinical Practice Guideline: Tinnitus Update](https://doi.org/10.1002/ohn.70417) (2026) | AAO-HNS | 5 | AI read the summary |
| [Clinical Practice Guideline: Tympanostomy Tubes in Children (Update)](https://doi.org/10.1177/01945998211065662) (2022) | AAO-HNS | 5 | AI read the summary |
| [Clinical Practice Guideline: Age-Related Hearing Loss](https://doi.org/10.1002/ohn.750) (2024) | AAO-HNS | 4 | AI read the summary |
| [Clinical Practice Guideline: Surgical Management of Chronic Rhinosinusitis](https://doi.org/10.1002/ohn.1287) (2025) | American Academy of Otolaryngology-Head and Neck Surgery | 4 | AI read the summary |
| [Clinical practice guideline: Bell's palsy](https://doi.org/10.1177/0194599813505967) (2013) | AAO-HNS | 4 | AI read the summary |
| [Clinical practice guideline: acute otitis externa](https://doi.org/10.1177/0194599813517083) (2014) | AAO-HNS | 4 | AI read the summary |
| [Management of the Neck in Squamous Cell Carcinoma of the Oral Cavity and Oropharynx: ASCO Clinical Practice Guideline](https://doi.org/10.1200/jco.18.01921) (2019) | ASCO | 4 | AI read the summary |
| [ACR Appropriateness Criteria® Neck Mass-Adenopathy](https://doi.org/10.1016/j.jacr.2019.02.025) (2019) | ACR | 3 | AI read the summary |
| [American Cochlear Implant Alliance Task Force Guidelines for Determining Cochlear Implant Candidacy in Children](https://doi.org/10.1097/aud.0000000000001087) (2022) | American Cochlear Implant Alliance | 3 | AI read the summary |
| [Clinical Practice Guideline: Ménière's Disease](https://doi.org/10.1177/0194599820909438) (2020) | AAO-HNS | 3 | AI read the summary |
| [Clinical Practice Guideline: Otitis Media with Effusion (Update)](https://doi.org/10.1177/0194599815623467) (2016) | AAO-HNS | 3 | AI read the summary |
| [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guideline on Surgical Resection for the Treatment of Patients With Vestibular Schwannomas: Update](https://doi.org/10.1227/neu.0000000000003473) (2026) | CNS | 3 | AI read the summary |
| [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guidelines Update for the Role of Audiologic Screening in the Diagnosis and Management of Patients With Vestibular Schwannomas](https://doi.org/10.1227/neu.0000000000003426) (2026) | CNS | 3 | AI read the summary |
| [Diagnosis and Management of Squamous Cell Carcinoma of Unknown Primary in the Head and Neck: ASCO Guideline](https://doi.org/10.1200/jco.20.00275) (2020) | ASCO | 3 | AI read the summary |
| [Inspire Upper Airway Stimulation System, PMA supplement P130008/S090 summary](https://www.accessdata.fda.gov/cdrh_docs/pdf13/P130008S090B.pdf) | FDA | 3 | AI saw it only in search results |
| [Management of Salivary Gland Malignancy: ASCO Guideline](https://doi.org/10.1200/jco.21.00449) (2021) | ASCO | 3 | AI read the summary |
| [Neck Mass in Adults: Guideline for Evaluation Provides Framework for Timely Diagnosis (press release and fact sheet)](https://www.entnet.org/resource/aao-hnsf-updated-cpg-neck-mass-press-release-fact-sheet/) (2017) | AAO-HNS | 3 | AI saw it only in search results |
| [Premarket approval letter P960058/S167, HiResolution Bionic Ear System](https://www.accessdata.fda.gov/cdrh_docs/pdf/P960058S167A.pdf) (2026) | FDA | 3 | AI saw it only in search results |
| [Radiation Therapy for HPV-Positive Oropharyngeal Squamous Cell Carcinoma: An ASTRO Clinical Practice Guideline](https://www.astro.org/provider-resources/guidelines/clinical-practice-guidelines) (2024) | ASTRO | 3 | AI saw it only in search results |
| [The Joint Task Force on Practice Parameters GRADE guidelines for the medical management of chronic rhinosinusitis with nasal polyposis](https://doi.org/10.1016/j.jaci.2022.10.026) (2023) | Allergy-Immunology Joint Task Force on Practice Parameters | 3 | AI read the summary |
| [Use of Larynx-Preservation Strategies in the Treatment of Laryngeal Cancer: American Society of Clinical Oncology Clinical Practice Guideline Update](https://doi.org/10.1200/jco.2017.75.7385) (2018) | ASCO | 3 | AI read the summary |
| [A Consensus Statement on the Administration of Systemic Bevacizumab in Patients with Recurrent Respiratory Papillomatosis](https://doi.org/10.1002/lary.31670) (2024) | RRP Foundation bevacizumab working group | 2 | AI read the summary |
| [ACR Appropriateness Criteria® Hearing Loss and/or Vertigo](https://doi.org/10.1016/j.jacr.2018.09.020) (2018) | ACR | 2 | AI read the summary |
| [ACR Appropriateness Criteria® Tinnitus: 2023 Update](https://doi.org/10.1016/j.jacr.2023.08.017) (2023) | ACR | 2 | AI read the summary |
| [American Cochlear Implant Alliance Task Force: Recommendations for Determining Cochlear Implant Candidacy in Adults](https://doi.org/10.1002/lary.30879) (2024) | American Cochlear Implant Alliance | 2 | AI read the summary |
| [Clinical Practice Guideline: Benign Paroxysmal Positional Vertigo (Update)](https://doi.org/10.1177/0194599816689667) (2017) | AAO-HNS | 2 | AI read the summary |
| [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guideline on Hearing Preservation Outcomes in Patients With Sporadic Vestibular Schwannoma: Update](https://doi.org/10.1227/neu.0000000000003551) (2026) | CNS | 2 | AI read the summary |
| [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guideline on the Role of Radiosurgery (Stereotactic Radiosurgery) and Radiation Therapy in the Management of Patients With Vestibular Schwannomas: Updates](https://doi.org/10.1227/neu.0000000000003416) (2026) | CNS | 2 | AI read the summary |
| [ESR Essentials: imaging of middle ear cholesteatoma-practice recommendations by the European Society of Head and Neck Radiology](https://doi.org/10.1007/s00330-024-11021-x) (2025) | European Society of Head and Neck Radiology | 2 | AI read the summary |
| [FDA Approves First-Ever Gene Therapy for Treatment of Genetic Hearing Loss](https://fda.gov/news-events/press-announcements/fda-approves-first-ever-gene-therapy-treatment-genetic-hearing-loss-under-national-priority-voucher) | FDA | 2 | AI saw it only in search results |
| [FDA Approves Perioperative Pembrolizumab for Resectable, Locally Advanced HNSCC](https://www.onclive.com/view/fda-approves-perioperative-pembrolizumab-for-resectable-locally-advanced-hnscc) (2025) | OncLive news | 2 | AI saw it only in search results |
| [Genio System 2.1 premarket approval P240024](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P240024) (2025) | FDA | 2 | AI saw it only in search results |
| [Guidelines for reasonable and appropriate care in the emergency department 3 (GRACE-3): Acute dizziness and vertigo in the emergency department](https://doi.org/10.1111/acem.14728) (2023) | SAEM | 2 | AI read the summary |
| [International Consensus Statement: Spontaneous Cerebrospinal Fluid Rhinorrhea](https://doi.org/10.1002/alr.22704) (2021) | International consensus group | 2 | AI read the summary |
| [International Surgical Sleep Society Position Statement: Hypoglossal Nerve Stimulation for Obstructive Sleep Apnea in Adults](https://doi.org/10.1002/ohn.70517) (2026) | International Surgical Sleep Society | 2 | AI read the summary |
| [International pediatric otolaryngology group (IPOG) consensus on approach to aspiration](https://doi.org/10.1016/j.ijporl.2023.111810) (2024) | International Pediatric Otolaryngology Group | 2 | AI read the summary |
| [Intratympanic corticosteroids for sudden sensorineural hearing loss](https://doi.org/10.1002/14651858.cd008080.pub2) (2022) | Cochrane | 2 | AI read the summary |
| [Pharyngocutaneous Fistula After Total Laryngectomy: IFOS Consensus on Prevention, Diagnosis, and Management](https://doi.org/10.1002/hed.70436) (2026) | IFOS | 2 | AI read the summary |
| [Premarket approval P000025/S134, MED-EL Cochlear Implant System](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfPMA/pma.cfm?id=P000025S134) (2025) | FDA | 2 | AI saw it only in search results |
| [Prevention and Management of Osteoradionecrosis in Patients With Head and Neck Cancer Treated With Radiation Therapy: ISOO-MASCC-ASCO Guideline](https://doi.org/10.1200/jco.23.02750) (2024) | ISOO-MASCC-ASCO | 2 | AI read the summary |
| [Second International Guidelines for the Diagnosis and Management of Hereditary Hemorrhagic Telangiectasia](https://doi.org/10.7326/m20-1443) (2020) | International HHT Guidelines panel | 2 | AI read the summary |
| [Vestibular Rehabilitation for Peripheral Vestibular Hypofunction: An Updated Clinical Practice Guideline From the Academy of Neurologic Physical Therapy of the American Physical Therapy Association](https://doi.org/10.1097/npt.0000000000000382) (2022) | APTA | 2 | AI read the summary |
| [aura6000 system premarket approval P250013](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P250013) (2026) | FDA | 2 | AI saw it only in search results |
| [2022 American Society of Anesthesiologists Practice Guidelines for Management of the Difficult Airway](https://doi.org/10.1097/aln.0000000000004002) (2022) | ASA | 1 | AI read the summary |
| [A Clinical Consensus Statement on Pulmonary Recurrent Respiratory Papillomatosis](https://doi.org/10.1002/lary.32463) (2025) | National expert group with RRP Foundation | 1 | AI read the summary |
| [A pre-operative prognostic score for the selection of patients for salvage surgery after recurrent head and neck squamous cell carcinomas](https://doi.org/10.1038/s41598-020-79759-0) (2021) | Cohort (Scientific Reports) | 1 | AI read the summary |
| [ACG Clinical Guideline for the Diagnosis and Management of Gastroesophageal Reflux Disease](https://doi.org/10.14309/ajg.0000000000001538) (2022) | ACG | 1 | AI opened the full text |
| [ACR Appropriateness Criteria® Cranial Neuropathy: 2022 Update](https://doi.org/10.1016/j.jacr.2022.09.021) (2022) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Ingested or Aspirated Foreign Body-Child](https://doi.org/10.1016/j.jacr.2025.12.013) (2026) | ACR | 1 | AI read the summary |
| [American Cochlear Implant Alliance Task Force Guidelines for Clinical Assessment and Management of Adult Cochlear Implantation for Single-Sided Deafness](https://doi.org/10.1097/aud.0000000000001260) (2022) | American Cochlear Implant Alliance | 1 | AI read the summary |
| [American Cochlear Implant Alliance Task Force Guidelines for Clinical Assessment and Management of Cochlear Implantation in Children With Single-Sided Deafness](https://doi.org/10.1097/aud.0000000000001204) (2022) | American Cochlear Implant Alliance | 1 | AI read the summary |
| [Ask the Experts: An International Consensus on Managing Post-Infectious Olfactory Dysfunction Including COVID-19](https://doi.org/10.1007/s40136-022-00435-0) (2022) | International expert panel | 1 | AI read the summary |
| [Audiological ototoxicity monitoring guidelines: a review of current evidence and appraisal of quality using the AGREE II tool](https://doi.org/10.1080/14992027.2023.2278018) (2024) | Review of ASHA and AAA guidelines | 1 | AI read the summary |
| [Battery Ingestion Triage and Treatment Guideline](https://www.poison.org:443/battery/guideline) (2018) | National Capital Poison Center | 1 | AI saw it only in search results |
| [Brigatinib in NF2-Related Schwannomatosis with Progressive Tumors](https://doi.org/10.1056/nejmoa2400985) (2024) | Trial (N Engl J Med) | 1 | AI read the summary |
| [British Skull Base Society Consensus on Vestibular Schwannoma Surveillance](https://doi.org/10.1055/s-0044-1792035) (2025) | British Skull Base Society | 1 | AI read the summary |
| [Canadian Airway Focus Group updated consensus-based recommendations for management of the difficult airway: part 2. Planning and implementing safe management of the patient with an anticipated difficult airway](https://doi.org/10.1007/s12630-021-02008-z) (2021) | Canadian Airway Focus Group | 1 | AI opened the full text |
| [Care of the Infant With Congenital Cytomegalovirus Infection: Clinical Report](https://doi.org/10.1542/peds.2026-078595) (2026) | AAP | 1 | AI read the summary |
| [Clinical Consensus Statement: Balloon Dilation of the Eustachian Tube](https://doi.org/10.1177/0194599819848423) (2019) | AAO-HNS | 1 | AI read the summary |
| [Clinical Practice Guideline (Update): Earwax (Cerumen Impaction)](https://doi.org/10.1177/0194599816671491) (2017) | AAO-HNS | 1 | AI read the summary |
| [Clinical Practice Guideline for the Management of Infantile Hemangiomas](https://doi.org/10.1542/peds.2018-3475) (2019) | AAP | 1 | AI read the summary |
| [Clinical consensus statement: Diagnosis and management of nasal valve compromise](https://doi.org/10.1016/j.otohns.2010.04.019) (2010) | American Academy of Otolaryngology-Head and Neck Surgery | 1 | AI read the summary |
| [Clinical consensus statement: pediatric chronic rhinosinusitis](https://doi.org/10.1177/0194599814549302) (2014) | American Academy of Otolaryngology-Head and Neck Surgery | 1 | AI read the summary |
| [Clinical practice guideline for the diagnosis and management of acute bacterial sinusitis in children aged 1 to 18 years](https://doi.org/10.1542/peds.2013-1071) (2013) | AAP | 1 | AI read the summary |
| [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guidelines Update for the Role of Imaging in the Management of Patients With Vestibular Schwannomas](https://doi.org/10.1227/neu.0000000000003419) (2026) | CNS | 1 | AI read the summary |
| [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guidelines on Emerging Therapies for the Treatment of Patients With Vestibular Schwannomas](https://doi.org/10.1093/neuros/nyx516) (2018) | CNS | 1 | AI read the summary |
| [Consensus on Sclerotherapy for Patients With Hereditary Hemorrhagic Telangiectasia-Related Epistaxis](https://doi.org/10.1001/jamaoto.2025.2296) (2025) | US, Italian and Spanish expert panel | 1 | AI read the summary |
| [Development and Validation of Nomograms for Predicting Delayed Postoperative Radiotherapy Initiation in Head and Neck Squamous Cell Carcinoma](https://doi.org/10.1001/jamaoto.2020.0222) (2020) | Cohort (JAMA Otolaryngol Head Neck Surg) | 1 | AI read the summary |
| [Efficacy of Prednisolone for Bell Palsy in Children: A Randomized, Double-Blind, Placebo-Controlled, Multicenter Trial](https://doi.org/10.1212/wnl.0000000000201164) (2022) | Randomized trial (Neurology) | 1 | AI read the summary |
| [Evidence-based guideline update: steroids and antivirals for Bell palsy: report of the Guideline Development Subcommittee of the American Academy of Neurology](https://doi.org/10.1212/wnl.0b013e318275978c) (2012) | AAN | 1 | AI read the summary |
| [Executive Summary of the 2025 American Thyroid Association Management Guidelines for Adult Patients with Differentiated Thyroid Cancer](https://doi.org/10.1177/10507256251390877) (2025) | ATA | 1 | AI read the summary |
| [FDA Approves Tezspire for Chronic Rhinosinusitis With Nasal Polyps](https://www.amgen.com/newsroom/press-releases/2025/10/fda-approves-tezspire-for-chronic-rhinosinusitis-with-nasal-polyps) (2025) | Amgen press release on FDA approval | 1 | AI saw it only in search results |
| [FDA grants accelerated approval to amivantamab and hyaluronidase-lpuj for recurrent or metastatic head and neck squamous cell carcinoma](https://www.fda.gov/drugs/cancer-approvals/fda-grants-accelerated-approval-amivantamab-and-hyaluronidase-lpuj-recurrent-or-metastatic-head-and) (2026) | FDA | 1 | AI saw it only in search results |
| [Immunotherapy and Biomarker Testing in Recurrent and Metastatic Head and Neck Cancers: ASCO Guideline](https://doi.org/10.1200/jco.22.02328) (2023) | ASCO | 1 | AI read the summary |
| [International Pediatric Otolaryngology Group (IPOG) consensus recommendations: Diagnosis, pre-operative, operative and post-operative pediatric choanal atresia care](https://doi.org/10.1016/j.ijporl.2019.05.010) (2019) | International Pediatric Otolaryngology Group | 1 | AI read the summary |
| [International Pediatric Otolaryngology Group (IPOG) consensus recommendations: Hearing loss in the pediatric patient](https://doi.org/10.1016/j.ijporl.2016.09.016) (2016) | International Pediatric Otolaryngology Group | 1 | AI read the summary |
| [International Pediatric Otolaryngology Group (IPOG) management recommendations: Pediatric tracheostomy decannulation](https://doi.org/10.1016/j.ijporl.2020.110565) (2021) | International Pediatric Otolaryngology Group | 1 | AI read the summary |
| [International consensus statement on nasal septal perforation](https://doi.org/10.4193/rhin26.027) (2026) | International expert panel | 1 | AI read the summary |
| [Intratympanic methylprednisolone versus gentamicin in patients with unilateral Ménière's disease: a randomised, double-blind, comparative effectiveness trial](https://doi.org/10.1016/s0140-6736%2816%2931461-1) (2016) | Randomized trial (Lancet) | 1 | AI read the summary |
| [Large vestibular schwannoma treated using a cranial nerve sparing approach with planned subtotal microsurgical resection and stereotactic radiosurgery: meta-analysis and International Stereotactic Radiosurgery Society (ISRS) practice guidelines](https://doi.org/10.1007/s11060-025-04990-6) (2025) | ISRS | 1 | AI read the summary |
| [Management of Anxiety and Depression in Adult Survivors of Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco.23.00293) (2023) | ASCO | 1 | AI read the summary |
| [Nonsurgical skin cancer care: new approvals, news report](https://www.hcplive.com/view/nonsurgical-skin-cancer-care-new-approvals-todd-schlesinger-md) (2026) | FDA | 1 | AI saw it only in search results |
| [Optimal Perioperative Care in Major Head and Neck Cancer Surgery With Free Flap Reconstruction: A Consensus Review and Recommendations From the Enhanced Recovery After Surgery Society](https://doi.org/10.1001/jamaoto.2016.2981) (2017) | JAMA Otolaryngol Head Neck Surg | 1 | AI read the summary |
| [Optimizing Necrotizing Otitis Externa Management: The Role of PET-CT in Antibiotic Stewardship](https://doi.org/10.1097/mao.0000000000004777) (2026) | Cohort (Otol Neurotol) | 1 | AI read the summary |
| [Pneumococcal vaccine recommendations: cochlear implants](https://cdc.gov/pneumococcal/hcp/vaccine-recommendations/cochlear-implants.html) | CDC | 1 | AI saw it only in search results |
| [Prospective evaluation of the CASST score to guide elective tracheostomy following oral cancer surgery: challenges and clinical misalignment](https://doi.org/10.1016/j.ijom.2026.04.009) (2026) | Cohort (Int J Oral Maxillofac Surg) | 1 | AI read the summary |
| [Recurrent Respiratory Papillomatosis Foundation Position Statement on the Management of Adults With RRP](https://doi.org/10.1002/lary.70379) (2026) | Recurrent Respiratory Papillomatosis Foundation | 1 | AI read the summary |
| [Rhinitis 2020: A practice parameter update](https://doi.org/10.1016/j.jaci.2020.07.007) (2020) | AAAAI/ACAAI | 1 | AI read the summary |
| [Salivary Gland Hypofunction and/or Xerostomia Induced by Nonsurgical Cancer Therapies: ISOO/MASCC/ASCO Guideline](https://doi.org/10.1200/jco.21.01208) (2021) | ISOO/MASCC/ASCO | 1 | AI read the summary |
| [Surgery as a Last Resort for Persistent Auricular Perichondritis](https://doi.org/10.1177/01455613211038343) (2024) | Article (Ear Nose Throat J) | 1 | AI read the summary |
| [The American Thyroid Association Multidisciplinary Consensus Statement on Ambulatory Thyroid Surgery](https://doi.org/10.1177/10507256261442596) (2026) | ATA | 1 | AI read the summary |
| [The diagnosis and management of acute otitis media](https://doi.org/10.1542/peds.2012-3488) (2013) | AAP | 1 | AI read the summary |
| [Transoral Robotic Surgery in the Multidisciplinary Care of Patients With Oropharyngeal Squamous Cell Carcinoma: ASCO Guideline Clinical Insights](https://doi.org/10.1200/op-25-00249) (2025) | ASCO | 1 | AI saw it only in search results |
| [Treatment of Recurrent and/or Metastatic Nasopharyngeal Carcinoma: CSCO and ASCO Joint Guideline](https://doi.org/10.1200/JCO-26-02650) (2026) | CSCO/ASCO | 1 | AI read the summary |
| [Urgent and emergency tracheostomy in head and neck cancer: practical guide from the Brazilian Society of Surgical Oncology (SBCO)](https://doi.org/10.1016/j.bjorl.2026.101865) (2026) | Brazilian Society of Surgical Oncology | 1 | AI read the summary |

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Biopsy a mouth lesion now or recheck after removing the cause? ([Dental and oral health](dental-and-oral-health.md))
- Give oxygen by neck, face or both when a breathless patient has a neck opening and no history? ([Emergency medicine](emergency-medicine.md))
- Is continuous vertigo from the inner ear or a brainstem stroke? ([Emergency medicine](emergency-medicine.md))
- Open the neck wound at the bedside for swelling after thyroid surgery? ([General surgery and trauma](general-surgery-and-trauma.md))
- Keep a free flap patient in intensive care overnight, or send to a trained ward? ([Plastic surgery and burns](plastic-surgery-and-burns.md))
- Take a free flap back to surgery when its color or signal changes? ([Plastic surgery and burns](plastic-surgery-and-burns.md))
- Which next treatment for a child whose sleep apnea persists after tonsil removal? ([Pulmonology and sleep](pulmonology-and-sleep.md))
