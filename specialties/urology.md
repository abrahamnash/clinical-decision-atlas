# Urology

[← Plastic surgery and burns](plastic-surgery-and-burns.md) · [All specialties](README.md) · [Obstetrics and gynecology →](obstetrics-and-gynecology.md)

[Studies, code and data for this specialty](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/landscape/specialties/urology.md)

**318 decisions across 61 clinical problems.** Open a problem to see its decisions, in order of care.

■ AI acts, a clinician checks samples: 1 · ● AI recommends, the clinician decides: 142 · ▲ AI informs, the clinician decides: 175

AI might help with 301 of these. The other 17 rest on human judgment.

> **Research only. No clinician has reviewed it. Never use it for patient care.** AI wrote it. Each decision says how far it has been checked.

<details>
<summary><b>Acute scrotal pain in adults</b> (2)</summary>

**Explore sudden testis pain in an adult now, or treat it as infection?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Explore now / Ultrasound at once with urology called / Antibiotics with early recheck
- *It depends on:* hours of pain, sudden start, high or sideways testis, blood flow on ultrasound, urine white cells or discharge, nausea
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: sexually transmitted infections, epididymitis; ACR: acute scrotal pain imaging
- *Documents:* [Epididymitis, STI Treatment Guidelines](https://www.cdc.gov/std/treatment-guidelines/epididymitis.htm) (2021)
- <sub>`urolog-074`, checked by an AI acting as a specialist</sub>

**Which antibiotics for sudden epididymis infection, chosen by age and sexual contact?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cover chlamydia and gonorrhea / Cover chlamydia, gonorrhea and gut bacteria / Cover gut bacteria only
- *It depends on:* age, new partner or urethral discharge, insertive anal sex, recent catheter or prostate procedure, urine culture, fluoroquinolone risk or allergy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: sexually transmitted infections, epididymitis; PHAC: epididymitis
- *Documents:* [Epididymitis, STI Treatment Guidelines](https://www.cdc.gov/std/treatment-guidelines/epididymitis.htm) (2021); [STI-associated syndromes guide: Epididymitis](https://www.canada.ca/en/public-health/services/infectious-diseases/sexual-health-sexually-transmitted-infections/canadian-guidelines/sti-associated-syndromes/epididymitis.html)
- <sub>`urolog-075`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Advanced prostate cancer</b> (10)</summary>

**Send a man with prostate cancer and new back pain or leg weakness for emergency spine MRI?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency whole-spine MRI and steroid / Urgent MRI within a day / Clinic review
- *It depends on:* leg weakness, level of numbness, bladder or bowel change, known bone metastases, pain worse lying down, hours since onset
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: low back pain imaging; NCCN: prostate cancer
- *Documents:* [ACR Appropriateness Criteria® Low Back Pain: 2021 Update](https://doi.org/10.1016/j.jacr.2021.08.002) (2021)
- <sub>`urolog-060`, checked by an AI acting as a specialist</sub>

**Order inherited and tumor gene testing for a man with metastatic or high-risk prostate cancer?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Inherited gene panel plus tumor testing / Inherited gene panel only / Blood tumor DNA test when tissue is lacking
- *It depends on:* metastatic or node-positive disease, grade group, family history of related cancers, Ashkenazi ancestry, tumor tissue available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: prostate cancer; CUA: genetic testing in prostate cancer
- *Documents:* [Advanced Prostate Cancer: AUA/SUO Guideline Amendment (2026) Part I: Evaluation and Treatment…](https://doi.org/10.1097/ju.0000000000005220) (2026); [2023 Canadian Urological Association guideline: Genetic testing in prostate cancer](https://doi.org/10.5489/cuaj.8588) (2023); [Germline and Somatic Genomic Testing for Metastatic Prostate Cancer: ASCO Guideline](https://doi.org/10.1200/jco-24-02608) (2025)
- <sub>`urolog-001`, checked by an AI acting as a specialist</sub>

**Order a bone density scan when prostate cancer hormone treatment starts?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Scan now / Use a fracture risk score first / Treat on a past fragility fracture without waiting
- *It depends on:* planned length of treatment, past fracture, steroid use, age, last scan date, bone spread
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* CUA: Androgen deprivation therapy
- *Documents:* [Canadian Urological Association guideline on androgen deprivation therapy: Adverse events and…](https://doi.org/10.5489/cuaj.7355) (2021)
- <sub>`urolog-318`, draft</sub>

**How to relieve bladder blockage from a large advanced prostate cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Catheter and start hormone therapy / Limited resection to open a channel / Radiation to the prostate / Long-term suprapubic catheter
- *It depends on:* retained urine and kidney function, bleeding, hormones already started, spread, anesthesia risk, expected survival
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: prostate cancer
- <sub>`urolog-077`, checked by an AI acting as a specialist</sub>

**Start hormone treatment for a PSA rise after surgery and radiation when scans show no spread?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch PSA and delay treatment / Enzalutamide with or without hormone injections / Intermittent hormone therapy / Prostate-specific PET then focused treatment of visible spots
- *It depends on:* PSA doubling time, PSA level, grade group, years since local treatment, prostate-specific PET result, bone and heart health
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA/SUO: advanced prostate cancer; FDA: enzalutamide label
- *Documents:* [Advanced Prostate Cancer: AUA/SUO Guideline Amendment (2026) Part I: Evaluation and Treatment…](https://doi.org/10.1097/ju.0000000000005220) (2026); [Initial Management of Noncastrate Advanced, Recurrent, or Metastatic Prostate Cancer: ASCO…](https://doi.org/10.1200/jco.20.03256) (2021)
- *Also faced in:* [Oncology](oncology.md)
- <sub>`urolog-078`, checked by an AI acting as a specialist</sub>

**Which fast hormone treatment for untreated prostate cancer threatening the spine or kidneys tonight?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hormone blocker that avoids a testosterone surge / Emergency testis removal / Receptor blocker first then hormone injection
- *It depends on:* leg weakness, creatinine and blocked kidneys, very high PSA with bone spread, tissue proof or not, operating room access, clotting problems
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: prostate cancer; FDA: degarelix label
- <sub>`urolog-076`, checked by an AI acting as a specialist</sub>

**Which treatment next when metastatic prostate cancer grows despite an androgen pathway blocker?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Docetaxel, or cabazitaxel if already given / Lutetium therapy / DNA repair-targeted drug / Radium for painful bone-only spread
- *It depends on:* prior docetaxel, prostate-specific PET uptake, DNA repair gene variant, bone-only or organ spread, blood counts, performance status
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: prostate cancer; FDA: lutetium Lu 177 vipivotide tetraxetan label
- *Documents:* [Advanced Prostate Cancer: AUA/SUO Guideline Amendment (2026) Part II: Evaluation and…](https://doi.org/10.1097/ju.0000000000005219) (2026)
- <sub>`urolog-062`, checked by an AI acting as a specialist</sub>

**Give the hormone injection early, on time or late when the visit date does not fit?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Give it early / Give it on the exact date at another site / Give late and check testosterone
- *It depends on:* days early or late, product and length, testosterone level, symptoms or spine disease, radiation under way, clinic dates
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CUA: Androgen deprivation therapy
- <sub>`urolog-319`, draft</sub>

**Which treatment for bothersome hot flashes from prostate cancer hormone therapy?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cooling and behavior measures / Antidepressant or gabapentin / Progestin / Pause hormone therapy if safe
- *It depends on:* flash frequency and sleep loss, clot history, depression, other drugs, falls or memory problems, planned hormone duration
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CUA: androgen deprivation therapy adverse events
- *Documents:* [Canadian Urological Association guideline on androgen deprivation therapy: Adverse events and…](https://doi.org/10.5489/cuaj.7355) (2021)
- <sub>`urolog-079`, checked by an AI acting as a specialist</sub>

**Stop cancer drugs and hormone injections when a man with resistant prostate cancer nears death?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Stop all cancer drugs and give comfort care / Keep hormone injections only / Continue current drugs with early review
- *It depends on:* expected survival, symptom control, pill burden, hospice enrollment, spine at risk, patient and family wishes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASCO: palliative care for patients with cancer
- <sub>`urolog-080`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Bedwetting</b> (3)</summary>

**Which next step when bedwetting returns after the alarm or desmopressin is stopped?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat the alarm / Restart desmopressin and taper slowly / Alarm plus desmopressin / Add a bladder-relaxing drug
- *It depends on:* which treatment worked before, constipation, new daytime wetting, small bladder volume, snoring, stress at home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CPS: enuresis
- <sub>`urolog-081`, checked by an AI acting as a specialist</sub>

**Which treatment for a child aged 6 or older who still wets the bed most nights?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Advice and reward chart / Bed alarm / Desmopressin / Alarm plus desmopressin
- *It depends on:* daytime wetting or urgency, constipation, snoring, family motivation, wet nights per week, need for quick dryness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CPS: nocturnal enuresis
- <sub>`urolog-063`, checked by an AI acting as a specialist</sub>

**Hold desmopressin in a child with vomiting, fever or a sports day with heavy drinking?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Hold until well and drinking normally / Hold and check sodium today / Skip only tonight after heavy drinking when otherwise well
- *It depends on:* fluid intake, vomiting or diarrhea, headache or drowsiness, tablet or nasal form, kidney function, other drugs that lower sodium
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: desmopressin label
- <sub>`urolog-082`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Bladder exstrophy</b> (1)</summary>

**Close an open bladder in the first days of life, or plan a later closure?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transfer for early closure at an expert center / Protect the bladder and close weeks to months later / Closure with pelvic bone cuts
- *It depends on:* bladder plate size, prematurity, other anomalies, gap between the pelvic bones, experienced team on site, baby stable for anesthesia
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`urolog-278`, draft</sub>

</details>

<details>
<summary><b>Bladder injury</b> (1)</summary>

**Repair a ruptured bladder in surgery, or drain it with a catheter?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Catheter drainage alone / Surgical repair / Repair during pelvic fixation
- *It depends on:* leak inside or outside the abdominal lining on CT, bone fragment in bladder, bladder neck or rectal injury, pelvic fixation planned, clots blocking the catheter, penetrating injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: urotrauma
- *Documents:* [Urotrauma Guideline 2020: AUA Guideline](https://doi.org/10.1097/ju.0000000000001408) (2021)
- <sub>`urolog-064`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Bladder irrigation</b> (2)</summary>

**Speed up, slow or stop bladder irrigation from the color of the urine?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Speed up / Slow step by step / Stop and watch / Flush by hand first
- *It depends on:* color and clots in the tubing, outflow matches inflow, hours since surgery, bladder pain, hemoglobin trend
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`urolog-287`, draft</sub>

**Which step first when irrigation runs in but nothing drains out?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop the inflow and check the tubing / Flush clots out by hand / Change to a larger catheter / Call urology now
- *It depends on:* bladder fullness, kinked tubing, clots seen, catheter size, pulse and blood pressure, recent bladder repair
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`urolog-288`, draft</sub>

</details>

<details>
<summary><b>Bladder scope and office procedures</b> (1)</summary>

**Go ahead with today's office cystoscopy when there is burning and a positive dipstick?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Send a culture and postpone / Go ahead with one antibiotic dose / Go ahead without an antibiotic
- *It depends on:* fever, symptoms new or usual, reason for the scope, stent or catheter in place, weak immunity, past infection after procedures
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SUFU/AUA: Antibiotic prevention for office procedures
- <sub>`urolog-301`, draft</sub>

</details>

<details>
<summary><b>Bladder stone</b> (1)</summary>

**Treat the enlarged prostate at the same time as removing a bladder stone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove the stone and treat the prostate together / Remove the stone and start a prostate drug / Remove the stone only and correct another cause
- *It depends on:* leftover urine volume, prostate size, past retention, stone size and number, nerve disease or foreign body, fitness for anesthesia
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: benign prostatic hyperplasia
- <sub>`urolog-277`, draft</sub>

</details>

<details>
<summary><b>Blood in semen</b> (1)</summary>

**Order tests for blood in the semen, or reassure?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Reassure after exam and urine test / Sexual infection tests / PSA and rectal exam / Prostate MRI or ultrasound for lasting bleeding
- *It depends on:* age, repeated or lasting bleeding, recent prostate biopsy, visible blood in urine, sexual infection risk, blood pressure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: hematospermia imaging
- <sub>`urolog-275`, draft</sub>

</details>

<details>
<summary><b>Catheter after prostate removal</b> (2)</summary>

**Call urology or replace it yourself when the catheter falls out soon after prostate removal?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call urology before any attempt / Watch closely while passing urine freely / Place under a scope or wire by urology
- *It depends on:* days since surgery, able to pass urine, bladder scan volume, belly pain, difficulty at first placement, urologist distance
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`urolog-289`, draft</sub>

**Remove the catheter on the planned day after prostate removal, or X-ray for a leak first?**

- *When:* Monitor · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Remove as planned / Do a dye X-ray first / Leave it another week
- *It depends on:* days since surgery, drain output, tight or repaired bladder neck, past radiation, blood in urine, belly pain
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`urolog-290`, draft</sub>

</details>

<details>
<summary><b>Catheter problems</b> (8)</summary>

**Flush, change or remove a blocked long-term catheter tonight?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Change the catheter / Flush once then change if still blocked / Call urology before removing after recent surgery / Irrigate clots with a larger catheter
- *It depends on:* bladder full on scan, spinal cord injury with high blood pressure, blood clots or crust, fever, recent prostate or bladder surgery, past hard insertions
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CUA: catheter use
- <sub>`urolog-083`, checked by an AI acting as a specialist</sub>

**Replace a fallen-out suprapubic tube at the bedside, or call urology first?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Replace through the healed track now / Urethral catheter and urology in the morning / Scope or image-guided replacement
- *It depends on:* weeks since first placement, hours since it fell out, bladder full on scan, able to use the urethra, past bowel injury, blood thinner use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CUA: catheter use
- <sub>`urolog-084`, checked by an AI acting as a specialist</sub>

**Change the old catheter before taking a urine culture, or sample from it now?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Change it, then sample / Sample from the port now / Remove it and collect a voided sample
- *It depends on:* days the catheter has been in, fever or low blood pressure, difficult past changes, antibiotics about to start, still needed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: Catheter-associated urinary tract infection
- <sub>`urolog-295`, draft</sub>

**Treat a positive urine culture in a patient with a long-term catheter and no symptoms?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No antibiotic / Change the catheter and reculture only if symptoms appear / Treat before a procedure that breaks the lining
- *It depends on:* fever or new confusion, flank or pelvic pain, planned urology procedure, pregnancy, new spasm or sweating after spinal cord injury, catheter age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: asymptomatic bacteriuria; SHEA/IDSA/APIC: catheter-associated urinary tract infection prevention
- *Documents:* [Strategies to prevent catheter-associated urinary tract infections in acute-care hospitals:…](https://doi.org/10.1017/ice.2023.137) (2023); [Clinical Practice Guideline for the Management of Asymptomatic Bacteriuria: 2019 Update by the…](https://doi.org/10.1093/cid/ciy1121) (2019)
- <sub>`urolog-085`, checked by an AI acting as a specialist</sub>

**Does this person qualify for closed catheter kits under Medicare?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Order kits with the records / Order standard catheters and collect proof / Appeal a refusal
- *It depends on:* two proven infections, culture dates and symptoms recorded, nursing facility resident, weak immunity, pregnancy, spinal cord injury
- *AI:* ■ acts. Today: early research
- *Guidance to check:* CMS: Urological supplies coverage
- <sub>`urolog-297`, draft</sub>

**Use single-use, coated or cleaned and reused catheters for self-catheterization?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Single-use uncoated / Single-use coated / Closed no-touch kit / Clean and reuse with teaching
- *It depends on:* infections each year, urethral bleeding or pain, hand function, cost and coverage, clean water, travel or work
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/SUFU: Adult neurogenic bladder
- <sub>`urolog-296`, draft</sub>

**Which fix for urine leaking around a long-term catheter?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Clear blockage and treat constipation / Bladder-relaxing drug / Smaller catheter or balloon / Suprapubic tube or bladder neck closure
- *It depends on:* blocked or kinked tube, constipation, bladder spasm, catheter and balloon size, urethra worn open, bladder stone
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CUA: catheter use
- <sub>`urolog-086`, checked by an AI acting as a specialist</sub>

**Change a long-term catheter on a fixed date, or when it starts to block?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Change on the usual monthly date / Change earlier, just before expected blockage / Change only when problems start
- *It depends on:* days until past blockages, crusting on removed catheters, past infection, catheter material, home nurse visits, autonomic dysreflexia risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Catheter-associated urinary tract infection prevention
- <sub>`urolog-294`, draft</sub>

</details>

<details>
<summary><b>Child daytime wetting</b> (2)</summary>

**Look for a misplaced ureter in a girl who dribbles all day between normal voids?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI of the urinary tract / Careful exam and repeat ultrasound / Treat as habit wetting and recheck / Spine MRI when leg or back signs exist
- *It depends on:* never fully dry since birth, normal voiding pattern, double kidney on ultrasound, small hidden kidney, wetness seen near the vagina, spine signs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`urolog-087`, checked by an AI acting as a specialist</sub>

**Add a bladder drug for a child with urgency and daytime wetting after bladder training?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue timed voiding and bowel treatment / Add an anticholinergic / Add a beta-3 agonist / Nerve stimulation through the skin
- *It depends on:* constipation treated, voiding diary, leftover urine, urine infections, attention disorder, side effects or cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`urolog-088`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Child urinary reflux</b> (4)</summary>

**Order a bladder X-ray after a young child's first urinary infection with fever?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Kidney ultrasound first and bladder X-ray only if abnormal / Wait and image after a second infection with fever / Bladder X-ray or contrast ultrasound now
- *It depends on:* kidney ultrasound result, age, unusual germ, slow response to antibiotics, earlier fevers without a cause, constipation or wetting
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: urinary tract infection in young children
- *Documents:* [Clinical Practice Guideline for the Diagnosis and Treatment of Urinary Tract Infection in…](https://doi.org/10.1542/peds.2026-078565) (2026)
- <sub>`urolog-089`, checked by an AI acting as a specialist</sub>

**Operate after a fever infection breaks through a child's daily antibiotic for reflux?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Change the antibiotic and treat bladder and bowel habits / Endoscopic injection / Ureter reimplantation
- *It depends on:* reflux grade, new kidney scars, missed doses, resistant germ, constipation or wetting, age and chance of outgrowing it
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: vesicoureteral reflux in children
- *Documents:* [Summary of the AUA Guideline on Management of Primary Vesicoureteral Reflux in Children](https://doi.org/10.1016/j.juro.2010.05.065) (2010)
- <sub>`urolog-090`, checked by an AI acting as a specialist</sub>

**Treat a child's urinary reflux with observation, daily antibiotics or surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Observe and treat constipation / Daily preventive antibiotic / Endoscopic injection / Ureter reimplantation
- *It depends on:* reflux grade, breakthrough febrile infections, kidney scars, age, bladder and bowel problems, family preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: vesicoureteral reflux in children
- *Documents:* [Summary of the AUA Guideline on Management of Primary Vesicoureteral Reflux in Children](https://doi.org/10.1016/j.juro.2010.05.065) (2010)
- <sub>`urolog-002`, checked by an AI acting as a specialist</sub>

**Stop the daily antibiotic in a child with urinary reflux who has stayed free of infection?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and watch for fevers / Continue until toilet trained / Repeat the bladder X-ray then decide
- *It depends on:* reflux grade, months since last fever infection, toilet trained, constipation or wetting, kidney scars, family preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: vesicoureteral reflux in children; AAP: urinary tract infection in young children
- *Documents:* [Clinical Practice Guideline for the Diagnosis and Treatment of Urinary Tract Infection in…](https://doi.org/10.1542/peds.2026-078565) (2026); [Summary of the AUA Guideline on Management of Primary Vesicoureteral Reflux in Children](https://doi.org/10.1016/j.juro.2010.05.065) (2010)
- <sub>`urolog-091`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Complicated urinary infection</b> (1)</summary>

**Which first antibiotic for a kidney or complicated urinary infection needing hospital care?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Third-generation cephalosporin or similar narrow drug / Piperacillin-tazobactam or a fluoroquinolone by local resistance / Carbapenem for shock or past resistance / Newer drug for carbapenem-resistant bacteria
- *It depends on:* sepsis or shock, earlier resistant bacteria on culture, recent antibiotic or hospital stay, blockage or catheter, kidney function, drug allergy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: complicated urinary tract infections
- *Documents:* [2025 IDSA Guideline for Management of Complicated Urinary Tract Infections (cUTI) - Guideline…](https://www.guidelinecentral.com/guideline/4736978/) (2025); [Management of Complicated UTI: Guidelines From the IDSA](https://www.aafp.org/afp/2026/1200/practice-guidelines-complicated-uti) (2026)
- <sub>`urolog-092`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Differences of sex development</b> (2)</summary>

**Operate on a child's genitals now, or wait until the child can share the decision?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Wait and give family and peer support / Operate only for a blocked or unsafe passage / Early surgery after full team counseling
- *It depends on:* exact diagnosis, blocked urine or menstrual flow, infections, degree of genital difference, parents' values, state or local law
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AUA/SPU: differences of sex development; Endocrine Society: congenital adrenal hyperplasia
- *Documents:* [AUA Statements page: Circumcision (revised 2026) and Differences of Sex Development (2019)](https://www.auanet.org/about-us/aua-statements) (2026)
- <sub>`urolog-093`, checked by an AI acting as a specialist</sub>

**Remove or watch the internal gonads of a child with a difference of sex development?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove early / Watch with imaging until after puberty / Biopsy or move the gonad where it can be checked / Keep lifelong with informed follow-up
- *It depends on:* exact diagnosis, Y chromosome material, androgen insensitivity or poorly formed gonads, gonad position, puberty finished, fertility and patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA/SPU: differences of sex development
- *Documents:* [Tumor risk in patients with differences in sex development (DSD) statements and…](https://doi.org/10.1016/j.jpurol.2026.106267) (2026)
- <sub>`urolog-094`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Early bladder cancer</b> (17)</summary>

**Is fever after a BCG bladder treatment a passing reaction or body-wide infection to treat tonight?**

- *When:* Triage · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Observe and hold the next dose / Culture and treat as an ordinary urine infection / Admit and start tuberculosis drugs / Add steroids for severe illness
- *It depends on:* temperature and hours lasting, low blood pressure, traumatic catheter, cough or liver tests, urine culture, immune suppression
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: BCG live intravesical label
- <sub>`urolog-095`, checked by an AI acting as a specialist</sub>

**Add blue light to cystoscopy when removing or checking bladder tumors?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* White light alone / Blue light / Narrow-band light
- *It depends on:* first resection or follow-up, positive urine cells, past carcinoma in situ, multiple tumors, recent BCG, porphyria or dye allergy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/SUO: non-muscle-invasive bladder cancer
- *Documents:* [2026 Updates to the Diagnosis and Treatment of Non-muscle Invasive Bladder Cancer: AUA/SUO…](https://doi.org/10.1097/ju.0000000000005280) (2027)
- <sub>`urolog-096`, checked by an AI acting as a specialist</sub>

**What next when urine shows cancer cells but cystoscopy looks clear?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* CT urography plus bladder and prostate urethra biopsies / Blue light cystoscopy with biopsies / Upper tract washings and ureteroscopy / Repeat urine cells in weeks
- *It depends on:* high-grade or only atypical cells, past bladder or upper tract cancer, recent BCG, CT urography result, stone or infection, prostate urethra seen
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/SUO: non-muscle-invasive bladder cancer; NCCN: bladder cancer
- *Documents:* [2026 Updates to the Diagnosis and Treatment of Non-muscle Invasive Bladder Cancer: AUA/SUO…](https://doi.org/10.1097/ju.0000000000005280) (2027)
- <sub>`urolog-097`, checked by an AI acting as a specialist</sub>

**Repeat the resection within weeks for high-grade bladder cancer that has not reached muscle?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat resection / Start bladder instillations / Go to early bladder removal
- *It depends on:* tumor stage, high grade, muscle present in specimen, completeness of first resection, tumor number and size, variant cell type
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/SUO: non-muscle-invasive bladder cancer; NCCN: bladder cancer
- *Documents:* [2026 Updates to the Diagnosis and Treatment of Non-muscle Invasive Bladder Cancer: AUA/SUO…](https://doi.org/10.1097/ju.0000000000005280) (2027)
- <sub>`urolog-003`, checked by an AI acting as a specialist</sub>

**Is the risk of return high enough for a course of bladder treatment after a first tumor is removed?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Cystoscopy follow-up only / Chemotherapy course in the bladder / BCG course
- *It depends on:* tumor number and size, grade and stage, carcinoma in situ, earlier recurrences, tumor fully removed, bladder symptoms
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AUA/SUO: non-muscle-invasive bladder cancer
- *Documents:* [2026 Updates to the Diagnosis and Treatment of Non-muscle Invasive Bladder Cancer: AUA/SUO…](https://doi.org/10.1097/ju.0000000000005280) (2027); [Predicting recurrence and progression in individual patients with stage Ta T1 bladder cancer…](https://doi.org/10.1016/j.eururo.2005.12.031) (2006)
- <sub>`urolog-263`, draft</sub>

**Add durvalumab to BCG for new high-risk bladder cancer that has not reached muscle?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* BCG alone / BCG plus durvalumab / Chemotherapy instillation if BCG is unavailable / Early bladder removal
- *It depends on:* carcinoma in situ, tumor stage and grade, multiple or large tumors, autoimmune disease, transplant, BCG supply
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA/SUO: non-muscle-invasive bladder cancer; FDA: durvalumab label
- *Documents:* [2026 Updates to the Diagnosis and Treatment of Non-muscle Invasive Bladder Cancer: AUA/SUO…](https://doi.org/10.1097/ju.0000000000005280) (2027); [FDA approves durvalumab in combination with Bacillus Calmette-Guerin for high-risk non-muscle…](https://www.fda.gov/drugs/resources-information-approved-drugs/fda-approves-durvalumab-combination-bacillus-calmette-guerin-high-risk-non-muscle-invasive-bladder) (2026)
- <sub>`urolog-004`, checked by an AI acting as a specialist</sub>

**Remove the bladder early when a high-risk tumor has a variant cell type or invades deeply?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Early bladder removal / BCG with or without durvalumab / Drug treatment then bladder removal / Radiation with chemotherapy
- *It depends on:* cell type on expert review, depth of invasion, vessel invasion, repeat resection result, carcinoma in situ, fitness for surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA/SUO: non-muscle-invasive bladder cancer; NCCN: bladder cancer
- *Documents:* [2026 Updates to the Diagnosis and Treatment of Non-muscle Invasive Bladder Cancer: AUA/SUO…](https://doi.org/10.1097/ju.0000000000005280) (2027)
- <sub>`urolog-098`, checked by an AI acting as a specialist</sub>

**Remove the bladder or try another bladder-sparing drug when BCG has failed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bladder removal / Drug, gene therapy or drug-releasing device in the bladder / Intravenous immunotherapy / Clinical trial
- *It depends on:* carcinoma in situ or papillary tumor, tumor stage, adequate prior BCG, fitness for surgery, autoimmune disease, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA/SUO: non-muscle-invasive bladder cancer; FDA: gemcitabine intravesical system label
- *Documents:* [2026 Updates to the Diagnosis and Treatment of Non-muscle Invasive Bladder Cancer: AUA/SUO…](https://doi.org/10.1097/ju.0000000000005280) (2027); [FDA approves gemcitabine intravesical system for non-muscle invasive bladder cancer](https://www.fda.gov/drugs/resources-information-approved-drugs/fda-approves-gemcitabine-intravesical-system-non-muscle-invasive-bladder-cancer) (2025)
- <sub>`urolog-006`, checked by an AI acting as a specialist</sub>

**Which bladder treatment when BCG is in short supply?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep BCG for high-risk first courses / Split-dose BCG / Gemcitabine then docetaxel in the bladder / Early bladder removal
- *It depends on:* risk group, carcinoma in situ, first course or maintenance, vials that can be shared, fitness for surgery, chemotherapy access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/SUO: non-muscle-invasive bladder cancer; NCCN: bladder cancer
- *Documents:* [2026 Updates to the Diagnosis and Treatment of Non-muscle Invasive Bladder Cancer: AUA/SUO…](https://doi.org/10.1097/ju.0000000000005280) (2027)
- <sub>`urolog-099`, checked by an AI acting as a specialist</sub>

**Which bladder-sparing drug after BCG fails when bladder removal is declined or unsafe?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Gemcitabine-releasing bladder device / Nadofaragene gene therapy / Nogapendekin alfa plus BCG / Bladder chemotherapy or intravenous pembrolizumab
- *It depends on:* carcinoma in situ or papillary only, BCG doses received, bladder capacity, immune suppression, autoimmune disease, visit burden
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: gemcitabine intravesical system label; AUA/SUO: non-muscle-invasive bladder cancer
- *Documents:* [2026 Updates to the Diagnosis and Treatment of Non-muscle Invasive Bladder Cancer: AUA/SUO…](https://doi.org/10.1097/ju.0000000000005280) (2027); [FDA approves gemcitabine intravesical system for non-muscle invasive bladder cancer](https://www.fda.gov/drugs/resources-information-approved-drugs/fda-approves-gemcitabine-intravesical-system-non-muscle-invasive-bladder-cancer) (2025)
- <sub>`urolog-100`, checked by an AI acting as a specialist</sub>

**Which treatment for low-grade, intermediate-risk bladder tumors that keep coming back?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Resection plus chemotherapy instillation / Mitomycin gel instead of resection / Office burning or watching of small tumors / BCG
- *It depends on:* number of recurrences, tumor size and number, time since last tumor, proven low grade, surgical risk, drug allergy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/SUO: non-muscle-invasive bladder cancer; FDA: mitomycin intravesical label
- *Documents:* [2026 Updates to the Diagnosis and Treatment of Non-muscle Invasive Bladder Cancer: AUA/SUO…](https://doi.org/10.1097/ju.0000000000005280) (2027); [FDA approves mitomycin intravesical solution for recurrent low-grade intermediate-risk…](https://www.fda.gov/drugs/resources-information-approved-drugs/fda-approves-mitomycin-intravesical-solution-recurrent-low-grade-intermediate-risk-non-muscle) (2025)
- <sub>`urolog-005`, checked by an AI acting as a specialist</sub>

**Put chemotherapy into the bladder within hours of removing a tumor?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give one chemotherapy dose / Continuous saline irrigation instead / Give nothing
- *It depends on:* low-grade look, tumor number and size, suspected bladder wall hole, deep or wide resection, active bleeding, drug allergy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/SUO: non-muscle-invasive bladder cancer
- *Documents:* [2026 Updates to the Diagnosis and Treatment of Non-muscle Invasive Bladder Cancer: AUA/SUO…](https://doi.org/10.1097/ju.0000000000005280) (2027)
- <sub>`urolog-101`, checked by an AI acting as a specialist</sub>

**Give today's BCG bladder treatment, or postpone it?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Give it today / Postpone one week / Treat infection first / Stop the course and review
- *It depends on:* visible blood, fever or infection symptoms, difficult or bloody catheter placement, weak immunity, days since tumor removal
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/SUO: Non-muscle invasive bladder cancer; FDA: BCG live labeling
- <sub>`urolog-298`, draft</sub>

**Who gets the last BCG doses when supply runs short?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Keep doses for high-risk first courses / Split vials across patients on one day / Move maintenance patients to another drug / Send to a stocked center
- *It depends on:* risk group, first course or maintenance, grade and deep invasion, other drugs suitable, doses already received
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: BCG shortage
- <sub>`urolog-299`, draft</sub>

**How long to continue BCG maintenance after a clear first cystoscopy?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop after the first course / Maintain for one year / Maintain for three years
- *It depends on:* risk group, carcinoma in situ, bladder symptoms, doses completed, BCG supply, frailty
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/SUO: non-muscle-invasive bladder cancer
- *Documents:* [2026 Updates to the Diagnosis and Treatment of Non-muscle Invasive Bladder Cancer: AUA/SUO…](https://doi.org/10.1097/ju.0000000000005280) (2027)
- <sub>`urolog-102`, checked by an AI acting as a specialist</sub>

**How soon should the next cystoscopy be after treatment of early bladder cancer?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Cystoscopy in 3 months / Lengthen the interval / Stop surveillance
- *It depends on:* risk group, first follow-up cystoscopy result, tumor stage and grade, past recurrences, urine cytology, frailty
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AUA/SUO: non-muscle-invasive bladder cancer; NCCN: bladder cancer
- *Documents:* [2026 Updates to the Diagnosis and Treatment of Non-muscle Invasive Bladder Cancer: AUA/SUO…](https://doi.org/10.1097/ju.0000000000005280) (2027)
- <sub>`urolog-007`, checked by an AI acting as a specialist</sub>

**Phone, rebook or send a letter when a bladder cancer check is missed?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Phone and book the next list / Offer a closer clinic or transport / Send a tracked letter and tell primary care
- *It depends on:* last tumor grade, weeks overdue, new blood in urine, reason missed, transport, past missed visits
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/SUO: Non-muscle invasive bladder cancer
- <sub>`urolog-300`, draft</sub>

</details>

<details>
<summary><b>Enlarged prostate</b> (11)</summary>

**Which tests before a procedure for prostate symptoms?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Prostate size imaging with flow and leftover urine tests / Add cystoscopy / Add a pressure-flow bladder study
- *It depends on:* leftover urine volume, urine flow rate, nerve disease or diabetes, age, blood in urine, past prostate or urethral surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: benign prostatic hyperplasia
- *Documents:* [Management of Lower Urinary Tract Symptoms Attributed to Benign Prostatic Hyperplasia: AUA…](https://doi.org/10.1097/ju.0000000000005097) (2026)
- <sub>`urolog-103`, checked by an AI acting as a specialist</sub>

**Go ahead with prostate surgery when the bladder may be too weak to empty afterwards?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Prostate surgery / Bladder pressure and flow test first / Self-catheterization without surgery
- *It depends on:* leftover urine volume, bladder pressure and flow test, age, diabetes or nerve disease, weeks with a catheter, prostate size
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: benign prostatic hyperplasia
- *Documents:* [Management of Lower Urinary Tract Symptoms Attributed to Benign Prostatic Hyperplasia: AUA…](https://doi.org/10.1097/ju.0000000000005097) (2026)
- <sub>`urolog-268`, draft</sub>

**Add a second drug when an alpha-blocker does not control urinary symptoms?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add prostate-shrinking drug / Add bladder-relaxing drug / Switch to tadalafil / Refer for a procedure
- *It depends on:* prostate size, PSA, storage or emptying symptoms, leftover urine volume, sexual side effects, low standing blood pressure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: benign prostatic hyperplasia
- *Documents:* [Management of Lower Urinary Tract Symptoms Attributed to Benign Prostatic Hyperplasia: AUA…](https://doi.org/10.1097/ju.0000000000005098) (2026)
- <sub>`urolog-008`, checked by an AI acting as a specialist</sub>

**Delay starting an alpha-blocker until after planned cataract surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Start after eye surgery / Choose a different type of drug / Start now and tell the eye surgeon
- *It depends on:* cataract surgery date, symptom severity, retention risk, prostate size, erection problems, past alpha-blocker use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: benign prostatic hyperplasia; FDA: tamsulosin label
- *Documents:* [Management of Lower Urinary Tract Symptoms Attributed to Benign Prostatic Hyperplasia: AUA…](https://doi.org/10.1097/ju.0000000000005098) (2026)
- <sub>`urolog-105`, checked by an AI acting as a specialist</sub>

**Start a drug for prostate symptoms, or watch with lifestyle changes?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Lifestyle changes and watching / Alpha-blocker / Daily tadalafil / Alpha-blocker plus prostate-shrinking drug
- *It depends on:* symptom score and bother, prostate size, leftover urine volume, low standing blood pressure, erection problems, nitrate use
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AUA: benign prostatic hyperplasia
- *Documents:* [Management of Lower Urinary Tract Symptoms Attributed to Benign Prostatic Hyperplasia: AUA…](https://doi.org/10.1097/ju.0000000000005098) (2026)
- <sub>`urolog-106`, checked by an AI acting as a specialist</sub>

**Which operation for a very large prostate?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Laser enucleation / Robotic or open removal of the inner prostate / Water-jet removal / Artery embolization
- *It depends on:* prostate volume, bladder stones or pouches, blood thinner use, fitness for anesthesia, wish to keep ejaculation, local surgical skill
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: benign prostatic hyperplasia
- *Documents:* [Management of Lower Urinary Tract Symptoms Attributed to Benign Prostatic Hyperplasia: AUA…](https://doi.org/10.1097/ju.0000000000005099) (2026)
- <sub>`urolog-107`, checked by an AI acting as a specialist</sub>

**Which option for a frail man who cannot pass urine and is a poor candidate for surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Long-term catheter / Self-catheterization / Office procedure or prostate stent under local anesthesia / Artery embolization
- *It depends on:* life expectancy, anesthesia risk, hand function and memory, carer support, bladder muscle strength, blood thinner use, patient goals
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AUA: benign prostatic hyperplasia
- *Documents:* [Management of Lower Urinary Tract Symptoms Attributed to Benign Prostatic Hyperplasia: AUA…](https://doi.org/10.1097/ju.0000000000005099) (2026)
- <sub>`urolog-108`, checked by an AI acting as a specialist</sub>

**Which procedure for bothersome urinary symptoms from an enlarged prostate?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transurethral resection or water-jet removal / Laser enucleation / Office-based minimally invasive procedure / Prostate artery embolization
- *It depends on:* prostate size, middle lobe, repeated retention, anticoagulant use, wish to keep ejaculation, anesthesia risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: benign prostatic hyperplasia; CUA: male lower urinary tract symptoms
- *Documents:* [Management of Lower Urinary Tract Symptoms Attributed to Benign Prostatic Hyperplasia: AUA…](https://doi.org/10.1097/ju.0000000000005099) (2026); [Society of Interventional Radiology (SIR) 2026 Practice Guidance Document for Prostatic Artery…](https://www.urotoday.com/recent-abstracts/endourology-urolithiasis/minimally-invasive-procedures/169553-society-of-interventional-radiology-sir-2026-practice-guidance-document-for-prostatic-artery-embolization.html?acm=_15514) (2026)
- *Also faced in:* [Radiology](radiology.md)
- <sub>`urolog-009`, checked by an AI acting as a specialist</sub>

**Return to the operating room for heavy bleeding after prostate surgery, or keep irrigating?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Wash out clots and irrigate continuously / Add catheter traction and reverse the blood thinner / Return to the operating room / Artery embolization
- *It depends on:* clots blocking the catheter, blood pressure, hemoglobin drop, blood thinner restarted, days since surgery, response to washout
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`urolog-109`, checked by an AI acting as a specialist</sub>

**Stop one of two prostate drugs once urinary symptoms have settled?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue both / Stop the alpha-blocker and recheck / Stop the prostate-shrinking drug and recheck / Plan a procedure instead of lifelong drugs
- *It depends on:* months on both drugs, symptom score, prostate size, past retention, dizziness or falls, sexual side effects
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: benign prostatic hyperplasia
- <sub>`urolog-280`, draft</sub>

**Remove the catheter the morning after prostate surgery when urine is still pink?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove and try today / Keep it one more day / Go home with it and return for removal
- *It depends on:* urine color without irrigation, clots, blood thinner due, bladder strength, type of operation, distance from home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`urolog-291`, draft</sub>

</details>

<details>
<summary><b>Erectile dysfunction</b> (4)</summary>

**Give nitroglycerin for chest pain in a man who recently took an erection pill?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Withhold nitrates and use other chest pain treatment / Give nitrate only after the safe interval with monitoring / Transfer for urgent angiography without nitrates
- *It depends on:* which pill and hours since taken, blood pressure, ECG change, right heart strain or infarct, recreational nitrite use, kidney or liver disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: acute coronary syndromes; FDA: sildenafil label
- <sub>`urolog-110`, checked by an AI acting as a specialist</sub>

**Start an erection pill now, or check the heart first?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start the pill / Exercise test or cardiology visit first / Vacuum device or other non-pill treatment / Delay sex until the heart is stable
- *It depends on:* chest pain on exertion, able to climb stairs, recent heart attack or stroke, nitrate or riociguat use, blood pressure, alpha-blocker use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: erectile dysfunction; AHA: sexual activity and heart disease
- <sub>`urolog-111`, checked by an AI acting as a specialist</sub>

**Remove an infected penile implant and replace it now, later or not at all?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove, wash out and replace in one operation / Remove now and replace later / Remove without replacement / Antibiotics and close watch if only the skin is inflamed
- *It depends on:* sepsis or tissue death, implant visible through skin, diabetes control, organism, weeks since surgery, wish for future implant
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`urolog-112`, checked by an AI acting as a specialist</sub>

**Which next step when pills fail for erectile dysfunction?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Retry with teaching or a different pill / Penile injection or urethral alprostadil / Vacuum device / Add testosterone if low / Penile implant
- *It depends on:* correct pill use, nitrate use, heart disease, low testosterone, prior prostate surgery, penile curvature
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: erectile dysfunction
- <sub>`urolog-010`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Fever after prostate biopsy</b> (1)</summary>

**Admit a man with fever after a prostate biopsy, or treat and send home?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Admit for intravenous antibiotics / Observe after a first intravenous dose then home if well / Escalate to ICU care
- *It depends on:* low blood pressure or fast heart rate, lactate, days since biopsy, biopsy route, resistant bacteria history, unable to urinate
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: prostate biopsy complications; SCCM: sepsis
- <sub>`urolog-011`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Foreskin and child scrotal problems</b> (7)</summary>

**Circumcise a healthy newborn boy now, later or not at all?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Leave the foreskin and teach care / Newborn circumcision with pain relief / Delay and see a urologist
- *It depends on:* parents' values and faith, bleeding disorder in family, hypospadias or curved penis, buried penis, prematurity, kidney swelling or reflux
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AUA: circumcision; CUA: foreskin care and newborn circumcision
- *Documents:* [Canadian Urological Association guideline on the care of the normal foreskin and neonatal…](https://doi.org/10.5489/cuaj.5033) (2018); [AUA Statements page: Circumcision (revised 2026) and Differences of Sex Development (2019)](https://www.auanet.org/about-us/aua-statements) (2026)
- <sub>`urolog-113`, checked by an AI acting as a specialist</sub>

**Cut the foreskin tonight when a stuck, swollen foreskin will not slide back by hand?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat hand reduction with a nerve block or sedation / Needle punctures to let out swelling / Emergency slit of the foreskin
- *It depends on:* hours stuck, color of the tip, pain control tried, swelling after squeezing or sugar dressing, able to urinate, catheter present
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`urolog-114`, checked by an AI acting as a specialist</sub>

**Which next step when a newborn keeps bleeding after circumcision?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Firm pressure and a clotting dressing with watch / Stitch or seal the vessel now / Clotting tests and clotting treatment with a blood specialist
- *It depends on:* bleeding despite pressure, hours since the procedure, vitamin K given, bleeding disorder in family, pulse and color, plastic ring in place
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`urolog-273`, draft</sub>

**Repair a hydrocele in a young boy, or wait for it to close?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Wait and recheck after the first year or two / Planned repair through the groin / Ultrasound when the testis cannot be felt
- *It depends on:* age, size changes through the day, hernia felt, tense or painful, testis can be felt, groin swelling
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: inguinal hernia and hydrocele in children
- <sub>`urolog-115`, checked by an AI acting as a specialist</sub>

**Repair a teenager's varicocele, or follow testis growth?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Yearly exam or ultrasound of testis size / Surgical repair / Vein embolization / Abdominal imaging for a right-sided or fixed swelling
- *It depends on:* testis size difference over time, pain, semen test in an older teen, both sides affected, right side only or fixed when lying down, teen's wishes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASRM: varicocele and infertility
- <sub>`urolog-116`, checked by an AI acting as a specialist</sub>

**Treat a boy's tight foreskin with steroid cream, surgery or time alone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reassure and wait / Steroid cream with gentle stretching / Circumcision / Foreskin-sparing surgery
- *It depends on:* age, white scarred ring, urine infections, painful ballooning, past cream course, family preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CUA: foreskin care and newborn circumcision
- *Documents:* [Canadian Urological Association guideline on the care of the normal foreskin and neonatal…](https://doi.org/10.5489/cuaj.5033) (2018)
- <sub>`urolog-117`, checked by an AI acting as a specialist</sub>

**Open a narrowed urine hole after circumcision, or try treatment without surgery?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch if the stream is good / Steroid cream / Office cut of the opening / Surgical repair under anesthesia
- *It depends on:* upward or thin stream, pain or straining, white scarring, urine infections, leftover urine, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`urolog-118`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Fournier gangrene</b> (4)</summary>

**Take a patient with scrotal or perineal pain and skin change to surgery now?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Immediate surgical removal of dead tissue / Urgent CT with surgeon at bedside / Antibiotics and surgeon recheck within hours
- *It depends on:* pain out of proportion, skin crackling, sepsis signs, diabetes or gliflozin drug use, spread over hours, gas on CT
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: skin and soft tissue infections; FDA: canagliflozin label
- *Documents:* [Practice guidelines for the diagnosis and management of skin and soft tissue infections: 2014…](https://doi.org/10.1093/cid/ciu444) (2014); [Evidence-based, cost-effective management of necrotizing soft tissue infection: An algorithm…](https://doi.org/10.1097/ta.0000000000004943) (2026)
- <sub>`urolog-012`, checked by an AI acting as a specialist</sub>

**Transfer a patient with Fournier gangrene before or after the first operation?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Operate here first then transfer / Transfer at once when no surgeon can operate here / Operate and keep here with ICU care
- *It depends on:* blood pressure and lactate, surgeon able to operate here, travel time, extent of spread, ICU bed here, breathing support needed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: skin and soft tissue infections
- <sub>`urolog-272`, draft</sub>

**Divert urine or stool after surgery for Fournier gangrene?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Urethral catheter alone / Suprapubic tube / Rectal stool tube / Colostomy
- *It depends on:* urethra or anus involved, stool soiling the wound, sphincter damage, liquid stool, urethral catheter working, bowel surgeon available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`urolog-119`, checked by an AI acting as a specialist</sub>

**Go back to surgery within a day after the first removal of dead tissue?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Planned second look within a day / Return only if worse / Bedside dressing checks when clearly improving
- *It depends on:* vasopressor need, lactate trend, spreading redness or skin crackling, dark wound edges, white cell count, organ failure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: skin and soft tissue infections
- *Documents:* [Practice guidelines for the diagnosis and management of skin and soft tissue infections: 2014…](https://doi.org/10.1093/cid/ciu444) (2014); [Evidence-based, cost-effective management of necrotizing soft tissue infection: An algorithm…](https://doi.org/10.1097/ta.0000000000004943) (2026)
- <sub>`urolog-120`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Genital and urethral injury</b> (6)</summary>

**Explore a suspected penile fracture tonight, or image first?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Explore and repair now, checking the urethra when it may be torn / Ultrasound or MRI first when signs are unclear / Watch when imaging shows no tear
- *It depends on:* popping sound, sudden loss of erection, swelling and bruising, blood at the opening, unable to urinate, hours since injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: urotrauma
- *Documents:* [Urotrauma Guideline 2020: AUA Guideline](https://doi.org/10.1097/ju.0000000000001408) (2021)
- <sub>`urolog-013`, checked by an AI acting as a specialist</sub>

**Explore the scrotum tonight after a blow or wound, or rely on ultrasound?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Explore and repair or remove tonight / Ultrasound first / Rest, support and early recheck
- *It depends on:* penetrating or blunt, testis outline broken on ultrasound, size of blood collection, testis not seen, hours since injury, pain
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: urotrauma
- *Documents:* [Urotrauma Guideline 2020: AUA Guideline](https://doi.org/10.1097/ju.0000000000001408) (2021)
- <sub>`urolog-121`, checked by an AI acting as a specialist</sub>

**Pass a urethral catheter or image the urethra first after a pelvic fracture?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Urethral dye X-ray first / One gentle catheter attempt / Suprapubic catheter
- *It depends on:* blood at the opening, unable to urinate, perineal bruising, fracture pattern, unstable blood pressure, full bladder
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: urotrauma
- *Documents:* [Urotrauma Guideline 2020: AUA Guideline](https://doi.org/10.1097/ju.0000000000001408) (2021)
- <sub>`urolog-014`, checked by an AI acting as a specialist</sub>

**Realign a urethra torn by a pelvic fracture early, or drain above and repair later?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Suprapubic tube and delayed repair / Early scope realignment over a catheter / Immediate repair for bladder neck or rectal injury
- *It depends on:* partial or complete tear, stable for the operating room, bladder neck or rectal injury, pelvic plate planned, child or adult, urologist available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: urotrauma
- *Documents:* [Urotrauma Guideline 2020: AUA Guideline](https://doi.org/10.1097/ju.0000000000001408) (2021)
- <sub>`urolog-122`, checked by an AI acting as a specialist</sub>

**Reattach an amputated penis here, or transfer for microsurgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transfer with the part cooled / Microsurgical repair here / Reattach without vessel repair / Close the stump when the part is lost
- *It depends on:* hours since injury, cooled and kept part, bleeding controlled, microsurgeon on site, active psychosis or self-harm, transfer time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: urotrauma
- *Documents:* [Urotrauma Guideline 2020: AUA Guideline](https://doi.org/10.1097/ju.0000000000001408) (2021)
- <sub>`urolog-123`, checked by an AI acting as a specialist</sub>

**Repair a ureter injured during another operation now, or drain it and repair later?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repair now over a stent / Stent alone / Nephrostomy tube and later repair / Tie off and drain in an unstable patient
- *It depends on:* found during or after surgery, days since injury, patient stable, injury level and length, infection or urine collection, past radiation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: urotrauma
- *Documents:* [Urotrauma Guideline 2020: AUA Guideline](https://doi.org/10.1097/ju.0000000000001408) (2021)
- <sub>`urolog-124`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hematuria</b> (5)</summary>

**Admit a patient passing blood clots in the urine, or irrigate and send home?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Irrigate and discharge with urgent visit / Irrigate and observe / Admit for continuous irrigation or cystoscopy
- *It depends on:* clot retention, low blood pressure, hemoglobin drop, anticoagulant use, recent prostate or bladder procedure, pelvic radiation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`urolog-015`, checked by an AI acting as a specialist</sub>

**Which tests for microscopic blood in the urine: repeat urinalysis, or cystoscopy with imaging?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat urinalysis / Cystoscopy and ultrasound / Cystoscopy and CT urography / Urine marker to guide cystoscopy
- *It depends on:* red cells per field, age, sex, smoking pack-years, past visible blood, family history of urothelial cancer, chemical exposure
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AUA/SUFU: microhematuria
- *Documents:* [Updates to Microhematuria: AUA/SUFU Guideline (2025)](https://doi.org/10.1097/ju.0000000000004490) (2025)
- <sub>`urolog-016`, checked by an AI acting as a specialist</sub>

**Which tests for visible blood in the urine with no clear cause?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Cystoscopy plus CT urography / Cystoscopy plus MRI or ultrasound when CT is unsuitable / Treat a proven infection and recheck the urine
- *It depends on:* age, smoking, proven infection or stone, pregnancy, kidney function and dye allergy, blood thinner use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/SUFU: microhematuria; ACR: hematuria imaging
- *Documents:* [Updates to Microhematuria: AUA/SUFU Guideline (2025)](https://doi.org/10.1097/ju.0000000000004490) (2025)
- <sub>`urolog-125`, checked by an AI acting as a specialist</sub>

**Which treatment for bladder bleeding that starts years after pelvic radiation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Scope, clear clots and burn bleeding spots / Hyperbaric oxygen / Medicine placed in the bladder / Embolization or urine diversion
- *It depends on:* bleeding rate and clots, hemoglobin, blood thinner use, new bladder tumor excluded, earlier treatments tried, hyperbaric access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CUA: radiation-induced hemorrhagic cystitis; UHMS: delayed radiation injury
- <sub>`urolog-199`, checked by an AI acting as a specialist</sub>

**Repeat the full workup when microscopic blood continues after a clear first evaluation?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop routine urine checks / Repeat urinalysis later / Repeat cystoscopy and imaging / Kidney specialist visit
- *It depends on:* new visible blood, red cells per field, smoking, years since the first workup, new urinary symptoms, urine protein or falling eGFR
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/SUFU: microhematuria
- *Documents:* [Updates to Microhematuria: AUA/SUFU Guideline (2025)](https://doi.org/10.1097/ju.0000000000004490) (2025)
- <sub>`urolog-281`, draft</sub>

</details>

<details>
<summary><b>Hypospadias</b> (3)</summary>

**Order chromosome and hormone tests for a baby with hypospadias?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No tests for mild hypospadias with both testes down / Chromosome and hormone tests with pelvic ultrasound / Add gene testing
- *It depends on:* testes felt or not, opening position, very small penis, split scrotum, salt levels, family history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: cryptorchidism; Endocrine Society: congenital adrenal hyperplasia
- *Documents:* [Cryptorchidism guideline (2014, validity confirmed 2018 and 2025), listed on the AUA help page](https://helpdesk.auanet.org/hc/en-us/articles/40948838469143-Guidelines) (2025)
- <sub>`urolog-126`, checked by an AI acting as a specialist</sub>

**Repair hypospadias in an infant, and by which approach?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Single-stage repair in infancy / Staged repair, with or without testosterone first / No surgery for a mild form / Wait until the child can share the decision
- *It depends on:* position of the opening, penile curvature, foreskin still intact, undescended testis, anesthesia risk, family preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`urolog-065`, checked by an AI acting as a specialist</sub>

**Reoperate for a leak or narrowing after hypospadias repair, or wait?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Wait at least several months then repair / Stretch or scope now / Staged repair with a graft / Bladder drainage first when urine is blocked
- *It depends on:* months since surgery, weak stream or retention, leak size, remaining curvature, white scarring, number of past repairs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`urolog-127`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Infected obstructed kidney</b> (5)</summary>

**Drain a kidney abscess, or treat with antibiotics alone first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotics with early repeat scan / Needle or tube drainage with antibiotics / Open drainage or kidney removal
- *It depends on:* abscess size, response after 2 to 3 days, sepsis signs, diabetes or weak immunity, spread outside the kidney, blockage or stone
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`urolog-128`, checked by an AI acting as a specialist</sub>

**Drain an infected, blocked kidney tonight by stent or nephrostomy tube?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ureteral stent tonight / Nephrostomy tube tonight / Transfer tonight for drainage
- *It depends on:* fever, low blood pressure, lactate, single kidney, bleeding risk, anesthesia risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: surgical management of kidney and ureteral stones; SCCM: sepsis source control
- *Documents:* [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026) Part I: Evaluation and…](https://doi.org/10.1097/ju.0000000000004842) (2026); [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026). Part II: Evaluation…](https://doi.org/10.1097/ju.0000000000004843) (2026); [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026). Part III: Treatment…](https://doi.org/10.1097/ju.0000000000004844) (2026); [ACR Appropriateness Criteria® Radiologic Management of Urinary Tract Obstruction](https://doi.org/10.1016/j.jacr.2020.01.039) (2020); [ACR-SIR-SPR Practice Parameter for the Performance of Percutaneous Nephrostomy](https://gravitas.acr.org/PPTS/GetDocumentView?docId=182) (2026)
- *Also faced in:* [Radiology](radiology.md)
- <sub>`urolog-017`, checked by an AI acting as a specialist</sub>

**Drain or remove a kidney with gas in its tissue from severe infection?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotics with drainage tubes / Antibiotics alone if gas is only in the urine passages / Kidney removal
- *It depends on:* extent of gas on CT, shock, low platelets, creatinine, confusion, blockage, single kidney
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`urolog-129`, checked by an AI acting as a specialist</sub>

**Which next step when fever persists days after an infected, blocked kidney was drained?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Repeat CT for a blocked tube or abscess / Change the antibiotic by culture and keep watching / Replace or add a drain now
- *It depends on:* hours since drainage, tube output, blood pressure and lactate, culture result, diabetes or weak immunity, other fever source
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: acute pyelonephritis imaging
- *Documents:* [ACR Appropriateness Criteria® Acute Pyelonephritis: 2022 Update](https://doi.org/10.1016/j.jacr.2022.09.017) (2022)
- <sub>`urolog-130`, checked by an AI acting as a specialist</sub>

**When should the stone be removed after an infected, blocked kidney was drained?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* After the antibiotic course, as a planned visit / Early once fever and blood tests settle / Leave the tube and avoid surgery if too frail
- *It depends on:* days without fever, culture and antibiotic course, stone size and place, stent symptoms, frailty, tube that keeps blocking
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: surgical management of kidney and ureteral stones
- *Documents:* [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026) Part I: Evaluation and…](https://doi.org/10.1097/ju.0000000000004842) (2026); [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026). Part II: Evaluation…](https://doi.org/10.1097/ju.0000000000004843) (2026); [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026). Part III: Treatment…](https://doi.org/10.1097/ju.0000000000004844) (2026)
- <sub>`urolog-131`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Kidney drainage tubes</b> (3)</summary>

**Send in tonight or book tomorrow when a nephrostomy tube falls out?**

- *When:* Triage · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Go to hospital now for replacement / Call radiology for a slot next morning / Dress the site and review the need for a tube
- *It depends on:* weeks since first placed, single or blocked kidney, fever or pain, stent also in place, time since it fell out
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* SIR: Percutaneous nephrostomy
- <sub>`urolog-311`, draft</sub>

**Is high drain output after bladder or kidney surgery urine, lymph or belly fluid?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Send drain fluid creatinine / Scan with late dye pictures / Keep the drain and watch / Take the drain off suction
- *It depends on:* drain fluid creatinine against blood, color, output trend, urine by catheter, node removal, belly pain
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`urolog-312`, draft</sub>

**Which step first when a nephrostomy tube stops draining?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Check for kinks and position / Flush gently with sterile saline / Image and change the tube today
- *It depends on:* flank pain or fever, tube length showing, kinks, urine by the bladder, blood or debris, single kidney
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* SIR: Percutaneous nephrostomy
- <sub>`urolog-310`, draft</sub>

</details>

<details>
<summary><b>Kidney injury from trauma</b> (6)</summary>

**Order a kidney CT for a child with blood in the urine after a blow or fall?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT with contrast and delayed images / Ultrasound with repeat exam and urine test / Watch and recheck the urine
- *It depends on:* visible blood, red cell count, force of injury, flank bruise or tenderness, blood pressure and pulse, other injuries
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: urotrauma
- *Documents:* [Urotrauma Guideline 2020: AUA Guideline](https://doi.org/10.1097/ju.0000000000001408) (2021)
- <sub>`urolog-132`, checked by an AI acting as a specialist</sub>

**Is bleeding likely enough to transfer a stable patient with a severe kidney injury?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Transfer now to a trauma center with embolization / ICU here with repeat blood counts / Monitored ward here with repeat blood counts
- *It depends on:* size of blood collection, contrast leak on CT, stab or gunshot wound, early low blood pressure, other injuries, embolization available on site
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AUA: urotrauma
- *Documents:* [Urotrauma Guideline 2020: AUA Guideline](https://doi.org/10.1097/ju.0000000000001408) (2021); [External validation of a nomogram predicting risk of bleeding control interventions after…](https://doi.org/10.1097/TA.0000000000002987) (2021); [External validation of the MiGUTS nomogram for the prediction of bleeding control intervention…](https://doi.org/10.1007/s00345-024-05231-7) (2024)
- <sub>`urolog-264`, draft</sub>

**Explore a stab or gunshot wound of the kidney when blood pressure is stable?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch closely with repeat counts / Selective embolization / Surgical exploration
- *It depends on:* gunshot or stab, contrast leak on CT, expanding blood collection, belly organ injury, main vessel injury, two working kidneys
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: urotrauma; EAST: penetrating abdominal trauma
- *Documents:* [Urotrauma Guideline 2020: AUA Guideline](https://doi.org/10.1097/ju.0000000000001408) (2021)
- <sub>`urolog-133`, checked by an AI acting as a specialist</sub>

**Observe, embolize or operate on a bleeding kidney after blunt trauma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Observe with close monitoring and repeat blood counts / Embolization / Surgery
- *It depends on:* blood pressure response, injury grade, contrast leak on CT, hematoma size, transfusion need, other injuries
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AUA: urotrauma; AAST: kidney injury
- *Documents:* [Urotrauma Guideline 2020: AUA Guideline](https://doi.org/10.1097/ju.0000000000001408) (2021)
- <sub>`urolog-018`, checked by an AI acting as a specialist</sub>

**Drain a urine leak after a kidney injury, or let it seal by itself?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch and repeat CT / Ureteral stent / Stent plus drain through the skin / Surgical repair of a torn ureter
- *It depends on:* leak growing on repeat CT, fever, pain, bowel slowing, torn ureter or renal pelvis, clots blocking the ureter
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: urotrauma
- *Documents:* [Urotrauma Guideline 2020: AUA Guideline](https://doi.org/10.1097/ju.0000000000001408) (2021)
- <sub>`urolog-134`, checked by an AI acting as a specialist</sub>

**Embolize the kidney for fresh bleeding days after an injury?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* CT angiography then selective embolization / Embolization at once / Watch in hospital / Surgery when unstable
- *It depends on:* blood pressure and pulse, hemoglobin drop, penetrating wound or high-grade injury, vessel bulge on CT, clot retention, blood thinner use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: urotrauma
- *Documents:* [Urotrauma Guideline 2020: AUA Guideline](https://doi.org/10.1097/ju.0000000000001408) (2021)
- <sub>`urolog-135`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Kidney mass</b> (13)</summary>

**Offer inherited gene testing to a person with kidney cancer?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No gene testing / Genetic counseling with a gene panel / Special tumor stains first
- *It depends on:* age at diagnosis, tumors in both kidneys or several tumors, family history, cell type, skin or lung signs, past adrenal or eye tumor
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: renal mass and localized renal cancer; NCCN: kidney cancer
- *Documents:* [Renal Mass and Localized Renal Cancer: Evaluation, Management, and Follow-Up: AUA Guideline:…](https://doi.org/10.1097/ju.0000000000001911) (2021)
- <sub>`urolog-276`, draft</sub>

**What next when a treated kidney tumor still takes up dye after ablation?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Early repeat scan / Biopsy the area / Ablate again / Remove part or all of the kidney
- *It depends on:* months since ablation, growth or new nodule, first tumor size, biopsy result, kidney function, surgical risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: renal mass and localized renal cancer
- *Documents:* [Renal Mass and Localized Renal Cancer: Evaluation, Management, and Follow-up: AUA Guideline:…](https://doi.org/10.1097/ju.0000000000001912) (2021)
- <sub>`urolog-137`, checked by an AI acting as a specialist</sub>

**Operate on or monitor a complex kidney cyst found on a scan?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat imaging / Kidney MRI or contrast ultrasound / Surgery / No follow-up
- *It depends on:* wall thickness, enhancing nodules, cyst category, growth, age and frailty, kidney function
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AUA: renal mass and localized renal cancer; ACR: incidental renal mass
- *Documents:* [Renal Mass and Localized Renal Cancer: Evaluation, Management, and Follow-up: AUA Guideline:…](https://doi.org/10.1097/ju.0000000000001912) (2021); [2023 UPDATE - Canadian Urological Association guideline: Management of cystic renal lesions…](https://doi.org/10.5489/cuaj.8389) (2023)
- <sub>`urolog-019`, checked by an AI acting as a specialist</sub>

**Send a patient to a kidney specialist before kidney cancer surgery because low eGFR is likely after it?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Operate with routine kidney checks after / Kidney specialist visit before surgery / Change to a kidney-sparing treatment
- *It depends on:* eGFR now, urine protein, diabetes, age, tumor size, whole or partial removal planned
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AUA: renal mass and localized renal cancer
- *Documents:* [Renal Mass and Localized Renal Cancer: Evaluation, Management, and Follow-Up: AUA Guideline:…](https://doi.org/10.1097/ju.0000000000001911) (2021); [Validation of new baseline renal function predictive model in robotic-assisted partial…](https://doi.org/10.1111/iju.15006) (2022)
- <sub>`urolog-265`, draft</sub>

**How to stop sudden bleeding from a kidney tumor tonight?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Embolization now / Transfuse and watch in ICU / Emergency kidney surgery / Transfer to an embolization center
- *It depends on:* blood pressure response, active leak on CT, fatty tumor or cancer, pregnancy, blood thinner use, single kidney
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* TSC Alliance: tuberous sclerosis surveillance and management
- *Documents:* [Updated International Tuberous Sclerosis Complex Diagnostic Criteria and Surveillance and…](https://doi.org/10.1016/j.pediatrneurol.2021.07.011) (2021)
- <sub>`urolog-136`, checked by an AI acting as a specialist</sub>

**Operate on a kidney cancer with tumor clot in the main vein?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove kidney and clot soon / Drug treatment first / Focused radiation to the clot / Comfort-focused care
- *It depends on:* height of the clot, spread elsewhere, lung clot or leg swelling, heart function, fitness for surgery, cell type
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: kidney cancer
- <sub>`urolog-138`, checked by an AI acting as a specialist</sub>

**Remove, ablate or watch a solid kidney mass under 4 cm?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Partial kidney removal / Ablation with biopsy / Active surveillance / Biopsy first
- *It depends on:* mass size and location, growth rate, kidney function, single kidney, frailty, hereditary syndrome
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: renal mass and localized renal cancer; NCCN: kidney cancer
- *Documents:* [Renal Mass and Localized Renal Cancer: Evaluation, Management, and Follow-Up: AUA Guideline:…](https://doi.org/10.1097/ju.0000000000001911) (2021); [Renal Mass and Localized Renal Cancer: Evaluation, Management, and Follow-up: AUA Guideline:…](https://doi.org/10.1097/ju.0000000000001912) (2021)
- *Also faced in:* [Radiology](radiology.md)
- <sub>`urolog-020`, checked by an AI acting as a specialist</sub>

**Start immunotherapy after surgery for higher-risk clear cell kidney cancer?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Surveillance only / Pembrolizumab / Pembrolizumab plus belzutifan
- *It depends on:* tumor stage and grade, node status, removed metastases, autoimmune disease, anemia or low oxygen, pregnancy potential
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* NCCN: kidney cancer; FDA: belzutifan label
- *Documents:* [Renal Mass and Localized Renal Cancer: Evaluation, Management, and Follow-Up: AUA Guideline:…](https://doi.org/10.1097/ju.0000000000001911) (2021); [Adjuvant therapy for renal cell carcinoma: 2023 Canadian Kidney Cancer Forum consensus…](https://doi.org/10.5489/cuaj.8381) (2023)
- <sub>`urolog-021`, checked by an AI acting as a specialist</sub>

**Take out part or all of the kidney for a kidney cancer larger than 4 cm?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Partial kidney removal / Whole kidney removal / Active surveillance if life expectancy is short
- *It depends on:* size and complexity score, vein or fat invasion on scan, other kidney normal, kidney function and urine protein, bleeding risk, inherited syndrome
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AUA: renal mass and localized renal cancer; NCCN: kidney cancer
- *Documents:* [Renal Mass and Localized Renal Cancer: Evaluation, Management, and Follow-Up: AUA Guideline:…](https://doi.org/10.1097/ju.0000000000001911) (2021)
- <sub>`urolog-140`, checked by an AI acting as a specialist</sub>

**Treat or watch a fatty benign kidney tumor that has not bled?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with yearly imaging / Planned embolization / Everolimus in tuberous sclerosis / Partial kidney removal
- *It depends on:* size and growth, blood vessel bulge size, tuberous sclerosis, pregnancy planned or current, blood thinner use, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* TSC Alliance: tuberous sclerosis surveillance and management; FDA: everolimus label
- *Documents:* [Clinical practice recommendations for kidney involvement in tuberous sclerosis complex: a…](https://doi.org/10.1038/s41581-024-00818-0) (2024); [Updated International Tuberous Sclerosis Complex Diagnostic Criteria and Surveillance and…](https://doi.org/10.1016/j.pediatrneurol.2021.07.011) (2021)
- <sub>`urolog-141`, checked by an AI acting as a specialist</sub>

**Use focused radiation for a kidney cancer in someone unfit for surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Focused radiation / Heat or cold ablation / Active surveillance / Watch for symptoms only
- *It depends on:* tumor size and place, bowel close by, kidney function, blood thinner use, growth on scans, life expectancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: kidney cancer
- <sub>`urolog-142`, checked by an AI acting as a specialist</sub>

**Switch from watching a small kidney mass to treating it?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Keep watching / Biopsy now / Ablate / Operate
- *It depends on:* growth rate, current size, new invasion or spread on scan, biopsy result, health change, patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: renal mass and localized renal cancer
- *Documents:* [Renal Mass and Localized Renal Cancer: Evaluation, Management, and Follow-up: AUA Guideline:…](https://doi.org/10.1097/ju.0000000000001912) (2021)
- <sub>`urolog-143`, checked by an AI acting as a specialist</sub>

**How often to scan after kidney cancer is removed, and when to stop?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Chest and abdomen scans twice a year / Yearly scans / Stop routine scans
- *It depends on:* stage and grade, cell type, margin, kidney function, years without cancer, life expectancy
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AUA: renal mass and localized renal cancer; ACR: renal cell carcinoma follow-up
- *Documents:* [Renal Mass and Localized Renal Cancer: Evaluation, Management, and Follow-up: AUA Guideline:…](https://doi.org/10.1097/ju.0000000000001912) (2021)
- <sub>`urolog-144`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Kidney stone</b> (23)</summary>

**Admit a patient with kidney stone pain, or send home with pain relief?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Discharge with follow-up / Observe in the emergency department / Admit and call urology
- *It depends on:* fever, single or transplanted kidney, creatinine, uncontrolled pain, vomiting, pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: surgical management of kidney and ureteral stones
- *Documents:* [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026) Part I: Evaluation and…](https://doi.org/10.1097/ju.0000000000004842) (2026); [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026). Part II: Evaluation…](https://doi.org/10.1097/ju.0000000000004843) (2026); [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026). Part III: Treatment…](https://doi.org/10.1097/ju.0000000000004844) (2026)
- <sub>`urolog-022`, checked by an AI acting as a specialist</sub>

**Order genetic testing in a patient with early, frequent or two-sided kidney stones?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat urine tests and stone analysis first / Gene panel now / Gene panel plus kidney specialist referral
- *It depends on:* age at first stone, urine oxalate level, cystine crystals, calcium deposits in the kidney, falling eGFR, relatives with stones, bowel disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: medical management of kidney stones
- *Documents:* [Medical Management of Kidney Stones: AUA Guideline (2026) Part I: Evaluation of Patients With…](https://doi.org/10.1097/ju.0000000000005227) (2026)
- <sub>`urolog-146`, checked by an AI acting as a specialist</sub>

**Repeat imaging on the morning of stone surgery, or go ahead on the old scan?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* X-ray this morning / Repeat low-dose CT / Go ahead on the old scan
- *It depends on:* weeks since last scan, stone size and place, pain stopped, stone seen on plain X-ray, stent in place, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: Surgical management of stones
- <sub>`urolog-306`, draft</sub>

**Is sepsis after stone surgery likely enough to keep this patient overnight?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Keep overnight with close checks / Go home with a next-day call / Repeat blood tests before deciding
- *It depends on:* urine culture before surgery, infection stone, operating time, diabetes, older age, fever in recovery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: Surgical management of stones
- <sub>`urolog-309`, draft</sub>

**Dissolve a likely uric acid stone with alkali tablets, or remove it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Alkali tablets with repeat scan / Ureteroscopy or shock wave lithotripsy / Stent plus alkali tablets
- *It depends on:* stone density on CT, urine pH, blockage or infection, stone size, potassium and kidney function, ability to test urine at home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: medical management of kidney stones; CUA: kidney stone evaluation and medical management
- *Documents:* [Medical Management of Kidney Stones: AUA Guideline (2026) Part I: Evaluation of Patients With…](https://doi.org/10.1097/ju.0000000000005227) (2026); [Medical Management of Kidney Stones: AUA Guideline (2026) Part II: Treatment and Follow-up of…](https://doi.org/10.1097/ju.0000000000005228) (2026)
- <sub>`urolog-147`, checked by an AI acting as a specialist</sub>

**Drain tonight or remove the stone first when a stone blocks an only kidney without fever?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ureteral stent tonight / Nephrostomy tube tonight / Urgent ureteroscopy with stone removal if stable and not infected
- *It depends on:* urine output, potassium, creatinine rise, hidden infection signs, stone size and place, anesthesia and bleeding risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: surgical management of kidney and ureteral stones
- *Documents:* [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026) Part I: Evaluation and…](https://doi.org/10.1097/ju.0000000000004842) (2026); [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026). Part II: Evaluation…](https://doi.org/10.1097/ju.0000000000004843) (2026); [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026). Part III: Treatment…](https://doi.org/10.1097/ju.0000000000004844) (2026)
- <sub>`urolog-145`, checked by an AI acting as a specialist</sub>

**Go back for stone fragments left after surgery, or watch them?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with scans and stone prevention / Repeat ureteroscopy / Shock wave lithotripsy
- *It depends on:* fragment size and place, infection stone, pain or blockage, single kidney, metabolic stone disease, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: surgical management of kidney and ureteral stones
- *Documents:* [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026) Part I: Evaluation and…](https://doi.org/10.1097/ju.0000000000004842) (2026); [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026). Part II: Evaluation…](https://doi.org/10.1097/ju.0000000000004843) (2026); [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026). Part III: Treatment…](https://doi.org/10.1097/ju.0000000000004844) (2026)
- <sub>`urolog-148`, checked by an AI acting as a specialist</sub>

**Pull out a ureteral stent left in for many months, or stage its removal?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Simple removal by cystoscopy / CT then combined crust removal and stent removal / Nephrostomy tube first, then staged removal
- *It depends on:* months in place, crust on CT, stone at the kidney or bladder end, urine infection, kidney function, stent break
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: surgical management of kidney and ureteral stones
- *Documents:* [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026) Part I: Evaluation and…](https://doi.org/10.1097/ju.0000000000004842) (2026); [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026). Part II: Evaluation…](https://doi.org/10.1097/ju.0000000000004843) (2026); [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026). Part III: Treatment…](https://doi.org/10.1097/ju.0000000000004844) (2026)
- <sub>`urolog-149`, checked by an AI acting as a specialist</sub>

**Remove a large branched infection stone in a frail patient, or manage it without surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Staged keyhole removal through the back / Removal of a barely working kidney / Long-term antibiotic and monitoring without surgery
- *It depends on:* sepsis episodes, kidney function on each side, frailty and anesthesia risk, spinal deformity, spread of stone, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: surgical management of kidney and ureteral stones
- *Documents:* [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026) Part I: Evaluation and…](https://doi.org/10.1097/ju.0000000000004842) (2026); [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026). Part II: Evaluation…](https://doi.org/10.1097/ju.0000000000004843) (2026); [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026). Part III: Treatment…](https://doi.org/10.1097/ju.0000000000004844) (2026)
- <sub>`urolog-150`, checked by an AI acting as a specialist</sub>

**Treat a kidney stone that causes no symptoms, or watch it?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch with regular scans / Shock wave lithotripsy or ureteroscopy / Remove it during surgery for another stone
- *It depends on:* stone size and growth, past infection, single kidney, job such as pilot, planned pregnancy or remote travel, another stone already being treated
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: surgical management of kidney and ureteral stones
- *Documents:* [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026) Part I: Evaluation and…](https://doi.org/10.1097/ju.0000000000004842) (2026); [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026). Part II: Evaluation…](https://doi.org/10.1097/ju.0000000000004843) (2026); [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026). Part III: Treatment…](https://doi.org/10.1097/ju.0000000000004844) (2026)
- <sub>`urolog-151`, checked by an AI acting as a specialist</sub>

**Wait for a ureteral stone to pass, or remove it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Wait with pain relief / Wait with an alpha-blocker / Ureteroscopy / Shock wave lithotripsy
- *It depends on:* stone size, stone location, infection, single kidney, kidney function, weeks of symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: surgical management of kidney and ureteral stones; CUA: ureteral stones
- *Documents:* [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026) Part I: Evaluation and…](https://doi.org/10.1097/ju.0000000000004842) (2026)
- <sub>`urolog-023`, checked by an AI acting as a specialist</sub>

**Watch, stent or remove a ureteral stone during pregnancy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Wait with pain relief / Ureteroscopy / Ureteral stent or nephrostomy tube
- *It depends on:* fever, pain control, single kidney, gestational age, stone size, uterine contractions
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: surgical management of kidney and ureteral stones
- *Documents:* [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026) Part I: Evaluation and…](https://doi.org/10.1097/ju.0000000000004842) (2026); [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026). Part II: Evaluation…](https://doi.org/10.1097/ju.0000000000004843) (2026); [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026). Part III: Treatment…](https://doi.org/10.1097/ju.0000000000004844) (2026)
- <sub>`urolog-025`, checked by an AI acting as a specialist</sub>

**Which procedure for a kidney stone that needs removal?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ureteroscopy / Shock wave lithotripsy / Keyhole removal through the back
- *It depends on:* total stone size, lower pole location, stone density on CT, kidney anatomy, bleeding risk, body size
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: surgical management of kidney and ureteral stones
- *Documents:* [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026) Part I: Evaluation and…](https://doi.org/10.1097/ju.0000000000004842) (2026); [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026). Part II: Evaluation…](https://doi.org/10.1097/ju.0000000000004843) (2026)
- <sub>`urolog-024`, checked by an AI acting as a specialist</sub>

**Which treatment for a child's kidney or ureteral stone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with pain relief, with or without an alpha-blocker / Shock wave lithotripsy / Ureteroscopy / Keyhole removal through the back
- *It depends on:* stone size and place, age and size of child, kidney anatomy, infection, single kidney, cystine or other inherited disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: surgical management of kidney and ureteral stones
- *Documents:* [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026) Part I: Evaluation and…](https://doi.org/10.1097/ju.0000000000004842) (2026); [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026). Part II: Evaluation…](https://doi.org/10.1097/ju.0000000000004843) (2026); [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026). Part III: Treatment…](https://doi.org/10.1097/ju.0000000000004844) (2026)
- <sub>`urolog-152`, checked by an AI acting as a specialist</sub>

**Go ahead, treat first or postpone stone surgery when the urine culture is positive?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Culture-guided antibiotic course then surgery / Short antibiotic lead-in and surgery as booked / Drain first if ill and postpone stone removal
- *It depends on:* fever or symptoms, organism and resistance, stent or nephrostomy tube in place, suspected infection stone, planned procedure, stone blocking the kidney
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: surgical management of kidney and ureteral stones
- *Documents:* [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026) Part I: Evaluation and…](https://doi.org/10.1097/ju.0000000000004842) (2026); [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026). Part II: Evaluation…](https://doi.org/10.1097/ju.0000000000004843) (2026); [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026). Part III: Treatment…](https://doi.org/10.1097/ju.0000000000004844) (2026)
- <sub>`urolog-153`, checked by an AI acting as a specialist</sub>

**Leave a stent after ureteroscopy for a stone, or finish without one?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No stent / Short-term stent on a string removed at home / Stent removed later by cystoscopy
- *It depends on:* ureter injury or swelling, single kidney, stone left behind, second procedure planned, infection, stent placed before surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: surgical management of kidney and ureteral stones
- *Documents:* [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026) Part I: Evaluation and…](https://doi.org/10.1097/ju.0000000000004842) (2026); [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026). Part II: Evaluation…](https://doi.org/10.1097/ju.0000000000004843) (2026); [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026). Part III: Treatment…](https://doi.org/10.1097/ju.0000000000004844) (2026)
- <sub>`urolog-154`, checked by an AI acting as a specialist</sub>

**Pause the blood thinner for stone surgery, or operate while it continues?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Ureteroscopy with the blood thinner continued / Pause it for the planned procedure / Stent now and operate when pausing is safe
- *It depends on:* reason for blood thinner, recent heart stent or clot, stone size, planned procedure, kidney function, infection or blockage
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: surgical management of kidney and ureteral stones
- *Documents:* [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026) Part I: Evaluation and…](https://doi.org/10.1097/ju.0000000000004842) (2026); [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026). Part II: Evaluation…](https://doi.org/10.1097/ju.0000000000004843) (2026); [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026). Part III: Treatment…](https://doi.org/10.1097/ju.0000000000004844) (2026)
- <sub>`urolog-155`, checked by an AI acting as a specialist</sub>

**Treat stones on both sides in one operation, or one side at a time?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat both today / Treat the worse side and rebook / Stent one side and finish the other
- *It depends on:* stone size each side, operating time, infected urine, kidney function, trouble on the first side, travel burden
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: Surgical management of stones
- <sub>`urolog-307`, draft</sub>

**Stretch a tight ureter to reach the stone, or stop and leave a stent?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Leave a stent and return later / Stretch gently with a balloon / Change to a smaller scope
- *It depends on:* resistance felt, narrowing on earlier scans, stone urgency, child or adult, wall injury seen, smaller scope ready
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* AUA: Surgical management of stones
- <sub>`urolog-308`, draft</sub>

**Which relief for pain and urgency from a new ureteral stent?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Alpha-blocker / Add a bladder-relaxing drug / Remove or change the stent early / Test for infection or a moved stent first
- *It depends on:* fever, urine culture, stent position, leftover urine volume, days until planned removal, low blood pressure or memory problems
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: surgical management of kidney and ureteral stones
- *Documents:* [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026) Part I: Evaluation and…](https://doi.org/10.1097/ju.0000000000004842) (2026); [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026). Part II: Evaluation…](https://doi.org/10.1097/ju.0000000000004843) (2026); [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026). Part III: Treatment…](https://doi.org/10.1097/ju.0000000000004844) (2026)
- <sub>`urolog-156`, checked by an AI acting as a specialist</sub>

**Start a drug to prevent recurrent calcium stones, or continue diet changes alone?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Diet and fluids alone / Add potassium citrate / Add a thiazide-type diuretic / Add allopurinol
- *It depends on:* 24-hour urine calcium, urine citrate, urine uric acid, blood potassium, recurrence rate, gout
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: medical management of kidney stones
- *Documents:* [Medical Management of Kidney Stones: AUA Guideline (2026) Part II: Treatment and Follow-up of…](https://doi.org/10.1097/ju.0000000000005228) (2026)
- <sub>`urolog-026`, checked by an AI acting as a specialist</sub>

**Send a patient home the same day after keyhole kidney stone surgery?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home the same day with a next-day call / Stay overnight / Step up to ICU when sepsis is suspected
- *It depends on:* bleeding and hemoglobin, infection stone or positive culture, fever or fast pulse, kidney tube or stent, pain control, help and distance from hospital
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: surgical management of kidney and ureteral stones
- <sub>`urolog-282`, draft</sub>

**Scan again or accept the report when a patient says the ureteral stone has passed?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Accept and send the stone for testing / Ultrasound with a plain X-ray / Low-dose CT
- *It depends on:* stone caught and seen, pain gone, first stone size, kidney swelling before, pregnancy or radiation concern, single kidney
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: Surgical management of stones
- <sub>`urolog-305`, draft</sub>

</details>

<details>
<summary><b>Low testosterone</b> (2)</summary>

**Start testosterone in a man with past prostate cancer and low testosterone?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Do not start and treat symptoms another way / Start with close PSA checks after oncology agrees / Wait for more cancer-free time
- *It depends on:* cancer treatment type, grade group, PSA trend, years since treatment, active surveillance, symptom burden, heart and clot history
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: testosterone deficiency; FDA: testosterone label
- *Documents:* [Testosterone Therapy in Men With Hypogonadism: An Endocrine Society Clinical Practice Guideline](https://www.endocrine.org/clinical-practice-guidelines/testosterone-therapy) (2018)
- <sub>`urolog-157`, checked by an AI acting as a specialist</sub>

**Continue, reduce or stop testosterone when red blood cell levels or PSA rise?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Lower the dose or change the form / Pause and recheck / Stop / Continue and refer for PSA rise
- *It depends on:* hematocrit, PSA change, blood pressure, clot history, sleep apnea, symptom benefit
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: testosterone deficiency; FDA: testosterone label
- *Documents:* [Testosterone Therapy in Men With Hypogonadism: An Endocrine Society Clinical Practice Guideline](https://www.endocrine.org/clinical-practice-guidelines/testosterone-therapy) (2018)
- <sub>`urolog-027`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Male infertility</b> (5)</summary>

**Order hormone and gene tests after a low sperm count, or repeat the semen test first?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat semen test first / Hormone tests only / Hormone tests plus chromosome and Y chromosome tests / Cystic fibrosis gene test
- *It depends on:* sperm concentration, testis size, follicle-stimulating hormone, absent vas deferens, repeated miscarriage, testosterone use, partner age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/ASRM: male infertility
- *Documents:* [Updates to Male Infertility: AUA/ASRM Guideline (2024)](https://doi.org/10.1097/ju.0000000000004180) (2024)
- <sub>`urolog-158`, checked by an AI acting as a specialist</sub>

**Repair a varicocele, or go straight to assisted reproduction?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repair varicocele / Insemination or in vitro fertilization / Repair then assisted reproduction / Keep trying and repeat the semen test
- *It depends on:* varicocele felt on exam, semen quality, partner age and ovarian reserve, years of trying, cost
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA/ASRM: male infertility
- *Documents:* [Updates to Male Infertility: AUA/ASRM Guideline (2024)](https://doi.org/10.1097/ju.0000000000004180) (2024)
- <sub>`urolog-028`, checked by an AI acting as a specialist</sub>

**Reverse a vasectomy, or retrieve sperm for in vitro fertilization?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vasectomy reversal / Sperm retrieval with in vitro fertilization / Reversal plus sperm freezing / Donor sperm
- *It depends on:* years since vasectomy, partner age and ovarian reserve, past pregnancies together, number of children wanted, cost, prior failed reversal
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: vasectomy
- *Documents:* [Fertility Restoration After Vasectomy: AUA Guideline (2026) Part II](https://doi.org/10.1097/ju.0000000000004862) (2026)
- <sub>`urolog-159`, checked by an AI acting as a specialist</sub>

**Which plan for a man on testosterone or anabolic steroids who wants a child?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop and recheck semen over months / Stop and add a testis-stimulating drug / Freeze any sperm or retrieve sperm early
- *It depends on:* sperm count, months or years of use, partner age, testis size, low mood or fatigue on stopping, other cause of low sperm
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/ASRM: male infertility; AUA: testosterone deficiency
- *Documents:* [Updates to Male Infertility: AUA/ASRM Guideline (2024)](https://doi.org/10.1097/ju.0000000000004180) (2024)
- <sub>`urolog-160`, checked by an AI acting as a specialist</sub>

**Which way to have a child when the semen contains no sperm?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repair the blockage / Needle sperm retrieval with in vitro fertilization / Microsurgical sperm search in the testis / Donor sperm or adoption
- *It depends on:* blocked or non-blocked cause, testis size and hormones, Y chromosome deletion type, partner age, cost, views on donor sperm
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA/ASRM: male infertility; CUA: azoospermia
- *Documents:* [2023 Canadian Urological Association guideline: Evaluation and management of azoospermia](https://doi.org/10.5489/cuaj.8445) (2023)
- <sub>`urolog-161`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Malignant ureteral obstruction</b> (3)</summary>

**Drain kidneys blocked by advanced pelvic cancer, or focus on comfort?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Nephrostomy tube / Ureteral stent / No drainage with comfort care
- *It depends on:* expected survival, further cancer treatment available, potassium and creatinine, symptoms of kidney failure, patient goals, burden of tubes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACR: radiologic management of urinary tract obstruction; ASCO: palliative care for patients with cancer
- *Documents:* [ACR Appropriateness Criteria® Radiologic Management of Urinary Tract Obstruction](https://doi.org/10.1016/j.jacr.2020.01.039) (2020)
- <sub>`urolog-066`, checked by an AI acting as a specialist</sub>

**Which next drainage when a ureteral stent fails in advanced cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Nephrostomy tube / Tougher metal or paired stents / Same stent changed sooner / No more drainage
- *It depends on:* fever, creatinine and urine output, one or both kidneys, bladder invaded by tumor, bleeding risk, expected survival
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: radiologic management of urinary tract obstruction
- *Documents:* [ACR Appropriateness Criteria® Radiologic Management of Urinary Tract Obstruction](https://doi.org/10.1016/j.jacr.2020.01.039) (2020)
- <sub>`urolog-162`, checked by an AI acting as a specialist</sub>

**Stop routine stent or kidney tube changes near the end of life?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Stop changes and give comfort care / Change only for symptoms / Keep the regular schedule
- *It depends on:* expected survival, infections and pain from tubes, travel for changes, kidney failure if stopped, further cancer treatment planned, patient wishes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASCO: palliative care for patients with cancer
- <sub>`urolog-163`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Muscle-invasive bladder cancer</b> (12)</summary>

**Which first step for fever or rising creatinine in the weeks after bladder removal?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Culture, antibiotics and close recheck / Drain the pouch or conduit with a catheter and give antibiotics / Urgent CT for a collection, leak or blocked ureter / Drain a blocked infected kidney now
- *It depends on:* blood pressure and lactate, kidney swelling on ultrasound, stents in place or just removed, pouch or conduit draining, belly pain, days since surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`urolog-271`, draft</sub>

**Send a frail older adult for fitness training before bladder removal, or change the plan?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Operate on schedule / Fitness and nutrition program during drug treatment / Bladder-sparing radiation instead / Comfort-focused treatment
- *It depends on:* frailty score, walking speed, weight loss and albumin, memory, support at home, tumor stage, weeks since diagnosis
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: geriatric oncology; AUA/ASCO/SUO: muscle-invasive bladder cancer
- *Documents:* [Treatment of Non-Metastatic Muscle-Invasive Bladder Cancer: AUA/ASCO/SUO Guideline (2017;…](https://doi.org/10.1097/ju.0000000000003981) (2024)
- <sub>`urolog-165`, checked by an AI acting as a specialist</sub>

**Keep the bladder after drug treatment clears all visible muscle-invasive cancer?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove the bladder as planned / Radiation with chemotherapy / Close surveillance in a trial
- *It depends on:* repeat resection result, MRI or CT, urine and blood tumor DNA, first tumor stage, carcinoma in situ, drugs given, patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA/ASCO/SUO: muscle-invasive bladder cancer; NCCN: bladder cancer
- *Documents:* [Treatment of Non-Metastatic Muscle-Invasive Bladder Cancer: AUA/ASCO/SUO Guideline (2017;…](https://doi.org/10.1097/ju.0000000000003981) (2024)
- <sub>`urolog-164`, checked by an AI acting as a specialist</sub>

**Remove the bladder, or spare it with chemoradiation, for muscle-invasive cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bladder removal with drug treatment / Maximal resection plus chemoradiation / Palliative radiation
- *It depends on:* single or multiple tumors, hydronephrosis, carcinoma in situ, bladder function, fitness for surgery, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA/ASCO/SUO: muscle-invasive bladder cancer; ASTRO: radiation therapy for bladder cancer
- *Documents:* [Treatment of Non-Metastatic Muscle-Invasive Bladder Cancer: AUA/ASCO/SUO Guideline (2017;…](https://doi.org/10.1097/ju.0000000000003981) (2024); [Executive Summary of the American Radium Society Appropriate Use Criteria for Radiation…](https://doi.org/10.1016/j.ijrobp.2020.10.031) (2021); [Radiation Therapy for Bladder Cancer: An ASTRO Clinical Practice Guideline](https://doi.org/10.1016/j.prro.2026.09.001) (2026)
- *Also faced in:* [Oncology](oncology.md)
- <sub>`urolog-029`, checked by an AI acting as a specialist</sub>

**Start immunotherapy after bladder removal when tumor DNA is found in the blood?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start atezolizumab / Start nivolumab by stage / Repeat the tumor DNA test and watch / Imaging surveillance only
- *It depends on:* tumor DNA result, pathologic stage, node status, drugs given before surgery, autoimmune disease, time since surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: bladder cancer; FDA: atezolizumab label
- *Documents:* [10 bladder cancer advances of 2026 patients should know](https://curetoday.com/view/10-bladder-cancer-advances-of-2026-patients-should-know) (2026)
- <sub>`urolog-031`, checked by an AI acting as a specialist</sub>

**Which drug treatment before bladder removal for muscle-invasive cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Enfortumab vedotin plus pembrolizumab or durvalumab / Cisplatin chemotherapy plus durvalumab / Cisplatin chemotherapy alone / Surgery without drugs first
- *It depends on:* kidney function and cisplatin eligibility, hearing loss, nerve damage, heart failure, autoimmune disease, diabetes control
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: bladder cancer; FDA: enfortumab vedotin label
- *Documents:* [FDA approves durvalumab with enfortumab vedotin-ejfv for muscle invasive bladder cancer](https://www.ons.org/publications-research/voice/news-views/11-2026/fda-approves-durvalumab-enfortumab-vedotin-ejfv-muscle-invasive-bladder-cancer) (2026); [New bladder cancer treatment](https://www.labiotech.eu/in-depth/new-bladder-cancer-treatment/) (2026)
- <sub>`urolog-030`, checked by an AI acting as a specialist</sub>

**Which treatment when bladder cancer returns only in the pelvis after bladder removal?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Whole-body drug treatment / Radiation with or without chemotherapy / Surgery in a selected patient / Comfort care
- *It depends on:* proof by biopsy, whole-body scan, drugs already given, past pelvic radiation, kidney function, pain or leg swelling
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: bladder cancer
- <sub>`urolog-166`, checked by an AI acting as a specialist</sub>

**Which urinary diversion at bladder removal: conduit, new bladder or catheterized pouch?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ileal conduit / New bladder joined to the urethra / Catheterized pouch
- *It depends on:* kidney function, cancer at the urethral margin, hand function, bowel disease or radiation, liver function, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA/ASCO/SUO: muscle-invasive bladder cancer
- *Documents:* [Treatment of Non-Metastatic Muscle-Invasive Bladder Cancer: AUA/ASCO/SUO Guideline (2017;…](https://doi.org/10.1097/ju.0000000000003981) (2024)
- <sub>`urolog-067`, checked by an AI acting as a specialist</sub>

**How widely to remove pelvic lymph nodes with the bladder?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Standard both-sided removal / Extended removal up to the aorta / Limited removal in a frail patient
- *It depends on:* nodes on scan, tumor stage, drugs before surgery, past pelvic radiation, clot risk, frailty
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA/ASCO/SUO: muscle-invasive bladder cancer
- *Documents:* [Treatment of Non-Metastatic Muscle-Invasive Bladder Cancer: AUA/ASCO/SUO Guideline (2017;…](https://doi.org/10.1097/ju.0000000000003981) (2024)
- <sub>`urolog-167`, checked by an AI acting as a specialist</sub>

**Treat low bicarbonate after a new bladder or pouch is made from bowel?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drain the pouch more often / Start oral bicarbonate / Admit for fluids and catheter drainage / Recheck without treatment
- *It depends on:* bicarbonate and chloride, kidney function, urine left behind, fatigue or weight loss, type of diversion, bone density
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/ASCO/SUO: muscle-invasive bladder cancer
- *Documents:* [Treatment of Non-Metastatic Muscle-Invasive Bladder Cancer: AUA/ASCO/SUO Guideline (2017;…](https://doi.org/10.1097/ju.0000000000003981) (2024)
- <sub>`urolog-168`, checked by an AI acting as a specialist</sub>

**How to treat a narrowed ureter where it joins the bowel after bladder removal?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Nephrostomy drainage first / Balloon stretch or stent / Open or robotic repair / Watch a mild stable swelling
- *It depends on:* fever, creatinine and split function, months since surgery, length and side, cancer return excluded, past radiation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`urolog-169`, checked by an AI acting as a specialist</sub>

**Home with routine visits, home with close checks, or a care facility after bladder removal?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with routine clinic visit / Home with nursing visits and early blood tests / Rehabilitation or nursing facility / Stay until drinking and pouch care are safe
- *It depends on:* eating and drinking, creatinine, stoma or catheter care skills, walking, length of stay and other illness, help at home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [The LACE Score as a Tool to Identify Radical Cystectomy Patients at Increased Risk of 90-Day…](https://doi.org/10.1159/000447226) (2018)
- <sub>`urolog-283`, draft</sub>

</details>

<details>
<summary><b>Neurogenic bladder</b> (7)</summary>

**Operate tonight for belly pain in a person whose bladder was enlarged with bowel?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bladder CT with contrast now / Surgical exploration now / Catheter drainage and antibiotics with hourly review
- *It depends on:* missed catheterizations, fever or shock, belly tenderness (may be dull with nerve injury), free fluid on scan, leak on bladder CT, shunt in the belly
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`urolog-170`, checked by an AI acting as a specialist</sub>

**Test or repair the bladder before kidney transplant in a person with past bladder disease?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* List without bladder tests / Bladder pressure test and bladder X-ray first / Start self-catheterization before transplant / Enlarge or divert the bladder before transplant
- *It depends on:* cause of kidney failure, urine made each day, past valves or spina bifida, leftover urine, repeated infections, able to self-catheterize
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`urolog-270`, draft</sub>

**Enlarge the bladder with bowel when drugs and botulinum toxin fail to lower its pressure?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bladder enlargement with or without a belly catheter channel / Repeat or change drug and toxin treatment / Urinary conduit / Permanent catheter
- *It depends on:* kidney function trend, bladder pressure and capacity, able and willing to catheterize for life, bowel disease, hand function, latex allergy or shunt
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA/SUFU: adult neurogenic lower urinary tract dysfunction; CUA/PUC: pediatric neurogenic lower urinary tract dysfunction
- *Documents:* [The AUA/SUFU Guideline on Adult Neurogenic Lower Urinary Tract Dysfunction: Treatment and…](https://doi.org/10.1097/ju.0000000000002239) (2021)
- <sub>`urolog-171`, checked by an AI acting as a specialist</sub>

**Operate on an enlarged prostate in a man with Parkinson disease and urinary symptoms?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bladder pressure test before deciding / Prostate procedure / Drug treatment without surgery / Catheter-based drainage
- *It depends on:* signs of multiple system atrophy, blockage on bladder pressure test, urgency or poor emptying, leftover urine, thinking and mobility, blood pressure drops on standing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA/SUFU: adult neurogenic lower urinary tract dysfunction
- *Documents:* [The AUA/SUFU Guideline on Adult Neurogenic Lower Urinary Tract Dysfunction: Treatment and…](https://doi.org/10.1097/ju.0000000000002239) (2021); [The AUA/SUFU Guideline on Adult Neurogenic Lower Urinary Tract Dysfunction: Diagnosis and…](https://doi.org/10.1097/ju.0000000000002235) (2021)
- <sub>`urolog-172`, checked by an AI acting as a specialist</sub>

**Start catheters and a bladder drug soon after birth in spina bifida, or watch closely?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch with early ultrasound and pressure testing / Start intermittent catheters / Catheters plus a bladder-relaxing drug
- *It depends on:* bladder pressure test, leftover urine volume, kidney swelling, reflux, fever infections, family able to catheterize
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CUA/PUC: pediatric neurogenic lower urinary tract dysfunction; Spina Bifida Association: urologic care
- *Documents:* [2023 Canadian Urological Association/Pediatric Urologists of Canada guideline: Pediatric…](https://doi.org/10.5489/cuaj.8390) (2023); [Urologic guidelines for the care and management of people with spina bifida](https://doi.org/10.3233/prm-200712) (2020)
- *Also faced in:* [Rehabilitation medicine](rehabilitation-medicine.md)
- <sub>`urolog-173`, checked by an AI acting as a specialist</sub>

**Which bladder plan for an adult with spinal cord injury or multiple sclerosis who leaks or retains?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Intermittent catheters with a bladder-relaxing drug / Botulinum toxin injection / Suprapubic catheter / Sphincter cut or urinary diversion
- *It depends on:* bladder pressure test result, leftover urine volume, hand function and carer help, kidney swelling or function, urine infections, autonomic dysreflexia
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA/SUFU: adult neurogenic lower urinary tract dysfunction
- *Documents:* [The AUA/SUFU Guideline on Adult Neurogenic Lower Urinary Tract Dysfunction: Treatment and…](https://doi.org/10.1097/ju.0000000000002239) (2021)
- <sub>`urolog-174`, checked by an AI acting as a specialist</sub>

**Order bladder pressure testing for a patient with spinal cord injury or spina bifida?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Bladder pressure testing now / Kidney ultrasound and creatinine only / Continue routine yearly review
- *It depends on:* level of nerve injury, new kidney swelling, creatinine change, repeated febrile infections, new leakage, last test date
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/SUFU: adult neurogenic lower urinary tract dysfunction; CUA/PUC: pediatric neurogenic lower urinary tract dysfunction
- *Documents:* [The AUA/SUFU Guideline on Adult Neurogenic Lower Urinary Tract Dysfunction: Treatment and…](https://doi.org/10.1097/ju.0000000000002239) (2021); [The AUA/SUFU Guideline on Adult Neurogenic Lower Urinary Tract Dysfunction: Diagnosis and…](https://doi.org/10.1097/ju.0000000000002235) (2021)
- *Also faced in:* [Rehabilitation medicine](rehabilitation-medicine.md)
- <sub>`urolog-032`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Overactive bladder</b> (7)</summary>

**Do a cystoscopy for new urgency when the urine culture is negative?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat as overactive bladder first / Cystoscopy with urine cell test / Pelvic exam and leftover urine test, then decide
- *It depends on:* blood in urine, smoking history, age, pelvic radiation, bladder pain, past pelvic mesh surgery, nerve disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/SUFU: overactive bladder
- *Documents:* [The AUA/SUFU Guideline on the Diagnosis and Treatment of Idiopathic Overactive Bladder](https://doi.org/10.1097/ju.0000000000003985) (2024)
- <sub>`urolog-175`, checked by an AI acting as a specialist</sub>

**Start with bladder training, a drug or an office procedure for overactive bladder?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Bladder and pelvic floor training / Training plus a drug / Nerve stimulation or botulinum toxin without trying drugs
- *It depends on:* bother, constipation, fluid and caffeine intake, memory problems, leftover urine volume, other drugs, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/SUFU: overactive bladder
- *Documents:* [The AUA/SUFU Guideline on the Diagnosis and Treatment of Idiopathic Overactive Bladder](https://doi.org/10.1097/ju.0000000000003985) (2024)
- <sub>`urolog-176`, checked by an AI acting as a specialist</sub>

**Which drug, if any, for overactive bladder in an older adult?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bladder training only / Beta-3 agonist / Anticholinergic
- *It depends on:* dementia or memory loss, leftover urine volume, uncontrolled high blood pressure, glaucoma, constipation, other anticholinergic drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/SUFU: overactive bladder; AGS: Beers Criteria
- *Documents:* [The AUA/SUFU Guideline on the Diagnosis and Treatment of Idiopathic Overactive Bladder](https://doi.org/10.1097/ju.0000000000003985) (2024)
- <sub>`urolog-033`, checked by an AI acting as a specialist</sub>

**Which next treatment when bladder training and drugs fail for overactive bladder?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Botulinum toxin injection / Sacral nerve stimulator / Tibial nerve stimulation
- *It depends on:* leftover urine volume, ability to self-catheterize, repeated infections, bowel leakage, dexterity, visit burden
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/SUFU: overactive bladder
- *Documents:* [The AUA/SUFU Guideline on the Diagnosis and Treatment of Idiopathic Overactive Bladder](https://doi.org/10.1097/ju.0000000000003985) (2024)
- <sub>`urolog-034`, checked by an AI acting as a specialist</sub>

**Which treatment for an adult who wakes many times at night to pass urine?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat the cause such as sleep apnea or fluid timing / Bladder or prostate drug / Desmopressin tablets off label with sodium checks
- *It depends on:* night share of urine on a bladder diary, blood sodium, age over 65, heart failure or leg swelling, snoring, evening diuretic or alcohol
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CUA: male lower urinary tract symptoms; AGS: Beers Criteria
- <sub>`urolog-177`, checked by an AI acting as a specialist</sub>

**Add a second drug or change course when one bladder drug only partly helps?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Combine a beta-3 agonist and an anticholinergic / Switch to the other drug type / Move to botulinum toxin or nerve stimulation
- *It depends on:* weeks of use, side effects, leftover urine volume, memory problems, blood pressure, constipation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/SUFU: overactive bladder
- *Documents:* [The AUA/SUFU Guideline on the Diagnosis and Treatment of Idiopathic Overactive Bladder](https://doi.org/10.1097/ju.0000000000003985) (2024)
- <sub>`urolog-178`, checked by an AI acting as a specialist</sub>

**Reprogram, test or replace a nerve stimulator when bladder benefit fades?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Change the program / X-ray and check the lead / Replace the battery or lead / Treat infection first
- *It depends on:* time since implant, battery left, lead checks, new fall or pain, urine infection, settings already tried
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/SUFU: Overactive bladder
- <sub>`urolog-320`, draft</sub>

</details>

<details>
<summary><b>Painful bladder syndrome</b> (3)</summary>

**Do a cystoscopy before treating suspected painful bladder syndrome?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Start treatment without cystoscopy / Office cystoscopy to look for ulcers / Cystoscopy with biopsy under anesthesia
- *It depends on:* age over 50, blood in urine, smoking, small voided volumes, negative cultures, pelvic floor tenderness, failed first treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: interstitial cystitis and bladder pain syndrome
- *Documents:* [(The interpretation of the updated American Urological Association guideline of interstitial…](https://doi.org/10.3760/cma.j.cn112139-20230713-00006) (2024)
- <sub>`urolog-179`, checked by an AI acting as a specialist</sub>

**Which treatment for painful bladder syndrome after diet and stress measures?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pelvic floor physical therapy / Amitriptyline or another tablet / Drug instilled into the bladder / Burn or inject bladder ulcers
- *It depends on:* bladder ulcers seen, pelvic floor tenderness, other pain conditions, memory problems, able to self-catheterize, past treatments
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: interstitial cystitis and bladder pain syndrome; CUA: interstitial cystitis and bladder pain syndrome
- *Documents:* [(The interpretation of the updated American Urological Association guideline of interstitial…](https://doi.org/10.3760/cma.j.cn112139-20230713-00006) (2024); [2025 Canadian Urological Association Guideline: Selected treatment recommendations for…](https://doi.org/10.5489/cuaj.9182) (2025)
- <sub>`urolog-180`, checked by an AI acting as a specialist</sub>

**Continue, stop or avoid pentosan given the risk of retinal damage?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Do not start or stop now / Continue with baseline and regular retinal exams / Switch to another treatment
- *It depends on:* years of use and total dose, retinal disease, eye exam result, reading or night vision trouble, benefit so far, bleeding risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: interstitial cystitis and bladder pain syndrome; FDA: pentosan label
- *Documents:* [(The interpretation of the updated American Urological Association guideline of interstitial…](https://doi.org/10.3760/cma.j.cn112139-20230713-00006) (2024)
- <sub>`urolog-181`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Penile cancer</b> (6)</summary>

**Biopsy a penile sore or plaque that has not healed, or treat as inflammation first?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Biopsy now / Short cream trial then biopsy if not healed / Circumcision with tissue sent to pathology
- *It depends on:* weeks present, firm or ulcerated lesion, tight foreskin, groin nodes, HIV or genital wart history, response to cream
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: penile cancer
- *Documents:* [Penile cancer: ESMO-EURACAN Clinical Practice Guideline for diagnosis, treatment and follow-up](https://doi.org/10.1016/j.esmoop.2024.103481) (2024)
- <sub>`urolog-068`, checked by an AI acting as a specialist</sub>

**Stage the groin nodes surgically in penile cancer when no nodes can be felt?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Sentinel node biopsy / Inguinal node dissection / Surveillance with exam and imaging
- *It depends on:* tumor stage, grade, vessel or nerve invasion, body size limiting exam, imaging findings, ability to attend follow-up
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: penile cancer
- *Documents:* [Penile cancer: ESMO-EURACAN Clinical Practice Guideline for diagnosis, treatment and follow-up](https://doi.org/10.1016/j.esmoop.2024.103481) (2024)
- <sub>`urolog-069`, checked by an AI acting as a specialist</sub>

**Try more treatment or focus on comfort when penile cancer returns in the groin?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Whole-body drugs or a trial / Radiation for local control / Repeat surgery with wound cover / Comfort and wound care
- *It depends on:* site and spread, earlier chemotherapy or radiation, wound, smell or bleeding, vessel at risk, performance status, patient goals
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* NCCN: penile cancer; ASCO: palliative care for patients with cancer
- <sub>`urolog-182`, checked by an AI acting as a specialist</sub>

**Which first step for swollen groin nodes in penile cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Needle biopsy first / Remove groin nodes on both sides / Chemotherapy then surgery / Radiation with chemotherapy
- *It depends on:* node size, fixed or movable, one or both sides, pelvic nodes on scan, tumor grade and stage, fitness for chemotherapy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: penile cancer
- *Documents:* [Penile cancer: ESMO-EURACAN Clinical Practice Guideline for diagnosis, treatment and follow-up](https://doi.org/10.1016/j.esmoop.2024.103481) (2024)
- <sub>`urolog-183`, checked by an AI acting as a specialist</sub>

**Which penis-sparing or partial removal for a penile cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Local or laser removal with circumcision / Glans removal with graft / Partial penis removal / Radiation or implanted seeds
- *It depends on:* depth of invasion, grade, site and size, erection and standing to urinate priorities, ability to attend follow-up, past radiation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: penile cancer
- *Documents:* [Penile cancer: ESMO-EURACAN Clinical Practice Guideline for diagnosis, treatment and follow-up](https://doi.org/10.1016/j.esmoop.2024.103481) (2024)
- <sub>`urolog-184`, checked by an AI acting as a specialist</sub>

**Which treatment for precancer of the penis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Circumcision or local removal / Fluorouracil or imiquimod cream / Laser / Resurface the glans
- *It depends on:* biopsy shows no invasion, size and site, foreskin involved, immune suppression, earlier cream failure, ability to attend follow-up
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: penile cancer
- *Documents:* [Penile cancer: ESMO-EURACAN Clinical Practice Guideline for diagnosis, treatment and follow-up](https://doi.org/10.1016/j.esmoop.2024.103481) (2024)
- <sub>`urolog-185`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Peyronie's disease</b> (1)</summary>

**Which treatment for penile curvature that prevents intercourse?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Observe until stable / Collagenase injections / Plication or grafting surgery / Penile implant
- *It depends on:* months since onset, pain or changing curve, degree of curvature, erectile function, plaque calcification, hourglass narrowing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: Peyronie's disease
- <sub>`urolog-070`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Posterior urethral valves</b> (5)</summary>

**Drain the bladder of a newborn boy with a thick bladder wall before any imaging?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bladder catheter now then bladder X-ray / Same-day ultrasound first / Catheter and transfer to a children's center
- *It depends on:* urine output and stream, breathing trouble, potassium and creatinine trend, signs of sepsis, both kidneys swollen, pediatric urologist on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CUA/PUC: antenatal hydronephrosis
- *Documents:* [Canadian Urological Association/Pediatric Urologists of Canada guideline on the investigation…](https://doi.org/10.5489/cuaj.5094) (2018)
- <sub>`urolog-186`, checked by an AI acting as a specialist</sub>

**Bring in the kidney team early for a boy with valves because kidney failure is likely?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Urology visits with yearly kidney checks / Shared kidney clinic from infancy / Early dialysis and transplant planning
- *It depends on:* lowest creatinine after drainage, first creatinine, urine protein, blood pressure, bladder function, kidney appearance on ultrasound
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [A clinical predictive model of chronic kidney disease in children with posterior urethral…](https://doi.org/10.1007/s00467-018-4078-0) (2019)
- <sub>`urolog-266`, draft</sub>

**Cut the urethral valves first, or open the bladder to the skin, in a newborn?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Valve ablation by scope / Temporary bladder opening on the skin / Keep the catheter until the baby grows
- *It depends on:* birth weight, urethra wide enough for the scope, creatinine after catheter drainage, infection, swelling after drainage, surgical skill on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`urolog-187`, checked by an AI acting as a specialist</sub>

**Offer treatment before birth for a boy with a suspected blocked bladder outlet?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch and plan birth at a children's center / Bladder shunt before birth / Fetal cystoscopy / Comfort-focused care or ending the pregnancy where legal
- *It depends on:* amniotic fluid volume, weeks of pregnancy, fetal kidney appearance, fetal urine results, other anomalies, parents' goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`urolog-188`, checked by an AI acting as a specialist</sub>

**Which bladder treatment when a boy still empties poorly years after valve surgery?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Timed and double voiding / Bladder-relaxing drug or alpha-blocker / Daytime self-catheterization / Overnight catheter drainage
- *It depends on:* leftover urine volume, bladder pressure test, kidney function, urine volume at night, remaining valve tissue, able to self-catheterize
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`urolog-189`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Premature ejaculation and low desire</b> (2)</summary>

**Which first treatment for premature ejaculation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Behavioral or sex therapy / Numbing cream or spray / Daily or on-demand serotonin drug / Erection pill, alone or added
- *It depends on:* lifelong or new, erection problems, antidepressant or tramadol use, bipolar disorder, partner numbness concern, wish for on-demand use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/SMSNA: disorders of ejaculation
- *Documents:* [Disorders of Ejaculation: AUA/SMSNA Guideline (2027)](https://doi.org/10.1097/ju.0000000000005378) (2026)
- <sub>`urolog-190`, checked by an AI acting as a specialist</sub>

**Which step for a man who can no longer ejaculate or takes far too long?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Change or lower the causing drug with its prescriber / Sex therapy / Test and treat low testosterone / Sperm retrieval if a child is wanted
- *It depends on:* new drug such as an antidepressant, low testosterone, nerve disease or diabetes, pelvic surgery, wish for a child, relationship distress
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/SMSNA: disorders of ejaculation
- *Documents:* [Disorders of Ejaculation: AUA/SMSNA Guideline (2027)](https://doi.org/10.1097/ju.0000000000005378) (2026)
- <sub>`urolog-191`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Priapism</b> (5)</summary>

**Is an erection lasting over 4 hours blocking blood flow and in need of drainage now?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drain and inject now / Penile blood gas or ultrasound first / Shunt surgery / Watch a painless non-blocked erection
- *It depends on:* hours of erection, pain and rigidity, penile blood gas, sickle cell disease, injected or oral drugs, trauma
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA/SMSNA: priapism
- *Documents:* [Acute Ischemic Priapism: An AUA/SMSNA Guideline](https://doi.org/10.1097/ju.0000000000002236) (2021)
- <sub>`urolog-035`, checked by an AI acting as a specialist</sub>

**Embolize or watch a painless, partly rigid erection after a groin injury?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with follow-up / Embolization of the leaking artery / Surgical tying of the artery if embolization fails
- *It depends on:* penile blood gas, artery leak on ultrasound, weeks since injury, bother, erectile function, child or adult
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/SMSNA: non-ischemic priapism
- *Documents:* [The Diagnosis and Management of Recurrent Ischemic Priapism, Priapism in Sickle Cell Patients,…](https://doi.org/10.1097/ju.0000000000002767) (2022)
- <sub>`urolog-192`, checked by an AI acting as a specialist</sub>

**Which prevention for painful erections that keep coming back?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat sickle cell disease and triggers / Daily low-dose tadalafil or sildenafil / Hormone-blocking drug / Home injection plan for attacks
- *It depends on:* sickle cell disease, attacks per week, growth finished, wish for children, blood pressure, current hydroxyurea use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/SMSNA: recurrent ischemic priapism
- *Documents:* [The Diagnosis and Management of Recurrent Ischemic Priapism, Priapism in Sickle Cell Patients,…](https://doi.org/10.1097/ju.0000000000002767) (2022)
- <sub>`urolog-193`, checked by an AI acting as a specialist</sub>

**Add a transfusion to penile drainage for priapism in sickle cell disease?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drain now with fluids and pain relief / Drain and add exchange transfusion / Simple transfusion for severe anemia before surgery
- *It depends on:* hours of erection, hemoglobin, response to drainage, chest or brain symptoms, antibodies from past transfusion, surgery planned
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA/SMSNA: priapism in sickle cell disease; NHLBI: sickle cell disease
- *Documents:* [The Diagnosis and Management of Recurrent Ischemic Priapism, Priapism in Sickle Cell Patients,…](https://doi.org/10.1097/ju.0000000000002767) (2022)
- <sub>`urolog-194`, checked by an AI acting as a specialist</sub>

**Shunt now or keep injecting when a painful erection does not settle after drainage?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* More drainage and injection / Shunt at the tip with or without tunneling / Early penile implant after a very long erection
- *It depends on:* hours of erection, phenylephrine doses given, repeat penile blood gas or flow, blood pressure and heart disease, sickle cell disease, wish for future erections
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA/SMSNA: acute ischemic priapism
- *Documents:* [Acute Ischemic Priapism: An AUA/SMSNA Guideline](https://doi.org/10.1097/ju.0000000000002236) (2021)
- <sub>`urolog-195`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Prostate cancer</b> (21)</summary>

**Watch, test further or treat when cancer is found in tissue removed for an enlarged prostate?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* PSA follow-up / MRI and biopsy of the remaining prostate / Surgery or radiation
- *It depends on:* grade group, share of tissue with cancer, PSA after surgery, life expectancy, inherited cancer gene, urine leakage risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA/ASTRO: clinically localized prostate cancer
- *Documents:* [Clinically Localized Prostate Cancer: AUA/ASTRO Guideline, Part I: Introduction, Risk…](https://doi.org/10.1097/ju.0000000000002757) (2022); [Clinically Localized Prostate Cancer: AUA/ASTRO Guideline, Part II: Principles of Active…](https://doi.org/10.1097/ju.0000000000002758) (2022)
- <sub>`urolog-104`, checked by an AI acting as a specialist</sub>

**Is this localized prostate cancer likely to spread or kill within 10 years, judged from the biopsy slide?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Discuss surveillance / Keep standard treatment plan / Discuss stronger treatment
- *It depends on:* grade group, PSA, tumor stage, digital biopsy slide pattern, percent positive cores, age
- *AI:* ▲ informs. Today: authorized product, such as ArteraAI Prostate
- *Guidance to check:* AUA/ASTRO: clinically localized prostate cancer; NCCN: prostate cancer
- *Documents:* [Clinically Localized Prostate Cancer: AUA/ASTRO Guideline Amendment (2026)](https://doi.org/10.1097/ju.0000000000005060) (2026)
- <sub>`urolog-036`, checked by an AI acting as a specialist</sub>

**Order a prostate-specific PET scan or CT and bone scan to stage new higher-risk prostate cancer?**

- *When:* Risk and prognosis · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Prostate-specific PET scan / CT and bone scan / No further staging
- *It depends on:* grade group, PSA, tumor stage, MRI lymph node findings, bone pain, scan access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/ASTRO: clinically localized prostate cancer; NCCN: prostate cancer
- *Documents:* [Clinically Localized Prostate Cancer: AUA/ASTRO Guideline Amendment (2026)](https://doi.org/10.1097/ju.0000000000005060) (2026)
- *Also faced in:* [Oncology](oncology.md), [Radiology](radiology.md)
- <sub>`urolog-037`, checked by an AI acting as a specialist</sub>

**Repeat the biopsy early to confirm low-risk prostate cancer before settling on surveillance?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* MRI and targeted biopsy within months / Full repeat biopsy within a year / Start scheduled follow-up without early biopsy
- *It depends on:* MRI before first biopsy, PSA density, number and length of positive cores, inherited variant, Black ancestry, life expectancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/ASTRO: clinically localized prostate cancer; NCCN: prostate cancer
- *Documents:* [Clinically Localized Prostate Cancer: AUA/ASTRO Guideline, Part II: Principles of Active…](https://doi.org/10.1097/ju.0000000000002758) (2022)
- <sub>`urolog-196`, checked by an AI acting as a specialist</sub>

**Is this low-risk prostate cancer safe to watch, or is there good reason to treat it now?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Active surveillance / Confirm with MRI and targeted biopsy first / Surgery or radiation / Watch for symptoms only when life expectancy is short
- *It depends on:* PSA density, number and length of positive cores, MRI finding, inherited variant, life expectancy, able to attend follow-up, patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA/ASTRO: clinically localized prostate cancer; NCCN: prostate cancer
- *Documents:* [Clinically Localized Prostate Cancer: AUA/ASTRO Guideline, Part I: Introduction, Risk…](https://doi.org/10.1097/ju.0000000000002757) (2022); [Clinically Localized Prostate Cancer: AUA/ASTRO Guideline, Part II: Principles of Active…](https://doi.org/10.1097/ju.0000000000002758) (2022)
- <sub>`urolog-260`, draft</sub>

**Order a tumor gene activity test when surveillance or treatment is a close call?**

- *When:* Risk and prognosis · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No test and decide on known facts / Tissue gene activity test / MRI and repeat targeted biopsy first
- *It depends on:* grade group, PSA density, MRI finding, percent positive cores, life expectancy, whether the result would change the plan
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/ASTRO: clinically localized prostate cancer; NCCN: prostate cancer
- *Documents:* [Clinically Localized Prostate Cancer: AUA/ASTRO Guideline, Part I: Introduction, Risk…](https://doi.org/10.1097/ju.0000000000002757) (2022)
- <sub>`urolog-261`, draft</sub>

**Give radiation soon after prostate removal for high-risk findings, or wait for PSA to rise?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch PSA and give early radiation if it rises / Radiation now / Radiation plus hormone therapy now
- *It depends on:* PSA after surgery, cancer at the cut edge, seminal vesicle invasion, grade group, positive nodes, urine control recovered
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AUA/ASTRO: clinically localized prostate cancer; NCCN: prostate cancer
- *Documents:* [Clinically Localized Prostate Cancer: AUA/ASTRO Guideline, Part II: Principles of Active…](https://doi.org/10.1097/ju.0000000000002758) (2022); [The CAPRA-S score: A straightforward tool for improved prediction of outcomes after radical…](https://doi.org/10.1002/cncr.26169) (2011)
- <sub>`urolog-262`, draft</sub>

**List for kidney transplant now when low-risk prostate cancer is under surveillance?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* List now and continue surveillance / MRI and confirming biopsy before listing / Treat the cancer first then list
- *It depends on:* grade group, PSA density, MRI and repeat biopsy result, inherited variant, time on dialysis, expected survival
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* KDIGO: transplant candidate evaluation; AST: cancer before transplant
- *Documents:* [Summary of the Kidney Disease: Improving Global Outcomes (KDIGO) Clinical Practice Guideline…](https://doi.org/10.1097/tp.0000000000003137) (2020)
- <sub>`urolog-269`, draft</sub>

**Choose surgery or radiation with hormone therapy for high-risk localized prostate cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Prostate removal, with later radiation if needed / Radiation with long hormone therapy / Radiation, hormones and abiraterone for very high risk / Watchful waiting if frail
- *It depends on:* grade group, PSA, tumor and node stage, life expectancy, urinary symptoms, bowel disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA/ASTRO: clinically localized prostate cancer; NCCN: prostate cancer
- *Documents:* [Clinically Localized Prostate Cancer: AUA/ASTRO Guideline, Part I: Introduction, Risk…](https://doi.org/10.1097/ju.0000000000002757) (2022)
- <sub>`urolog-039`, checked by an AI acting as a specialist</sub>

**Choose surveillance or treatment for favorable intermediate-risk prostate cancer?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Active surveillance / Surgery / Radiation / Focal therapy in selected men
- *It depends on:* grade group, PSA density, percent positive cores, MRI findings, life expectancy, urinary and sexual priorities
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AUA/ASTRO: clinically localized prostate cancer; NCCN: prostate cancer
- *Documents:* [Clinically Localized Prostate Cancer: AUA/ASTRO Guideline, Part I: Introduction, Risk…](https://doi.org/10.1097/ju.0000000000002757) (2022)
- *Also faced in:* [Oncology](oncology.md)
- <sub>`urolog-038`, checked by an AI acting as a specialist</sub>

**Hold treatment until symptoms in a man over 75 or frail with localized prostate cancer?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Watch and treat only symptoms / Surveillance with planned biopsies / Short radiation course / Hormones plus radiation for high-risk disease
- *It depends on:* life expectancy, frailty and other illness, grade group, PSA level, urinary symptoms, patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA/ASTRO: clinically localized prostate cancer; ASCO: geriatric oncology
- *Documents:* [Clinically Localized Prostate Cancer: AUA/ASTRO Guideline, Part I: Introduction, Risk…](https://doi.org/10.1097/ju.0000000000002757) (2022)
- <sub>`urolog-197`, checked by an AI acting as a specialist</sub>

**Which local treatment when prostate cancer comes back only in the prostate after radiation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Prostate removal / Freezing or focused ultrasound / Repeat focused radiation or seeds / Watch or later hormones
- *It depends on:* proven by biopsy, prostate-specific PET result, PSA doubling time, time since radiation, urinary and bowel function, life expectancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA/ASTRO/SUO: salvage therapy for prostate cancer; NCCN: prostate cancer
- *Documents:* [Salvage Therapy for Prostate Cancer: AUA/ASTRO/SUO Guideline Part III: Salvage Therapy After…](https://doi.org/10.1097/ju.0000000000003890) (2024)
- <sub>`urolog-198`, checked by an AI acting as a specialist</sub>

**Which treatment when only prostate-specific PET shows spread outside the prostate?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Biopsy a doubtful spot first / Curative treatment of prostate and nodes with hormones / Drugs plus focused radiation to each spot / Drugs alone
- *It depends on:* number and site of spots, CT and bone scan findings, doubtful rib or nerve uptake, grade group, life expectancy, bowel and urinary function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: prostate cancer; AUA/ASTRO: clinically localized prostate cancer
- *Documents:* [Clinically Localized Prostate Cancer: AUA/ASTRO Guideline Amendment (2026)](https://doi.org/10.1097/ju.0000000000005060) (2026)
- <sub>`urolog-200`, checked by an AI acting as a specialist</sub>

**Remove the pelvic lymph nodes during prostate removal?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Leave the nodes / Remove a wide set of nodes / Remove a limited set of nodes
- *It depends on:* predicted chance of node spread, grade group, PSA, prostate-specific PET result, clot history, leg swelling risk
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AUA/ASTRO: clinically localized prostate cancer; NCCN: prostate cancer
- *Documents:* [Clinically Localized Prostate Cancer: AUA/ASTRO Guideline, Part I: Introduction, Risk…](https://doi.org/10.1097/ju.0000000000002757) (2022); [Clinically Localized Prostate Cancer: AUA/ASTRO Guideline, Part II: Principles of Active…](https://doi.org/10.1097/ju.0000000000002758) (2022)
- <sub>`urolog-201`, checked by an AI acting as a specialist</sub>

**Spare the erection nerves on both sides, one side or neither during prostate removal?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Spare both sides / Spare one side / Partly spare with margin check in surgery / Remove both sides
- *It depends on:* cancer side and contact with the capsule on MRI, grade group on each side, erections before surgery, age, patient priorities, margin check available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA/ASTRO: clinically localized prostate cancer
- *Documents:* [Clinically Localized Prostate Cancer: AUA/ASTRO Guideline, Part II: Principles of Active…](https://doi.org/10.1097/ju.0000000000002758) (2022)
- <sub>`urolog-202`, checked by an AI acting as a specialist</sub>

**Which radiation plan for prostate cancer that has not spread?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Five-visit focused radiation / Four-week or longer external radiation / Seed implant alone / External radiation plus implant boost
- *It depends on:* risk group, prostate size, urinary symptoms, past prostate resection, inflammatory bowel disease, travel distance
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/ASTRO: clinically localized prostate cancer; NCCN: prostate cancer
- *Documents:* [Clinically Localized Prostate Cancer: AUA/ASTRO Guideline Amendment (2026)](https://doi.org/10.1097/ju.0000000000005060) (2026)
- <sub>`urolog-203`, checked by an AI acting as a specialist</sub>

**Move from surveillance to treatment when PSA, MRI or a repeat biopsy changes?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue surveillance / Early targeted biopsy first / Treat now / Step down to watching for symptoms
- *It depends on:* grade group on repeat biopsy, amount of higher-grade cancer, PSA density, MRI growth, life expectancy, patient anxiety or wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA/ASTRO: clinically localized prostate cancer; NCCN: prostate cancer
- *Documents:* [Clinically Localized Prostate Cancer: AUA/ASTRO Guideline, Part II: Principles of Active…](https://doi.org/10.1097/ju.0000000000002758) (2022)
- <sub>`urolog-204`, checked by an AI acting as a specialist</sub>

**Start erection recovery treatment early after prostate removal, or wait?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Daily or as-needed pill / Vacuum device or penile injection / Wait for natural recovery / Discuss an implant later
- *It depends on:* erections before surgery, nerves spared, nitrate use and heart disease, weeks since surgery, partner and patient goals, pelvic radiation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: erectile dysfunction
- <sub>`urolog-205`, checked by an AI acting as a specialist</sub>

**Tell a man his new prostate cancer result by phone today, by portal or at a visit?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Call today and book a visit / Bring in this week with a partner / Agree before biopsy how results will come
- *It depends on:* his stated wish, grade of cancer, result already released online, support at home, hearing or language needs, visit date
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`urolog-316`, draft</sub>

**Who chases a man on surveillance whose PSA, MRI or repeat biopsy is overdue?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Nurse navigator calls and books / Primary care draws PSA at a booked visit / Visit to agree a lighter plan
- *It depends on:* grade group, months overdue, last PSA trend, reason missed, life expectancy now, who leads follow-up
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/ASTRO: Localized prostate cancer
- <sub>`urolog-317`, draft</sub>

**Send home the same day or keep overnight after keyhole prostate removal?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home this evening with a next-day call / Keep overnight / Stay in nearby lodging
- *It depends on:* pain and nausea, drain output, hemoglobin, walking, caregiver able to handle the catheter, distance from hospital
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`urolog-322`, draft</sub>

</details>

<details>
<summary><b>Prostate cancer screening</b> (4)</summary>

**How long to wait before the next PSA test when the last result was low or normal?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat each year / Repeat every 2 to 4 years / Use a longer gap for a very low PSA / Stop testing
- *It depends on:* last PSA level, age, Black ancestry, family history, inherited variant, life expectancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/SUO: early detection of prostate cancer; ACS: prostate cancer early detection
- *Documents:* [Early Detection of Prostate Cancer: AUA/SUO Guideline Part I: Prostate Cancer Screening](https://doi.org/10.1097/ju.0000000000003491) (2023); [American Cancer Society guideline for the early detection of prostate cancer, 2026](https://doi.org/10.3322/caac.70112) (2026)
- <sub>`urolog-206`, checked by an AI acting as a specialist</sub>

**Offer a PSA blood test to a man aged 55 to 69 at average risk and without symptoms?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Discuss and test / Discuss and defer / Do not test
- *It depends on:* family history, Black ancestry, BRCA variant, life expectancy, earlier PSA results, patient values
- *AI:* ● recommends. Today: early research
- *Guidance to check:* USPSTF: prostate cancer screening; AUA/SUO: early detection of prostate cancer
- *Documents:* [Early Detection of Prostate Cancer: AUA/SUO Guideline Part I: Prostate Cancer Screening](https://doi.org/10.1097/ju.0000000000003491) (2023); [American Cancer Society guideline for the early detection of prostate cancer, 2026](https://doi.org/10.3322/caac.70112) (2026)
- <sub>`urolog-040`, checked by an AI acting as a specialist</sub>

**Start PSA testing before age 55 in a man at higher risk of prostate cancer?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start testing now / Wait until the usual age / Order inherited gene testing first
- *It depends on:* Black ancestry, BRCA or other inherited variant, relatives with prostate cancer, age, life expectancy, patient values
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/SUO: early detection of prostate cancer; NCCN: prostate cancer early detection
- *Documents:* [Early Detection of Prostate Cancer: AUA/SUO Guideline Part I: Prostate Cancer Screening](https://doi.org/10.1097/ju.0000000000003491) (2023)
- <sub>`urolog-041`, checked by an AI acting as a specialist</sub>

**Stop PSA testing in a man over 70 or with serious other illness?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Stop testing / Lengthen the gap between tests / Keep testing in a very healthy man
- *It depends on:* life expectancy, last PSA level, general health, past biopsy results, inherited variant, patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* USPSTF: prostate cancer screening; AUA/SUO: early detection of prostate cancer
- *Documents:* [Early Detection of Prostate Cancer: AUA/SUO Guideline Part I: Prostate Cancer Screening](https://doi.org/10.1097/ju.0000000000003491) (2023); [American Cancer Society guideline for the early detection of prostate cancer, 2026](https://doi.org/10.3322/caac.70112) (2026)
- <sub>`urolog-207`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Prostatitis and pelvic pain</b> (4)</summary>

**Admit a man with fever and a tender prostate, or treat at home?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home on tablets with early review / Admit for intravenous antibiotics / Admit and drain the bladder
- *It depends on:* sepsis signs, unable to pass urine, vomiting, recent biopsy or catheter, resistant bacteria history, diabetes or weak immunity
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`urolog-208`, checked by an AI acting as a specialist</sub>

**Drain a prostate abscess, or continue antibiotics alone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotics with repeat scan / Needle drainage by ultrasound / Drainage through the urethra
- *It depends on:* abscess size on CT or MRI, fever after 2 to 3 days of antibiotics, sepsis, retention, weak immunity, spread beyond the prostate
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`urolog-209`, checked by an AI acting as a specialist</sub>

**Give another antibiotic course for long-term pelvic pain when cultures are negative?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pelvic floor physical therapy and pain care, no antibiotic / Alpha-blocker for urinary symptoms / One antibiotic course if never tried
- *It depends on:* urine cultures, past antibiotic response, pelvic floor tenderness, urinary symptoms, low mood or widespread pain, sexual pain
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: male chronic pelvic pain
- *Documents:* [Male Chronic Pelvic Pain: AUA Guideline: Part II Treatment of Chronic Prostatitis/Chronic…](https://doi.org/10.1097/ju.0000000000004565) (2025)
- <sub>`urolog-210`, checked by an AI acting as a specialist</sub>

**Which next treatment for scrotal pain lasting over 3 months with a normal ultrasound?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drug and physical therapy without surgery / Spermatic cord nerve block / Cutting the cord nerves by microsurgery / Epididymis removal
- *It depends on:* tender spot on exam, relief from a cord nerve block, past vasectomy or hernia repair, back or hip pain, pelvic floor tenderness, mood
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: male chronic pelvic pain
- *Documents:* [Male Chronic Pelvic Pain: AUA Guideline: Part III Treatment of Chronic Scrotal Content Pain](https://doi.org/10.1097/ju.0000000000004566) (2025)
- <sub>`urolog-211`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Raised PSA</b> (11)</summary>

**Add random samples when MRI already shows a target for prostate biopsy?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Target plus samples from the whole prostate / Target plus samples around it / Target only
- *It depends on:* MRI suspicion score, PSA density, prior biopsy, target size and side, surveillance already planned, bleeding risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/SUO: early detection of prostate cancer
- *Documents:* [Updates to Early Detection of Prostate Cancer: AUA/SUO Guideline (2026)](https://doi.org/10.1097/ju.0000000000004995) (2026)
- <sub>`urolog-212`, checked by an AI acting as a specialist</sub>

**Biopsy the prostate when PSA stays raised but MRI shows no clear target?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Biopsy now / Order a blood or urine biomarker test / Repeat PSA and MRI later
- *It depends on:* PSA density, family history, Black ancestry, inherited variant, prior negative biopsy, rectal exam finding
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AUA/SUO: early detection of prostate cancer; NCCN: prostate cancer early detection
- *Documents:* [Updates to Early Detection of Prostate Cancer: AUA/SUO Guideline (2026)](https://doi.org/10.1097/ju.0000000000004995) (2026)
- <sub>`urolog-042`, checked by an AI acting as a specialist</sub>

**Order prostate MRI or a blood or urine marker first when PSA stays high on repeat?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Prostate MRI first / Blood or urine marker first / Biopsy without MRI / Watch PSA without more tests
- *It depends on:* repeat PSA, prostate size, rectal exam, age and family history, MRI access or metal implant, prior biopsy
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AUA/SUO: early detection of prostate cancer; ACR: prostate cancer pretreatment detection
- *Documents:* [Updates to Early Detection of Prostate Cancer: AUA/SUO Guideline (2026)](https://doi.org/10.1097/ju.0000000000004995) (2026)
- <sub>`urolog-213`, checked by an AI acting as a specialist</sub>

**Repeat the prostate biopsy when the first was negative but concern remains?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* MRI then repeat targeted biopsy / Tissue, blood or urine marker to decide / PSA and exam follow-up without biopsy
- *It depends on:* PSA trend and density, MRI target missed or new, number of cores taken, tissue or urine marker result, inherited variant, life expectancy
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AUA/SUO: early detection of prostate cancer
- *Documents:* [Updates to Early Detection of Prostate Cancer: AUA/SUO Guideline (2026)](https://doi.org/10.1097/ju.0000000000004995) (2026)
- <sub>`urolog-214`, checked by an AI acting as a specialist</sub>

**Take the prostate biopsy through the skin or through the rectum?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Through the skin without routine antibiotic / Through the skin with one antibiotic dose / Through the rectum with swab-guided antibiotic / Through the rectum with combined antibiotics
- *It depends on:* earlier infection after biopsy, resistant bacteria on rectal swab, target location, anesthesia access, immune suppression, past rectal surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/SUO: early detection of prostate cancer
- *Documents:* [Updates to Early Detection of Prostate Cancer: AUA/SUO Guideline (2026)](https://doi.org/10.1097/ju.0000000000004995) (2026)
- <sub>`urolog-215`, checked by an AI acting as a specialist</sub>

**Draw the PSA now, or wait some weeks after infection, catheter or biopsy?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Draw now / Wait six to eight weeks / Examine and draw now because cancer looks likely
- *It depends on:* date of infection or catheter, symptoms settled, earlier PSA values, hard area on exam, finasteride use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/SUO: Early detection of prostate cancer
- <sub>`urolog-315`, draft</sub>

**Does this prostate biopsy slide have a spot that needs another look before sign-out as benign?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Sign out as benign / Order special stains / Ask a second pathologist
- *It depends on:* small atypical glands, tissue artifact, cores with scant tissue, PSA, MRI finding
- *AI:* ● recommends. Today: authorized product, such as Paige Prostate
- *Guidance to check:* CAP: prostate biopsy reporting
- <sub>`urolog-044`, checked by an AI acting as a specialist</sub>

**Is this spot on a prostate MRI suspicious enough to report as a biopsy target?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Report as a biopsy target / Report as no target / Repeat the scan for poor quality
- *It depends on:* diffusion signal, lesion size, prostate zone, contrast uptake, image quality, PSA density
- *AI:* ● recommends. Today: authorized product, such as ProstatID
- *Guidance to check:* ACR: prostate MRI reporting
- <sub>`urolog-043`, checked by an AI acting as a specialist</sub>

**Which infection prevention before a prostate biopsy through the rectum?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Single standard antibiotic / Antibiotic chosen from a rectal swab / Two antibiotics / Go through the skin instead
- *It depends on:* recent antibiotics or travel, past infection after biopsy, rectal swab result, allergy, local resistance, skin route available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/SUO: Early detection of prostate cancer
- <sub>`urolog-313`, draft</sub>

**Go ahead with today's prostate biopsy when a blood thinner was taken this morning?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Go ahead / Postpone with a dated stop plan / Ask cardiology before rebooking
- *It depends on:* drug and last dose, reason for it, recent heart stent, urgency of biopsy, number of samples, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: Anticoagulants around urologic procedures
- <sub>`urolog-314`, draft</sub>

**What follow-up when a prostate biopsy shows atypical small glands or high-grade precancer?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Expert slide review / MRI then targeted repeat biopsy / PSA follow-up without early biopsy
- *It depends on:* atypical glands or precancer, number of cores involved, MRI before biopsy, PSA density, expert pathology review, life expectancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/SUO: early detection of prostate cancer
- *Documents:* [Updates to Early Detection of Prostate Cancer: AUA/SUO Guideline (2026)](https://doi.org/10.1097/ju.0000000000004995) (2026)
- <sub>`urolog-216`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Recurrent urinary infection</b> (5)</summary>

**Treat now, wait for culture or give no antibiotic when bladder symptoms return?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Send culture and start treatment / Pain relief while waiting for culture / No antibiotic if urinalysis is negative
- *It depends on:* white cells on urinalysis, fever or flank pain, symptoms unlike past infections, pregnancy, past resistant bacteria, vaginal symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/CUA/SUFU: recurrent urinary tract infections in women
- *Documents:* [Updates to Recurrent Uncomplicated Urinary Tract Infections in Women: AUA/CUA/SUFU Guideline…](https://doi.org/10.1097/ju.0000000000004723) (2026)
- <sub>`urolog-217`, checked by an AI acting as a specialist</sub>

**Give vaginal estrogen to a breast cancer survivor with repeated bladder infections?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Non-hormonal prevention first / Low-dose vaginal estrogen after talking with oncology / Daily or after-sex antibiotic
- *It depends on:* tumor hormone receptor status, aromatase inhibitor use, years since cancer, infection rate, vaginal dryness, failed other prevention
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA/SUFU/AUGS: genitourinary syndrome of menopause; ACOG: vaginal symptoms after breast cancer
- *Documents:* [Executive Summary: The AUA/SUFU/AUGS Guideline on Genitourinary Syndrome of Menopause](https://doi.org/10.1097/spv.0000000000001753) (2025); [Recurrent Uncomplicated Urinary Tract Infections in Women: AUA/CUA/SUFU Guideline (full text)](https://www.auanet.org/documents/Guidelines/PDF/2025%20Guidelines/rUTI%20Update/rUTI%202025%20Unabridged%20Final.pdf) (2025)
- *Also faced in:* [Primary care and prevention](primary-care-and-prevention.md)
- <sub>`urolog-218`, checked by an AI acting as a specialist</sub>

**Which prevention for a woman with repeated culture-proven bladder infections?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaginal estrogen / Methenamine / Cranberry or more fluids / Daily, after-sex or self-start antibiotic
- *It depends on:* menopause, link to sex, culture results, antibiotic allergies, kidney function, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/CUA/SUFU: recurrent urinary tract infections in women
- *Documents:* [Updates to Recurrent Uncomplicated Urinary Tract Infections in Women: AUA/CUA/SUFU Guideline…](https://doi.org/10.1097/ju.0000000000004723) (2026)
- <sub>`urolog-045`, checked by an AI acting as a specialist</sub>

**Which tablet for a resistant bacterial infection when older tablets will not work?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fosfomycin or nitrofurantoin if still active / Newer bladder infection tablet / Oral tebipenem if infection is beyond the bladder / Intravenous drug
- *It depends on:* infection limited to the bladder or beyond, resistance pattern, age and sex, drug allergy, kidney function, heart rhythm risk, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: antimicrobial-resistant gram-negative infections; FDA: tebipenem pivoxil label
- *Documents:* [FDA Approves First Oral Carbapenem Antibiotic for Complicated UTIs](https://www.ajmc.com/view/fda-approves-first-oral-carbapenem-antibiotic-for-complicated-utis) (2026); [Gepotidacin (Blujepa) - A New Antibiotic for Uncomplicated UTI](https://secure.medicalletter.org/TML-issue-1745) (2026)
- <sub>`urolog-219`, checked by an AI acting as a specialist</sub>

**Treat bacteria in the urine, or give no antibiotic, before a urology office procedure?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No testing and no antibiotic / Single preventive dose / Culture then treat before the procedure / Postpone if symptoms are present
- *It depends on:* procedure breaks the bladder lining, catheter or stent in place, urinalysis and culture result, weak immunity, poor bladder emptying, past sepsis
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SUFU/AUA: antibiotic prevention for office procedures; IDSA: asymptomatic bacteriuria
- *Documents:* [The SUFU/AUA Guideline on Antibiotic Prophylaxis for Office-Based Urogynecology and…](https://doi.org/10.1002/nau.70546) (2026); [Clinical Practice Guideline for the Management of Asymptomatic Bacteriuria: 2019 Update by the…](https://doi.org/10.1093/cid/ciy1121) (2019)
- <sub>`urolog-220`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Stress incontinence</b> (6)</summary>

**How to drain the bladder of a man with an artificial urinary sphincter in an emergency?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch off the cuff then pass a small catheter briefly / Ultrasound-guided suprapubic catheter / Wait for urology with no urethral attempt
- *It depends on:* device known to be switched off, retention or need for urine monitoring, years since implant, blood or pain at the opening, sepsis, pelvic radiation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`urolog-221`, checked by an AI acting as a specialist</sub>

**Order bladder pressure testing before surgery for a woman's stress leakage?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Cough test and leftover urine check only / Bladder pressure testing / Treat urgency first and reassess
- *It depends on:* leak seen on cough test, urgency leakage, past leakage surgery, leftover urine volume, nerve disease, severe prolapse
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/SUFU: stress urinary incontinence; CUA: female stress urinary incontinence
- *Documents:* [2024 Canadian Urological Association guideline: Female stress urinary incontinence](https://doi.org/10.5489/cuaj.8751) (2024)
- <sub>`urolog-222`, checked by an AI acting as a specialist</sub>

**Choose a mesh sling or a repair without mesh for a woman having stress leakage surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Synthetic mid-urethral sling / Sling from her own tissue / Stitch suspension of the bladder neck / Bulking injection
- *It depends on:* past mesh problem, urethral injury or fistula repair, pelvic radiation, past failed sling, plans for pregnancy, concern about mesh
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA/SUFU: stress urinary incontinence; CUA: female stress urinary incontinence
- *Documents:* [2024 Canadian Urological Association guideline: Female stress urinary incontinence](https://doi.org/10.5489/cuaj.8751) (2024)
- <sub>`urolog-223`, checked by an AI acting as a specialist</sub>

**When and how to treat urine leakage that persists after prostate surgery?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue pelvic floor therapy / Male sling / Artificial urinary sphincter / Adjustable balloon device
- *It depends on:* months since surgery, pad use, pelvic radiation, urethral narrowing, hand function, bother
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA/GURS/SUFU: incontinence after prostate treatment
- *Documents:* [Updates to Incontinence After Prostate Treatment: AUA/GURS/SUFU Guideline (2024)](https://doi.org/10.1097/ju.0000000000004088) (2024)
- <sub>`urolog-047`, checked by an AI acting as a specialist</sub>

**Loosen the sling now or wait when a woman cannot empty her bladder after sling surgery?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Catheter and recheck within days / Loosen the sling early / Cut the sling later
- *It depends on:* days since surgery, leftover urine volume, able to self-catheterize, pain or bladder injury, sling type, new urgency
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/SUFU: stress urinary incontinence; CUA: female stress urinary incontinence
- *Documents:* [2024 Canadian Urological Association guideline: Female stress urinary incontinence](https://doi.org/10.5489/cuaj.8751) (2024)
- <sub>`urolog-224`, checked by an AI acting as a specialist</sub>

**Remove, revise or watch an artificial urinary sphincter when leakage or pain returns?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove the whole device now / Cystoscopy and scan first / Replace the failed part / Watch with early recheck once infection and erosion are ruled out
- *It depends on:* scrotal redness or pus, cuff seen inside the urethra, fluid loss from the system, years since implant, recent catheter, pelvic radiation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA/GURS/SUFU: incontinence after prostate treatment
- *Documents:* [Updates to Incontinence After Prostate Treatment: AUA/GURS/SUFU Guideline (2024)](https://doi.org/10.1097/ju.0000000000004088) (2024)
- <sub>`urolog-225`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Swollen kidney before birth</b> (5)</summary>

**Which scans does a newborn need when kidney swelling was seen before birth?**

- *When:* Choose tests · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Ultrasound in the first 2 days / Ultrasound after the first week / Bladder dye X-ray plus ultrasound
- *It depends on:* both kidneys affected, dilated ureter, thick bladder wall, single kidney, boy with poor stream, severity on late ultrasound
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AAP: perinatal urinary tract dilation; CUA: antenatal hydronephrosis
- *Documents:* [Perinatal Urinary Tract Dilation: Recommendations on Pre-/Postnatal Imaging, Prophylactic…](https://doi.org/10.1542/peds.2025-071814) (2025); [Canadian Urological Association/Pediatric Urologists of Canada guideline on the investigation…](https://doi.org/10.5489/cuaj.5094) (2018)
- <sub>`urolog-048`, checked by an AI acting as a specialist</sub>

**Give a daily antibiotic to a newborn whose kidney swelling was seen before birth?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No antibiotic with fever advice / Daily antibiotic until imaging is done / Daily antibiotic through the first year
- *It depends on:* severity of swelling after birth, dilated ureter, sex, circumcised or not, bladder wall thickness, reflux found
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: perinatal urinary tract dilation; CUA: antenatal hydronephrosis
- *Documents:* [Perinatal Urinary Tract Dilation: Recommendations on Pre-/Postnatal Imaging, Prophylactic…](https://doi.org/10.1542/peds.2025-071814) (2025); [Canadian Urological Association/Pediatric Urologists of Canada guideline on the investigation…](https://doi.org/10.5489/cuaj.5094) (2018)
- <sub>`urolog-226`, checked by an AI acting as a specialist</sub>

**Operate or keep watching a baby with a blockage where the kidney meets the ureter?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch with repeat ultrasound / Repeat nuclear scan / Surgical repair
- *It depends on:* split kidney function, worsening swelling, fever with infection, single kidney, drainage on nuclear scan, pain
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CUA: antenatal hydronephrosis
- *Documents:* [Canadian Urological Association/Pediatric Urologists of Canada guideline on the investigation…](https://doi.org/10.5489/cuaj.5094) (2018)
- <sub>`urolog-049`, checked by an AI acting as a specialist</sub>

**Puncture a ureterocele in a baby with a double kidney, or choose another plan?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Endoscopic puncture / Watch with or without daily antibiotic / Remove the upper part of the kidney / Join or reimplant the ureters
- *It depends on:* fever infection now, bladder outlet blocked, function of the upper part, reflux into the lower part, position of the ureterocele, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`urolog-227`, checked by an AI acting as a specialist</sub>

**Stop ultrasound follow-up when kidney swelling seen before birth has improved?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop scans with advice on pain and fever / Repeat ultrasound in months / Order a kidney drainage scan
- *It depends on:* severity on last two scans, dilated ureter, age, fever infections, split kidney function, single kidney
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: perinatal urinary tract dilation; CUA: antenatal hydronephrosis
- *Documents:* [Perinatal Urinary Tract Dilation: Recommendations on Pre-/Postnatal Imaging, Prophylactic…](https://doi.org/10.1542/peds.2025-071814) (2025); [Canadian Urological Association/Pediatric Urologists of Canada guideline on the investigation…](https://doi.org/10.5489/cuaj.5094) (2018)
- <sub>`urolog-228`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Testicular cancer</b> (11)</summary>

**Refer a firm testicular lump for urgent surgery planning, or repeat the ultrasound?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Urgent urology visit with tumor markers / Early repeat ultrasound / Treat infection and repeat ultrasound
- *It depends on:* solid lump on ultrasound, tumor markers, lump size, single testis, prior undescended testis, infection signs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: early-stage testicular cancer; NCCN: testicular cancer
- *Documents:* [Diagnosis and Treatment of Early-Stage Testicular Cancer: AUA Guideline Amendment 2023](https://doi.org/10.1097/ju.0000000000003694) (2024)
- <sub>`urolog-050`, checked by an AI acting as a specialist</sub>

**What next when tumor markers stay high after testis removal but scans are clear?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat markers in weeks / Rule out false causes first / Start chemotherapy
- *It depends on:* marker type and rate of fall, expected clearing time, low testosterone, liver disease or cannabis use, lab interference, first pathology
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: early-stage testicular cancer; NCCN: testicular cancer
- *Documents:* [Diagnosis and Treatment of Early-Stage Testicular Cancer: AUA Guideline Amendment 2023](https://doi.org/10.1097/ju.0000000000003694) (2024)
- <sub>`urolog-229`, checked by an AI acting as a specialist</sub>

**Order regular scans, or teach self-exam only, when ultrasound shows tiny calcium specks in a testis?**

- *When:* Risk and prognosis · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Self-exam advice and no scans / Urology visit with exam and risk review / Regular ultrasound for selected high-risk men
- *It depends on:* solid mass, past testicular cancer, undescended testis, family history, small or poorly formed testis, infertility
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: early-stage testicular cancer
- *Documents:* [Diagnosis and Treatment of Early-Stage Testicular Cancer: AUA Guideline Amendment 2023](https://doi.org/10.1097/ju.0000000000003694) (2024)
- <sub>`urolog-267`, draft</sub>

**Bank sperm before surgery, chemotherapy or radiation for testicular cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bank before surgery / Bank before chemotherapy / Decline after counseling
- *It depends on:* treatment planned, urgency of treatment, single testis, semen result, wish for children, age or puberty stage
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AUA: early-stage testicular cancer; ASCO: fertility preservation
- *Documents:* [Fertility Preservation in People With Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco-24-02782) (2025)
- <sub>`urolog-052`, checked by an AI acting as a specialist</sub>

**Node surgery or chemotherapy for nonseminoma with small abdominal nodes?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lymph node surgery / Chemotherapy / Repeat scan in weeks for doubtful nodes
- *It depends on:* tumor markers after testis removal, node size and number, teratoma in the testis, kidney or lung disease, fertility and ejaculation wishes, expert surgeon access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: early-stage testicular cancer; NCCN: testicular cancer
- *Documents:* [Diagnosis and Treatment of Early-Stage Testicular Cancer: AUA Guideline Amendment 2023](https://doi.org/10.1097/ju.0000000000003694) (2024)
- <sub>`urolog-230`, checked by an AI acting as a specialist</sub>

**Operate on, scan or watch a mass left in the abdomen after chemotherapy for testicular cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove the remaining nodes / PET scan then watch or biopsy / Watch with scans / More chemotherapy when markers rise
- *It depends on:* seminoma or nonseminoma, mass size, tumor markers, PET result in seminoma, teratoma in the first tumor, expert surgeon access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CUA: testicular germ cell cancer; NCCN: testicular cancer
- *Documents:* [Canadian Urological Association consensus guideline: Management of testicular germ cell cancer](https://doi.org/10.5489/cuaj.7945) (2022)
- *Also faced in:* [Oncology](oncology.md)
- <sub>`urolog-231`, checked by an AI acting as a specialist</sub>

**Operate or give chemotherapy when testicular cancer returns more than two years later?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove all disease by surgery / Chemotherapy then surgery / Biopsy first then decide
- *It depends on:* single or several sites, tumor markers, biopsy result, teratoma or cancerous change in teratoma, earlier chemotherapy, expert surgeon access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: testicular cancer
- <sub>`urolog-232`, checked by an AI acting as a specialist</sub>

**Watch or treat stage 1 testicular cancer after the testis is removed?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Surveillance / One or two cycles of chemotherapy / Lymph node surgery for nonseminoma / Radiation for seminoma
- *It depends on:* seminoma or nonseminoma, vessel invasion, tumor markers after surgery, ability to attend follow-up, earlier radiation or bowel disease, fertility plans
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: early-stage testicular cancer; NCCN: testicular cancer
- *Documents:* [Diagnosis and Treatment of Early-Stage Testicular Cancer: AUA Guideline Amendment 2023](https://doi.org/10.1097/ju.0000000000003694) (2024)
- <sub>`urolog-051`, checked by an AI acting as a specialist</sub>

**Watch, sample or remove a small testis mass seen on ultrasound but not felt?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat ultrasound within weeks / Explore and spare the testis with quick pathology / Remove the testis
- *It depends on:* mass size and blood flow, tumor markers, other testis, infertility, growth on repeat scan, wish for children
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: early-stage testicular cancer
- *Documents:* [Diagnosis and Treatment of Early-Stage Testicular Cancer: AUA Guideline Amendment 2023](https://doi.org/10.1097/ju.0000000000003694) (2024)
- <sub>`urolog-233`, checked by an AI acting as a specialist</sub>

**Remove a testis with only a scar when germ cell cancer is found in the abdomen?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove it before chemotherapy / Remove it after chemotherapy / Leave it and follow with ultrasound
- *It depends on:* ultrasound scar or calcium, side of nodes, tumor markers, urgency of chemotherapy, other testis, wish for children
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: testicular cancer
- <sub>`urolog-234`, checked by an AI acting as a specialist</sub>

**Start testosterone in a man with low levels after testicular cancer treatment?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start testosterone / Recheck levels later / Fertility-sparing hormone treatment instead
- *It depends on:* two morning testosterone levels, pituitary hormones, symptoms, wish for children soon, hematocrit, heart risk and bone density
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: testosterone deficiency; Endocrine Society: testosterone therapy
- *Documents:* [Testosterone Therapy in Men With Hypogonadism: An Endocrine Society Clinical Practice Guideline](https://www.endocrine.org/clinical-practice-guidelines/testosterone-therapy) (2018)
- <sub>`urolog-235`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Testicular torsion</b> (7)</summary>

**Explore a hard, discolored scrotum in a newborn today, or plan surgery later?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Explore today and fix the other side / Fix the other side in the coming weeks / Watch without surgery
- *It depends on:* normal exam at birth then change, both sides affected, hours since noticed, anesthesia risk, prematurity, blood flow on ultrasound
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`urolog-236`, checked by an AI acting as a specialist</sub>

**Take a boy with sudden testicular pain straight to surgery without ultrasound?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Explore now / Immediate ultrasound with surgeon on the way / Untwist by hand then explore
- *It depends on:* hours of pain, high-riding testis, absent cremasteric reflex, hard swelling, nausea or vomiting, ultrasound delay
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACR: acute scrotal pain imaging
- *Also faced in:* [Emergency medicine](emergency-medicine.md)
- <sub>`urolog-053`, checked by an AI acting as a specialist</sub>

**Transfer a child with likely testicular torsion, or operate at the local hospital?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Operate locally now / Transfer at once without imaging / Untwist by hand then transfer
- *It depends on:* hours of pain, travel time, local surgeon able to explore, local anesthesia for age, untwisting tried, other illness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`urolog-054`, checked by an AI acting as a specialist</sub>

**Fix both testes in a boy whose sudden testis pain keeps coming and going by itself?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Planned fixing of both sides soon / Watch with return-at-once advice / Explore now if pain is present
- *It depends on:* number and length of attacks, sideways testis on exam, nausea, exam between attacks, ultrasound result, activity or sleep trigger
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`urolog-237`, checked by an AI acting as a specialist</sub>

**Operate on a teenager with suspected torsion when no parent can be reached?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Operate under the emergency exception / Take telephone consent from a parent / Operate on the teen's own consent where law allows
- *It depends on:* hours of pain, age, state or provincial consent law, teen's understanding and agreement, calls to parents documented, second doctor available
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: consent for emergency care of children and adolescents
- *Documents:* [Informed Consent in Decision-Making in Pediatric Practice](https://doi.org/10.1542/peds.2016-1485) (2016)
- <sub>`urolog-238`, checked by an AI acting as a specialist</sub>

**Operate tonight or next day when untwisting by hand has relieved a twisted testis?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Fix both testes tonight / Admit and fix both within a day / Explore at once if pain or poor flow remains
- *It depends on:* pain fully gone, normal blood flow on repeat ultrasound, hours of pain, surgeon and room available, able to stay in hospital
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`urolog-239`, checked by an AI acting as a specialist</sub>

**Remove or keep a testis that stays dark after it is untwisted?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove it and fix the other side / Keep it and fix both sides / Open the tight covering, cover with a flap and fix both sides
- *It depends on:* hours of pain, color after warm packs, bleeding from a small cut, age, opposite testis, consent given
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`urolog-240`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Undescended testis</b> (4)</summary>

**When should an infant with an undescended testis be seen by a surgeon?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Refer now / Recheck at 6 months corrected age / Same-day hormone and genetic workup
- *It depends on:* both testes not felt, hypospadias, age corrected for prematurity, testis felt or not, moves down on exam, hernia
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: cryptorchidism; CUA: cryptorchidism
- *Documents:* [Cryptorchidism guideline (2014, validity confirmed 2018 and 2025), listed on the AUA help page](https://helpdesk.auanet.org/hc/en-us/articles/40948838469143-Guidelines) (2025)
- <sub>`urolog-055`, checked by an AI acting as a specialist</sub>

**Order an ultrasound when a boy's testis cannot be felt, or refer for surgery without one?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Refer with no ultrasound for exam under anesthesia and camera surgery / Hormone and chromosome tests when both are absent / Ultrasound only if a uterus or a difference of sex development is in question
- *It depends on:* one or both testes not felt, hypospadias, body size limiting exam, opposite testis enlarged, age, exam repeated when relaxed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: cryptorchidism; CUA: cryptorchidism
- *Documents:* [Cryptorchidism guideline (2014, validity confirmed 2018 and 2025), listed on the AUA help page](https://helpdesk.auanet.org/hc/en-us/articles/40948838469143-Guidelines) (2025)
- <sub>`urolog-242`, checked by an AI acting as a specialist</sub>

**Test for adrenal hyperplasia today when no testis is felt in a newborn who looks male?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Same-day salts, hormone and chromosome tests / Wait for the newborn screen / Recheck the exam in weeks if one testis is felt
- *It depends on:* sodium and potassium, vomiting or poor feeding, weight loss, hypospadias, newborn screen result, family history of infant death
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: cryptorchidism; Endocrine Society: congenital adrenal hyperplasia
- *Documents:* [Cryptorchidism guideline (2014, validity confirmed 2018 and 2025), listed on the AUA help page](https://helpdesk.auanet.org/hc/en-us/articles/40948838469143-Guidelines) (2025)
- <sub>`urolog-241`, checked by an AI acting as a specialist</sub>

**Bring down, remove or leave an undescended testis found after puberty?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bring it down, with or without biopsy / Remove it / Leave it and teach self-exam
- *It depends on:* age, opposite testis normal, wish for children, testis size and position, abnormal cells on biopsy, anesthesia risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CUA: cryptorchidism
- <sub>`urolog-243`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Upper tract urothelial cancer</b> (6)</summary>

**Biopsy with a ureteroscope before treating a likely ureter or kidney-lining cancer?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Ureteroscopy with biopsy / Treat on CT and urine cells alone / Needle biopsy of a solid mass / Urine cells and repeat scan first
- *It depends on:* CT urography findings, urine cancer cells, kidney-sparing option possible, past bladder cancer, bleeding risk, drugs before surgery planned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/SUO: upper tract urothelial carcinoma
- *Documents:* [Diagnosis and Management of Non-Metastatic Upper Tract Urothelial Carcinoma: AUA/SUO Guideline](https://doi.org/10.1097/ju.0000000000003480) (2023)
- <sub>`urolog-244`, checked by an AI acting as a specialist</sub>

**Test for Lynch syndrome in a person with ureter or kidney-lining cancer?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Stain the tumor for missing repair proteins / Inherited gene test at once / Family history review only
- *It depends on:* age at diagnosis, own bowel or womb cancer, family history, tumor protein stain result, tissue available, patient wishes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: genetic and familial high-risk colorectal; AUA/SUO: upper tract urothelial carcinoma
- *Documents:* [Diagnosis and Management of Non-Metastatic Upper Tract Urothelial Carcinoma: AUA/SUO Guideline](https://doi.org/10.1097/ju.0000000000003480) (2023)
- <sub>`urolog-245`, checked by an AI acting as a specialist</sub>

**Give chemotherapy before or after removing the kidney and ureter?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Chemotherapy before surgery / Surgery first then chemotherapy by stage / Surgery first then immunotherapy / Surgery alone
- *It depends on:* biopsy grade, invasion on CT, kidney function now and expected after surgery, hearing or nerve damage, final stage and nodes, fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA/SUO: upper tract urothelial carcinoma; NCCN: bladder cancer
- *Documents:* [Diagnosis and Management of Non-Metastatic Upper Tract Urothelial Carcinoma: AUA/SUO Guideline](https://doi.org/10.1097/ju.0000000000003480) (2023)
- <sub>`urolog-246`, checked by an AI acting as a specialist</sub>

**Remove the whole kidney and ureter, or treat the tumor and keep the kidney?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Kidney and ureter removal / Endoscopic ablation, or mitomycin gel for low-grade tumors / Partial ureter removal / Watch with scans in a very frail patient
- *It depends on:* biopsy grade, tumor size and number, invasion on CT, kidney function, single kidney, Lynch syndrome, frailty
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA/SUO: upper tract urothelial carcinoma; NCCN: bladder cancer
- *Documents:* [Diagnosis and Management of Non-Metastatic Upper Tract Urothelial Carcinoma: AUA/SUO Guideline](https://doi.org/10.1097/ju.0000000000003480) (2023)
- <sub>`urolog-056`, checked by an AI acting as a specialist</sub>

**Give one dose of bladder chemotherapy around kidney and ureter removal?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Dose during surgery before opening the bladder / Dose before the catheter comes out / No dose
- *It depends on:* bladder closed watertight, dye leak test, past bladder cancer, kidney function, drug allergy, timing of catheter removal
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/SUO: upper tract urothelial carcinoma
- *Documents:* [Diagnosis and Management of Non-Metastatic Upper Tract Urothelial Carcinoma: AUA/SUO Guideline](https://doi.org/10.1097/ju.0000000000003480) (2023)
- <sub>`urolog-247`, checked by an AI acting as a specialist</sub>

**How to check a kidney that was spared after treatment of upper tract cancer?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat ureteroscopy with bladder check / CT or MRI urography with bladder check / Remove the kidney if high-grade cancer returns / Stop checks in a frail patient
- *It depends on:* tumor grade, time since treatment, last ureteroscopy result, kidney function and dye risk, single kidney, frailty
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/SUO: upper tract urothelial carcinoma
- *Documents:* [Diagnosis and Management of Non-Metastatic Upper Tract Urothelial Carcinoma: AUA/SUO Guideline](https://doi.org/10.1097/ju.0000000000003480) (2023); [Challenges in Follow-up After Kidney-sparing Surgery for Upper Tract Urothelial Carcinoma:…](https://doi.org/10.1016/j.euo.2025.07.003) (2025)
- <sub>`urolog-248`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Ureteral stents</b> (3)</summary>

**Remove a ureteral stent at home by its string, or in clinic by scope?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pull it at home with phone support / Pull it in clinic / Use a scope in clinic
- *It depends on:* string in place, stone-free on last check, age and comfort, only one kidney, someone at home, distance from care
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: Surgical management of stones
- <sub>`urolog-302`, draft</sub>

**Take the stent out within days of stone surgery, or leave it a week or two?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove within a few days / Remove in one to two weeks / Keep until the next procedure
- *It depends on:* ureter injury or stretching, stone left behind, swelling seen, infection, stent pain, single kidney
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: Surgical management of stones
- <sub>`urolog-303`, draft</sub>

**Who calls a patient whose ureteral stent is past its removal date?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Stent tracking nurse calls and books / Send a certified letter and call the emergency contact / Ask primary care or the emergency department to flag the chart
- *It depends on:* weeks overdue, phone and address valid, missed visits, pregnancy or language barrier, pain or fever, who placed it
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: Surgical management of stones
- <sub>`urolog-304`, draft</sub>

</details>

<details>
<summary><b>Urethral stricture</b> (4)</summary>

**Repair a narrowed urethra in a woman with tissue, or stretch it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Single dilation / Repair with a mouth-lining graft or vaginal flap / Self-dilation
- *It depends on:* stricture confirmed on imaging or scope, number of past dilations, length and position, leakage, scarring skin disease, able to self-catheterize
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: urethral stricture disease
- *Documents:* [Urethral Stricture Disease Guideline Amendment (2023)](https://doi.org/10.1097/ju.0000000000003482) (2023)
- <sub>`urolog-249`, checked by an AI acting as a specialist</sub>

**Stretch or cut a urethral stricture again, or refer for open repair?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Dilation or internal cut / Drug-coated balloon / Open urethral repair / Self-dilation
- *It depends on:* stricture length, location, number of prior dilations, cause, retention, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: male urethral stricture
- *Documents:* [Urethral Stricture Disease Guideline Amendment (2023)](https://doi.org/10.1097/ju.0000000000003482) (2023); [Canadian Urological Association guideline on male urethral stricture](https://doi.org/10.5489/cuaj.6792) (2020); [Optilume drug-coated balloon for anterior urethral stricture: 2-year results of the ROBUST III…](https://doi.org/10.1002/bco2.312) (2024)
- <sub>`urolog-057`, checked by an AI acting as a specialist</sub>

**Take a biopsy and treat lichen sclerosus before repairing the stricture it caused?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Biopsy and strong steroid cream first / Repair with a mouth-lining graft / Open the urethra behind the scrotum / Relieve retention first
- *It depends on:* white scarred skin, length of urethra involved, sore or lump that could be cancer, past skin-flap repair, retention, steroid cream response
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: urethral stricture disease
- *Documents:* [Urethral Stricture Disease Guideline Amendment (2023)](https://doi.org/10.1097/ju.0000000000003482) (2023)
- <sub>`urolog-250`, checked by an AI acting as a specialist</sub>

**Which treatment for scar at the bladder neck after prostate cancer surgery or radiation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stretch or cut by scope / Open or robotic repair / Self-catheterization / Suprapubic tube or urinary diversion
- *It depends on:* radiation given, number of past cuts, urine leakage now, full blockage, cancer recurrence, plan for an artificial sphincter
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: urethral stricture disease
- *Documents:* [Urethral Stricture Disease Guideline Amendment (2023)](https://doi.org/10.1097/ju.0000000000003482) (2023)
- <sub>`urolog-251`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Urinary fistula</b> (3)</summary>

**Repair a hole between bladder and vagina early, or try catheter drainage first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Catheter drainage for weeks / Early repair through the vagina / Delayed repair / Abdominal or robotic repair
- *It depends on:* weeks since surgery or birth, hole size and position, infected or healthy tissue, ureter injury ruled out, past radiation, repair route available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUGS: urogenital fistula after hysterectomy
- *Documents:* [Perioperative Strategies to Prevent Urogenital Fistula After Hysterectomy for Benign…](https://doi.org/10.1097/spv.0000000000001957) (2027)
- <sub>`urolog-252`, checked by an AI acting as a specialist</sub>

**Repair a urinary fistula in radiated tissue, or divert the urine for good?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repair with a healthy tissue flap / Permanent urinary diversion / Nephrostomy tubes for comfort / Catheter drainage and pads
- *It depends on:* cancer recurrence on biopsy, bladder capacity, tissue blood supply, rectum involved, frailty and survival, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`urolog-253`, checked by an AI acting as a specialist</sub>

**Operate on a hole between bowel and bladder, or manage it without surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove the bowel segment and repair the bladder / Stoma to divert stool first / Treat bowel disease with drugs in selected Crohn disease / Antibiotics as needed in a frail patient
- *It depends on:* cause such as diverticulitis, cancer or Crohn disease, colonoscopy result, sepsis or repeated infection, past radiation, frailty, nutrition
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: left-sided diverticulitis
- <sub>`urolog-279`, draft</sub>

</details>

<details>
<summary><b>Urinary retention</b> (8)</summary>

**Which way to drain the bladder when a urethral catheter will not pass?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Curved-tip catheter / Scope-guided catheter by urology / Suprapubic catheter
- *It depends on:* recent prostate or urethral surgery, known stricture, trauma, bladder size on ultrasound, anticoagulation, lower abdominal scars
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CUA: catheter use
- <sub>`urolog-058`, checked by an AI acting as a specialist</sub>

**Order an emergency spine MRI for a woman or young adult with new urinary retention?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Emergency spine MRI / Pelvic exam and ultrasound with drug review first / Brain and spine MRI with neurology review
- *It depends on:* leg weakness or numb saddle area, back pain, bowel change, new opioid or anticholinergic drug, genital sores, pelvic mass or pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: low back pain imaging
- *Documents:* [ACR Appropriateness Criteria® Low Back Pain: 2021 Update](https://doi.org/10.1016/j.jacr.2021.08.002) (2021)
- <sub>`urolog-254`, checked by an AI acting as a specialist</sub>

**Place a catheter now, or wait, when a patient has not passed urine hours after surgery?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Help to the toilet and rescan / Drain once and remove / Place a catheter with a removal date
- *It depends on:* bladder scan volume, hours since last void, pain or urge, spinal anesthesia, able to stand, fluids given
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Catheter-associated urinary tract infection prevention
- <sub>`urolog-292`, draft</sub>

**Which long-term way to drain a bladder that no longer empties?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Self-catheterization / Suprapubic catheter / Urethral catheter / No catheter with leftover urine and kidney checks
- *It depends on:* hand function and eyesight, memory, carer support, urethral scar or damage, sexual activity, blood thinner use, body size
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CUA: catheter use; AUA/SUFU: adult neurogenic lower urinary tract dysfunction
- *Documents:* [The AUA/SUFU Guideline on Adult Neurogenic Lower Urinary Tract Dysfunction: Treatment and…](https://doi.org/10.1097/ju.0000000000002239) (2021)
- <sub>`urolog-255`, checked by an AI acting as a specialist</sub>

**Try removing the catheter within days after sudden urinary retention in an older man?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Start alpha-blocker and try removal / Keep catheter and refer / Teach self-catheterization
- *It depends on:* volume drained, prior retention, prostate size, constipation, new anticholinergic or opioid drugs, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: benign prostatic hyperplasia
- *Documents:* [Management of Lower Urinary Tract Symptoms Attributed to Benign Prostatic Hyperplasia: AUA…](https://doi.org/10.1097/ju.0000000000005098) (2026)
- <sub>`urolog-059`, checked by an AI acting as a specialist</sub>

**Try without a catheter, or keep it until surgery, when retention has damaged the kidneys?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Keep the catheter until a prostate procedure / Teach self-catheterization / Trial without the catheter with close kidney checks
- *It depends on:* creatinine before and after drainage, swelling of both kidneys, volume drained, night-time leakage, prostate size, fitness for surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: benign prostatic hyperplasia
- *Documents:* [Management of Lower Urinary Tract Symptoms Attributed to Benign Prostatic Hyperplasia: AUA…](https://doi.org/10.1097/ju.0000000000005099) (2026)
- <sub>`urolog-256`, checked by an AI acting as a specialist</sub>

**Catheterize more often, or cut drinks, when intermittent catheter volumes run high?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Add one more catheterization / Shift drinks earlier in the day / Add a night drainage plan
- *It depends on:* volume each time, leaks between times, daily fluids, night volume, hand function, kidney swelling
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/SUFU: Adult neurogenic bladder
- <sub>`urolog-293`, draft</sub>

**Admit after draining a very full bladder, or send home with a catheter?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with a catheter and next-day blood tests / Observe for several hours / Admit for fluid and salt replacement
- *It depends on:* urine output per hour, creatinine, sodium and potassium, low standing blood pressure, confusion, help at home
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`urolog-257`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Urine stoma care</b> (1)</summary>

**Which step first when a urine stoma pouch keeps leaking?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Resize the opening and refit / Change to a curved base with a belt / See a stoma nurse this week / Send for surgical review
- *It depends on:* skin soreness, stoma height and folds, opening size, weight change, night drainage, hand function, bulge or hernia beside the stoma
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* WOCN Society: Urostomy care
- <sub>`urolog-321`, draft</sub>

</details>

<details>
<summary><b>Urology operating list</b> (3)</summary>

**Which waiting urology patient gets the next operating room slot?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Take the highest-risk cancer first / Take the blocked or stented kidney first / Fill the gap with a short case / Open an extra list
- *It depends on:* cancer grade and stage, blocked or infected kidney, stent already in and its date, pain and emergency visits, days waiting, operating time needed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`urolog-284`, draft</sub>

**Who gets a canceled cystoscopy slot this week?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Offer to visible blood in urine / Offer to an overdue high-risk check / Offer to an overdue stent removal
- *It depends on:* visible blood in urine, past high-grade tumor, weeks overdue, stent to remove, blood thinner, able to come at short notice
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`urolog-285`, draft</sub>

**Start kidney or ureter surgery when the consent, mark and scan disagree on the side?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Stop until the surgeon confirms on the images / Repeat imaging in the room / Postpone and correct the consent
- *It depends on:* scan viewed in the room, report wording, patient's own account, consent form, both kidneys affected, imaging labels
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Joint Commission: Universal protocol
- <sub>`urolog-286`, draft</sub>

</details>

<details>
<summary><b>Urology referral</b> (1)</summary>

**Which visit does a new urology referral need: this week, within weeks, routine or advice only?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Visit this week / Visit within a few weeks with tests booked first / Routine visit / Advice to the referring clinician without a visit
- *It depends on:* visible blood in urine, testis lump, PSA level and trend, swollen kidney or falling eGFR, retention, age and smoking
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`urolog-274`, draft</sub>

</details>

<details>
<summary><b>Vasectomy</b> (3)</summary>

**Go ahead with vasectomy, or pause, for a man who may want children later?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Go ahead after counseling / Take time to decide / Go ahead with sperm freezing / Choose reversible contraception
- *It depends on:* age, number of children, relationship change, understanding that it is permanent, pressure from others, partner's contraception options
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AUA: vasectomy
- *Documents:* [Vasectomy: AUA Guideline (2026) Part I](https://doi.org/10.1097/ju.0000000000004861) (2026)
- <sub>`urolog-258`, checked by an AI acting as a specialist</sub>

**Clear a man to stop other contraception after his post-vasectomy semen test?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Clear to stop contraception / Repeat the semen test / Repeat the vasectomy
- *It depends on:* sperm seen, moving sperm, sperm concentration, weeks and ejaculations since vasectomy, fresh or mailed sample, earlier test results
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: vasectomy
- *Documents:* [Vasectomy: AUA Guideline (2026) Part I](https://doi.org/10.1097/ju.0000000000004861) (2026)
- <sub>`urolog-071`, checked by an AI acting as a specialist</sub>

**Operate on, scan or watch a scrotum that is swelling after vasectomy?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Support, ice and next-day recheck / Same-day ultrasound / Surgical exploration tonight / Antibiotics if infected
- *It depends on:* speed of swelling, hours since surgery, severe pain, fever or pus, blood thinner use, low blood pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: vasectomy
- *Documents:* [Vasectomy: AUA Guideline (2026) Part I](https://doi.org/10.1097/ju.0000000000004861) (2026)
- <sub>`urolog-259`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Wilms tumor</b> (1)</summary>

**Start kidney ultrasound screening in a child with a syndrome that raises Wilms tumor risk?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Regular kidney ultrasound through early childhood / Ultrasound plus liver tumor blood test / No screening
- *It depends on:* syndrome or gene variant, estimated tumor risk, age, one-sided body overgrowth, absent iris, family history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AACR: childhood cancer predisposition surveillance
- <sub>`urolog-072`, checked by an AI acting as a specialist</sub>

</details>

## Documents behind this page

208 of 318 decisions name a document. When one of these changes, the decisions that use it need another look.

<details>
<summary>See all 104 documents</summary>

| Document | From | Decisions | How far AI read it |
| :--- | :--- | ---: | :--- |
| [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026) Part I: Evaluation and Treatment of Patients With Kidney and/or Ureteral Stones](https://doi.org/10.1097/ju.0000000000004842) (2026) | AUA | 16 | AI read the summary |
| [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026). Part II: Evaluation and Treatment of Patients With Kidney and/or Ureteral Stones](https://doi.org/10.1097/ju.0000000000004843) (2026) | AUA | 15 | AI read the summary |
| [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026). Part III: Treatment of Patients With Kidney and/or Ureteral Stones and Future Directions](https://doi.org/10.1097/ju.0000000000004844) (2026) | AUA | 14 | AI read the summary |
| [2026 Updates to the Diagnosis and Treatment of Non-muscle Invasive Bladder Cancer: AUA/SUO Guideline](https://doi.org/10.1097/ju.0000000000005280) (2027) | AUA/SUO | 13 | AI read the summary |
| [Urotrauma Guideline 2020: AUA Guideline](https://doi.org/10.1097/ju.0000000000001408) (2021) | AUA | 13 | AI read the summary |
| [Clinically Localized Prostate Cancer: AUA/ASTRO Guideline, Part I: Introduction, Risk Assessment, Staging, and Risk-Based Management](https://doi.org/10.1097/ju.0000000000002757) (2022) | AUA/ASTRO | 7 | AI read the summary |
| [Clinically Localized Prostate Cancer: AUA/ASTRO Guideline, Part II: Principles of Active Surveillance, Principles of Surgery, and Follow-Up](https://doi.org/10.1097/ju.0000000000002758) (2022) | AUA/ASTRO | 7 | AI read the summary |
| [Diagnosis and Management of Non-Metastatic Upper Tract Urothelial Carcinoma: AUA/SUO Guideline](https://doi.org/10.1097/ju.0000000000003480) (2023) | AUA/SUO | 6 | AI read the summary |
| [Diagnosis and Treatment of Early-Stage Testicular Cancer: AUA Guideline Amendment 2023](https://doi.org/10.1097/ju.0000000000003694) (2024) | AUA | 6 | AI read the summary |
| [Treatment of Non-Metastatic Muscle-Invasive Bladder Cancer: AUA/ASCO/SUO Guideline (2017; Amended 2020, 2024)](https://doi.org/10.1097/ju.0000000000003981) (2024) | AUA/ASCO/SUO | 6 | AI read the summary |
| [Updates to Early Detection of Prostate Cancer: AUA/SUO Guideline (2026)](https://doi.org/10.1097/ju.0000000000004995) (2026) | AUA/SUO | 6 | AI read the summary |
| [Canadian Urological Association/Pediatric Urologists of Canada guideline on the investigation and management of antenatally detected hydronephrosis](https://doi.org/10.5489/cuaj.5094) (2018) | CUA/PUC | 5 | AI saw it only in search results |
| [Penile cancer: ESMO-EURACAN Clinical Practice Guideline for diagnosis, treatment and follow-up](https://doi.org/10.1016/j.esmoop.2024.103481) (2024) | ESMO-EURACAN | 5 | AI read the summary |
| [Renal Mass and Localized Renal Cancer: Evaluation, Management, and Follow-Up: AUA Guideline: Part I](https://doi.org/10.1097/ju.0000000000001911) (2021) | AUA | 5 | AI read the summary |
| [Renal Mass and Localized Renal Cancer: Evaluation, Management, and Follow-up: AUA Guideline: Part II](https://doi.org/10.1097/ju.0000000000001912) (2021) | AUA | 5 | AI read the summary |
| [The AUA/SUFU Guideline on Adult Neurogenic Lower Urinary Tract Dysfunction: Treatment and Follow-up](https://doi.org/10.1097/ju.0000000000002239) (2021) | AUA/SUFU | 5 | AI read the summary |
| [The AUA/SUFU Guideline on the Diagnosis and Treatment of Idiopathic Overactive Bladder](https://doi.org/10.1097/ju.0000000000003985) (2024) | AUA/SUFU | 5 | AI read the summary |
| [Clinically Localized Prostate Cancer: AUA/ASTRO Guideline Amendment (2026)](https://doi.org/10.1097/ju.0000000000005060) (2026) | AUA/ASTRO | 4 | AI read the summary |
| [Cryptorchidism guideline (2014, validity confirmed 2018 and 2025), listed on the AUA help page](https://helpdesk.auanet.org/hc/en-us/articles/40948838469143-Guidelines) (2025) | AUA | 4 | AI saw it only in search results |
| [Early Detection of Prostate Cancer: AUA/SUO Guideline Part I: Prostate Cancer Screening](https://doi.org/10.1097/ju.0000000000003491) (2023) | AUA/SUO | 4 | AI opened the full text |
| [Management of Lower Urinary Tract Symptoms Attributed to Benign Prostatic Hyperplasia: AUA Guideline (2026) Part II: Medical Management](https://doi.org/10.1097/ju.0000000000005098) (2026) | AUA | 4 | AI read the summary |
| [Management of Lower Urinary Tract Symptoms Attributed to Benign Prostatic Hyperplasia: AUA Guideline (2026) Part III: Procedural/Surgical Management](https://doi.org/10.1097/ju.0000000000005099) (2026) | AUA | 4 | AI read the summary |
| [Urethral Stricture Disease Guideline Amendment (2023)](https://doi.org/10.1097/ju.0000000000003482) (2023) | AUA | 4 | AI read the summary |
| [2024 Canadian Urological Association guideline: Female stress urinary incontinence](https://doi.org/10.5489/cuaj.8751) (2024) | CUA | 3 | AI saw it only in search results |
| [ACR Appropriateness Criteria® Radiologic Management of Urinary Tract Obstruction](https://doi.org/10.1016/j.jacr.2020.01.039) (2020) | ACR | 3 | AI read the summary |
| [American Cancer Society guideline for the early detection of prostate cancer, 2026](https://doi.org/10.3322/caac.70112) (2026) | ACS | 3 | AI read the summary |
| [Perinatal Urinary Tract Dilation: Recommendations on Pre-/Postnatal Imaging, Prophylactic Antibiotics, and Follow-up: Clinical Report](https://doi.org/10.1542/peds.2025-071814) (2025) | AAP | 3 | AI read the summary |
| [Summary of the AUA Guideline on Management of Primary Vesicoureteral Reflux in Children](https://doi.org/10.1016/j.juro.2010.05.065) (2010) | AUA | 3 | AI read the summary |
| [Testosterone Therapy in Men With Hypogonadism: An Endocrine Society Clinical Practice Guideline](https://www.endocrine.org/clinical-practice-guidelines/testosterone-therapy) (2018) | Endocrine Society | 3 | AI saw it only in search results |
| [The Diagnosis and Management of Recurrent Ischemic Priapism, Priapism in Sickle Cell Patients, and Non-Ischemic Priapism: An AUA/SMSNA Guideline](https://doi.org/10.1097/ju.0000000000002767) (2022) | AUA/SMSNA | 3 | AI read the summary |
| [Updates to Male Infertility: AUA/ASRM Guideline (2024)](https://doi.org/10.1097/ju.0000000000004180) (2024) | AUA/ASRM | 3 | AI read the summary |
| [Updates to Microhematuria: AUA/SUFU Guideline (2025)](https://doi.org/10.1097/ju.0000000000004490) (2025) | AUA/SUFU | 3 | AI read the summary |
| [Vasectomy: AUA Guideline (2026) Part I](https://doi.org/10.1097/ju.0000000000004861) (2026) | AUA | 3 | AI read the summary |
| [(The interpretation of the updated American Urological Association guideline of interstitial cystitis/bladder pain syndrome in 2022)](https://doi.org/10.3760/cma.j.cn112139-20230713-00006) (2024) | Chinese authors on AUA guideline | 3 | AI read the summary |
| [ACR Appropriateness Criteria® Low Back Pain: 2021 Update](https://doi.org/10.1016/j.jacr.2021.08.002) (2021) | ACR | 2 | AI read the summary |
| [AUA Statements page: Circumcision (revised 2026) and Differences of Sex Development (2019)](https://www.auanet.org/about-us/aua-statements) (2026) | AUA | 2 | AI saw it only in search results |
| [Acute Ischemic Priapism: An AUA/SMSNA Guideline](https://doi.org/10.1097/ju.0000000000002236) (2021) | AUA/SMSNA | 2 | AI read the summary |
| [Advanced Prostate Cancer: AUA/SUO Guideline Amendment (2026) Part I: Evaluation and Treatment of Biochemically Recurrent (Following Exhaustion of Local Therapy) and Metastatic Hormone-Sensitive Prostate Cancer](https://doi.org/10.1097/ju.0000000000005220) (2026) | AUA/SUO | 2 | AI read the summary |
| [Canadian Urological Association guideline on androgen deprivation therapy: Adverse events and management strategies](https://doi.org/10.5489/cuaj.7355) (2021) | CUA | 2 | AI saw it only in search results |
| [Canadian Urological Association guideline on the care of the normal foreskin and neonatal circumcision in Canadian infants (full version)](https://doi.org/10.5489/cuaj.5033) (2018) | CUA | 2 | AI saw it only in search results |
| [Clinical Practice Guideline for the Diagnosis and Treatment of Urinary Tract Infection in Children From 8 Days to 5 Years of Age](https://doi.org/10.1542/peds.2026-078565) (2026) | AAP | 2 | AI read the summary |
| [Clinical Practice Guideline for the Management of Asymptomatic Bacteriuria: 2019 Update by the Infectious Diseases Society of America](https://doi.org/10.1093/cid/ciy1121) (2019) | IDSA | 2 | AI read the summary |
| [Disorders of Ejaculation: AUA/SMSNA Guideline (2027)](https://doi.org/10.1097/ju.0000000000005378) (2026) | AUA/SMSNA | 2 | AI read the summary |
| [Epididymitis, STI Treatment Guidelines](https://www.cdc.gov/std/treatment-guidelines/epididymitis.htm) (2021) | CDC | 2 | AI saw it only in search results |
| [Evidence-based, cost-effective management of necrotizing soft tissue infection: An algorithm of the Journal of Trauma and Acute Care Surgery emergency general surgery algorithms work group](https://doi.org/10.1097/ta.0000000000004943) (2026) | Journal of Trauma and Acute Care Surgery | 2 | AI saw it only in search results |
| [FDA approves gemcitabine intravesical system for non-muscle invasive bladder cancer](https://www.fda.gov/drugs/resources-information-approved-drugs/fda-approves-gemcitabine-intravesical-system-non-muscle-invasive-bladder-cancer) (2025) | FDA | 2 | AI read the summary |
| [Management of Lower Urinary Tract Symptoms Attributed to Benign Prostatic Hyperplasia: AUA Guideline (2026) Part I: Presentation and Evaluation](https://doi.org/10.1097/ju.0000000000005097) (2026) | AUA | 2 | AI read the summary |
| [Medical Management of Kidney Stones: AUA Guideline (2026) Part I: Evaluation of Patients With Kidney Stones and Dietary Management of Patients With Calcium Stones](https://doi.org/10.1097/ju.0000000000005227) (2026) | AUA | 2 | AI read the summary |
| [Medical Management of Kidney Stones: AUA Guideline (2026) Part II: Treatment and Follow-up of Kidney Stones](https://doi.org/10.1097/ju.0000000000005228) (2026) | AUA | 2 | AI read the summary |
| [Practice guidelines for the diagnosis and management of skin and soft tissue infections: 2014 update by the Infectious Diseases Society of America](https://doi.org/10.1093/cid/ciu444) (2014) | IDSA | 2 | AI read the summary |
| [The AUA/SUFU Guideline on Adult Neurogenic Lower Urinary Tract Dysfunction: Diagnosis and Evaluation](https://doi.org/10.1097/ju.0000000000002235) (2021) | AUA/SUFU | 2 | AI read the summary |
| [Updated International Tuberous Sclerosis Complex Diagnostic Criteria and Surveillance and Management Recommendations](https://doi.org/10.1016/j.pediatrneurol.2021.07.011) (2021) | International TSC Consensus Group | 2 | AI read the summary |
| [Updates to Incontinence After Prostate Treatment: AUA/GURS/SUFU Guideline (2024)](https://doi.org/10.1097/ju.0000000000004088) (2024) | AUA/GURS/SUFU | 2 | AI read the summary |
| [Updates to Recurrent Uncomplicated Urinary Tract Infections in Women: AUA/CUA/SUFU Guideline (2025)](https://doi.org/10.1097/ju.0000000000004723) (2026) | AUA/CUA/SUFU | 2 | AI read the summary |
| [10 bladder cancer advances of 2026 patients should know](https://curetoday.com/view/10-bladder-cancer-advances-of-2026-patients-should-know) (2026) | CURE, reporting FDA | 1 | AI read the summary |
| [2023 Canadian Urological Association guideline: Evaluation and management of azoospermia](https://doi.org/10.5489/cuaj.8445) (2023) | CUA | 1 | AI saw it only in search results |
| [2023 Canadian Urological Association guideline: Genetic testing in prostate cancer](https://doi.org/10.5489/cuaj.8588) (2023) | CUA | 1 | AI saw it only in search results |
| [2023 Canadian Urological Association/Pediatric Urologists of Canada guideline: Pediatric patients with neurogenic lower urinary tract dysfunction Full-text version](https://doi.org/10.5489/cuaj.8390) (2023) | CUA/PUC | 1 | AI saw it only in search results |
| [2023 UPDATE - Canadian Urological Association guideline: Management of cystic renal lesions Prior to original publication (March 2017), this guideline underwent review by the CUA Guidelines Committee, CUA members at large, and the CUA Executive Board. The 2023 updates were app roved by the CUA Guidelines Committee and CUA Executive Board](https://doi.org/10.5489/cuaj.8389) (2023) | CUA | 1 | AI saw it only in search results |
| [2025 Canadian Urological Association Guideline: Selected treatment recommendations for interstitial cystitis/bladder pain syndrome](https://doi.org/10.5489/cuaj.9182) (2025) | CUA | 1 | AI saw it only in search results |
| [2025 IDSA Guideline for Management of Complicated Urinary Tract Infections (cUTI) - Guideline Summary](https://www.guidelinecentral.com/guideline/4736978/) (2025) | IDSA | 1 | AI saw it only in search results |
| [A clinical predictive model of chronic kidney disease in children with posterior urethral valves.](https://doi.org/10.1007/s00467-018-4078-0) (2019) | Single-center valve cohort authors | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Acute Pyelonephritis: 2022 Update](https://doi.org/10.1016/j.jacr.2022.09.017) (2022) | ACR | 1 | AI read the summary |
| [ACR-SIR-SPR Practice Parameter for the Performance of Percutaneous Nephrostomy](https://gravitas.acr.org/PPTS/GetDocumentView?docId=182) (2026) | ACR/SIR/SPR | 1 | AI saw it only in search results |
| [Adjuvant therapy for renal cell carcinoma: 2023 Canadian Kidney Cancer Forum consensus statement](https://doi.org/10.5489/cuaj.8381) (2023) | Canadian Kidney Cancer Forum | 1 | AI read the summary |
| [Advanced Prostate Cancer: AUA/SUO Guideline Amendment (2026) Part II: Evaluation and Management of Metastatic Castration-Resistant Prostate Cancer](https://doi.org/10.1097/ju.0000000000005219) (2026) | AUA/SUO | 1 | AI read the summary |
| [Canadian Urological Association consensus guideline: Management of testicular germ cell cancer](https://doi.org/10.5489/cuaj.7945) (2022) | CUA | 1 | AI saw it only in search results |
| [Canadian Urological Association guideline on male urethral stricture](https://doi.org/10.5489/cuaj.6792) (2020) | CUA | 1 | AI read the summary |
| [Challenges in Follow-up After Kidney-sparing Surgery for Upper Tract Urothelial Carcinoma: Insights from a Delphi Consensus](https://doi.org/10.1016/j.euo.2025.07.003) (2025) | Delphi panel | 1 | AI read the summary |
| [Clinical practice recommendations for kidney involvement in tuberous sclerosis complex: a consensus statement by the ERKNet Working Group for Autosomal Dominant Structural Kidney Disorders and the ERA Genes &amp; Kidney Working Group](https://doi.org/10.1038/s41581-024-00818-0) (2024) | ERKNet/ERA | 1 | AI read the summary |
| [Executive Summary of the American Radium Society Appropriate Use Criteria for Radiation Treatment of Node-Negative Muscle Invasive Bladder Cancer](https://doi.org/10.1016/j.ijrobp.2020.10.031) (2021) | American Radium Society | 1 | AI read the summary |
| [Executive Summary: The AUA/SUFU/AUGS Guideline on Genitourinary Syndrome of Menopause](https://doi.org/10.1097/spv.0000000000001753) (2025) | AUA/SUFU/AUGS | 1 | AI read the summary |
| [External validation of a nomogram predicting risk of bleeding control interventions after high-grade renal trauma: The Multi-institutional Genito-Urinary Trauma Study.](https://doi.org/10.1097/TA.0000000000002987) (2021) | AAST Genito-Urinary Trauma Study authors | 1 | AI read the summary |
| [External validation of the MiGUTS nomogram for the prediction of bleeding control intervention after renal trauma.](https://doi.org/10.1007/s00345-024-05231-7) (2024) | Swiss trauma center authors | 1 | AI read the summary |
| [FDA Approves First Oral Carbapenem Antibiotic for Complicated UTIs](https://www.ajmc.com/view/fda-approves-first-oral-carbapenem-antibiotic-for-complicated-utis) (2026) | AJMC (news of FDA action) | 1 | AI saw it only in search results |
| [FDA approves durvalumab in combination with Bacillus Calmette-Guerin for high-risk non-muscle invasive bladder cancer](https://www.fda.gov/drugs/resources-information-approved-drugs/fda-approves-durvalumab-combination-bacillus-calmette-guerin-high-risk-non-muscle-invasive-bladder) (2026) | FDA | 1 | AI read the summary |
| [FDA approves durvalumab with enfortumab vedotin-ejfv for muscle invasive bladder cancer](https://www.ons.org/publications-research/voice/news-views/11-2026/fda-approves-durvalumab-enfortumab-vedotin-ejfv-muscle-invasive-bladder-cancer) (2026) | ONS, reporting FDA | 1 | AI read the summary |
| [FDA approves mitomycin intravesical solution for recurrent low-grade intermediate-risk non-muscle invasive bladder cancer](https://www.fda.gov/drugs/resources-information-approved-drugs/fda-approves-mitomycin-intravesical-solution-recurrent-low-grade-intermediate-risk-non-muscle) (2025) | FDA | 1 | AI read the summary |
| [Fertility Preservation in People With Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco-24-02782) (2025) | ASCO | 1 | AI read the summary |
| [Fertility Restoration After Vasectomy: AUA Guideline (2026) Part II](https://doi.org/10.1097/ju.0000000000004862) (2026) | AUA | 1 | AI read the summary |
| [Gepotidacin (Blujepa) - A New Antibiotic for Uncomplicated UTI](https://secure.medicalletter.org/TML-issue-1745) (2026) | Medical Letter | 1 | AI saw it only in search results |
| [Germline and Somatic Genomic Testing for Metastatic Prostate Cancer: ASCO Guideline](https://doi.org/10.1200/jco-24-02608) (2025) | ASCO | 1 | AI read the summary |
| [Informed Consent in Decision-Making in Pediatric Practice](https://doi.org/10.1542/peds.2016-1485) (2016) | AAP | 1 | AI read the summary |
| [Initial Management of Noncastrate Advanced, Recurrent, or Metastatic Prostate Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco.20.03256) (2021) | ASCO | 1 | AI read the summary |
| [Male Chronic Pelvic Pain: AUA Guideline: Part II Treatment of Chronic Prostatitis/Chronic Pelvic Pain Syndrome](https://doi.org/10.1097/ju.0000000000004565) (2025) | AUA | 1 | AI read the summary |
| [Male Chronic Pelvic Pain: AUA Guideline: Part III Treatment of Chronic Scrotal Content Pain](https://doi.org/10.1097/ju.0000000000004566) (2025) | AUA | 1 | AI read the summary |
| [Management of Complicated UTI: Guidelines From the IDSA](https://www.aafp.org/afp/2026/1200/practice-guidelines-complicated-uti) (2026) | AAFP | 1 | AI saw it only in search results |
| [New bladder cancer treatment](https://www.labiotech.eu/in-depth/new-bladder-cancer-treatment/) (2026) | Labiotech, reporting FDA | 1 | AI read the summary |
| [Optilume drug-coated balloon for anterior urethral stricture: 2-year results of the ROBUST III trial](https://doi.org/10.1002/bco2.312) (2024) | ROBUST III trial (US and Canada) | 1 | AI read the summary |
| [Perioperative Strategies to Prevent Urogenital Fistula After Hysterectomy for Benign Indications](https://doi.org/10.1097/spv.0000000000001957) (2027) | AUGS | 1 | AI read the summary |
| [Predicting recurrence and progression in individual patients with stage Ta T1 bladder cancer using EORTC risk tables: a combined analysis of 2596 patients from seven EORTC trials.](https://doi.org/10.1016/j.eururo.2005.12.031) (2006) | EORTC trial authors | 1 | AI read the summary |
| [Radiation Therapy for Bladder Cancer: An ASTRO Clinical Practice Guideline](https://doi.org/10.1016/j.prro.2026.09.001) (2026) | ASTRO | 1 | AI read the summary |
| [Recurrent Uncomplicated Urinary Tract Infections in Women: AUA/CUA/SUFU Guideline (full text)](https://www.auanet.org/documents/Guidelines/PDF/2025%20Guidelines/rUTI%20Update/rUTI%202025%20Unabridged%20Final.pdf) (2025) | AUA/CUA/SUFU | 1 | AI saw it only in search results |
| [STI-associated syndromes guide: Epididymitis](https://www.canada.ca/en/public-health/services/infectious-diseases/sexual-health-sexually-transmitted-infections/canadian-guidelines/sti-associated-syndromes/epididymitis.html) | Public Health Agency of Canada | 1 | AI saw it only in search results |
| [Salvage Therapy for Prostate Cancer: AUA/ASTRO/SUO Guideline Part III: Salvage Therapy After Radiotherapy or Focal Therapy, Pelvic Nodal Recurrence and Oligometastasis, and Future Directions](https://doi.org/10.1097/ju.0000000000003890) (2024) | AUA/ASTRO/SUO | 1 | AI read the summary |
| [Society of Interventional Radiology (SIR) 2026 Practice Guidance Document for Prostatic Artery Embolization](https://www.urotoday.com/recent-abstracts/endourology-urolithiasis/minimally-invasive-procedures/169553-society-of-interventional-radiology-sir-2026-practice-guidance-document-for-prostatic-artery-embolization.html?acm=_15514) (2026) | SIR | 1 | AI read the summary |
| [Strategies to prevent catheter-associated urinary tract infections in acute-care hospitals: 2022 Update](https://doi.org/10.1017/ice.2023.137) (2023) | SHEA/IDSA/APIC | 1 | AI read the summary |
| [Summary of the Kidney Disease: Improving Global Outcomes (KDIGO) Clinical Practice Guideline on the Evaluation and Management of Candidates for Kidney Transplantation](https://doi.org/10.1097/tp.0000000000003137) (2020) | KDIGO | 1 | AI opened the full text |
| [The CAPRA-S score: A straightforward tool for improved prediction of outcomes after radical prostatectomy.](https://doi.org/10.1002/cncr.26169) (2011) | CaPSURE registry authors | 1 | AI read the summary |
| [The LACE Score as a Tool to Identify Radical Cystectomy Patients at Increased Risk of 90-Day Readmission and Mortality.](https://doi.org/10.1159/000447226) (2018) | California inpatient database authors | 1 | AI read the summary |
| [The SUFU/AUA Guideline on Antibiotic Prophylaxis for Office-Based Urogynecology and Reconstructive Pelvic Surgery (URPS) Procedures](https://doi.org/10.1002/nau.70546) (2026) | SUFU/AUA | 1 | AI read the summary |
| [Tumor risk in patients with differences in sex development (DSD) statements and recommendations from the first update of the German guideline for DSD](https://doi.org/10.1016/j.jpurol.2026.106267) (2026) | German DSD guideline group (not North American) | 1 | AI read the summary |
| [Urologic guidelines for the care and management of people with spina bifida](https://doi.org/10.3233/prm-200712) (2020) | Spina Bifida Association | 1 | AI read the summary |
| [Validation of new baseline renal function predictive model in robotic-assisted partial nephrectomy cohort.](https://doi.org/10.1111/iju.15006) (2022) | Robotic partial nephrectomy cohort authors | 1 | AI read the summary |

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Use ultrasound rather than CT for suspected kidney stone pain? ([Emergency medicine](emergency-medicine.md))
- Start testosterone in a man with symptoms and a low result? ([Endocrinology and diabetes](endocrinology-and-diabetes.md))
- Which hormone tests or repeat imaging does an adrenal mass found by chance need? ([Endocrinology and diabetes](endocrinology-and-diabetes.md))
- Order metabolic tests after a first kidney stone, or give diet advice only? ([Nephrology](nephrology.md))
- Which treatment for bothersome urine leakage with coughing or exercise? ([Obstetrics and gynecology](obstetrics-and-gynecology.md))
- Add an androgen pathway drug when PSA rises on hormone therapy but scans show no spread? ([Oncology](oncology.md))
- Give salvage radiation for a rising PSA after prostatectomy, and add hormone therapy? ([Oncology](oncology.md))
- Remove the kidney first or give chemotherapy first for a child with a kidney tumor? ([Oncology](oncology.md))
- Remove the kidney when clear cell kidney cancer has already spread? ([Oncology](oncology.md))
- Start a bone-strengthening drug in a man on long-term hormone therapy? ([Oncology](oncology.md))
- Which treatment to add to hormone therapy plus an androgen pathway drug in new metastatic prostate cancer? ([Oncology](oncology.md))
