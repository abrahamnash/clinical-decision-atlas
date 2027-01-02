# Orthopedics and sports medicine

[← General surgery and trauma](general-surgery-and-trauma.md) · [All specialties](README.md) · [Heart, chest and vascular surgery →](heart-chest-and-vascular-surgery.md)

[Studies, code and data for this specialty](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/landscape/specialties/orthopedics-and-sports-medicine.md)

**310 decisions across 87 clinical problems.** Open a problem to see its decisions, in order of care.

■ AI acts, a clinician checks samples: 3 · ● AI recommends, the clinician decides: 127 · ▲ AI informs, the clinician decides: 180

AI might help with 301 of these. The other 9 rest on human judgment.

> **Research only. No clinician has reviewed it. Never use it for patient care.** AI wrote it. Each decision says how far it has been checked.

<details>
<summary><b>Achilles tendon rupture</b> (1)</summary>

**Repair a ruptured Achilles tendon, or treat it in a boot with early functional rehabilitation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Boot with early functional rehabilitation / Open repair / Minimally invasive repair
- *It depends on:* days since injury, tendon gap with the foot pointed down, age, sport and job demands, diabetes or smoking, clot risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AOFAS: acute Achilles tendon rupture; AAOS: acute Achilles tendon rupture
- <sub>`orthop-055`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Achondroplasia</b> (1)</summary>

**Start a growth medicine for a child with achondroplasia, and by daily or weekly injection?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* No growth medicine with routine supervision / Daily vosoritide / Weekly navepegritide / Refer for a trial of an oral medicine
- *It depends on:* age under or over two years, open growth plates, blood pressure, injection burden, family goals, spinal cord narrowing signs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: achondroplasia health supervision; FDA: navepegritide label
- *Documents:* [FDA approves drug for pediatric patients with most common form of dwarfism](https://www.fda.gov/drugs/news-events-human-drugs/fda-approves-drug-pediatric-patients-most-common-form-dwarfism) (2026)
- <sub>`orthop-001`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Adult joint infection</b> (1)</summary>

**Wash out an adult's hot, swollen natural joint tonight, or aspirate and wait for results?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Aspirate now and wash out tonight if fluid suggests infection / Antibiotics after aspiration with repeated needle drainage / Admit and repeat examination while cultures grow
- *It depends on:* joint fluid cell count and stain, fever or sepsis, crystals in the fluid, immune suppression or injection drug use, hours of symptoms, joint affected such as hip or shoulder
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-067`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>After joint replacement</b> (15)</summary>

**Which cause to chase when a replaced knee still hurts and infection tests are clear?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT for implant rotation and loosening / Examine and image the hip and spine / Pain and therapy program with recheck / Repeat infection tests
- *It depends on:* pain at rest or on starting to walk, time since surgery, looseness or stiffness on exam, change on serial X-rays, hip and back findings, pain before surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: imaging after total knee replacement
- <sub>`orthop-068`, checked by an AI acting as a specialist</sub>

**Manipulate a stiff replaced knee under anesthesia, or carry on with therapy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Intensive therapy with an early recheck / Manipulation under anesthesia / Scar release surgery / Search for infection or a malplaced implant
- *It depends on:* weeks since surgery, bend and straightening range, infection ruled out, implant position on X-ray, pain control, bone strength
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-069`, checked by an AI acting as a specialist</sub>

**Revise a replaced hip that has dislocated again, or brace it and strengthen?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Brace and therapy after reduction / Revise the malplaced part / Change to a dual mobility or locked bearing
- *It depends on:* number of dislocations, time since surgery, socket and stem position, hip muscle damage, infection tests, memory problems or falls
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-070`, checked by an AI acting as a specialist</sub>

**Use aspirin or a stronger blood thinner to prevent clots after hip or knee replacement?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Aspirin / Direct oral anticoagulant / Short direct anticoagulant course then aspirin / Low molecular weight heparin
- *It depends on:* past clot, active cancer, body weight, bleeding risk, kidney function, expected mobility
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASH: clot prevention in surgical patients
- *Documents:* [American Society of Hematology 2019 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2019000975) (2019)
- <sub>`orthop-002`, checked by an AI acting as a specialist</sub>

**Stand and walk on the evening of joint replacement, or wait until morning?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Walk tonight with a therapist or nurse / Sit on the bed edge tonight / Wait until morning
- *It depends on:* leg strength after the block, dizziness and blood pressure, pain, nausea, staff on shift, home plan
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APTA: physical therapy after knee replacement; American Association of Hip and Knee Surgeons: early walking
- <sub>`orthop-293`, draft</sub>

**Order blood metal levels or a special MRI for a hip with metal parts that rub?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Blood metal levels plus metal-reducing MRI / Blood metal levels and X-ray / X-ray and a set follow-up visit
- *It depends on:* hip pain or swelling, implant model and recall status, socket angle, both hips replaced, kidney function, nerve or heart symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: metal-on-metal hip implants; ACR: imaging after total hip replacement
- *Documents:* [ACR Appropriateness Criteria® Imaging After Total Hip Arthroplasty](https://doi.org/10.1016/j.jacr.2023.08.015) (2023)
- <sub>`orthop-071`, checked by an AI acting as a specialist</sub>

**Reopen the wound tonight for new foot drop after hip or knee replacement?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Loosen dressings, bend the knee and recheck within the hour / Urgent scan for a blood collection / Return to the operating room now
- *It depends on:* time since surgery, spinal or nerve block still working, thigh or buttock swelling, rising pain, blood thinner given, leg lengthened or deformity corrected
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-072`, checked by an AI acting as a specialist</sub>

**Scan the leg for a clot when the calf swells after joint replacement?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Leg ultrasound today / Chest CT now if breathless / Elevate and re-examine tomorrow
- *It depends on:* swelling compared with the other leg, calf pain, breathlessness or chest pain, clot prevention missed, past clot, days since surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: diagnosis of venous thromboembolism
- *Documents:* [American Society of Hematology 2018 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2018024828) (2018)
- <sub>`orthop-073`, checked by an AI acting as a specialist</sub>

**Take a joint replacement wound that is still draining after several days back to surgery?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Return to surgery for washout and closure / Pressure or vacuum dressing with blood thinner review and daily checks / Sample the joint fluid before any antibiotic
- *It depends on:* days since surgery, amount and look of fluid, fever and redness, blood thinner in use, blood collection, nutrition and diabetes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* MSIS: periprosthetic joint infection
- <sub>`orthop-074`, checked by an AI acting as a specialist</sub>

**Give antibiotic tablets for a red joint replacement wound, or test for deep infection first?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Examine today and sample the joint before antibiotics / Antibiotics for clear skin infection with surgeon recheck within two days / Watch with daily photos when it is only bruising
- *It depends on:* days since surgery, drainage, fever, rising pain or stiffness, C-reactive protein trend, edge of redness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: prosthetic joint infection; AAOS: diagnosis and prevention of joint implant infection
- <sub>`orthop-264`, draft</sub>

**Lift movement limits early after hip replacement, or keep them for weeks?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* No limits from the first day / Limits for about six weeks / Longer limits with a brace for high risk
- *It depends on:* surgical approach, past spine fusion, first or repeat operation, hip muscle strength, memory problems, bearing design
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-265`, draft</sub>

**Change a partly soaked dressing, or leave it sealed?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Leave sealed and mark the edge / Change it in a clean manner now / Call the surgeon today
- *It depends on:* stain size and spread, seal at the edges, day after surgery, color and smell, blood thinner use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-295`, draft</sub>

**Send the patient home the same day after hip or knee replacement?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Same-day discharge / One night in hospital / Discharge to a rehabilitation facility
- *It depends on:* heart and lung disease, sleep apnea, help at home, walking after surgery, pain control, ability to pass urine
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAHKS: outpatient joint replacement
- <sub>`orthop-003`, checked by an AI acting as a specialist</sub>

**How often to X-ray a painless hip replacement over the years?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Yearly / Every few years / Only if symptoms appear
- *It depends on:* years since surgery, bearing type, age and activity, bone loss on the last film, recall on this implant
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: imaging after hip replacement; American Association of Hip and Knee Surgeons: follow-up after joint replacement
- *Documents:* [ACR Appropriateness Criteria® Imaging After Total Hip Arthroplasty](https://doi.org/10.1016/j.jacr.2023.08.015) (2023)
- <sub>`orthop-292`, draft</sub>

**Clinic therapy, home therapist or an app after knee replacement?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Clinic therapy / Home therapist / App or self-led program with phone checks
- *It depends on:* knee bend at discharge, home stairs and transport, motivation, phone skills, other illness, insurance cover
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APTA: physical therapy after knee replacement
- <sub>`orthop-294`, draft</sub>

</details>

<details>
<summary><b>Ankle fracture</b> (5)</summary>

**Operate on a swollen or blistered ankle fracture now, or wait for the skin to settle?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Operate now / Outside frame now and fix later / Splint, raise and recheck skin in days
- *It depends on:* days since injury, skin wrinkles back or not, clear or bloody blisters, joint still out of place, diabetes or smoking
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Orthopaedic Trauma Association: ankle and lower shin fractures
- <sub>`orthop-285`, draft</sub>

**Operate on this ankle fracture, or treat it in a boot or cast with early weight-bearing?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Boot or cast with weight-bearing / Plate and screw fixation / Stress or weight-bearing X-rays first then decide
- *It depends on:* joint alignment on weight-bearing or stress X-rays, inner ankle injury, widening between tibia and fibula, diabetes with nerve damage, skin condition, bone quality
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-056`, checked by an AI acting as a specialist</sub>

**Treat an unstable ankle fracture in a frail older adult in a molded cast, or operate?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Close-contact cast with early repeat X-rays / Plate and screws / Nail in the fibula / Nail through the heel
- *It depends on:* reduction holds in a cast, skin quality, circulation, ability to limit weight, walking before injury, bone quality
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-075`, checked by an AI acting as a specialist</sub>

**Which fixation for a widened joint between the shin bones in an ankle fracture?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Screws / Flexible suture button / Fix the back fragment, then retest / No extra fixation if stable
- *It depends on:* stability test in surgery, fibula fracture height, back edge fragment, body weight, bone quality, diabetes with nerve damage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-076`, checked by an AI acting as a specialist</sub>

**Add stronger fixation and longer protection for an ankle fracture with diabetic nerve damage?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Usual fixation and usual recovery time / Extra fixation with longer protected weight / Nail through the heel / Cast with frequent skin checks
- *It depends on:* protective sensation, foot circulation, A1c, foot ulcer, displacement, kidney disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-077`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Ankle osteoarthritis</b> (3)</summary>

**Fuse or replace the ankle for end-stage arthritis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Brace, injection and exercise therapy / Ankle fusion / Ankle replacement / Realignment or joint distraction in a younger adult
- *It depends on:* age, activity demands, deformity, nearby joint arthritis, bone quality, diabetes with nerve damage
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: ankle osteoarthritis; AOFAS: total ankle replacement
- <sub>`orthop-004`, checked by an AI acting as a specialist</sub>

**Fuse painful midfoot or hindfoot arthritis, or keep to insoles and injections?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stiff-soled shoe, insole or brace / Steroid injection under imaging / Fusion of the worn joints
- *It depends on:* which joints are worn, relief from a guided numbing injection, deformity, smoking, diabetes with nerve damage, arthritis in the ankle above
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-078`, checked by an AI acting as a specialist</sub>

**Revise, fuse or watch an ankle replacement that is loosening or breaking down?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with set X-rays or CT / Exchange worn plastic and graft cysts / Revise the replacement / Remove and fuse
- *It depends on:* implant model and safety notice, pain, cysts on CT, infection tests, bone stock, nearby joint arthritis
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: Hintermann H3 ankle replacement failure
- *Documents:* [Safety Communications (list; Hintermann Series H3 Total Ankle Replacement update)](https://www.fda.gov/MedicalDevices/Safety/AlertsandNotices/) (2026)
- <sub>`orthop-079`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Ankle sprain and tendon injury</b> (4)</summary>

**Let an athlete play on today after an ankle sprain?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Return with brace or tape / Sit out today / Send for an X-ray first
- *It depends on:* walking and hopping without a limp, bone tenderness, swelling, sport and position, brace or tape on hand, past sprains
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NATA: ankle sprain care in athletes
- *Documents:* [National Athletic Trainers' Association position statement: conservative management and…](https://doi.org/10.4085/1062-6050-48.4.02) (2013)
- <sub>`orthop-305`, draft</sub>

**Which imaging for a suspected high ankle sprain when the first X-ray looks normal?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Weight-bearing X-rays of both ankles / MRI / Weight-bearing CT of both ankles
- *It depends on:* pain above the ankle on squeeze or outward twist, inability to push off, ability to stand for films, sport level, tenderness near the knee, days since injury
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: acute ankle trauma imaging
- <sub>`orthop-080`, checked by an AI acting as a specialist</sub>

**Rehabilitate, brace or operate for an ankle that keeps giving way?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Balance and strength program / Program plus brace or tape for sport / Ligament repair or reconstruction
- *It depends on:* months of supervised rehabilitation done, looseness on exam or stress views, high-arched or tilted heel, cartilage or tendon damage on MRI, loose joints elsewhere, sport demands
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NATA: ankle sprains in athletes
- *Documents:* [National Athletic Trainers' Association position statement: conservative management and…](https://doi.org/10.4085/1062-6050-48.4.02) (2013)
- <sub>`orthop-081`, checked by an AI acting as a specialist</sub>

**Rest, drill or graft a cartilage lesion of the ankle bone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Boot or activity limits with therapy / Keyhole removal and drilling / Fix a large bone fragment / Cartilage or bone graft
- *It depends on:* lesion size and depth, loose fragment, cyst under the cartilage on CT, age, ankle looseness or tilt, months of rest tried
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-262`, draft</sub>

</details>

<details>
<summary><b>Anterior cruciate ligament tear</b> (7)</summary>

**Add an outer-knee tendon procedure when rebuilding the ligament with a hamstring graft?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ligament reconstruction alone / Reconstruction plus outer-knee tendon procedure / Reconstruction with a different graft instead
- *It depends on:* age under 25, pivoting sport, high-grade looseness on pivot test, knees that bend backward, slope of the shin bone, open growth plates
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: anterior cruciate ligament injuries
- *Documents:* [American Academy of Orthopaedic Surgeons Clinical Practice Guideline Summary: Management of…](https://doi.org/10.5435/jaaos-d-22-01020) (2023)
- <sub>`orthop-083`, checked by an AI acting as a specialist</sub>

**Reconstruct now or wait for more growth when a child tears the ligament?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Rehabilitation, brace and activity limits with close follow-up / Growth-plate-sparing reconstruction now / Soft tissue graft across the growth plate now
- *It depends on:* bone age and growth left, giving way despite rehabilitation, repairable meniscus tear, partial or full tear, ability to limit sport, family goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: anterior cruciate ligament injuries
- *Documents:* [American Academy of Orthopaedic Surgeons Clinical Practice Guideline Summary: Management of…](https://doi.org/10.5435/jaaos-d-22-01020) (2023)
- <sub>`orthop-084`, checked by an AI acting as a specialist</sub>

**Reconstruct the ligament early, or start rehabilitation and decide later?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Early reconstruction / Rehabilitation with optional later surgery / Rehabilitation only
- *It depends on:* giving way, sport demands, meniscus tear, age, other ligament injury, knee motion
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: anterior cruciate ligament injuries
- *Documents:* [American Academy of Orthopaedic Surgeons Clinical Practice Guideline Summary: Management of…](https://doi.org/10.5435/jaaos-d-22-01020) (2023)
- <sub>`orthop-005`, checked by an AI acting as a specialist</sub>

**Revise a re-torn ligament graft, or manage the knee without more surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Rehabilitation and activity change / One-stage revision / Bone grafting first then revision / Revision with slope correction or outer-knee procedure
- *It depends on:* giving way in daily life or sport, cause of graft failure, widened bone tunnels on CT, slope of the shin bone, meniscus and cartilage state, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-085`, checked by an AI acting as a specialist</sub>

**Wash out a hot, swollen knee tonight in the weeks after ligament reconstruction?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Aspirate now and wash out tonight if fluid suggests infection / Wash out tonight without waiting for results / Aspirate now, admit and repeat examination while cultures grow
- *It depends on:* days since surgery, fever, joint fluid cell count and stain, C-reactive protein trend, wound drainage, recent antibiotics
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-082`, checked by an AI acting as a specialist</sub>

**Which graft for ligament reconstruction in a young, active adult?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Kneecap tendon graft / Hamstring graft / Quadriceps tendon graft / Donor tissue graft
- *It depends on:* age, sport and level, kneeling work, past surgery on either knee, hamstring or thigh strength needs, wish to avoid donor tissue
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: anterior cruciate ligament injuries
- *Documents:* [American Academy of Orthopaedic Surgeons Clinical Practice Guideline Summary: Management of…](https://doi.org/10.5435/jaaos-d-22-01020) (2023)
- <sub>`orthop-086`, checked by an AI acting as a specialist</sub>

**Clear this athlete to return to cutting sport after ligament reconstruction?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Clear for full sport / Graded return with retest / Hold for more rehabilitation
- *It depends on:* months since surgery and graft type, strength compared with the other leg, hop tests, confidence, age and sport level, earlier reinjury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: anterior cruciate ligament injuries
- *Documents:* [American Academy of Orthopaedic Surgeons Clinical Practice Guideline Summary: Management of…](https://doi.org/10.5435/jaaos-d-22-01020) (2023); [American Academy of Orthopaedic Surgeons Appropriate Use Criteria: Case Study on Return to…](https://doi.org/10.5435/jaaos-d-24-01272) (2025)
- <sub>`orthop-006`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Bone cyst in a child</b> (1)</summary>

**Watch, inject or scrape out a bone cyst in a child?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with activity limits and X-rays / Injection or drilling / Scrape out and graft, with fixation if weak / Biopsy first when the image is not typical
- *It depends on:* site such as upper arm or hip, fracture through the cyst, bone wall thickness, distance from the growth plate, fluid levels on MRI, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-261`, draft</sub>

</details>

<details>
<summary><b>Bone or soft tissue mass</b> (6)</summary>

**Refer a suspicious mass to a sarcoma center before anyone takes a biopsy?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer before biopsy / MRI first then decide / Ultrasound and short recheck
- *It depends on:* size, depth below fascia, growth, night pain, X-ray appearance, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: soft tissue sarcoma; NCCN: bone cancer
- <sub>`orthop-007`, checked by an AI acting as a specialist</sub>

**Ultrasound, MRI or no scan for a new lump in an arm or leg?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Ultrasound / MRI with contrast / No scan with clear return advice
- *It depends on:* size and growth, depth, firmness, pain, past cancer, injury or blood thinner that could explain it
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: soft tissue masses; Society of Radiologists in Ultrasound: superficial soft tissue masses
- *Documents:* [Ultrasonography of Superficial Soft-Tissue Masses: Society of Radiologists in Ultrasound…](https://doi.org/10.1148/radiol.211101) (2022); [ACR Appropriateness Criteria® Soft Tissue Masses: 2022 Update](https://doi.org/10.1016/j.jacr.2023.02.009) (2023)
- <sub>`orthop-087`, checked by an AI acting as a specialist</sub>

**Operate first or shrink a giant cell tumor of bone with denosumab?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Scrape out with bone cement or graft / Denosumab first, then surgery / Denosumab alone when surgery would maim / Wide removal and joint rebuild
- *It depends on:* site and joint surface at risk, soft tissue spread, fracture, operation possible without severe loss of function, pregnancy plans, teeth and jaw health
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: denosumab label; NCCN: bone cancer
- <sub>`orthop-088`, checked by an AI acting as a specialist</sub>

**Save the limb or amputate for a bone or soft tissue sarcoma?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Limb-sparing removal with implant or graft / Amputation / Turn-around leg surgery in a growing child / More treatment, then decide again
- *It depends on:* main nerve and artery involved, response to treatment before surgery, clear edges achievable, growth left in a child, infection or open tumor, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: bone cancer; NCCN: soft tissue sarcoma
- <sub>`orthop-089`, checked by an AI acting as a specialist</sub>

**Watch, scrape out or widely remove a cartilage tumor in a long bone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with repeat imaging / Scrape out with bone filling / Wide removal at a sarcoma center
- *It depends on:* pain at rest, size and growth, inner cortex worn away, site such as pelvis or arm, MRI pattern, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: bone cancer
- <sub>`orthop-090`, checked by an AI acting as a specialist</sub>

**Fix a broken bone tonight when the X-ray shows a hole of unknown cause at the break?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Splint or traction, full staging and biopsy before any nail / Fix now when spread is already proven / Transfer to a sarcoma center
- *It depends on:* known cancer and proof of bone spread, single or many lesions, age, calcium level, blood flow and skin at the break, pain control in a splint or traction
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* MSTS: metastatic disease of the femur; NCCN: bone cancer
- <sub>`orthop-091`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Bone stress injury</b> (6)</summary>

**Stop all weight-bearing and get an MRI now for groin pain in a runner?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* MRI within a day plus crutches / Crutches now and MRI within a week / CT plus crutches when MRI is not possible
- *It depends on:* night or resting pain, pain on hopping, training jump, missed periods or low energy intake, past stress fracture, normal X-ray
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: stress fracture imaging
- *Documents:* [ACR Appropriateness Criteria® Stress (Fatigue-Insufficiency) Fracture Including Sacrum…](https://doi.org/10.1016/j.jacr.2024.08.019) (2024)
- *Also faced in:* [Rehabilitation medicine](rehabilitation-medicine.md)
- <sub>`orthop-008`, checked by an AI acting as a specialist</sub>

**Brace a teenage athlete's lower back stress fracture, or rest from sport alone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Rest from sport plus core therapy / Rest plus rigid brace / Surgical repair after months of failed care
- *It depends on:* early or old break on MRI or CT, one or both sides, pain on bending back, vertebral slip, weeks of rest tried, sport season
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-092`, checked by an AI acting as a specialist</sub>

**Fix a stress fracture at a high-risk foot or shin site, or protect it in a cast?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No weight-bearing in a cast or boot / Screw or nail fixation / Fixation with bone graft
- *It depends on:* site (navicular, front of shin or inner ankle bone), fracture line on CT, displacement or hardening, months of rest failed, competition calendar, vitamin D and energy intake
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [International Delphi consensus on bone stress injuries in athletes](https://doi.org/10.1136/bjsports-2024-108616) (2025)
- <sub>`orthop-093`, checked by an AI acting as a specialist</sub>

**Pin a femoral neck stress fracture tonight, or protect it on crutches?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Urgent fixation / Crutches with no weight-bearing and repeat imaging within days / Admit for bed rest and surgical review in the morning
- *It depends on:* upper or lower side of the neck, share of the neck crossed on MRI, displacement, pain at rest, ability to stay off the leg, low energy intake
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [International Delphi consensus on bone stress injuries in athletes](https://doi.org/10.1136/bjsports-2024-108616) (2025)
- <sub>`orthop-094`, checked by an AI acting as a specialist</sub>

**Hold an athlete with low energy intake out of training after a stress fracture?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Full clearance / Limited training with a written plan / No training until reassessed
- *It depends on:* eating disorder signs, weight change and body mass index, bone density, number and site of stress fractures, heart rate and blood salts, missed periods or low testosterone
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Female Athlete Triad Coalition: return to play; IOC: relative energy deficiency in sport
- *Documents:* [2023 International Olympic Committee's (IOC) consensus statement on Relative Energy Deficiency…](https://doi.org/10.1136/bjsports-2023-106994) (2023); [Review of the scientific rationale, development and validation of the International Olympic…](https://doi.org/10.1136/bjsports-2023-106914) (2023)
- <sub>`orthop-009`, checked by an AI acting as a specialist</sub>

**Let an athlete start running again after a bone stress injury?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Start a graded run program / More protected loading and recheck / Repeat MRI or CT before running
- *It depends on:* pain on walking and hopping, bone tenderness, high-risk site, weeks of protected loading, energy intake and periods, past stress injury
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [International Delphi consensus on bone stress injuries in athletes](https://doi.org/10.1136/bjsports-2024-108616) (2025)
- <sub>`orthop-095`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Bursitis</b> (1)</summary>

**Needle a red, swollen elbow bursa before treating it as infected?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Sample fluid for cells, crystals and culture / Antibiotics without sampling and recheck within two days / Padding and rest when infection signs are absent
- *It depends on:* fever, skin break or spreading redness, warmth, gout history, immune suppression, pain on small elbow movements
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-259`, draft</sub>

</details>

<details>
<summary><b>Carpal tunnel syndrome</b> (4)</summary>

**Send tissue for amyloid testing at carpal tunnel surgery?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Send tendon lining for amyloid stain / Heart scan and blood protein tests without tissue / No testing
- *It depends on:* age over 50 in men or 60 in women, both hands affected, past trigger finger or biceps tendon tear, spinal narrowing, heart failure or thick heart muscle, long-term dialysis
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC: cardiac amyloidosis
- *Documents:* [2023 ACC Expert Consensus Decision Pathway on Comprehensive Multidisciplinary Care for the…](https://doi.org/10.1016/j.jacc.2022.11.022) (2023)
- <sub>`orthop-096`, checked by an AI acting as a specialist</sub>

**Offer surgery now, or a splint or steroid injection first, for carpal tunnel syndrome?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Night splint / Steroid injection / Surgical release
- *It depends on:* thumb muscle wasting, constant numbness, symptom duration, diabetes, response to splint or injection so far, nerve test severity
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOS: carpal tunnel syndrome
- *Documents:* [American Academy of Orthopaedic Surgeons/ASSH Clinical Practice Guideline Summary Management…](https://doi.org/10.5435/jaaos-d-24-01179) (2025); [AAOS Clinical Practice Guidelines for Carpal Tunnel Syndrome: Synopsis and Practice…](https://doi.org/10.1007/s11606-026-10968-5) (2026)
- *Also faced in:* [Plastic surgery and burns](plastic-surgery-and-burns.md), [Rehabilitation medicine](rehabilitation-medicine.md)
- <sub>`orthop-010`, checked by an AI acting as a specialist</sub>

**Operate again when carpal tunnel numbness comes back after a release?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Nerve test or ultrasound first / Splint or steroid injection / Repeat release with or without a flap over the nerve
- *It depends on:* symptom-free time after surgery, new or same pattern, nerve test compared with before, scar tenderness, diabetes or neck disease, relief from injection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOS: carpal tunnel syndrome
- *Documents:* [AAOS Clinical Practice Guidelines for Carpal Tunnel Syndrome: Synopsis and Practice…](https://doi.org/10.1007/s11606-026-10968-5) (2026)
- <sub>`orthop-097`, checked by an AI acting as a specialist</sub>

**Splint, inject or operate for severe carpal tunnel numbness in pregnancy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Night splints and review after birth / Steroid injection / Surgical release under local anesthetic
- *It depends on:* weeks pregnant, constant numbness, thumb weakness, sleep loss, diabetes, symptoms before pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOS: carpal tunnel syndrome
- *Documents:* [American Academy of Orthopaedic Surgeons/ASSH Clinical Practice Guideline Summary Management…](https://doi.org/10.5435/jaaos-d-24-01179) (2025)
- <sub>`orthop-098`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cast care</b> (6)</summary>

**Put on a full cast today, or use a splint until the swelling falls?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Splint now and cast in days / Full cast split down the side / Full cast now
- *It depends on:* hours since injury, amount of swelling, fracture stability after setting, patient able to report pain, return visit possible
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOS: cast and splint care
- <sub>`orthop-276`, draft</sub>

**Bring in tonight a patient who phones about a tight or painful cast?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Come to the emergency department now / Raise the limb and phone back within an hour / Clinic tomorrow morning
- *It depends on:* pain getting worse or not, finger or toe movement, numbness, color and warmth, days since cast, pain tablets helping or not
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: cast care and compartment syndrome
- <sub>`orthop-274`, draft</sub>

**Change a wet, cracked or loose cast today, or wait for the booked visit?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Change it today / Dry, pad or patch it and keep the visit / Move to a brace or splint
- *It depends on:* cast type and lining, how wet or loose, fracture stability, skin soreness or smell, days to next visit
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* AAOS: cast care
- <sub>`orthop-275`, draft</sub>

**Take the cast off for good today, or keep the bone protected longer?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove and start moving / Change to a removable brace / Recast and review in weeks
- *It depends on:* weeks since injury, tenderness at the break, healing on X-ray, bone involved, age, smoking or diabetes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-278`, draft</sub>

**Take the cast off before today's X-ray, or image through it?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* X-ray in the cast / Remove the cast, then X-ray / X-ray in the cast, then remove if healed
- *It depends on:* risk of the break moving, weeks since injury, detail needed on healing, cast due for change today, child or adult
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`orthop-279`, draft</sub>

**Split a new cast before a patient goes home far away or takes a flight?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Split it and wrap it / Leave it whole with warning advice / Delay travel a day or two
- *It depends on:* hours since injury or surgery, swelling, flight length, numb limb after a block, access to help on arrival
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`orthop-277`, draft</sub>

</details>

<details>
<summary><b>Child abuse and fractures</b> (1)</summary>

**Start a child abuse evaluation for a fracture in a child under three?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Full abuse evaluation with report to child protection / Child abuse team opinion today / Document accidental cause with routine follow-up
- *It depends on:* walking ability, history that fits or not, delay in seeking care, fracture type, bruises, bone disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: evaluating children with fractures for physical abuse; AAOS: pediatric femur fractures
- *Documents:* [Evaluating Young Children With Fractures for Child Abuse: Clinical Report](https://doi.org/10.1542/peds.2024-070074) (2025); [The evaluation of suspected child physical abuse](https://doi.org/10.1542/peds.2015-0356) (2015)
- <sub>`orthop-011`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Child bone and joint infection</b> (5)</summary>

**Start antibiotics before MRI and cultures in a child with suspected bone infection?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Blood cultures then antibiotics now / Hold antibiotics briefly for MRI and bone sample if stable / Go to surgery for samples then treat
- *It depends on:* sepsis or fast decline, hours until MRI and sedation, blood culture already taken, surgery likely tonight, joint swelling, past antibiotics
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* PIDS/IDSA: acute bone infection in children
- *Documents:* [Clinical Practice Guideline by the Pediatric Infectious Diseases Society and the Infectious…](https://doi.org/10.1093/jpids/piab027) (2021)
- <sub>`orthop-099`, checked by an AI acting as a specialist</sub>

**Drain a bone abscess in a child, or continue antibiotics alone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotics alone with close recheck / Surgical drainage / Needle drainage guided by imaging
- *It depends on:* abscess size and site on MRI, response after two to four days, sepsis or lasting bacteria in blood, resistant staph, closeness to growth plate or joint, joint infection too
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* PIDS/IDSA: acute bone infection in children
- *Documents:* [Clinical Practice Guideline by the Pediatric Infectious Diseases Society and the Infectious…](https://doi.org/10.1093/jpids/piab027) (2021)
- <sub>`orthop-100`, checked by an AI acting as a specialist</sub>

**Look for a deep clot or lung spread in a child who stays ill with staph bone infection?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Vein ultrasound and chest imaging today / Vein ultrasound alone / Repeat limb MRI for undrained pus / Watch closely when markers are falling
- *It depends on:* breathing rate and oxygen need, limb swelling, days of positive blood cultures, resistant staph, central line, C-reactive protein peak
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* PIDS/IDSA: acute bone infection in children
- *Documents:* [Clinical Practice Guideline by the Pediatric Infectious Diseases Society and the Infectious…](https://doi.org/10.1093/jpids/piab027) (2021)
- <sub>`orthop-101`, checked by an AI acting as a specialist</sub>

**Return to the operating room when fever persists after a child's joint washout?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat MRI then decide / Repeat washout now / Continue antibiotics and recheck within a day / Change antibiotics after culture review
- *It depends on:* days since washout, C-reactive protein trend, joint swelling and motion, bone infection next to the joint, germ and antibiotic match, blood cultures
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* PIDS/IDSA: bacterial arthritis in children
- *Documents:* [Clinical Practice Guideline by the Pediatric Infectious Diseases Society (PIDS) and the…](https://doi.org/10.1093/jpids/piad089) (2024)
- <sub>`orthop-102`, checked by an AI acting as a specialist</sub>

**Switch a child with bone infection from intravenous to oral antibiotics now?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Switch to oral now / Continue intravenous and recheck / Repeat imaging before switching
- *It depends on:* fever trend, C-reactive protein fall, germ and sensitivities, blood culture clearance, tolerating oral medicine, family reliability
- *AI:* ● recommends. Today: early research
- *Guidance to check:* PIDS/IDSA: acute bone infection in children
- *Documents:* [Clinical Practice Guideline by the Pediatric Infectious Diseases Society and the Infectious…](https://doi.org/10.1093/jpids/piab027) (2021)
- <sub>`orthop-013`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Child elbow fracture</b> (5)</summary>

**Cast or pin a child's fracture of the outer elbow (lateral condyle)?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cast with X-ray within a week / Closed reduction and pins / Open reduction and pins or screw
- *It depends on:* displacement on the oblique view, joint surface broken on arthrogram, days since injury, swelling, reliability of weekly follow-up, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-103`, checked by an AI acting as a specialist</sub>

**Explore the artery when a child's hand is pink but pulseless after elbow fracture reduction?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Admit with close observation / Explore the artery now / Vascular surgery opinion or transfer now
- *It depends on:* hand warmth and refill, Doppler signal, nerve deficit, forearm tightness, quality of reduction, pain trend
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: pediatric supracondylar humerus fractures
- <sub>`orthop-014`, checked by an AI acting as a specialist</sub>

**Pin a displaced child's elbow fracture tonight, or safely wait until morning?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Operate tonight / Splint, observe and operate in the morning / Transfer to a children's center
- *It depends on:* pulse, nerve function, skin puckering, swelling, displacement type, other forearm fracture
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: pediatric supracondylar humerus fractures
- <sub>`orthop-015`, checked by an AI acting as a specialist</sub>

**Explore a hand nerve that is not working after a child's elbow fracture is pinned?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Observe with monthly checks / Remove or move the inner pin now / Nerve tests at about three months / Explore the nerve now
- *It depends on:* nerve normal before surgery, pin on the inner side, fracture gap after reduction, open fracture, hand blood flow, weeks without recovery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-104`, checked by an AI acting as a specialist</sub>

**Pull the wires from a child's pinned elbow today, or wait another week?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Pull them today in clinic / Wait a week and X-ray again / Remove them under sedation
- *It depends on:* weeks since surgery, new bone on X-ray, age, fracture type, redness at the wires, child's distress
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOS: child elbow fractures
- <sub>`orthop-284`, draft</sub>

</details>

<details>
<summary><b>Child femur fracture</b> (1)</summary>

**Cast, nail or plate a femoral shaft fracture in a child?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cast / Flexible nails / Rigid nail or plate / Harness for a young infant
- *It depends on:* age, body weight, shortening, fracture pattern, other injuries, family ability to manage a cast
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: pediatric femur fractures
- <sub>`orthop-016`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Child forearm and leg fracture</b> (4)</summary>

**Order a CT for a teenager's ankle growth plate fracture before choosing cast or surgery?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT after reduction / X-rays alone and cast / Surgery planned from X-rays
- *It depends on:* joint surface involved, gap on X-ray after reduction, growth left, ability to reduce in the cast, swelling and skin, other foot injury
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: acute ankle trauma imaging
- <sub>`orthop-105`, checked by an AI acting as a specialist</sub>

**Order elbow X-rays when a child breaks only one forearm bone?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Dedicated elbow and wrist X-rays now / Compare with the other elbow / Orthopedic review of current films today
- *It depends on:* line from radius to elbow center on the films taken, elbow or wrist pain, bend in the ulna without a clear break, elbow turning limited, quality of side view, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-106`, checked by an AI acting as a specialist</sub>

**Accept the angle of a child's broken forearm, or reduce it again?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cast and accept the angle / Repeat closed reduction and cast / Flexible nails or plate / Pins across a wrist fracture
- *It depends on:* age and growth left, angle and rotation, distance from the wrist, days since injury, redisplacement in the cast, skin or nerve problem
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-107`, checked by an AI acting as a specialist</sub>

**Scan for early growth arrest after a growth plate fracture, or follow with X-rays?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* X-rays at set intervals / MRI or CT of the growth plate now / Discharge with return advice when low risk
- *It depends on:* site such as lower thigh or shin, displacement, break into the joint, years of growth left, new tilt or shortening, repeated reductions
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-266`, draft</sub>

</details>

<details>
<summary><b>Child in a body cast</b> (1)</summary>

**Send a child in a hip-to-toe body cast home before a safe car seat is found?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Go home in a fitted special seat / Medical transport home / Stay until a seat arrives
- *It depends on:* cast shape and width, child's weight, loan seat on site, medical transport cover, distance, family taught lifting and toileting
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* AAP: car travel for children with special health needs
- <sub>`orthop-310`, draft</sub>

</details>

<details>
<summary><b>Clots after fracture</b> (4)</summary>

**Give clot prevention to a patient sent home in a leg cast or boot without surgery?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No drug, with warning signs taught / Low molecular weight heparin while immobile / Direct oral anticoagulant while immobile / Aspirin while immobile
- *It depends on:* past clot, cancer, estrogen use or pregnancy, body weight, above-knee cast or no weight allowed, bleeding risk
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* CHEST: clot prevention in orthopedic surgery
- <sub>`orthop-108`, checked by an AI acting as a specialist</sub>

**Place a vena cava filter in an injured patient without a clot who cannot have heparin?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Leg compression devices and daily heparin review / Compression devices plus leg vein scans / Removable filter with a removal date
- *It depends on:* days until heparin is safe, brain or spine bleeding, pelvic or long-bone fractures, leg vein scan result, plan for removal
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SIR: vena cava filters; EAST: clot prevention in trauma
- *Documents:* [Society of Interventional Radiology Clinical Practice Guideline for Inferior Vena Cava Filters…](https://doi.org/10.1016/j.jvir.2020.06.014) (2020)
- <sub>`orthop-109`, checked by an AI acting as a specialist</sub>

**Use aspirin or injected heparin to prevent clots after surgery for a limb or pelvic fracture?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Low molecular weight heparin / Aspirin / Direct oral anticoagulant / No drug with early walking
- *It depends on:* past clot, active cancer, pelvic or hip region fracture, bleeding risk, kidney function, expected time off the leg
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASH: clot prevention in surgical patients
- *Documents:* [American Society of Hematology 2019 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2019000975) (2019)
- <sub>`orthop-017`, checked by an AI acting as a specialist</sub>

**Stop clot prevention at about two weeks after fracture surgery, or go on to five weeks?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop at about two weeks / Continue to about five weeks / Switch to a tablet for the remaining weeks
- *It depends on:* hip or pelvic fracture or lower leg, walking level, past clot or cancer, bleeding or wound drainage, kidney function, ability to inject at home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASH: clot prevention in surgical patients; AAOS: hip fractures in older adults
- *Documents:* [American Society of Hematology 2019 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2019000975) (2019)
- <sub>`orthop-110`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Clubfoot and foot shape</b> (2)</summary>

**Cast, inject or operate on a painful stiff flatfoot in a teenager?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Walking cast or insert / Steroid injection into the joint / Remove the bone bridge / Fusion or heel realignment
- *It depends on:* joined foot bones on CT, size of the bridge, arthritis in nearby joints, heel alignment, months of cast or insert tried, both feet
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-111`, checked by an AI acting as a specialist</sub>

**Recast, change bracing or operate when a clubfoot starts to turn in again?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Restart or change the brace / Repeat casting then brace / Repeat casting then tendon transfer / Limited or full surgical release
- *It depends on:* age, brace hours worn, stiffness, foot turning up on walking, past tendon cut, nerve or muscle disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-112`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Compartment syndrome</b> (5)</summary>

**Monitor compartment pressure when an unconscious or numb patient cannot report pain?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Continuous pressure monitoring / Repeated single measurements / Hourly examination alone / Fasciotomy during another operation
- *It depends on:* injury type, sedation or nerve block, limb tightness, diastolic blood pressure, staff able to recheck, expected hours until awake
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: acute compartment syndrome
- *Documents:* [(Interpretation of 2025 American Academy of Orthopaedic Surgeons (AAOS) on Management of Acute…](https://doi.org/10.7507/1002-1892.202603087) (2026)
- <sub>`orthop-113`, checked by an AI acting as a specialist</sub>

**Open the compartments now for a tight, painful limb, or keep checking?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Fasciotomy now / Measure pressures now then decide / Recheck at short set intervals
- *It depends on:* pain out of proportion, pain on passive stretch, compartment pressure against blood pressure, injury type, time since injury, alertness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: acute compartment syndrome; ACS: orthopedic trauma
- *Documents:* [(Interpretation of 2025 American Academy of Orthopaedic Surgeons (AAOS) on Management of Acute…](https://doi.org/10.7507/1002-1892.202603087) (2026)
- <sub>`orthop-018`, checked by an AI acting as a specialist</sub>

**Fix the broken bone at the same operation as the fasciotomy, or later?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Final fixation now / External frame now, fix at a later washout / Splint only
- *It depends on:* blood pressure and other injuries, contamination, muscle still alive, fracture site, surgeon and implants on hand
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: acute compartment syndrome
- *Documents:* [(Interpretation of 2025 American Academy of Orthopaedic Surgeons (AAOS) on Management of Acute…](https://doi.org/10.7507/1002-1892.202603087) (2026)
- <sub>`orthop-114`, checked by an AI acting as a specialist</sub>

**Is splitting the cast enough when pain keeps rising in an adult or child?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Split cast and padding to skin and recheck within the hour / Remove everything and measure pressures / Fasciotomy now
- *It depends on:* pain relief needs over time, pain on finger or toe stretch, numbness, hours since injury or surgery, anxiety or agitation in a child
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: acute compartment syndrome
- *Documents:* [(Interpretation of 2025 American Academy of Orthopaedic Surgeons (AAOS) on Management of Acute…](https://doi.org/10.7507/1002-1892.202603087) (2026)
- <sub>`orthop-115`, checked by an AI acting as a specialist</sub>

**Open the compartments when the diagnosis comes late, or leave the skin closed?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Leave closed and protect the kidneys / Fasciotomy now / Amputate dead or infected limb
- *It depends on:* hours since pressure rose, any muscle movement left, foot or hand circulation, potassium and kidney injury, infection signs, pressure still high
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: acute compartment syndrome
- *Documents:* [(Interpretation of 2025 American Academy of Orthopaedic Surgeons (AAOS) on Management of Acute…](https://doi.org/10.7507/1002-1892.202603087) (2026)
- <sub>`orthop-116`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Diabetic Charcot foot</b> (4)</summary>

**Which test to separate bone infection from Charcot change under a foot ulcer?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI of the foot / Bone sample for culture and tissue / White cell nuclear scan / Start antibiotics now for sepsis and sample at once
- *It depends on:* bone felt with a probe, ulcer over the changed bone, fever or sepsis, inflammation markers, recent antibiotics, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: diabetic foot infection; ACR: osteomyelitis of the foot in diabetes
- *Documents:* [IWGDF/IDSA Guidelines on the Diagnosis and Treatment of Diabetes-related Foot Infections…](https://doi.org/10.1093/cid/ciad527) (2023); [ACR Appropriateness Criteria® Suspected Osteomyelitis of the Foot in Patients With Diabetes…](https://doi.org/10.1016/j.jacr.2025.08.031) (2025); [Guidelines on the diagnosis and treatment of active Charcot neuro-osteoarthropathy in persons…](https://doi.org/10.1002/dmrr.3646) (2024)
- <sub>`orthop-117`, checked by an AI acting as a specialist</sub>

**Treat a hot, swollen diabetic foot with no ulcer as Charcot foot, or as infection?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Knee-high cast and no weight-bearing now, with X-ray then MRI / Cast plus antibiotics while tests settle it / Antibiotics and admission for infection
- *It depends on:* loss of protective sensation, skin break or ulcer, temperature difference between feet, X-ray changes, inflammation markers, fever
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: foot care
- *Documents:* [Guidelines on the diagnosis and treatment of active Charcot neuro-osteoarthropathy in persons…](https://doi.org/10.1002/dmrr.3646) (2024)
- <sub>`orthop-057`, checked by an AI acting as a specialist</sub>

**Operate on an unstable or ulcerated Charcot foot, or stay with cast and brace?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cast then custom brace / Remove the bony lump / Realign and fuse / Below-knee amputation
- *It depends on:* ulcer that returns over a bony lump, ability to fit a brace, joint instability, bone infection, leg blood flow, kidney disease and A1c
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: foot care
- *Documents:* [Guidelines on the diagnosis and treatment of active Charcot neuro-osteoarthropathy in persons…](https://doi.org/10.1002/dmrr.3646) (2024)
- <sub>`orthop-118`, checked by an AI acting as a specialist</sub>

**Move from the cast to a shoe now, or keep the Charcot foot in a cast?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue the knee-high cast / Step to a removable walking brace / Move to custom shoes with close temperature checks
- *It depends on:* skin temperature difference between feet, swelling and redness, healing on X-ray or MRI, weeks in a cast, foot shape and stability, other foot problems
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: foot care
- *Documents:* [Guidelines on the diagnosis and treatment of active Charcot neuro-osteoarthropathy in persons…](https://doi.org/10.1002/dmrr.3646) (2024)
- <sub>`orthop-119`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Distal radius fracture</b> (5)</summary>

**Is this set wrist fracture likely enough to slip to need an X-ray within a week?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* X-ray within a week / X-ray at two weeks / Ask about surgery now
- *It depends on:* age, first tilt and shortening, broken back edge, joint surface involved, ulna broken, quality of the setting
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAOS: wrist fractures
- <sub>`orthop-304`, draft</sub>

**Operate or cast a displaced wrist fracture after reduction?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cast / Surgical fixation with plate, pins or frame / Repeat reduction then recheck in a week
- *It depends on:* age over 65, alignment after reduction, joint step-off, hand demands, nerve symptoms, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: distal radius fractures
- *Documents:* [American Academy of Orthopaedic Surgeons/American Society for Surgery of the Hand Clinical…](https://doi.org/10.5435/jaaos-d-21-00719) (2022)
- <sub>`orthop-019`, checked by an AI acting as a specialist</sub>

**Which fixation once surgery is chosen for a wrist fracture?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Palm-side locking plate / Pins with a cast / External frame or bridge plate / Fragment-specific or dorsal plate
- *It depends on:* number and size of joint fragments, dorsal or palm-side break, open wound, bone quality, need for early hand use, other injuries
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOS: distal radius fractures
- *Documents:* [American Academy of Orthopaedic Surgeons/American Society for Surgery of the Hand Clinical…](https://doi.org/10.5435/jaaos-d-21-00719) (2022)
- <sub>`orthop-120`, checked by an AI acting as a specialist</sub>

**Operate when a wrist fracture has slipped at the one-week X-ray?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Accept the position and finish the cast / Surgical fixation / Repeat reduction and cast
- *It depends on:* age and hand demands, amount of slip, joint step, median nerve symptoms, bone quality, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: distal radius fractures
- *Documents:* [American Academy of Orthopaedic Surgeons/American Society for Surgery of the Hand Clinical…](https://doi.org/10.5435/jaaos-d-21-00719) (2022)
- <sub>`orthop-121`, checked by an AI acting as a specialist</sub>

**Skip further routine X-rays once a wrist fracture is stable after two weeks?**

- *When:* Monitor · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* No more X-rays unless symptoms change / X-ray at each visit / One X-ray when the cast comes off
- *It depends on:* cast or surgery, starting displacement, pain level, new fall, loss of motion, numbness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOS: distal radius fractures
- *Documents:* [American Academy of Orthopaedic Surgeons/American Society for Surgery of the Hand Clinical…](https://doi.org/10.5435/jaaos-d-21-00719) (2022)
- <sub>`orthop-122`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Driving after limb injury</b> (1)</summary>

**When may this patient drive again after a leg operation or an arm in a sling?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Not yet, review at the next visit / After a brake or control test / Now, with cautions
- *It depends on:* which limb, cast or sling still on, car type, opioid use, emergency stop strength, job driving
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-302`, draft</sub>

</details>

<details>
<summary><b>Elbow, forearm and scaphoid fracture</b> (6)</summary>

**Cast or screw a scaphoid fracture through the waist or upper end?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cast with CT to check healing / Screw fixation now / Cast first, screw if healing stalls
- *It depends on:* displacement on CT, waist or upper-end break, weeks since injury, other wrist injury, work or sport needs, smoking
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Surgery versus cast immobilisation for adults with a bicortical fracture of the scaphoid waist…](https://doi.org/10.1016/s0140-6736%2820%2930931-4) (2020); [Clinical effectiveness of early surgical fixation versus cast immobilization for adults with a…](https://doi.org/10.1302/0301-620x.108b1.bjj-2025-0122.r1) (2026)
- *Also faced in:* [Plastic surgery and burns](plastic-surgery-and-burns.md)
- <sub>`orthop-124`, checked by an AI acting as a specialist</sub>

**Fix a displaced point-of-elbow fracture in an older adult, or leave it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Sling and early motion / Plate fixation / Wire or suture fixation
- *It depends on:* age and arm demands, can straighten the elbow, elbow stable on X-ray, skin quality, need for a walker, open wound
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-125`, checked by an AI acting as a specialist</sub>

**Fix or replace the elbow for a shattered lower upper-arm bone in an older adult?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Plate fixation / Total elbow replacement / Lower-end upper arm bone replacement / Sling and early motion
- *It depends on:* joint fragment size, bone quality, elbow arthritis, open wound, ability to accept lifelong lifting limits, fitness for surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-126`, checked by an AI acting as a specialist</sub>

**Move early, fix or replace a broken radial head?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Short sling and early motion / Fix with screws or plate / Replace the radial head / Remove the radial head
- *It depends on:* number of pieces, block to forearm turning after draining the joint, elbow stability, forearm and wrist pain, displacement, arm demands
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-127`, checked by an AI acting as a specialist</sub>

**Operate on a dislocated elbow with breaks of the radial head and coronoid?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repair the bones and ligaments / Splint briefly with weekly X-rays / Temporary hinge or frame
- *It depends on:* joint stays in place on CT, radial head pieces, coronoid fragment size, elbow stable near full straightening, days since injury, arm demands
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-128`, checked by an AI acting as a specialist</sub>

**Reduce or operate tonight on a dislocated lunate or wrist?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Closed reduction now, then planned repair / Open reduction and nerve release tonight / Transfer tonight to a hand surgeon
- *It depends on:* median nerve numbness and trend, lunate position on the side X-ray, open wound, hours since injury, closed reduction worked or not
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-123`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Exertional heat stroke</b> (1)</summary>

**Cool a collapsed athlete on site before transport, or leave at once for hospital?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Cool on site then transport / Transport with active cooling on the way / Treat another cause first while cooling
- *It depends on:* rectal temperature, confusion, cold water tub on site, airway safety, ambulance arrival time, other causes of collapse
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACSM: exertional heat illness; NATA: exertional heat illness
- *Documents:* [National Athletic Trainers' Association Position Statement: Exertional Heat Illnesses](https://doi.org/10.4085/1062-6050-50.9.07) (2015); [Prehospital management of exertional heat stroke at sports competitions: International Olympic…](https://doi.org/10.1136/bjsports-2020-103854) (2021)
- *Also faced in:* [Public health, travel and occupational medicine](public-health-travel-and-occupational-medicine.md)
- <sub>`orthop-020`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Exertional leg pain</b> (1)</summary>

**Measure muscle pressures for a runner's tight, painful lower legs?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Training and running form change first / Pressure test before and after exercise / MRI for stress fracture / Artery scan after exercise
- *It depends on:* pain onset and relief with rest, numbness or foot weakness, bone tenderness, pulses after exercise, training change, past leg surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-260`, draft</sub>

</details>

<details>
<summary><b>Femoral shaft fracture</b> (1)</summary>

**Hold a broken thigh bone with skin traction, a bone pin or a splint until surgery?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Padded splint or pillow / Skin traction / Pin through the bone with weights / External frame if surgery is delayed or the patient is unstable
- *It depends on:* hours until surgery, fracture site and shortening, age and weight, skin condition, pelvic or knee injury, pain
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-282`, draft</sub>

</details>

<details>
<summary><b>Femur and tibia shaft fracture</b> (7)</summary>

**Add thin-cut CT or MRI for a hidden femoral neck break before nailing a femoral shaft?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Thin-cut CT plus hip X-rays in surgery / Fast MRI plus hip X-rays in surgery / Hip X-rays in surgery alone
- *It depends on:* high-energy crash, hip pain, quality of hip X-rays, existing pelvis CT, blood pressure, delay the scan would cause
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-129`, checked by an AI acting as a specialist</sub>

**Is new confusion or low oxygen after a femur fracture fat embolism or something else?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Oxygen and ICU care as fat embolism / Oxygen plus CT of the lung arteries now / Oxygen plus head CT or MRI now
- *It depends on:* hours since injury, pinpoint skin spots, oxygen need, one-sided weakness, clot prevention given, head or chest injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-130`, checked by an AI acting as a specialist</sub>

**Cast or nail a closed tibial shaft fracture?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cast then walking brace / Nail / Plate / External frame
- *It depends on:* alignment and shortening after reduction, fibula broken or not, swelling and compartment risk, knee or ankle joint involved, work needs, smoking
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-131`, checked by an AI acting as a specialist</sub>

**Fix a femur fracture beside a hip or knee replacement, or revise the implant?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Plate or nail and keep the implant / Longer-stem revision with fixation / Replace the end of the femur / Brace and comfort care
- *It depends on:* implant loose or solid, fracture level, bone left, infection signs, pain before the fall, fitness for surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-132`, checked by an AI acting as a specialist</sub>

**Which operation for a break just above the knee in a frail older adult?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Plate or nail / Nail and plate together / Knee replacement that replaces the femur end / Brace with comfort care
- *It depends on:* joint surface broken, bone quality, knee arthritis, metal already in the leg, walking before the fall, fitness for surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-133`, checked by an AI acting as a specialist</sub>

**Nail a broken femur now, or use a temporary frame first, in a badly injured patient?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Nail within a day once resuscitated / External frame now and nail later / Traction for a short time while resuscitating
- *It depends on:* lactate and base deficit trend, blood pressure after transfusion, temperature and clotting, lung injury, brain pressure, other operations needed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EAST: timing of femur fracture fixation; ACS: orthopedic trauma
- <sub>`orthop-134`, checked by an AI acting as a specialist</sub>

**Plate a high-energy break into the knee or ankle end of the tibia now, or frame it first?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Spanning frame, then plate when swelling settles / Early plate fixation / Splint and raise, then plate / Circular frame as final treatment
- *It depends on:* skin blisters and wrinkling, swelling, compartment signs, foot pulses, shortening or dislocation, open wound
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: orthopedic trauma
- <sub>`orthop-135`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Finger amputation</b> (1)</summary>

**Transfer a patient with an amputated finger or thumb to a replantation center tonight?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transfer now for replantation / Local wound closure or revision amputation / Send photos and X-rays for hand surgeon review first
- *It depends on:* thumb or several digits, level of amputation, clean cut or crush, hours without blood flow and cooling, child, smoking
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Patient-Reported and Functional Outcomes After Revision Amputation and Replantation of Digit…](https://doi.org/10.1001/jamasurg.2019.0418) (2019)
- <sub>`orthop-058`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Finger tendon sheath infection</b> (1)</summary>

**Wash out a swollen, bent finger tonight, or start antibiotics and watch?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Washout tonight / Intravenous antibiotics with recheck within hours / Transfer to a hand surgeon tonight
- *It depends on:* pain on passive straightening, swelling along the whole finger, hours since onset, bite or puncture, immune suppression, finger blood flow
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Also faced in:* [Plastic surgery and burns](plastic-surgery-and-burns.md)
- <sub>`orthop-021`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Foot fracture</b> (6)</summary>

**Which next image for midfoot pain and sole bruising when standard X-rays look normal?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Standing X-rays of both feet / CT / MRI / Boot and repeat standing X-rays in a week or two
- *It depends on:* ability to stand, bruise on the sole, twisting or crush injury, pain on midfoot stress, diabetes with nerve damage, swelling
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: acute foot trauma imaging
- <sub>`orthop-137`, checked by an AI acting as a specialist</sub>

**Boot, no-weight cast or screw for a break near the base of the fifth foot bone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stiff shoe or boot with walking / Cast without weight / Screw fixation
- *It depends on:* exact fracture zone, new break or stress break on X-ray, competitive sport, past break there, high-arched foot, displacement
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-138`, checked by an AI acting as a specialist</sub>

**Fix or fuse an unstable midfoot joint injury?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Screw or plate fixation / Primary fusion / Temporary frame or pins first / Cast without surgery
- *It depends on:* ligament tear alone or with fracture, joint surface damage, weeks since injury, skin and swelling, age and sport, diabetes with nerve damage
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-139`, checked by an AI acting as a specialist</sub>

**Operate on a displaced heel bone fracture, or treat it without surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No surgery with early motion / Fixation through a small cut / Open plate fixation / Primary joint fusion
- *It depends on:* joint step on CT, heel widening and tilt, smoking, diabetes or poor circulation, work demands, skin swelling
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-140`, checked by an AI acting as a specialist</sub>

**Operate tonight on a heel fracture that is stretching the skin over the Achilles?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Operate tonight / Splint with toes down and recheck within hours / Transfer tonight
- *It depends on:* skin pale or not refilling, bone displacement, hours since injury, skin already broken, smoking or diabetes, circulation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-136`, checked by an AI acting as a specialist</sub>

**Reduce or fix a displaced talus neck fracture tonight, or plan surgery for later?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Urgent closed reduction, then planned fixation / Open reduction and fixation tonight / Transfer tonight / Splint and early planned fixation if not dislocated
- *It depends on:* joint dislocated, skin stretched or broken, foot blood flow, nerve symptoms, closed reduction worked or not, surgeon experience
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-141`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Forefoot and heel pain</b> (6)</summary>

**Brace or rebuild a painful collapsing flat foot that is still flexible?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Brace or insole with calf and tendon strengthening / Tendon transfer with heel bone shift / Add lengthening of the outer foot or a midfoot correction
- *It depends on:* single-leg heel rise, heel tilt, forefoot drift on standing X-ray or CT, months of bracing tried, body weight, diabetes or smoking
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AOFAS: progressive collapsing foot deformity
- *Documents:* [Progressive Collapsing Foot Deformity: Consensus on Goals for Operative Correction](https://doi.org/10.1177/1071100720950759) (2020); [Consensus for the Indication of a Medializing Displacement Calcaneal Osteotomy in the…](https://doi.org/10.1177/1071100720950747) (2020)
- <sub>`orthop-142`, checked by an AI acting as a specialist</sub>

**Fuse the hindfoot or save motion when a collapsing flat foot has turned stiff?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Custom ankle brace / Fuse the joint below the ankle / Fuse several hindfoot joints / Correct the foot and treat the tilted ankle in stages
- *It depends on:* joint arthritis, how far the heel corrects by hand, ankle tilt, age and body weight, bone density, diabetes with nerve damage
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AOFAS: progressive collapsing foot deformity
- *Documents:* [Progressive Collapsing Foot Deformity: Consensus on Goals for Operative Correction](https://doi.org/10.1177/1071100720950759) (2020); [Consensus on Indications for Isolated Subtalar Joint Fusion and Naviculocuneiform Fusions for…](https://doi.org/10.1177/1071100720950738) (2020)
- <sub>`orthop-143`, checked by an AI acting as a specialist</sub>

**Inject or remove a nerve lump between the toes that still hurts after shoe changes?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Shoe insert and pad / Steroid injection / Nerve removal / Nerve decompression
- *It depends on:* size on ultrasound or MRI, relief from numbing injection, number of steroid injections, unstable toe joint nearby, diabetes with nerve damage, acceptance of toe numbness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACFAS: forefoot disorders
- <sub>`orthop-144`, checked by an AI acting as a specialist</sub>

**Operate on a bunion, or keep to wider shoes and pads?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Wider shoes, pads and insole / Realign the big toe bone / Fuse the big toe or midfoot joint
- *It depends on:* pain in roomy shoes, overlapping toes or sores, bunion angle on standing X-ray, blood flow, diabetes with nerve damage, appearance as the only concern
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACFAS: bunion; AOFAS: bunion surgery
- *Documents:* [The American College of Foot and Ankle Surgeons® Clinical Consensus Statement: Hallux Valgus](https://doi.org/10.1053/j.jfas.2021.08.011) (2022)
- <sub>`orthop-145`, checked by an AI acting as a specialist</sub>

**Trim, fuse or replace the joint of a stiff, arthritic big toe?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stiff-soled shoe and steroid injection / Trim the bone spur / Fuse the joint / Joint implant
- *It depends on:* joint space left, pain in mid-motion or only at the end, toe alignment, running or heel-wearing goals, bone quality, smoking
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACFAS: stiff big toe
- *Documents:* [ACFAS Clinical Consensus Statements: Hallux Rigidus](https://doi.org/10.1053/j.jfas.2024.07.006) (2024)
- <sub>`orthop-146`, checked by an AI acting as a specialist</sub>

**Which next step when heel pain lasts months despite stretching and shoe changes?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Shock wave treatment / One steroid injection / Night splint and taping / Surgical release
- *It depends on:* months of symptoms, past steroid injections, morning first-step pain, fat pad thinning, nerve tingling, work standing time
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APTA: heel pain and plantar fasciitis; ACFAS: heel pain
- *Documents:* [Assessing Comparator Interventions in Trials in People With Plantar Heel Pain: A Scoping…](https://doi.org/10.2519/jospt.2026.14309) (2026)
- <sub>`orthop-147`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Fracture clinic list</b> (1)</summary>

**Which new fracture referrals need a clinic visit this week, and which can wait or be phoned?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Clinic within days / Clinic in one to two weeks / Phone or video review / Discharge with written advice
- *It depends on:* fracture site and shift, age, joint involved, skin or nerve worry, splint in place, days since injury
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [The clinical and cost effectiveness of a virtual fracture clinic service: An interrupted time…](https://doi.org/10.1302/2046-3758.65.BJR-2017-0330.R1) (2017)
- <sub>`orthop-273`, draft</sub>

</details>

<details>
<summary><b>Fracture healed with metal in place</b> (1)</summary>

**Remove plates, nails or screws after the fracture has healed, or leave them in?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Leave in / Prove the metal is the cause with an injection or scan first / Remove
- *It depends on:* pain at the metal, healing on X-ray or CT, growth left in a child, infection signs, nerve close to the metal, months since surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-267`, draft</sub>

</details>

<details>
<summary><b>Fracture not healing</b> (6)</summary>

**Is a nailed shin fracture unlikely enough to heal that repeat surgery should be planned early?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Keep watching with set X-rays to about six months / CT and infection tests now / Plan early repeat surgery
- *It depends on:* weeks since nailing, bridging bone on X-ray, open fracture or flap, gap at the break, infection, compartment syndrome, smoking or diabetes
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACR: delayed fracture healing imaging
- *Documents:* [NURD 2.0: Prediction of tibial nonunion after intramedullary nail fixation at any time within…](https://doi.org/10.1016/j.injury.2020.12.024) (2021)
- <sub>`orthop-252`, draft</sub>

**Keep or remove the metal when a fracture is infected before it has healed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Wash out, keep the metal, antibiotics until healed / Remove and refix in one operation / Remove, frame and refix in stages / Antibiotics alone if unfit for surgery
- *It depends on:* weeks since fixation, fixation stable or loose, healing on CT, germ and drug choices, soft tissue cover, health and smoking
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [2025 Update to WikiGuidelines for the management of pyogenic osteomyelitis in adults](https://doi.org/10.1016/j.amjmed.2025.10.040) (2026)
- *Also faced in:* [Infectious disease](infectious-disease.md)
- <sub>`orthop-148`, checked by an AI acting as a specialist</sub>

**Which repair for a missing segment of leg bone after an open fracture or infection?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Two-stage graft around a cement spacer / Gradual bone transport / Shorten now, lengthen later / Amputation
- *It depends on:* gap length, infection cleared, soft tissue cover, foot sensation and blood flow, smoking, tolerance of months in a frame
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-149`, checked by an AI acting as a specialist</sub>

**Which repeat operation for an uninfected thigh or shin bone that has not healed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Exchange for a larger nail / Add a plate with or without graft / Remove locking screws to let it compress / Circular frame
- *It depends on:* infection tests, callus present or absent, gap size, alignment, fixation loose or broken, smoking
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-150`, checked by an AI acting as a specialist</sub>

**Does this slow-healing fracture meet the payer's rules for a bone growth stimulator?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Order the device / Repeat X-rays to complete the proof / Choose surgery instead
- *It depends on:* months since injury, X-ray dates and change, bone involved, gap size, surgery already done, smoking
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: coverage of bone growth stimulators
- <sub>`orthop-298`, draft</sub>

**Revise a slow-healing fracture now, or give it more time?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Wait with repeat imaging / CT plus infection tests, then decide / Revise the fixation, with graft if needed / Bone growth stimulator
- *It depends on:* months since injury, infection signs and blood markers, bridging bone on CT, smoking, fixation stability, vitamin D
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: delayed fracture healing imaging; FDA: bone growth stimulators
- *Documents:* [ACR Appropriateness Criteria® Delayed Fracture Healing](https://doi.org/10.1016/j.jacr.2026.11.015) (2026)
- <sub>`orthop-022`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Fragility fracture prevention</b> (5)</summary>

**Order bone density testing when a hip or pelvis X-ray taken for another reason suggests weak bone?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Order a bone density scan / Calculate fracture risk first / No action
- *It depends on:* age 50 or over, sex, past fracture, steroid use, falls, previous bone density result
- *AI:* ■ acts. Today: authorized product, such as OsteoSight Hip
- *Guidance to check:* USPSTF: osteoporosis screening; ACR: osteoporosis imaging
- *Documents:* [Screening for Osteoporosis to Prevent Fractures: US Preventive Services Task Force…](https://doi.org/10.1001/jama.2024.27154) (2025)
- <sub>`orthop-023`, checked by an AI acting as a specialist</sub>

**X-ray both whole femurs for thigh pain in someone on long-term bone medicine?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* X-ray both femurs / MRI if X-ray is normal / Treat as muscle pain with early recheck
- *It depends on:* years on bisphosphonate or denosumab, groin or thigh pain, pain on weight-bearing, steroid use, past femur fracture
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASBMR: atypical femur fractures; FDA: bisphosphonate label
- *Documents:* [The clinician's guide to prevention and treatment of osteoporosis](https://doi.org/10.1007/s00198-021-05900-y) (2022)
- <sub>`orthop-024`, checked by an AI acting as a specialist</sub>

**Nail the other thigh bone before it breaks after an atypical femur fracture?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Preventive nail / Protected weight with repeat imaging / Usual walking with imaging if pain starts
- *It depends on:* thigh or groin pain, crack line on X-ray or MRI, swelling in the bone, femur bowing, years on bone medicine, fitness for surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASBMR: atypical femur fractures
- <sub>`orthop-151`, checked by an AI acting as a specialist</sub>

**Treat for osteoporosis on the fracture alone, or wait for a bone density scan?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start treatment now and scan later / Scan first, then decide / Blood tests for other causes before treatment
- *It depends on:* fracture site, force of the fall, age and sex, steroid use, kidney function and calcium, signs of cancer
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASBMR: secondary fracture prevention
- *Documents:* [The clinician's guide to prevention and treatment of osteoporosis](https://doi.org/10.1007/s00198-021-05900-y) (2022)
- <sub>`orthop-152`, checked by an AI acting as a specialist</sub>

**Who starts bone protection after this fracture, and who checks it happened?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Start before discharge by the ward team / Refer to a fracture prevention service / Write to the family doctor and check at a set date
- *It depends on:* fracture service on site, family doctor in place, drug already taken, kidney function, dental work planned, hospital stay or clinic only
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Orthopaedic Association: Own the Bone; ASBMR: secondary fracture prevention
- <sub>`orthop-301`, draft</sub>

</details>

<details>
<summary><b>Front knee pain</b> (1)</summary>

**Which first treatment for front knee pain without injury in an active person?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Hip and thigh strengthening / Strengthening plus short-term taping or insoles / Cut running load first / Examine hip and image when warning signs exist
- *It depends on:* pain on stairs and squatting, swelling or locking, hip and thigh strength, recent training jump, hip motion in a teenager, weeks of symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APTA: patellofemoral pain
- <sub>`orthop-263`, draft</sub>

</details>

<details>
<summary><b>Frozen shoulder</b> (1)</summary>

**Inject, stretch the joint or release a frozen shoulder, or stay with exercise?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Exercise therapy with pain relief / Steroid injection into the joint plus therapy / Fluid stretching injection / Manipulation or keyhole release
- *It depends on:* months of symptoms, pain or stiffness as the main complaint, diabetes, motion lost in all directions, X-ray free of arthritis, therapy already tried
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APTA: shoulder adhesive capsulitis
- *Also faced in:* [Rehabilitation medicine](rehabilitation-medicine.md)
- <sub>`orthop-153`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hand bite wound</b> (1)</summary>

**Wash out a knuckle cut from a punch to the mouth in surgery, or clean it and give antibiotics?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Surgical washout of the joint with antibiotics / Bedside washout, antibiotics, leave open and recheck within a day / Transfer to a hand surgeon
- *It depends on:* wound over the knuckle joint, hours since injury, joint or tendon seen in the wound, redness or pus, pain on moving the finger, fracture or tooth fragment on X-ray
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: skin and soft tissue infections
- *Documents:* [Practice guidelines for the diagnosis and management of skin and soft tissue infections: 2014…](https://doi.org/10.1093/cid/ciu444) (2014)
- <sub>`orthop-154`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hand fracture</b> (1)</summary>

**Buddy-tape or operate on a broken knuckle bone of the little finger?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Buddy tape or soft wrap with early motion / Closed reduction and splint / Pins or plate
- *It depends on:* angle of the break, finger rotation or overlap when making a fist, open wound or bite, shortening, hand demands, days since injury
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-155`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Heat and storms at sport</b> (2)</summary>

**Go ahead, shorten or cancel practice in today's heat?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Go ahead with extra breaks / Shorten and drop pads / Move indoors or to a cooler hour / Cancel
- *It depends on:* heat index from a field meter, days of heat training so far, pads worn, athletes at higher risk, cold tub on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NATA: exertional heat illness
- *Documents:* [National Athletic Trainers' Association Position Statement: Exertional Heat Illnesses](https://doi.org/10.4085/1062-6050-50.9.07) (2015)
- <sub>`orthop-306`, draft</sub>

**When should play stop for lightning, and when may it start again?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and clear the field now / Get ready and watch the storm / Restart after a set clear time
- *It depends on:* distance or time to thunder, storm direction, minutes to safe shelter, crowd size, minutes since last strike
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NATA: lightning safety in sport
- *Documents:* [National Athletic Trainers' Association position statement: lightning safety for athletics and…](https://doi.org/10.4085/1062-6050-48.2.25) (2013)
- <sub>`orthop-307`, draft</sub>

</details>

<details>
<summary><b>Hip fracture</b> (13)</summary>

**Keep a hip fracture patient at a small hospital, or transfer for faster surgery?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Operate here within a day / Transfer today / Stabilize here with an agreed transfer time
- *It depends on:* hours until surgery here and there, blood thinner, heart or lung disease needing ICU, fracture type and implants on hand, pain control, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: hip fractures in older adults
- <sub>`orthop-256`, draft</sub>

**Order an MRI when hip X-rays look normal but an older adult cannot bear weight after a fall?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI now / CT now / Admit and MRI in the morning
- *It depends on:* ability to bear weight, pain on hip rotation, age, bone density history, MRI safety, time until scanner is free
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: acute hip pain imaging; AAOS: hip fractures in older adults
- *Documents:* [ACR Appropriateness Criteria® Acute Hip Pain: 2024 Update](https://doi.org/10.1016/j.jacr.2025.02.039) (2025)
- <sub>`orthop-025`, checked by an AI acting as a specialist</sub>

**Is early death or confusion likely enough to put a hip fracture patient under shared geriatric care?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Shared surgical and geriatric care from admission / Surgical ward with geriatric consultation when needed / Medical ward with surgical consultation
- *It depends on:* age, memory and confusion, hemoglobin, heart lung or kidney disease, cancer, living in a care home, walking before the fall
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAOS: hip fractures in older adults
- *Documents:* [Prediction of Postoperative Outcomes Following Hip Fracture Surgery: Independent Validation…](https://doi.org/10.1016/j.jamda.2020.07.013) (2021); [Effects of Orthogeriatric Care Models on Outcomes of Hip Fracture Patients: A Systematic…](https://doi.org/10.1007/s00223-021-00913-5) (2022)
- <sub>`orthop-249`, draft</sub>

**Fix or replace the hip for an undisplaced femoral neck fracture in a frail older adult?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fix with screws or a sliding hip screw / Partial hip replacement / Total hip replacement / No operation with early walking and repeat X-rays
- *It depends on:* backward tilt on the side X-ray, age, walking before the fall, bone quality, hip arthritis, fitness for a longer operation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: hip fractures in older adults
- *Documents:* [AAOS Clinical Practice Guideline Summary: Management of Hip Fractures in Older Adults](https://doi.org/10.5435/jaaos-d-22-00125) (2022)
- <sub>`orthop-156`, checked by an AI acting as a specialist</sub>

**Replace half or all of the hip, or fix it, for a displaced femoral neck fracture in an older adult?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Partial hip replacement / Total hip replacement / Fix with screws or a sliding hip screw / Comfort care without surgery
- *It depends on:* age, fitness for surgery, walking before the fall, cognition, existing hip arthritis, life expectancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: hip fractures in older adults
- *Documents:* [AAOS Clinical Practice Guideline Summary: Management of Hip Fractures in Older Adults](https://doi.org/10.5435/jaaos-d-22-00125) (2022)
- <sub>`orthop-026`, checked by an AI acting as a specialist</sub>

**Use a nail or a sliding hip screw for a hip fracture just below the femoral neck?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Sliding hip screw / Short nail / Long nail
- *It depends on:* number of fragments, outer bone wall intact or thin, reverse-slope or lower extension, bowed thigh bone, metal already in the femur, cancer in the bone
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOS: hip fractures in older adults
- *Documents:* [(Interpretations of Management of Hip Fractures in Older Adults:Evidence-Based Clinical…](https://doi.org/10.12200/j.issn.1003-0034.2023.03.017) (2023)
- <sub>`orthop-157`, checked by an AI acting as a specialist</sub>

**Which hip fracture patient goes first on tomorrow's operating list?**

- *When:* Choose treatment · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Longest wait first when all are ready / Frailest or most confused first / Ready patient first while another is made ready
- *It depends on:* hours since arrival, medically ready or not, blood thinner timing, confusion and pain, fracture type, surgeon skill needed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: hip fractures in older adults; ACS: orthopedic trauma best practices
- <sub>`orthop-272`, draft</sub>

**Cement the stem for a hip fracture replacement when heart or lung disease is severe?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cemented stem with collapse precautions / Uncemented stem / Screw fixation instead of replacement
- *It depends on:* heart failure or lung artery pressure, blood pressure under anesthesia, thigh bone shape and quality, cancer in the femur, anesthesia team readiness, walking goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: hip fractures in older adults
- *Documents:* [(Interpretations of Management of Hip Fractures in Older Adults:Evidence-Based Clinical…](https://doi.org/10.12200/j.issn.1003-0034.2023.03.017) (2023)
- <sub>`orthop-158`, checked by an AI acting as a specialist</sub>

**Fix a displaced femoral neck fracture tonight in an adult under about 60?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Reduce and fix tonight / First case in the morning / Transfer tonight to a trauma center / Total hip replacement for a diseased joint
- *It depends on:* hours since injury, displacement, life-threatening injuries, hip surgeon available, bone or joint disease, alcohol or steroid use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-159`, checked by an AI acting as a specialist</sub>

**Operate within a day, or wait to correct a medical problem or a blood thinner first?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Operate at the next available slot / Reverse the blood thinner and operate within a day / Short delay with a set target to correct / Operate under general anesthesia instead of spinal
- *It depends on:* time since admission, last blood thinner dose, kidney function, unstable heart or lung disease, spinal anesthesia plan, frailty
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: hip fractures in older adults; ASRA: regional anesthesia with blood thinners
- *Documents:* [(Interpretations of Management of Hip Fractures in Older Adults:Evidence-Based Clinical…](https://doi.org/10.12200/j.issn.1003-0034.2023.03.017) (2023)
- <sub>`orthop-027`, checked by an AI acting as a specialist</sub>

**Allow full weight on the leg the day after hip fracture surgery?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Full weight as tolerated / Partial weight until a repeat X-ray / Bed-to-chair transfers only for a short set period
- *It depends on:* fracture pattern, quality of the fixation or replacement, age, ability to follow limits, other limb injuries, pain
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOS: hip fractures in older adults
- *Documents:* [AAOS Clinical Practice Guideline Summary: Management of Hip Fractures in Older Adults](https://doi.org/10.5435/jaaos-d-22-00125) (2022)
- <sub>`orthop-160`, checked by an AI acting as a specialist</sub>

**Which rescue when screws cut out or a hip fracture fails to heal?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Total or partial hip replacement / Refix with a change of angle or graft / Remove the metal only / Pain control without surgery
- *It depends on:* infection tests, femoral head and socket damage, age, bone left, walking before the fracture, fitness for surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-161`, checked by an AI acting as a specialist</sub>

**Send home, to a rehabilitation hospital or to a nursing facility after hip fracture surgery?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with therapy visits / Rehabilitation hospital / Skilled nursing facility
- *It depends on:* walking and self-care before the fall, walking now, memory and confusion, help and stairs at home, medical needs, insurance cover
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: inpatient rehabilitation facility coverage
- <sub>`orthop-269`, draft</sub>

</details>

<details>
<summary><b>Hip osteoarthritis</b> (4)</summary>

**Which next test when worn hip and lower back could each explain the pain?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Numbing injection into the hip under imaging / Lower spine MRI / Exercise therapy with recheck before more tests
- *It depends on:* groin or buttock pain, pain on hip rotation, leg numbness or weakness, hip X-ray severity, walking distance and relief on sitting, past spine surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: chronic hip pain imaging; ACR: low back pain imaging
- *Documents:* [ACR Appropriateness Criteria® Chronic Hip Pain: 2022 Update](https://doi.org/10.1016/j.jacr.2023.02.019) (2023)
- <sub>`orthop-162`, checked by an AI acting as a specialist</sub>

**Give a steroid injection into an arthritic hip, or avoid it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid injection under imaging / Exercise therapy with an oral anti-inflammatory if safe / Skip injection and plan replacement / Inject and set surgery for a later date
- *It depends on:* planned replacement date, number of past hip injections, fast joint loss on X-ray, diabetes control, infection signs, pain blocking exercise
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOS: hip osteoarthritis; ACR (rheumatology): osteoarthritis management
- *Documents:* [American Academy of Orthopaedic Surgeons Clinical Practice Guideline Summary Management of…](https://doi.org/10.5435/jaaos-d-24-00420) (2024); [2019 American College of Rheumatology/Arthritis Foundation Guideline for the Management of…](https://doi.org/10.1002/art.41142) (2020)
- <sub>`orthop-163`, checked by an AI acting as a specialist</sub>

**Realign the socket or replace the joint in a young adult with a painful shallow hip?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Socket realignment surgery / Total hip replacement / Exercise therapy and activity change
- *It depends on:* cartilage loss on X-ray or MRI, socket coverage angle, age, hip motion, labrum tear, plans for pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-164`, checked by an AI acting as a specialist</sub>

**Replace the hip now or hold off in an adult under 50 with severe arthritis?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Replace now / Joint-preserving surgery while cartilage remains / Continue exercise and medicines with a review date
- *It depends on:* pain and lost function, cartilage left, cause such as dysplasia or childhood hip disease, job demands, likely need for repeat surgery, treatments already tried
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR (rheumatology)/AAHKS: timing of joint replacement; AAOS: hip osteoarthritis
- *Documents:* [2023 American College of Rheumatology and American Association of Hip and Knee Surgeons…](https://doi.org/10.1016/j.arth.2023.09.003) (2023)
- <sub>`orthop-165`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hip osteonecrosis</b> (7)</summary>

**Order a hip MRI for groin pain with normal X-rays in a patient on steroids or with sickle cell?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI of both hips now / Repeat X-ray in weeks / Treat as muscle strain with early recheck
- *It depends on:* steroid dose and duration, alcohol use, sickle cell or Gaucher disease, past hip fracture or dislocation, pain on hip rotation, opposite hip symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: osteonecrosis imaging
- <sub>`orthop-059`, checked by an AI acting as a specialist</sub>

**Scan the other hip, knees and shoulders when one hip has osteonecrosis?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI of both hips / MRI of both hips and any painful joint / Whole-body MRI
- *It depends on:* pain in other joints, steroid dose and duration, sickle cell disease, lupus, number of sites already known, whether finding it would change treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: osteonecrosis imaging
- <sub>`orthop-166`, checked by an AI acting as a specialist</sub>

**Treat bone swelling on a hip MRI in late pregnancy as temporary, or as early bone death?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Crutches with repeat MRI in weeks / Orthopedic review for osteonecrosis treatment / Strict bed-to-chair care and urgent surgical opinion for a crack
- *It depends on:* crescent or band line on MRI, crack in the femoral neck, steroid or alcohol use, weeks pregnant or since birth, ability to bear weight, opposite hip pain
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: osteonecrosis imaging
- <sub>`orthop-167`, checked by an AI acting as a specialist</sub>

**Grade this hip MRI as a lesion likely to collapse, or as a small one safe to watch?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Plan joint-preserving surgery / Watch with repeat imaging / CT to look for early collapse
- *It depends on:* share of femoral head involved, lesion under the weight-bearing dome, bone swelling on MRI, crescent line on X-ray or CT, continued steroid use, pain
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACR: osteonecrosis imaging
- <sub>`orthop-060`, checked by an AI acting as a specialist</sub>

**Offer core decompression before the femoral head collapses, or watch and wait?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Core decompression / Observation with repeat imaging / Core decompression with bone marrow cells or graft / Rotational osteotomy
- *It depends on:* stage and lesion size, symptoms, age, cause still active such as steroids, opposite hip status, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-061`, checked by an AI acting as a specialist</sub>

**Replace the hip, or try to save it, in a young adult whose femoral head has collapsed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Total hip replacement / Vascularized bone graft or osteotomy / Pain control and delay
- *It depends on:* depth of collapse, socket cartilage damage, age, pain and function, cause such as sickle cell or steroids, expected implant life
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR (rheumatology)/AAHKS: timing of joint replacement
- *Documents:* [2023 American College of Rheumatology and American Association of Hip and Knee Surgeons…](https://doi.org/10.1016/j.arth.2023.09.003) (2023)
- <sub>`orthop-062`, checked by an AI acting as a specialist</sub>

**Repeat hip imaging at this visit for known osteonecrosis without collapse, or wait for symptoms?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat MRI now / X-rays now with MRI if changed / Clinical review at a set interval
- *It depends on:* months since last MRI, new or worse groin pain, lesion size at baseline, continued steroid or alcohol exposure, opposite hip status, activity of the underlying disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: osteonecrosis imaging
- <sub>`orthop-063`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Implant not available</b> (1)</summary>

**Start the operation when the planned implant size or set is not in the building?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Wait for delivery / Use another suitable system / Change the list order / Postpone
- *It depends on:* other sizes or systems on the shelf, delivery time, patient asleep or not, urgency, surgeon's practice with another system
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`orthop-288`, draft</sub>

</details>

<details>
<summary><b>Implant recall</b> (1)</summary>

**Which patients must be called back after a joint implant is recalled?**

- *When:* Monitor · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Visit and X-ray soon / Letter with advice and a routine check / No visit, correct the record
- *It depends on:* exact part and lot number, implant still in place, symptoms, last X-ray date, recall advice, current address
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: medical device recalls; American Joint Replacement Registry: implant tracing
- <sub>`orthop-290`, draft</sub>

</details>

<details>
<summary><b>Infant hip dysplasia</b> (5)</summary>

**Order a hip ultrasound for an infant whose hip exam is normal?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No scan with repeat exams / Ultrasound at about six weeks / X-ray after the hip bone appears
- *It depends on:* breech position, family history, history of instability, tight swaddling, age in weeks, sex
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOS: infant hip dysplasia; AAP: infant hip dysplasia
- *Documents:* [Detection and Nonoperative Management of Pediatric Developmental Dysplasia of the Hip in…](https://guidelinecentral.com/guideline/1675736) (2022)
- <sub>`orthop-028`, checked by an AI acting as a specialist</sub>

**Act on this infant's hip ultrasound as dysplasia, or repeat it later?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Start a harness / Repeat ultrasound in weeks / Return to routine checks
- *It depends on:* alpha angle, socket coverage, hip stability on exam, age in weeks, breech position, scan quality
- *AI:* ● recommends. Today: authorized product, such as MEDO ARIA
- *Guidance to check:* AAOS: infant hip dysplasia; AAP: infant hip dysplasia
- *Documents:* [Detection and Nonoperative Management of Pediatric Developmental Dysplasia of the Hip in…](https://guidelinecentral.com/guideline/1675736) (2022)
- <sub>`orthop-029`, checked by an AI acting as a specialist</sub>

**Closed or open reduction for a dislocated hip found after six months of age?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Closed reduction and body cast / Open reduction / Open reduction with bone realignment / Leave alone in an older child with both hips out
- *It depends on:* age and walking, stability and width of the safe zone under anesthesia, blocked reduction on contrast X-ray, bone center of the ball visible, past treatment, both hips involved
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-168`, checked by an AI acting as a specialist</sub>

**Change treatment when a harness has not reduced a dislocated infant hip after three weeks?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refit and allow a short further trial / Stop and switch to a rigid brace / Stop and plan reduction under anesthesia
- *It depends on:* age in weeks, hip position on ultrasound, ball able to be pushed back in, hours worn and fit, both hips involved, nerve or skin problem
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: infant hip dysplasia
- *Documents:* [Detection and Nonoperative Management of Pediatric Developmental Dysplasia of the Hip in…](https://guidelinecentral.com/guideline/1675736) (2022)
- <sub>`orthop-169`, checked by an AI acting as a specialist</sub>

**Stop the harness when a treated baby no longer kicks the leg?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove the harness and recheck within days / Loosen the front straps and recheck within days / Switch to a different brace after recovery
- *It depends on:* knee straightening on tickle, hip bend angle in the harness, days since fitting or change, hip stability, baby's size and age, fever or pain on movement
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-170`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Knee cartilage injury</b> (2)</summary>

**Rest, drill or fix a loosening bone and cartilage lesion in a teenager's knee?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Rest from impact with repeat imaging / Drill the lesion / Fix the fragment / Remove it and restore the cartilage
- *It depends on:* open or closed growth plates, lesion size and site, fluid behind the lesion on MRI, locking or catching, months of rest tried, sport level
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: osteochondritis dissecans of the knee
- <sub>`orthop-171`, checked by an AI acting as a specialist</sub>

**Which treatment for a single full-thickness cartilage defect in an active adult's knee?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Exercise and activity change / Marrow stimulation / Bone and cartilage plug graft / Implant of the patient's own grown cartilage cells
- *It depends on:* defect size and depth, age, leg alignment, meniscus state, ligament stability, arthritis elsewhere in the knee
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: autologous cultured chondrocytes label
- <sub>`orthop-172`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Knee injury referral list</b> (1)</summary>

**Which new sports knee injuries should be seen within days rather than weeks?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Seen within days / Seen within two weeks / Start therapy and review in six weeks
- *It depends on:* knee locked or unable to straighten, swelling within hours, unable to lift the straight leg, past kneecap dislocation, X-ray result, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOS: anterior cruciate ligament injury; Local policy
- <sub>`orthop-311`, draft</sub>

</details>

<details>
<summary><b>Knee osteoarthritis</b> (9)</summary>

**Is lasting pain after knee replacement likely enough to change the plan before surgery?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Go ahead after an honest talk about likely benefit / Treat mood, opioid use or widespread pain first / Continue care without surgery
- *It depends on:* X-ray severity, pain at many body sites, long-term opioid use, anxiety or depression, past knee surgery, expectations
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-253`, draft</sub>

**Add a weight loss medicine to exercise for painful knee arthritis with obesity?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Exercise and diet program alone / Add semaglutide or a similar medicine / Refer for bariatric surgery
- *It depends on:* body mass index, diabetes, muscle strength and frailty, pancreatitis or gallstone history, cost cover, surgery timing
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR (rheumatology): osteoarthritis management; FDA: semaglutide label
- <sub>`orthop-031`, checked by an AI acting as a specialist</sub>

**Give a steroid injection for a knee flare, or avoid it because replacement is planned soon?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid injection / Topical or oral anti-inflammatory / Steroid injection and set surgery for a later date / No injection and proceed to surgery
- *It depends on:* planned surgery date, diabetes control, number of past injections, infection signs, response to anti-inflammatories
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOS: knee osteoarthritis; AAOS: surgical management of knee osteoarthritis
- *Documents:* [American Academy of Orthopaedic Surgeons Clinical Practice Guideline Summary of Surgical…](https://doi.org/10.5435/jaaos-d-23-00338) (2023); [AAOS Clinical Practice Guideline Summary: Management of Osteoarthritis of the Knee…](https://doi.org/10.5435/jaaos-d-21-01233) (2022)
- <sub>`orthop-030`, checked by an AI acting as a specialist</sub>

**Go ahead with knee replacement now, or delay for further non-surgical care?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Replace now / Short delay with a set target to improve a risk factor / Structured exercise, weight care and medicines first
- *It depends on:* pain and function, X-ray severity, treatments tried, weight, diabetes control and nicotine use, depression, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR (rheumatology)/AAHKS: timing of joint replacement; AAOS: surgical management of knee osteoarthritis
- *Documents:* [2023 American College of Rheumatology and American Association of Hip and Knee Surgeons…](https://doi.org/10.1016/j.arth.2023.09.003) (2023)
- <sub>`orthop-032`, checked by an AI acting as a specialist</sub>

**Offer a nerve or artery procedure for knee arthritis pain when replacement is unsafe or unwanted?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Heat or cold treatment of the knee nerves / Knee artery embolization / Stay with brace, exercise and medicines / Improve health and reassess for replacement
- *It depends on:* fitness for surgery, relief from a test nerve block, arthritis severity, kidney function and contrast dye risk, leg artery disease, implanted heart device
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOS: knee osteoarthritis
- *Documents:* [AAOS Clinical Practice Guideline Summary: Management of Osteoarthritis of the Knee…](https://doi.org/10.5435/jaaos-d-21-01233) (2022); [Society of Interventional Radiology Position Statement on Genicular Artery Embolization for…](https://doi.org/10.1016/j.jvir.2026.108803) (2026)
- *Also faced in:* [Radiology](radiology.md)
- <sub>`orthop-173`, checked by an AI acting as a specialist</sub>

**Realign the leg instead of replacing the joint in a younger, active adult with one-sided knee arthritis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Realignment bone cut / Partial knee replacement / Unloading brace, exercise and weight care
- *It depends on:* age, leg alignment angle, cartilage left on the other side, smoking, body weight, job and sport demands
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: knee osteoarthritis
- *Documents:* [AAOS Clinical Practice Guideline Summary: Management of Osteoarthritis of the Knee…](https://doi.org/10.5435/jaaos-d-21-01233) (2022)
- <sub>`orthop-174`, checked by an AI acting as a specialist</sub>

**Replace one side or the whole knee when arthritis is limited to one compartment?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Partial knee replacement / Total knee replacement / Unloading brace and exercise for now
- *It depends on:* which compartments are worn, front cruciate ligament intact, inflammatory arthritis, leg deformity that corrects, age and activity, surgeon's yearly number of partial knees
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: surgical management of knee osteoarthritis
- *Documents:* [American Academy of Orthopaedic Surgeons Clinical Practice Guideline Summary of Surgical…](https://doi.org/10.5435/jaaos-d-23-00338) (2023)
- <sub>`orthop-175`, checked by an AI acting as a specialist</sub>

**Take weight off or operate on a knee with a stress crack under the cartilage on MRI?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Crutches or brace with repeat imaging and bone health tests / Repair a meniscus root tear and protect the knee / Partial or total replacement
- *It depends on:* surface collapse on X-ray, size of the crack and swelling on MRI, meniscus root tear, bone density, existing arthritis, ability to use crutches
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-176`, checked by an AI acting as a specialist</sub>

**Which injection, if any, once steroid injections stop helping an arthritic knee?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Platelet-rich plasma / Hyaluronic acid gel / No more injections and strengthen exercise, weight care and brace / Assess for replacement
- *It depends on:* X-ray severity, relief from past injections and how long it lasted, age, out-of-pocket cost, infection or bleeding risk, plans for replacement
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOS: knee osteoarthritis; VA/DoD: hip and knee osteoarthritis
- *Documents:* [American Academy of Orthopaedic Surgeons Technology Overview Summary: Platelet-Rich Plasma…](https://doi.org/10.5435/jaaos-d-23-00957) (2024); [Intra-articular Hyaluronic Acid for Knee Osteoarthritis: Stabilizing Utilization Trends Amid…](https://doi.org/10.2106/jbjs.oa.25.00335) (2026)
- <sub>`orthop-177`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Leg length difference in a child</b> (1)</summary>

**Lift, slow the longer leg or lengthen the shorter one for a child's leg length difference?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Shoe lift or no treatment / Slow growth of the longer leg / Lengthen the shorter leg / Shorten the longer leg at maturity
- *It depends on:* predicted difference at maturity, bone age, cause, joint stability and foot condition, height wishes, ability to manage a long treatment
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-178`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Limb circulation and nerve checks</b> (1)</summary>

**How often to check feeling, movement and pulse after limb surgery or injury?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Every hour / Every four hours / Each shift
- *It depends on:* injury energy, cast or tight dressing, numbing block still working, pain trend, alertness, last check result
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* National Association of Orthopaedic Nurses: nerve and blood flow checks
- <sub>`orthop-300`, draft</sub>

</details>

<details>
<summary><b>Meniscus tear</b> (2)</summary>

**Repair a meniscus root tear in midlife, or treat it as arthritis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Exercise and weight care / Root repair / Root repair plus realignment osteotomy / Knee replacement when arthritis is advanced
- *It depends on:* cartilage loss on MRI and X-ray, leg alignment, body mass index, time since tear, bone swelling or collapse, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-179`, checked by an AI acting as a specialist</sub>

**Repair, trim or leave a torn meniscus?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Exercise therapy / Repair / Trim torn tissue
- *It depends on:* locked knee, tear pattern and site, age, arthritis on X-ray, ligament stability, root tear
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOS: acute isolated meniscal pathology; AAOS: knee osteoarthritis
- *Documents:* [Academy of Orthopaedic Surgeons Clinical Practice Guideline Summary: Management of Acute…](https://doi.org/10.5435/jaaos-d-25-00135) (2025)
- <sub>`orthop-033`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Metastatic bone disease</b> (2)</summary>

**Is survival likely long enough to justify a durable implant for a limb broken by cancer?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Nail or plate for quick use of the limb / Durable joint or bone replacement / Splint, radiation and comfort care without surgery
- *It depends on:* tumor type and drug options left, organ spread, daily function, hemoglobin and albumin, number of bone sites, bone left near the joint, patient goals
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* MSTS: metastatic disease of the femur
- *Documents:* [External Evaluation Reveals Reduced Performance of the PathFX Survival Model in 1018 Patients…](https://doi.org/10.1097/CORR.0000000000003955) (2026)
- <sub>`orthop-250`, draft</sub>

**Stabilize a femur weakened by metastasis before it breaks, or give radiation first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Prophylactic nail or replacement / Radiation first / Surgery then radiation / Protected walking with repeat imaging
- *It depends on:* pain on weight-bearing, lesion site and size, cortex involved, Mirels score, tumor type, life expectancy
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* MSTS: metastatic disease of the femur
- *Documents:* [AAOS Clinical Practice Guideline Summary: Treatment of Metastatic Carcinoma and Myeloma of the…](https://doi.org/10.5435/jaaos-d-21-00888) (2023)
- <sub>`orthop-034`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>More than one broken limb</b> (1)</summary>

**Which broken bone should be fixed first when several limbs are injured?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Limb without blood flow first / Thigh bone first / Open wounds cleaned first / Splint all and stop for now
- *It depends on:* pulse below each break, open wounds, shock and blood loss, swelling in the muscle compartments, lung or head injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: orthopedic trauma best practices
- <sub>`orthop-287`, draft</sub>

</details>

<details>
<summary><b>Muscle strain</b> (1)</summary>

**Let an athlete sprint again after a hamstring strain?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Graded return to full sprinting / More strength and running drills, then retest / MRI and surgical review for a tendon tear
- *It depends on:* pain on palpation and stretch, strength compared with the other leg, sprint drills completed, past hamstring strain, bruising or tendon tear signs, weeks since injury
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APTA: hamstring strain injury
- *Documents:* [Hamstring Strain Injury in Athletes](https://doi.org/10.2519/jospt.2022.0301) (2022)
- <sub>`orthop-271`, draft</sub>

</details>

<details>
<summary><b>Open fracture</b> (5)</summary>

**Try to save this badly injured leg, or amputate early?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Limb salvage / Early amputation / Temporary stabilization then decide
- *It depends on:* blood flow and time without it, soft tissue and bone loss, shock, other injuries, foot sensation, patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: limb salvage or early amputation
- *Documents:* [American Academy of Orthopaedic Surgeons Clinical Practice Guideline Summary for Limb Salvage…](https://doi.org/10.5435/jaaos-d-20-00188) (2021)
- *Also faced in:* [Plastic surgery and burns](plastic-surgery-and-burns.md)
- <sub>`orthop-035`, checked by an AI acting as a specialist</sub>

**Wash out a low-velocity gunshot fracture in surgery, or clean it at the bedside?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bedside wound care, antibiotic and splint or cast / Surgical washout with fixation / Fixation without opening the bullet path
- *It depends on:* bullet speed and wound size, joint entered, bowel crossed, vessel or nerve injury, fracture stable or not, dirt or clothing in the wound
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: infection after major extremity trauma
- *Documents:* [AAOS Clinical Practice Guideline Summary: Prevention of Surgical Site Infection After Major…](https://doi.org/10.5435/jaaos-d-22-00792) (2023)
- <sub>`orthop-180`, checked by an AI acting as a specialist</sub>

**Take this open fracture to surgery tonight, or first thing in the morning?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Tonight / First case within a day / Transfer now to a trauma center
- *It depends on:* contamination, blood flow to the limb, soft tissue loss, other injuries, surgeon and theater availability, antibiotics given
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: orthopedic trauma; AAOS: infection after major extremity trauma
- *Documents:* [AAOS Clinical Practice Guideline Summary: Prevention of Surgical Site Infection After Major…](https://doi.org/10.5435/jaaos-d-22-00792) (2023)
- <sub>`orthop-037`, checked by an AI acting as a specialist</sub>

**Widen antibiotics beyond a first-generation cephalosporin for this open fracture?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cephalosporin alone / Add gram-negative cover / Add anaerobic cover / Allergy alternative
- *It depends on:* wound size, contamination with soil or water, soft tissue loss, kidney function, antibiotic allergy, time since injury
- *AI:* ● recommends. Today: early research
- *Guidance to check:* EAST: open fracture antibiotics; AAOS: infection after major extremity trauma
- *Documents:* [AAOS Clinical Practice Guideline Summary: Prevention of Surgical Site Infection After Major…](https://doi.org/10.5435/jaaos-d-22-00792) (2023)
- <sub>`orthop-036`, checked by an AI acting as a specialist</sub>

**Stop preventive antibiotics soon after surgery for an open fracture, or continue?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop within a day of wound closure / Continue up to about three days for severe wounds / Treat as infection with new cultures
- *It depends on:* wound closed or still open, wound severity, hours since last washout, infection signs, farm or water contamination, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* EAST: open fracture antibiotics; AAOS: infection after major extremity trauma
- *Documents:* [AAOS Clinical Practice Guideline Summary: Prevention of Surgical Site Infection After Major…](https://doi.org/10.5435/jaaos-d-22-00792) (2023)
- <sub>`orthop-181`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Other knee ligament and kneecap</b> (5)</summary>

**Add bone correction to ligament reconstruction for a kneecap that keeps dislocating?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Supervised exercise program alone / Ligament reconstruction alone / Ligament reconstruction plus tubercle shift / Ligament reconstruction plus groove reshaping
- *It depends on:* groove depth, kneecap height, tubercle to groove distance, leg rotation, open growth plates, cartilage damage
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Management of first-time patellar dislocation: The ESSKA 2024 formal consensus-Part 2](https://doi.org/10.1002/ksa.12637) (2025); [A modified Delphi consensus statement on patellar instability: part II](https://doi.org/10.1302/0301-620x.105b12.bjj-2023-0110.r1) (2023)
- <sub>`orthop-182`, checked by an AI acting as a specialist</sub>

**Operate after a first kneecap dislocation, or treat with exercise first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Exercise program with or without a short brace / Fix or remove the loose piece and stabilize the kneecap / Ligament reconstruction for high recurrence risk
- *It depends on:* loose bone or cartilage piece, age and open growth plates, shallow groove or high kneecap, dislocation on the other side, sport demands, low-force injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* PRiSM: first-time patellar dislocation in adolescents
- *Documents:* [Consensus-Based Guidelines for Management of First-Time Patellar Dislocation in Adolescents](https://doi.org/10.1097/bpo.0000000000002616) (2024); [Management of first-time patellar dislocation: The ESSKA 2024 formal consensus-Part 2](https://doi.org/10.1002/ksa.12637) (2025)
- <sub>`orthop-183`, checked by an AI acting as a specialist</sub>

**Operate on the inner knee ligament too when it tears with the anterior cruciate?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Brace the inner ligament, then reconstruct the cruciate / Repair or reconstruct both in one operation / Brace and rehabilitation for both
- *It depends on:* looseness with the knee straight, tear site and trapped tissue on MRI, knee motion, sport demands, other ligaments torn, skin and swelling
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: anterior cruciate ligament injuries
- *Documents:* [American Academy of Orthopaedic Surgeons Clinical Practice Guideline Summary: Management of…](https://doi.org/10.5435/jaaos-d-22-01020) (2023)
- <sub>`orthop-184`, checked by an AI acting as a specialist</sub>

**Repair a torn quadriceps or kneecap tendon within days, or brace it?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repair within days to two weeks / Brace straight for a partial tear with recheck / Late reconstruction with a graft
- *It depends on:* ability to lift the straight leg, partial or full tear on ultrasound or MRI, days since injury, kidney failure or steroid use, past knee replacement, frailty
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-185`, checked by an AI acting as a specialist</sub>

**Operate early, in stages, or late on a knee with several torn ligaments?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Early single operation / Staged operations / External frame or brace then late reconstruction / Brace and rehabilitation without reconstruction
- *It depends on:* blood flow and vascular repair, foot drop, skin and swelling, other injuries, tendon or bone avulsion, activity demands
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-186`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Outside bone frame</b> (1)</summary>

**Which step for a red or leaking pin site on an outside bone frame?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* More cleaning and recheck in days / Antibiotic tablets and recheck / Remove or move the pin
- *It depends on:* amount of redness and fluid, fever, pin loose or firm, pain, weeks since frame placed, later nail planned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-283`, draft</sub>

</details>

<details>
<summary><b>Overuse and tendon injury</b> (8)</summary>

**Inject, operate or wait for outer elbow tendon pain that has lasted months?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Loading exercise and activity change with time / Platelet-rich plasma injection / Steroid injection for short-term relief / Surgical release
- *It depends on:* months of symptoms, grip strength and work demands, past steroid injections, exercise program completed, tear on ultrasound or MRI, neck or nerve cause excluded
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APTA: lateral elbow pain
- <sub>`orthop-187`, checked by an AI acting as a specialist</sub>

**Offer hip arthroscopy, or more physical therapy, for hip impingement pain?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Targeted physical therapy / Therapy plus joint injection / Hip arthroscopy with bone reshaping / Refer for socket realignment when dysplasia is present
- *It depends on:* joint space left on X-ray, shallow socket, months of targeted therapy, relief from joint injection, age, sport demands
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APTA: nonarthritic hip joint pain
- <sub>`orthop-188`, checked by an AI acting as a specialist</sub>

**Rebuild a missed Achilles rupture found weeks later, or manage without surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Brace and strengthening / Direct repair when the gap is short / Tendon transfer or graft reconstruction
- *It depends on:* weeks since rupture, gap on ultrasound or MRI, push-off strength and walking, diabetes or poor blood flow, skin quality, activity goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-189`, checked by an AI acting as a specialist</sub>

**Rehabilitate, repair or reconstruct a torn inner elbow ligament in a throwing athlete?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Rest and throwing program / Repair with internal brace / Tendon graft reconstruction / Change position or stop pitching
- *It depends on:* partial or full tear and its site on MRI, tissue quality, level and years left in sport, months of rest and therapy, ulnar nerve symptoms, past elbow surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Elbow Ulnar Collateral Ligament Tears: A Modified Consensus Statement](https://doi.org/10.1016/j.arthro.2022.12.033) (2023)
- <sub>`orthop-190`, checked by an AI acting as a specialist</sub>

**Repair a biceps tendon torn at the elbow, or treat it without surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repair within a few weeks / Therapy without surgery / Late reconstruction with a graft
- *It depends on:* days since injury, complete or partial tear on exam or MRI, dominant arm, need for forceful forearm turning at work, age and health, tendon pulled far back
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-191`, checked by an AI acting as a specialist</sub>

**Repair a hamstring torn off the sitting bone early, or rehabilitate?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Rehabilitation without surgery / Repair within weeks / Late reconstruction if rehabilitation fails
- *It depends on:* number of tendons torn, distance pulled back on MRI, days since injury, sciatic nerve symptoms, age and sport demands, bleeding or anesthesia risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-192`, checked by an AI acting as a specialist</sub>

**Splint, inject or operate for thumb-side wrist tendon pain in a new mother?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Thumb splint and lifting changes / Steroid injection with or without splint / Surgical release
- *It depends on:* months since birth, breastfeeding, pain when lifting the baby, diabetes, splint already tried, past injection response
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-245`, checked by an AI acting as a specialist</sub>

**Which step to add when Achilles tendon pain persists after three months of loading exercise?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Change and supervise the loading program / Add shock wave therapy / Offer surgery
- *It depends on:* mid-tendon or heel insertion, exercise truly completed, recent quinolone or steroid use, inflammatory arthritis or high cholesterol signs, partial tear on imaging, sport demands
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APTA: Achilles tendinopathy
- <sub>`orthop-193`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pain after fracture or surgery</b> (2)</summary>

**Add an opioid to non-opioid pain relief after orthopedic injury or surgery?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Acetaminophen with or without an anti-inflammatory / Add a short opioid course / Add suzetrigine / Nerve block
- *It depends on:* pain severity, opioid use history, sleep apnea, sedating drugs, kidney function, risk of compartment syndrome
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: opioid prescribing for pain; AAOS: pain relief after extremity and pelvis surgery
- *Documents:* [American Academy of Orthopaedic Surgeons/Major Extremity Trauma and Rehabilitation Consortium…](https://doi.org/10.5435/jaaos-d-23-00166) (2023)
- <sub>`orthop-038`, checked by an AI acting as a specialist</sub>

**Give an anti-inflammatory drug after a fracture despite worry about slow healing?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Short course plus acetaminophen / Acetaminophen without it / Short opioid course instead
- *It depends on:* kidney function, stomach bleeding history, anticoagulant use, planned length of use, smoking or poor healing risk, opioid need
- *AI:* ● recommends. Today: early research
- *Guidance to check:* EAST/OTA: anti-inflammatory drugs after fracture
- *Documents:* [Efficacy and safety of non-steroidal anti-inflammatory drugs (NSAIDs) for the treatment of…](https://doi.org/10.1136/tsaco-2022-001056) (2023)
- <sub>`orthop-194`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pelvic and socket fracture</b> (6)</summary>

**Order CT or MRI of the pelvis when X-rays miss, or show only part of, a low-energy break?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI of the pelvis and sacrum / CT of the pelvis / Pain relief and walking with early recheck
- *It depends on:* low back or groin pain, ability to walk, osteoporosis or past pelvic radiation, cancer history, metal implants, would the result change care
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: stress fracture imaging; ACR: acute hip pain imaging
- *Documents:* [ACR Appropriateness Criteria® Stress (Fatigue-Insufficiency) Fracture Including Sacrum…](https://doi.org/10.1016/j.jacr.2024.08.019) (2024); [ACR Appropriateness Criteria® Acute Hip Pain: 2024 Update](https://doi.org/10.1016/j.jacr.2025.02.039) (2025)
- <sub>`orthop-195`, checked by an AI acting as a specialist</sub>

**Fix a fragility fracture of the pelvis or sacrum, or treat with pain relief and walking?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pain relief and walking as able / Walking trial, then fix if it fails / Screws through the skin / Cement injected into the sacrum
- *It depends on:* ability to walk after a few days of pain relief, back ring involved on CT or MRI, displacement, days in bed, bone quality, life expectancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Current consensus and clinical approach to fragility fractures of the pelvis: an international…](https://doi.org/10.1097/oi9.0000000000000293) (2023)
- <sub>`orthop-196`, checked by an AI acting as a specialist</sub>

**Fix, replace or rest a broken hip socket in an older adult?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Protected walking without surgery / Plate fixation / Fixation with hip replacement in one operation / Hip replacement later if arthritis develops
- *It depends on:* joint step and dome damage on CT, hip centered or not, femoral head damage, bone quality, walking before injury, fitness for major surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-197`, checked by an AI acting as a specialist</sub>

**Free the nerves early when a sacral fracture causes leg weakness or bladder or bowel loss?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Decompress and fix early / Fix without decompression / Repeat nerve exams without surgery
- *It depends on:* bladder, bowel and saddle sensation, bone in the canal on CT, spine-pelvis stability, deficit complete or worsening, blood pressure, skin over the sacrum
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-198`, checked by an AI acting as a specialist</sub>

**Operate after a dislocated natural hip is back in place?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Protected walking without surgery / Stability test under anesthesia then decide / Remove loose fragments / Open fixation of the wall or head
- *It depends on:* fragments in the joint on CT, share of the back wall broken, joint fit, stability when tested, femoral head break, sciatic nerve function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-199`, checked by an AI acting as a specialist</sub>

**Take off the pelvic binder now, or leave it on?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Release with staff and blood ready, then repeat X-ray / Keep on with skin checks until surgery / Swap for an external frame
- *It depends on:* hours since it went on, blood pressure and transfusion need, fracture pattern on CT, skin under the binder, time until fixation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: orthopedic trauma
- <sub>`orthop-200`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Perthes disease and hip pain</b> (2)</summary>

**Operate to contain the hip in Perthes disease, or treat without surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Activity limits, therapy and pain relief / Bracing or cast with tendon release / Thigh bone or pelvic realignment surgery
- *It depends on:* age at onset, collapse of the outer third of the ball, stage of disease, hip motion, ball sliding out on X-ray, family goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-201`, checked by an AI acting as a specialist</sub>

**Limit running and jumping in a child with Perthes disease, or allow normal play?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Normal play guided by pain / Limit high-impact play with swimming or cycling / Crutches or wheelchair for a short flare
- *It depends on:* pain and limp, stage on X-ray, hip motion, age, recent surgery, mood and school life
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Clinical consensus recommendations for the non-surgical treatment of children with Perthes'…](https://doi.org/10.1302/0301-620x.106b5.bjj-2023-1283.r1) (2024)
- <sub>`orthop-202`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Planning joint replacement</b> (12)</summary>

**Screen for and clear staph from the nose and skin before joint replacement?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Screen then decolonize carriers / Decolonize everyone without screening / Standard skin preparation alone
- *It depends on:* staph carrier status, past resistant staph infection, days until surgery, skin condition, antiseptic allergy, local resistant staph rate
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SHEA/IDSA: surgical site infection prevention; CDC: surgical site infection prevention
- <sub>`orthop-064`, checked by an AI acting as a specialist</sub>

**Postpone joint replacement to improve blood sugar, smoking or weight?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Proceed as booked / Short delay with a set target / Refer to an optimization clinic
- *It depends on:* A1c, body mass index, smoking, anemia, nutrition, disability from waiting
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR (rheumatology)/AAHKS: timing of joint replacement
- *Documents:* [2023 American College of Rheumatology and American Association of Hip and Knee Surgeons…](https://doi.org/10.1016/j.arth.2023.09.003) (2023)
- <sub>`orthop-039`, checked by an AI acting as a specialist</sub>

**Is a facility stay likely enough after joint replacement to arrange it before surgery?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Plan home with outpatient or home exercise / Plan home with nursing and therapy visits / Reserve a rehabilitation or nursing facility bed
- *It depends on:* age, walking distance and aid used, help at home, home support services, other illness, patient expectation
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Local policy
- *Documents:* [Arthroplasty Care Redesign Impacts the Predictive Accuracy of the Risk Assessment and…](https://doi.org/10.1016/j.arth.2019.06.035) (2019)
- <sub>`orthop-254`, draft</sub>

**Move a patient up the waiting list for hip or knee replacement?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep the place with a set review date / Move up as urgent / Offer an earlier slot with another surgeon or center
- *It depends on:* pain at rest, loss of work or caring role, falls or loss of independence, fast bone loss on X-ray, opioid use while waiting, months waited
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-255`, draft</sub>

**Offer joint replacement to a frail older adult, or focus on comfort and walking aids?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Replacement with geriatric team planning / Injections, brace, walking aid and home help / Strengthening and nutrition program, then decide again
- *It depends on:* frailty score, memory, pain at rest and at night, life expectancy, who will help at home, what matters most to the patient
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACS/AGS: surgery in older adults
- <sub>`orthop-203`, checked by an AI acting as a specialist</sub>

**Replace both worn knees in one operation, or months apart?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Two operations months apart / Both knees in one operation / Replace the worse knee and reassess the other
- *It depends on:* heart and lung disease, age, body weight, hemoglobin, deformity in both knees, help at home and rehabilitation access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: surgical management of knee osteoarthritis
- *Documents:* [American Academy of Orthopaedic Surgeons Clinical Practice Guideline Summary of Surgical…](https://doi.org/10.5435/jaaos-d-23-00338) (2023)
- <sub>`orthop-204`, checked by an AI acting as a specialist</sub>

**Book a hip or knee replacement at a surgery center or at a hospital?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgery center / Hospital with same-day discharge / Hospital with an overnight bed
- *It depends on:* heart, lung and sleep apnea problems, body weight, past anesthesia trouble, helper at home, distance to emergency care
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Association of Hip and Knee Surgeons: outpatient joint replacement; CMS: surgery center covered procedures
- <sub>`orthop-296`, draft</sub>

**Does this joint replacement request meet the payer's rules, or need more proof first?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Submit now / Add missing records, then submit / Ask for a doctor-to-doctor call
- *It depends on:* joint damage on X-ray, treatments tried and dates, walking and daily limits, weight or smoking rule, missing notes
- *AI:* ■ acts. Today: early research
- *Guidance to check:* CMS: coverage of major joint replacement
- <sub>`orthop-297`, draft</sub>

**Cancel tomorrow's joint replacement for a skin sore or bacteria found in the urine?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Go ahead and leave symptom-free urine bacteria untreated / Postpone until the skin heals / Treat an active infection and rebook
- *It depends on:* site and depth of the sore, distance from the incision, fever, urinary symptoms, immune-weakening drugs, inflammation markers
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: asymptomatic bacteriuria; CDC: surgical site infection prevention
- *Documents:* [Clinical Practice Guideline for the Management of Asymptomatic Bacteriuria: 2019 Update by the…](https://doi.org/10.1093/cid/ciy1121) (2019)
- <sub>`orthop-205`, checked by an AI acting as a specialist</sub>

**Hold the biologic or other immune drug before joint replacement?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue / Hold and time surgery to the end of a dosing cycle / Ask rheumatology before booking
- *It depends on:* drug and dosing interval, underlying disease, flare risk, past infection, steroid dose, surgery date
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR (rheumatology)/AAHKS: antirheumatic drugs around joint replacement
- *Documents:* [2022 American College of Rheumatology/American Association of Hip and Knee Surgeons Guideline…](https://doi.org/10.1002/art.42140) (2022)
- <sub>`orthop-040`, checked by an AI acting as a specialist</sub>

**Stop estrogen before hip or knee replacement to lower the chance of a clot?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue unchanged with standard clot prevention / Switch from tablet to patch / Stop weeks before surgery
- *It depends on:* tablet or skin patch, past clot, known clotting disorder, body weight, reason for estrogen, need for contraception
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Withholding of Hormone Replacement Therapy Prior to Total Joint Arthroplasty Surgery to Reduce…](https://doi.org/10.1016/j.arth.2023.08.061) (2024)
- <sub>`orthop-206`, checked by an AI acting as a specialist</sub>

**Which hip replacement design when a past spine fusion raises the chance of dislocation?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Standard bearing with an adjusted socket angle / Dual mobility bearing / Large head with a standard socket
- *It depends on:* fusion length and pelvis level, pelvis movement on sitting and standing X-rays, age, muscle strength, bone quality, planned surgical approach
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-207`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Planning repeat joint replacement</b> (1)</summary>

**Keep searching for the make of an old implant, or book surgery with a full backup set?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Ask the first hospital again / Match the X-ray with a computer tool / Book with full removal sets ready
- *It depends on:* old operation note or sticker, X-ray look, records from the first hospital, parts likely to stay in, urgency
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-289`, draft</sub>

</details>

<details>
<summary><b>Prosthetic joint infection</b> (9)</summary>

**Hold antibiotics until joint fluid is taken from a suspected infected joint replacement?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Aspirate then treat / Treat now for sepsis with cultures taken at once / Hold until samples at surgery
- *It depends on:* sepsis or unstable blood pressure, time to aspiration, recent antibiotics, skin infection, joint surgeon availability
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: diagnosis and prevention of joint implant infection; IDSA: prosthetic joint infection
- *Documents:* [Diagnosis and management of prosthetic joint infection: clinical practice guidelines by the…](https://doi.org/10.1093/cid/cis803) (2013)
- <sub>`orthop-041`, checked by an AI acting as a specialist</sub>

**Sample a painless joint replacement when blood cultures grow staph?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Examine every implant daily and sample at the first symptom / Sample the joint fluid now / PET scan to search for hidden sites
- *It depends on:* new pain, warmth or stiffness in the joint, days of positive cultures, source found, number of implants, time since joint surgery, new back pain or heart murmur
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: prosthetic joint infection
- <sub>`orthop-208`, checked by an AI acting as a specialist</sub>

**Which next step when a joint replacement looks infected but cultures stay negative?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat samples off antibiotics with longer cultures / Add genetic testing of joint fluid / Test for fungus and mycobacteria / Treat as infected with broad cover
- *It depends on:* antibiotics in the past weeks, joint fluid cell count, sinus tract, unusual exposures, immune suppression, how samples were taken and held
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOS: diagnosis and prevention of joint implant infection; IDSA: prosthetic joint infection
- *Documents:* [Perspective: Nordic perspective on the International Consensus Meeting, Istanbul, May 8-10,…](https://doi.org/10.2340/17453674.2026.46432) (2026)
- <sub>`orthop-209`, checked by an AI acting as a specialist</sub>

**Treat a painful joint replacement as infected, or look for loosening or another cause?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat as infected / Repeat aspiration off antibiotics / Pursue loosening or referred pain
- *It depends on:* sinus tract, blood inflammation markers, joint fluid cell count, cultures, time since surgery, recent antibiotics
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAOS: diagnosis and prevention of joint implant infection; IDSA: prosthetic joint infection
- *Documents:* [Which International Consensus Meeting Preoperative Minor Criteria is the Most Accurate Marker…](https://doi.org/10.1016/j.arth.2021.06.030) (2021)
- <sub>`orthop-042`, checked by an AI acting as a specialist</sub>

**Is one positive culture from repeat joint surgery an infection, or a stray germ?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat as infection / Treat as contamination and watch / Ask for longer culture or more tests first
- *It depends on:* type of germ, number of samples grown, days to growth, joint fluid cells, blood markers, tissue under the microscope
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* IDSA: infected joint replacement; Musculoskeletal Infection Society: definition of joint infection
- *Documents:* [Diagnosis and management of prosthetic joint infection: clinical practice guidelines by the…](https://doi.org/10.1093/cid/cis803) (2013)
- <sub>`orthop-291`, draft</sub>

**Put the new joint in now, or wait longer with the antibiotic spacer?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Implant the new joint now / Repeat joint fluid test first / Exchange the spacer and treat again / Keep the spacer for good in a frail patient
- *It depends on:* wound healing, trend of inflammation markers, germ, repeat joint fluid result, nutrition and diabetes, bone loss
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* MSIS: periprosthetic joint infection; IDSA: prosthetic joint infection
- *Documents:* [Diagnosis and management of prosthetic joint infection: clinical practice guidelines by the…](https://doi.org/10.1093/cid/cis803) (2013)
- <sub>`orthop-210`, checked by an AI acting as a specialist</sub>

**Exchange an infected joint replacement in one operation, or in two?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* One-stage exchange / Two-stage exchange / Clean out and keep the implant / Long-term antibiotic suppression
- *It depends on:* symptom duration and time since implant, implant fixed or loose, germ and its drug sensitivity, sinus tract, soft tissue and bone loss, frailty and immune state
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: prosthetic joint infection
- *Documents:* [Diagnosis and management of prosthetic joint infection: clinical practice guidelines by the…](https://doi.org/10.1093/cid/cis803) (2013)
- <sub>`orthop-043`, checked by an AI acting as a specialist</sub>

**Settle for lifelong antibiotic tablets instead of surgery in a frail person with an infected implant?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Lifelong antibiotic tablets with monitoring / Washout then tablets / Remove the implant and leave it out / Comfort care with wound dressings
- *It depends on:* life expectancy, anesthesia risk, germ treatable by tablets, implant loose or fixed, drug side effects and interactions, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: prosthetic joint infection
- *Documents:* [Considerations for Long-Term Suppression When Debridement, Antibiotics, and Implant Retention…](https://academic.oup.com/view-large/446456690)
- <sub>`orthop-211`, checked by an AI acting as a specialist</sub>

**Wash out again or remove the implant when infection continues after a first washout?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat washout and change the plastic parts / Remove the implant and rebuild in one or two stages / Keep the implant on long-term antibiotic tablets
- *It depends on:* days since symptoms began, implant firmly fixed, germ and drug sensitivity, sinus tract, soft tissue cover, fitness for more surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: prosthetic joint infection
- *Documents:* [Diagnosis and management of prosthetic joint infection: clinical practice guidelines by the…](https://doi.org/10.1093/cid/cis803) (2013)
- <sub>`orthop-212`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Rotator cuff tear</b> (6)</summary>

**Which scan to confirm a suspected rotator cuff tear?**

- *When:* Choose tests · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* MRI without contrast / Ultrasound / CT with joint contrast
- *It depends on:* MRI safety and claustrophobia, past repair or metal in the shoulder, ultrasound skill available, surgery being planned, arthritis on X-ray, sudden weakness after injury
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOS: rotator cuff injuries; ACR: chronic shoulder pain imaging
- *Documents:* [(Interpretation of the 2025 American Academy of Orthopaedic Surgeons (AAOS) on Management of…](https://doi.org/10.7507/1002-1892.202511084) (2026); [ACR Appropriateness Criteria® Chronic Shoulder Pain: 2022 Update](https://doi.org/10.1016/j.jacr.2023.02.017) (2023)
- <sub>`orthop-213`, checked by an AI acting as a specialist</sub>

**Is the tendon likely enough to heal to offer repair of a large, long-standing cuff tear?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Exercise therapy with or without injection / Repair / Repair with a graft patch / Reverse shoulder replacement
- *It depends on:* tear size and pull-back, fatty change in the muscle on MRI, age over 70, bone density, heavy work, smoking or diabetes
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AAOS: rotator cuff injuries
- *Documents:* [The Rotator Cuff Healing Index: A New Scoring System to Predict Rotator Cuff Healing After…](https://doi.org/10.1177/0363546518810763) (2019)
- <sub>`orthop-251`, draft</sub>

**Repair a full-thickness rotator cuff tear early, or try exercise therapy first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Exercise therapy first / Early repair / Injection plus exercise therapy
- *It depends on:* sudden injury, tear size, muscle wasting on MRI, age, weakness, work demands
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: rotator cuff injuries
- *Documents:* [(Interpretation of the 2025 American Academy of Orthopaedic Surgeons (AAOS) on Management of…](https://doi.org/10.7507/1002-1892.202511084) (2026)
- *Also faced in:* [Rehabilitation medicine](rehabilitation-medicine.md)
- <sub>`orthop-044`, checked by an AI acting as a specialist</sub>

**Repair a high-grade partial cuff tear, or keep going with exercise?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue exercise therapy with or without injection / Repair in place or after completing the tear / Collagen patch over the tendon / Trim the tendon without repair
- *It depends on:* share of tendon thickness torn, months of exercise tried, age and work demands, joint or outer side of the tendon, sudden injury, overhead sport
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: rotator cuff injuries
- *Documents:* [(Interpretation of the 2025 American Academy of Orthopaedic Surgeons (AAOS) on Management of…](https://doi.org/10.7507/1002-1892.202511084) (2026)
- <sub>`orthop-214`, checked by an AI acting as a specialist</sub>

**Which treatment for a cuff tear that cannot be repaired when arthritis is absent?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Deltoid-focused exercise and injection / Trim with partial repair or biceps release / Balloon spacer, capsule reconstruction or tendon transfer / Reverse shoulder replacement
- *It depends on:* age and activity, ability to raise the arm, front or back tendons torn, muscle wasting on MRI, deltoid nerve function, main complaint pain or weakness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: rotator cuff injuries; FDA: subacromial balloon spacer
- *Documents:* [(Interpretation of the 2025 American Academy of Orthopaedic Surgeons (AAOS) on Management of…](https://doi.org/10.7507/1002-1892.202511084) (2026); [Rotator Cuff Consensus Part III: Reverse Total Shoulder Arthroplasty, Revisions,…](https://doi.org/10.1002/arj.70367) (2026)
- <sub>`orthop-215`, checked by an AI acting as a specialist</sub>

**Stop wearing the sling now after rotator cuff repair, or keep it on?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop it today / Wear it only outside and at night / Keep it on until the next visit
- *It depends on:* weeks since repair, tear size and tissue quality, pain, stiffness, sleep and work demands
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Society of Shoulder and Elbow Therapists: recovery after cuff repair
- *Documents:* [The American Society of Shoulder and Elbow Therapists' consensus statement on rehabilitation…](https://doi.org/10.1016/j.jse.2015.12.018) (2016)
- <sub>`orthop-303`, draft</sub>

</details>

<details>
<summary><b>Scoliosis in children</b> (7)</summary>

**Order a spine MRI before treating a child's scoliosis as the common type?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Whole-spine MRI / Repeat X-ray at the usual interval / Neurology or neurosurgery review with MRI
- *It depends on:* age under 10, left chest curve, fast progression, pain or headache, abnormal reflexes or foot shape, planned surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: child scoliosis imaging
- <sub>`orthop-216`, checked by an AI acting as a specialist</sub>

**Choose a flexible tether instead of fusion for a growing child with a progressing curve?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue bracing / Spinal fusion / Flexible tether / Delay until more mature then fuse
- *It depends on:* bone age and growth left, curve size and flexibility, brace tried, heart or lung disease, acceptance of repeat surgery, center experience
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: vertebral body tethering system for scoliosis
- <sub>`orthop-217`, checked by an AI acting as a specialist</sub>

**Offer spinal fusion to a teenager with a large curve, or keep watching?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with X-rays / Fusion now / Fusion later if the curve grows
- *It depends on:* curve angle and site, growth left, documented progression, lung function, pain and body image, family goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Scoliosis Research Society: adolescent idiopathic scoliosis
- <sub>`orthop-218`, checked by an AI acting as a specialist</sub>

**Start a brace for a growing child with a moderate spinal curve?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Observe with repeat X-ray / Full-time brace with or without specific exercises / Night-time brace / Scoliosis-specific exercise alone for a small curve
- *It depends on:* curve angle, bone maturity stage, documented progression, curve location, willingness to wear a brace, skin tolerance
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Scoliosis Research Society: adolescent idiopathic scoliosis
- *Documents:* [Non-operative treatment of idiopathic scoliosis using physiotherapeutic scoliosis-specific…](https://doi.org/10.1007/s43390-026-01576-8) (2026); [Scoliosis Research Society survey: brace management in adolescent idiopathic scoliosis](https://doi.org/10.1007/s43390-020-00265-4) (2021)
- *Also faced in:* [Rehabilitation medicine](rehabilitation-medicine.md)
- <sub>`orthop-045`, checked by an AI acting as a specialist</sub>

**Which growth-friendly treatment for a large curve in a child under 10?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeated body casts / Brace / Growing rods lengthened over time / Early fusion of a short segment
- *It depends on:* age, curve cause, curve angle, lung function, nutrition and weight, anesthesia risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Scoliosis Research Society: early-onset scoliosis
- <sub>`orthop-219`, checked by an AI acting as a specialist</sub>

**Return to surgery at once for new leg weakness hours after scoliosis surgery?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Raise blood pressure and return to surgery now / Emergency CT or MRI then decide / Raise blood pressure and re-examine within the hour
- *It depends on:* time weakness was noticed, blood pressure, hemoglobin, screw position, spinal cord signals during surgery, loss of bladder or sensation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-220`, checked by an AI acting as a specialist</sub>

**Stop or wean the scoliosis brace as growth ends?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop now with follow-up X-rays / Wean over months / Continue full-time and recheck
- *It depends on:* bone maturity stage, height gain in recent months, months since first period, curve size and change, hours worn
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Scoliosis Research Society: adolescent idiopathic scoliosis
- *Documents:* [Scoliosis Research Society survey: brace management in adolescent idiopathic scoliosis](https://doi.org/10.1007/s43390-020-00265-4) (2021)
- <sub>`orthop-268`, draft</sub>

</details>

<details>
<summary><b>Shoulder and collarbone fracture</b> (7)</summary>

**Send a collarbone pushed behind the breastbone straight to a center with chest surgeons?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* CT here now, then urgent transfer / Transfer now with airway support / Reduce in the operating room here with a chest surgeon ready
- *It depends on:* trouble breathing or swallowing, arm swelling or weak pulse, hours since injury, age under 25 with open growth plate, CT finding, chest surgeon on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-257`, draft</sub>

**Brace or operate on a broken humeral shaft?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Functional brace / Plate / Nail / Brace first, operate if healing stalls
- *It depends on:* alignment in the brace, body shape, gap at the fracture, other limb injuries, need for crutches, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-221`, checked by an AI acting as a specialist</sub>

**Explore the radial nerve now, or wait, when the wrist drops after a humerus fracture?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Splint the wrist and recheck, with nerve tests if no recovery / Explore now with fixation / Early ultrasound then decide
- *It depends on:* open or closed fracture, nerve loss before or after reduction, vessel injury, surgery already planned, weeks without recovery, nerve ultrasound
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Also faced in:* [Plastic surgery and burns](plastic-surgery-and-burns.md)
- <sub>`orthop-222`, checked by an AI acting as a specialist</sub>

**Fix or replace a three-part or four-part upper arm fracture in a healthy adult under 65?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Plate or nail fixation / Partial or reverse shoulder replacement / Sling and early motion
- *It depends on:* dislocation or split head, tilt of the head, bone quality, CT detail, arm demands, nerve injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASES: proximal humerus fractures
- *Documents:* [Consensus statement on the treatment of proximal humerus fractures: a Delphi approach by the…](https://doi.org/10.1016/j.jse.2024.12.005) (2025)
- <sub>`orthop-223`, checked by an AI acting as a specialist</sub>

**Operate on a displaced mid-shaft collarbone fracture in an adult, or use a sling?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Sling and early motion / Plate / Nail
- *It depends on:* shortening and displacement, number of fragments, skin at risk or open, smoking, arm demands, nerve or vessel injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: clavicle fractures
- *Documents:* [American Academy of Orthopaedic Surgeons Clinical Practice Guideline Summary on the Treatment…](https://doi.org/10.5435/jaaos-d-23-00472) (2023); [AAOS Appropriate Use Criteria Summary: Treatment of Mid-Shaft Clavicle Fractures](https://doi.org/10.5435/jaaos-d-26-00629) (2026)
- <sub>`orthop-224`, checked by an AI acting as a specialist</sub>

**Operate on a displaced upper arm fracture near the shoulder in an older adult?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Sling and early movement / Fix with plate or nail / Reverse or partial shoulder replacement
- *It depends on:* fracture parts and head split, dislocation, bone quality, arm demands, frailty, nerve injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASES: proximal humerus fractures
- *Documents:* [Consensus statement on the treatment of proximal humerus fractures: a Delphi approach by the…](https://doi.org/10.1016/j.jse.2024.12.005) (2025)
- <sub>`orthop-046`, checked by an AI acting as a specialist</sub>

**Operate on a separated joint at the outer end of the collarbone, or use a sling?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Sling then rehabilitation / Early surgical stabilization / Rehabilitation first, reconstruct later if symptoms persist
- *It depends on:* grade of displacement on X-ray, collarbone pushed back or through muscle, skin tenting, overhead work or sport, weeks since injury, symptoms after rehabilitation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-225`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Shoulder arthritis and replacement</b> (4)</summary>

**Biopsy a painful shoulder replacement for a slow skin germ when blood tests look normal?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Tissue biopsy with extended cultures / Joint fluid sample and blood tests first / Revise and take several samples at surgery / Recheck with repeat X-ray
- *It depends on:* months since surgery, new stiffness, bone loss around the stem, redness or drainage, past shoulder surgery, recent antibiotics
- *AI:* ● recommends. Today: early research
- *Guidance to check:* MSIS: periprosthetic joint infection
- *Documents:* [Proceedings from the 2025 International Consensus Meeting on Orthopedic Infections: the…](https://doi.org/10.1016/j.jse.2026.09.016) (2026)
- <sub>`orthop-226`, checked by an AI acting as a specialist</sub>

**Replace the shoulder of a heavy laborer under 55 with arthritis, or delay?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Therapy, medicines and injection with job changes / Keyhole cleanup and release / Half replacement with or without socket reshaping / Total replacement with lifting limits
- *It depends on:* job lifting demands, age, socket shape and wear, past instability surgery, motion and pain, willingness to change work
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: shoulder osteoarthritis
- <sub>`orthop-227`, checked by an AI acting as a specialist</sub>

**Replace the shoulder or stay with therapy when arthritis follows a long-standing torn cuff?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Therapy for the deltoid with or without injection / Reverse shoulder replacement / Half replacement when the deltoid or nerve has failed
- *It depends on:* ability to raise the arm, pain at night, deltoid and armpit nerve function, active infection, age and frailty, reliance on arms for walking aids
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: shoulder osteoarthritis; AAOS: rotator cuff injuries
- *Documents:* [Rotator Cuff Consensus Part III: Reverse Total Shoulder Arthroplasty, Revisions,…](https://doi.org/10.1002/arj.70367) (2026)
- <sub>`orthop-228`, checked by an AI acting as a specialist</sub>

**Use a standard or a reverse design when replacing an arthritic shoulder with an intact cuff?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Standard total shoulder replacement / Reverse shoulder replacement / Half replacement without a socket
- *It depends on:* age, cuff muscle quality on MRI or CT, socket wear and tilt, activity demands, bone quality, past shoulder surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: shoulder osteoarthritis
- <sub>`orthop-229`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Shoulder instability</b> (4)</summary>

**Scan early for a tendon tear when an arm stays weak after dislocation in someone over 40?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI or ultrasound within days / Recheck strength in one to two weeks then scan / Scan plus nerve tests when numbness persists
- *It depends on:* age, active lifting strength, numbness over the outer shoulder, days since injury, fracture on X-ray, function before injury
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: acute shoulder pain imaging
- *Documents:* [ACR Appropriateness Criteria® Acute Shoulder Pain: 2024 Update](https://doi.org/10.1016/j.jacr.2025.02.015) (2025)
- <sub>`orthop-230`, checked by an AI acting as a specialist</sub>

**Operate after a first shoulder dislocation, or rehabilitate first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Short sling and rehabilitation / Arthroscopic repair / Bone block surgery when bone loss is large
- *It depends on:* age, contact or overhead sport, socket bone loss on imaging, other ligament laxity, seizure disorder, season timing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-047`, checked by an AI acting as a specialist</sub>

**Soft tissue repair or a bone block for repeat shoulder dislocation in a contact athlete?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Arthroscopic soft tissue repair / Repair plus tendon fill of the bone dent / Bone block transfer / Rehabilitation without surgery
- *It depends on:* socket bone loss on CT, dent in the ball of the shoulder, age, sport and position, past failed repair, seizure disorder
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* Local policy
- <sub>`orthop-231`, checked by an AI acting as a specialist</sub>

**Let an athlete finish the season after a shoulder dislocation?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Graded return with brace once strong / Stop the season and rehabilitate / Stop the season and operate now
- *It depends on:* bone loss or fracture on imaging, strength and motion back to normal, fear of dislocation on testing, weeks left in season, contact or overhead role, first or repeat dislocation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-232`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Sideline emergencies and sport medicine</b> (5)</summary>

**Call an ambulance when an athlete with sickle cell trait slumps with weak, painful muscles?**

- *When:* Triage · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Stop, give oxygen, cool if hot and call an ambulance now / Rest with constant monitoring and call if not better in minutes / Treat as cardiac arrest if there is no pulse
- *It depends on:* awake and talking, muscles soft or hard, onset early in intense effort, rectal temperature, oxygen level, heat or altitude
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NATA: sickle cell trait and the athlete
- <sub>`orthop-233`, checked by an AI acting as a specialist</sub>

**Prescribe a banned medicine with an exemption, or switch to an allowed one, for an athlete?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Allowed alternative / Apply for an exemption before starting / Treat now in an emergency and apply afterward
- *It depends on:* diagnosis confirmed by records, in or out of competition, level of sport and testing pool, allowed alternatives tried, route and dose limits, time before the event
- *AI:* ● recommends. Today: early research
- *Guidance to check:* USADA: therapeutic use exemptions
- <sub>`orthop-234`, checked by an AI acting as a specialist</sub>

**Give hypertonic saline on site to an unwell endurance athlete with suspected low sodium?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hypertonic saline bolus now / Restrict fluids and give salty broth when alert with mild symptoms / Cool first when heat stroke is present, then test sodium
- *It depends on:* sodium on a rapid test, rectal temperature, confusion or seizure or vomiting, weight gain and fluids drunk, blood glucose, ambulance time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Wilderness Medical Society: exercise-associated hyponatremia
- <sub>`orthop-235`, checked by an AI acting as a specialist</sub>

**Remove the helmet and pads on the field for a suspected neck injury?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove helmet and pads together before transport / Leave both on and remove the face mask / Leave both on until hospital
- *It depends on:* airway and breathing, number of trained rescuers, helmet fit, need for chest access, numbness or weakness, transport distance
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Spine Injury in Sport Group: spine-injured athlete care
- *Documents:* [Best Practices and Current Care Concepts in Prehospital Care of the Spine-Injured Athlete in…](https://doi.org/10.4085/1062-6050-430-19) (2020)
- <sub>`orthop-236`, checked by an AI acting as a specialist</sub>

**Clear an athlete to return to contact sport after infectious mononucleosis?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Light non-contact exercise now and contact later / Full contact sport now / No sport until symptoms settle / Ultrasound of the spleen before clearing
- *It depends on:* weeks since symptoms began, fever and fatigue resolved, spleen felt or enlarged on ultrasound, contact or collision sport, belly or left shoulder pain, body size
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AMSSM: mononucleosis and athletic participation
- *Also faced in:* [Pediatrics and newborn care](pediatrics-and-newborn-care.md)
- <sub>`orthop-237`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Skin infection in sport</b> (1)</summary>

**Let a wrestler with a skin sore compete today?**

- *When:* Prevent and screen · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Compete with it covered / Keep out until treated long enough / Swab or see a doctor first
- *It depends on:* look and wetness of the sore, days on treatment, new spots, can it be covered, event rules, doctor's note
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NATA: skin infections in athletes
- *Documents:* [National athletic trainers' association position statement: skin diseases](https://doi.org/10.4085/1062-6050-45.4.411) (2010)
- <sub>`orthop-308`, draft</sub>

</details>

<details>
<summary><b>Slipped hip growth plate</b> (6)</summary>

**Test for hormone or kidney disease in a child with a slipped hip?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No tests when age and build are typical / Thyroid and kidney blood tests / Refer to endocrinology for full tests
- *It depends on:* age under 10 or over 16, low body weight for age, short stature, both hips slipped, growth hormone or thyroid treatment, past radiation or kidney disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Slipped Capital Femoral Epiphysis: Diagnosis and Management](https://www.aafp.org/afp/2010/0801/p258) (2010)
- <sub>`orthop-238`, checked by an AI acting as a specialist</sub>

**X-ray the hips when a teenager has thigh or knee pain and a normal knee exam?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Frog-leg and front hip X-rays today without weight-bearing / Cross-table side view instead when unable to walk / Knee X-ray and early recheck if hip motion is full and painless
- *It depends on:* limp or outward foot turn, pain on inward hip rotation, body weight, age and growth stage, ability to walk, weeks of symptoms
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Slipped Capital Femoral Epiphysis: Diagnosis and Management](https://www.aafp.org/afp/2010/0801/p258) (2010)
- <sub>`orthop-239`, checked by an AI acting as a specialist</sub>

**Admit tonight and stop all weight-bearing for a teenager with a slipped hip growth plate?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Admit tonight for urgent surgery / Transfer tonight without weight-bearing / Admit on bed rest with surgery next day if stable
- *It depends on:* ability to walk even with crutches, symptom duration, slip on frog-leg view, sudden worsening, opposite hip pain, transport options
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Slipped Capital Femoral Epiphysis: Diagnosis and Management](https://www.aafp.org/afp/2010/0801/p258) (2010)
- <sub>`orthop-048`, checked by an AI acting as a specialist</sub>

**Pin a severe but stable slipped hip in place, or realign it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pin in place / Pin in place with later reshaping or osteotomy / Open realignment at an expert center
- *It depends on:* slip angle, growth left, hip motion lost, blood supply risk, center experience, pain and activity goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [A Delphi consensus study on the treatment of slipped capital femoral epiphysis: Considerable…](https://doi.org/10.1177/18632521231177272) (2023)
- <sub>`orthop-240`, checked by an AI acting as a specialist</sub>

**Pin the unaffected hip too when one hip growth plate has slipped?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pin affected side only with X-ray follow-up / Pin both sides / Test for hormone disease then decide
- *It depends on:* age, growth left, hormone or kidney disease, body weight, follow-up reliability, slip severity
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* Local policy
- *Documents:* [A Delphi consensus study on the treatment of slipped capital femoral epiphysis: Considerable…](https://doi.org/10.1177/18632521231177272) (2023)
- <sub>`orthop-049`, checked by an AI acting as a specialist</sub>

**Which urgent operation for a slipped hip when the child cannot walk even with crutches?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Urgent gentle repositioning and pinning with joint decompression / Urgent pinning in place / Transfer now to a center for open realignment
- *It depends on:* hours since sudden worsening, slip severity, joint swelling under pressure, surgeon and center experience, fasting status, other hip
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [A Delphi consensus study on the treatment of slipped capital femoral epiphysis: Considerable…](https://doi.org/10.1177/18632521231177272) (2023)
- <sub>`orthop-241`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Sports event cover</b> (1)</summary>

**Which events get the athletic trainer when several games run at once?**

- *When:* Prevent and screen · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Highest-risk contact game first / Share one trainer between near sites / Hire cover or move a game
- *It depends on:* injury risk of the sport, age group, number of players, distance to an ambulance, coach trained in first aid, heat
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* NATA: medical care for school athletes
- <sub>`orthop-309`, draft</sub>

</details>

<details>
<summary><b>Sports injury prevention</b> (2)</summary>

**Prescribe a neuromuscular warm-up program to a young athlete to prevent knee ligament injury?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Team warm-up program all season / Individual program with a therapist / No program
- *It depends on:* sex, age, cutting or landing sport, past knee ligament injury, landing pattern on jump test, coach and team support
- *AI:* ■ acts. Today: early research
- *Guidance to check:* NATA: anterior cruciate ligament injury prevention; AAOS: anterior cruciate ligament injuries
- *Documents:* [American Academy of Orthopaedic Surgeons Clinical Practice Guideline Summary: Management of…](https://doi.org/10.5435/jaaos-d-22-01020) (2023)
- <sub>`orthop-065`, checked by an AI acting as a specialist</sub>

**Cut a young pitcher's throwing or rest for months to prevent arm injury?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Continue within age limits / Cut innings and stop at tiredness / Take several months off throwing / Examine first when pain is present
- *It depends on:* age, pitches per game and per year, months off each year, arm tiredness or pain, pitching for several teams, also playing catcher
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AMSSM: overuse injuries in youth sports
- <sub>`orthop-258`, draft</sub>

</details>

<details>
<summary><b>Suspected limb fracture</b> (4)</summary>

**Get an early MRI for wrist pain over the scaphoid when the first X-ray is normal?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI within days / CT within days / Splint and repeat X-ray in two weeks
- *It depends on:* snuffbox tenderness, pain on thumb loading, fall on outstretched hand, job or sport demands, MRI access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: acute hand and wrist trauma imaging
- *Documents:* [ACR Appropriateness Criteria® Acute Hand and Wrist Trauma](https://doi.org/10.1016/j.jacr.2019.02.029) (2019)
- <sub>`orthop-051`, checked by an AI acting as a specialist</sub>

**X-ray this injured ankle or knee, or treat as a sprain?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* X-ray / No X-ray with return advice / Re-examine in a few days
- *It depends on:* bone tenderness at key points, ability to take four steps, age, injury force, numbness or poor sensation
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACR: acute ankle trauma imaging; ACR: acute knee trauma imaging
- <sub>`orthop-050`, checked by an AI acting as a specialist</sub>

**Act on this limb X-ray as a fracture, or as negative, in a patient aged two or older?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat as a fracture / Treat as a soft tissue injury with recheck / Order more views, CT or MRI
- *It depends on:* site of tenderness, X-ray views obtained, growth plates, joint fluid, age, injury mechanism
- *AI:* ● recommends. Today: authorized product, such as BoneView
- *Guidance to check:* ACR: acute hand and wrist trauma imaging; ACR: acute ankle trauma imaging
- *Documents:* [BoneView 1.1-US 510(k) K222176](https://www.accessdata.fda.gov/cdrh_docs/pdf22/K222176.pdf) (2023)
- <sub>`orthop-052`, checked by an AI acting as a specialist</sub>

**Discharge a simple, stable fracture with self-care advice, or book a fracture clinic visit?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Discharge with written advice and a helpline / Phone or video review by the fracture team / Fracture clinic visit within days
- *It depends on:* fracture site and pattern, displacement, open wound or numbness, open growth plates, diabetes with nerve damage, ability to follow advice
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [The clinical and cost effectiveness of a virtual fracture clinic service: An interrupted time…](https://doi.org/10.1302/2046-3758.65.BJR-2017-0330.R1) (2017)
- <sub>`orthop-270`, draft</sub>

</details>

<details>
<summary><b>Tenosynovial giant cell tumor</b> (1)</summary>

**Start tablets that shrink the tumor, or operate, for a symptomatic joint lining tumor?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Surgery / Start pimicotinib or vimseltinib / Start pexidartinib under its liver safety program / Observe with repeat MRI
- *It depends on:* diffuse or localized disease, expected loss of function from surgery, prior recurrence, liver tests, pregnancy plans, symptoms
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: pimicotinib label; FDA: vimseltinib label
- *Documents:* [FDA approves pimicotinib symptomatic tenosynovial giant cell tumor](https://www.ons.org/publications-research/voice/news-views/11-2026/fda-approves-pimicotinib-symptomatic-tenosynovial-giant-cell-tumor) (2026)
- <sub>`orthop-053`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Therapist time</b> (1)</summary>

**Which ward patients get the few weekend therapist visits?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* First day after hip fracture surgery first / Likely to go home today first / Nurse-led walking for the rest
- *It depends on:* day after surgery, can go home after one visit, lung or confusion risk, walking before, nurse able to help, missed visits
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* APTA: acute care therapy priorities
- <sub>`orthop-299`, draft</sub>

</details>

<details>
<summary><b>Thumb and hand arthritis</b> (4)</summary>

**Send a patient with rheumatoid arthritis who suddenly cannot straighten a finger to a hand surgeon this week?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hand surgeon within days / Splint and ultrasound first, then decide / Nerve testing for a nerve palsy
- *It depends on:* which fingers dropped and when, wrist swelling or bony spur, finger moves with the wrist bent, elbow nerve weakness, joint dislocated at the knuckle, plate or screws in the wrist
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-242`, checked by an AI acting as a specialist</sub>

**Leave, drain or remove a wrist ganglion?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Leave alone with return advice / Drain with a needle / Remove by surgery / Ultrasound or MRI first when it does not light up
- *It depends on:* pain or nerve pressure, doubt about the diagnosis, back or palm side of wrist, artery close by, past drainage, job or appearance concerns
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`orthop-243`, checked by an AI acting as a specialist</sub>

**Operate on thumb base arthritis, and by bone removal, fusion or implant?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* More splinting and injection / Remove the small wrist bone, with or without tendon support / Fuse the joint / Joint implant
- *It depends on:* months of splint and therapy tried, age and grip demands, wear in the neighboring joint, thumb middle joint collapse, bone quality, carpal tunnel symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Also faced in:* [Plastic surgery and burns](plastic-surgery-and-burns.md)
- <sub>`orthop-244`, checked by an AI acting as a specialist</sub>

**Which first treatment for arthritis at the base of the thumb?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Splint with hand therapy and joint protection / Add anti-inflammatory gel or tablet / Steroid injection
- *It depends on:* pain on pinch, joint looseness, hand demands at work, stomach or kidney risk from anti-inflammatories, diabetes, X-ray severity
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR (rheumatology): osteoarthritis management; American Society of Hand Therapists: thumb arthritis
- *Documents:* [2019 American College of Rheumatology/Arthritis Foundation Guideline for the Management of…](https://doi.org/10.1002/art.41142) (2020); [Assessment and treatment of nonsurgical thumb carpometacarpal joint osteoarthritis: A modified…](https://doi.org/10.1016/j.jht.2023.08.008) (2023)
- <sub>`orthop-246`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Tourniquet time in surgery</b> (1)</summary>

**Let the limb tourniquet down now, or finish this step first?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Let it down now and finish without it / Finish the step within a set limit / Let it down for a rest, then reinflate
- *It depends on:* minutes inflated so far, cuff pressure, minutes of work left, bleeding expected, age and artery disease, nerve trouble before
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AORN: pneumatic tourniquet safety
- *Documents:* [Guidelines in Practice: Pneumatic Tourniquet Safety](https://doi.org/10.1002/aorn.14425) (2025)
- <sub>`orthop-286`, draft</sub>

</details>

<details>
<summary><b>Trigger finger</b> (1)</summary>

**Inject steroid again, or release the pulley, for a trigger finger that has come back?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid injection / Open release / Needle release through the skin / Splint
- *It depends on:* number of past injections, diabetes, finger locked in flexion, symptom duration, several fingers involved, hand demands
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Also faced in:* [Plastic surgery and burns](plastic-surgery-and-burns.md)
- <sub>`orthop-066`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Vertebral compression fracture</b> (3)</summary>

**Order MRI, or biopsy, to tell a cancer fracture from an osteoporotic one?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI of the whole spine now / MRI of the painful level soon / CT if MRI is unsafe / Biopsy, alone or with cement, if MRI is unclear
- *It depends on:* cancer history, night pain, weight loss, new leg weakness or bladder trouble, fracture shape on CT, age and bone density
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: vertebral compression fracture management; NASS: neoplastic vertebral fractures
- *Documents:* [ACR Appropriateness Criteria® Management of Vertebral Compression Fractures: 2022 Update](https://doi.org/10.1016/j.jacr.2023.02.015) (2023); [Guideline summary review: an evidence-based clinical guideline for the diagnosis and treatment…](https://doi.org/10.1016/j.spinee.2025.03.019) (2025)
- <sub>`orthop-247`, checked by an AI acting as a specialist</sub>

**Offer cement augmentation for a painful osteoporotic spine fracture?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pain control and early movement / Brace plus pain control / Cement augmentation
- *It depends on:* pain severity and duration, bone swelling on MRI, ability to walk, neurological signs, fracture shape, cancer suspicion
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NASS: osteoporotic vertebral compression fractures; ACR: vertebral compression fracture management
- *Documents:* [ACR Appropriateness Criteria® Management of Vertebral Compression Fractures: 2022 Update](https://doi.org/10.1016/j.jacr.2023.02.015) (2023); [Guideline summary review: an evidence-based clinical guideline for the diagnosis and treatment…](https://doi.org/10.1016/j.spinee.2025.01.016) (2025)
- *Also faced in:* [Radiology](radiology.md)
- <sub>`orthop-054`, checked by an AI acting as a specialist</sub>

**Operate when an osteoporotic spine fracture causes leg weakness or keeps collapsing?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Urgent decompression and fusion / Cement-strengthened short fixation / Cement alone if nerves are safe / Brace and repeat imaging
- *It depends on:* weakness, bladder or bowel change, bone pushing on the nerves on MRI, growing hunch, pain on standing, bone quality, fitness for surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NASS: osteoporotic vertebral compression fractures
- *Documents:* [Guideline summary review: an evidence-based clinical guideline for the diagnosis and treatment…](https://doi.org/10.1016/j.spinee.2025.01.016) (2025)
- <sub>`orthop-248`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Weight on a healing leg</b> (2)</summary>

**Change the plan when a patient cannot or will not keep weight off the leg?**

- *When:* Dose and deliver · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Keep the limit with wheelchair and home help / Allow some weight in a stronger brace or cast / Short rehabilitation stay
- *It depends on:* arm strength and balance, memory, home stairs and helpers, work or care duties, strength of the fixation
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`orthop-281`, draft</sub>

**How much weight may this patient put on a healing leg fracture from today?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Keep weight off / Part weight with crutches or walker / Full weight as comfort allows
- *It depends on:* fracture type and fixation strength, weeks since surgery, healing on X-ray, pain when standing, bone quality, balance
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Orthopaedic Trauma Association: weight-bearing after fracture surgery
- <sub>`orthop-280`, draft</sub>

</details>

## Documents behind this page

148 of 310 decisions name a document. When one of these changes, the decisions that use it need another look.

<details>
<summary>See all 107 documents</summary>

| Document | From | Decisions | How far AI read it |
| :--- | :--- | ---: | :--- |
| [American Academy of Orthopaedic Surgeons Clinical Practice Guideline Summary: Management of Anterior Cruciate Ligament Injuries](https://doi.org/10.5435/jaaos-d-22-01020) (2023) | AAOS | 7 | AI opened the full text |
| [Diagnosis and management of prosthetic joint infection: clinical practice guidelines by the Infectious Diseases Society of America](https://doi.org/10.1093/cid/cis803) (2013) | IDSA | 5 | AI read the summary |
| [(Interpretation of 2025 American Academy of Orthopaedic Surgeons (AAOS) on Management of Acute Compartment Syndrome Evidence-Based Clinical Practice Guideline)](https://doi.org/10.7507/1002-1892.202603087) (2026) | AAOS (summary by others) | 5 | AI read the summary |
| [2023 American College of Rheumatology and American Association of Hip and Knee Surgeons Clinical Practice Guideline for the Optimal Timing of Elective Hip or Knee Arthroplasty for Patients With Symptomatic Moderate-to-Severe Osteoarthritis or Advanced Symptomatic Osteonecrosis With Secondary Arthritis for Whom Nonoperative Therapy Is Ineffective](https://doi.org/10.1016/j.arth.2023.09.003) (2023) | American College of Rheumatology/AAHKS | 4 | AI read the summary |
| [AAOS Clinical Practice Guideline Summary: Prevention of Surgical Site Infection After Major Extremity Trauma](https://doi.org/10.5435/jaaos-d-22-00792) (2023) | AAOS | 4 | AI read the summary |
| [American Academy of Orthopaedic Surgeons/American Society for Surgery of the Hand Clinical Practice Guideline Summary Management of Distal Radius Fractures](https://doi.org/10.5435/jaaos-d-21-00719) (2022) | AAOS/ASSH | 4 | AI opened the full text |
| [Clinical Practice Guideline by the Pediatric Infectious Diseases Society and the Infectious Diseases Society of America: 2021 Guideline on Diagnosis and Management of Acute Hematogenous Osteomyelitis in Pediatrics](https://doi.org/10.1093/jpids/piab027) (2021) | PIDS/IDSA | 4 | AI read the summary |
| [Guidelines on the diagnosis and treatment of active Charcot neuro-osteoarthropathy in persons with diabetes mellitus (IWGDF 2023)](https://doi.org/10.1002/dmrr.3646) (2024) | IWGDF (international) | 4 | AI read the summary |
| [(Interpretation of the 2025 American Academy of Orthopaedic Surgeons (AAOS) on Management of Rotator Cuff Injuries Evidence-Based Clinical Practice Guideline)](https://doi.org/10.7507/1002-1892.202511084) (2026) | AAOS | 4 | AI read the summary |
| [A Delphi consensus study on the treatment of slipped capital femoral epiphysis: Considerable consensus in mild and moderate slips and limited consensus in severe slips](https://doi.org/10.1177/18632521231177272) (2023) | International expert group | 3 | AI read the summary |
| [AAOS Clinical Practice Guideline Summary: Management of Hip Fractures in Older Adults](https://doi.org/10.5435/jaaos-d-22-00125) (2022) | AAOS | 3 | AI read the summary |
| [AAOS Clinical Practice Guideline Summary: Management of Osteoarthritis of the Knee (Nonarthroplasty), Third Edition](https://doi.org/10.5435/jaaos-d-21-01233) (2022) | AAOS | 3 | AI read the summary |
| [American Academy of Orthopaedic Surgeons Clinical Practice Guideline Summary of Surgical Management of Osteoarthritis of the Knee](https://doi.org/10.5435/jaaos-d-23-00338) (2023) | AAOS | 3 | AI read the summary |
| [American Society of Hematology 2019 guidelines for management of venous thromboembolism: prevention of venous thromboembolism in surgical hospitalized patients](https://doi.org/10.1182/bloodadvances.2019000975) (2019) | ASH | 3 | AI read the summary |
| [Detection and Nonoperative Management of Pediatric Developmental Dysplasia of the Hip in Infants up to Six Months of Age](https://guidelinecentral.com/guideline/1675736) (2022) | AAOS | 3 | AI saw it only in search results |
| [International Delphi consensus on bone stress injuries in athletes](https://doi.org/10.1136/bjsports-2024-108616) (2025) | International expert group | 3 | AI read the summary |
| [Slipped Capital Femoral Epiphysis: Diagnosis and Management](https://www.aafp.org/afp/2010/0801/p258) (2010) | AAFP | 3 | AI saw it only in search results |
| [(Interpretations of Management of Hip Fractures in Older Adults:Evidence-Based Clinical Practice Guideline dopted by AAOS 2021)](https://doi.org/10.12200/j.issn.1003-0034.2023.03.017) (2023) | AAOS (summary by others) | 3 | AI read the summary |
| [2019 American College of Rheumatology/Arthritis Foundation Guideline for the Management of Osteoarthritis of the Hand, Hip, and Knee](https://doi.org/10.1002/art.41142) (2020) | ACR/Arthritis Foundation | 2 | AI read the summary |
| [AAOS Clinical Practice Guidelines for Carpal Tunnel Syndrome: Synopsis and Practice Implications](https://doi.org/10.1007/s11606-026-10968-5) (2026) | AAOS (synopsis) | 2 | AI read the summary |
| [ACR Appropriateness Criteria® Acute Hip Pain: 2024 Update](https://doi.org/10.1016/j.jacr.2025.02.039) (2025) | ACR | 2 | AI read the summary |
| [ACR Appropriateness Criteria® Imaging After Total Hip Arthroplasty](https://doi.org/10.1016/j.jacr.2023.08.015) (2023) | ACR | 2 | AI read the summary |
| [ACR Appropriateness Criteria® Management of Vertebral Compression Fractures: 2022 Update](https://doi.org/10.1016/j.jacr.2023.02.015) (2023) | ACR | 2 | AI read the summary |
| [ACR Appropriateness Criteria® Stress (Fatigue-Insufficiency) Fracture Including Sacrum Excluding Other Vertebrae: 2024 Update](https://doi.org/10.1016/j.jacr.2024.08.019) (2024) | ACR | 2 | AI read the summary |
| [American Academy of Orthopaedic Surgeons/ASSH Clinical Practice Guideline Summary Management of Carpal Tunnel Syndrome](https://doi.org/10.5435/jaaos-d-24-01179) (2025) | AAOS/ASSH | 2 | AI opened the full text |
| [Consensus statement on the treatment of proximal humerus fractures: a Delphi approach by the Neer Circle of the American Shoulder and Elbow Surgeons](https://doi.org/10.1016/j.jse.2024.12.005) (2025) | ASES | 2 | AI read the summary |
| [Guideline summary review: an evidence-based clinical guideline for the diagnosis and treatment of adults with osteoporotic vertebral compression fractures](https://doi.org/10.1016/j.spinee.2025.01.016) (2025) | NASS | 2 | AI read the summary |
| [Management of first-time patellar dislocation: The ESSKA 2024 formal consensus-Part 2](https://doi.org/10.1002/ksa.12637) (2025) | ESSKA | 2 | AI read the summary |
| [National Athletic Trainers' Association Position Statement: Exertional Heat Illnesses](https://doi.org/10.4085/1062-6050-50.9.07) (2015) | NATA | 2 | AI read the summary |
| [National Athletic Trainers' Association position statement: conservative management and prevention of ankle sprains in athletes](https://doi.org/10.4085/1062-6050-48.4.02) (2013) | NATA | 2 | AI read the summary |
| [Progressive Collapsing Foot Deformity: Consensus on Goals for Operative Correction](https://doi.org/10.1177/1071100720950759) (2020) | Expert consensus (Foot Ankle Int) | 2 | AI read the summary |
| [Rotator Cuff Consensus Part III: Reverse Total Shoulder Arthroplasty, Revisions, Rehabilitation, and Follow-Up-An International Consensus Expert Statement](https://doi.org/10.1002/arj.70367) (2026) | International expert consensus | 2 | AI read the summary |
| [Scoliosis Research Society survey: brace management in adolescent idiopathic scoliosis](https://doi.org/10.1007/s43390-020-00265-4) (2021) | SRS | 2 | AI read the summary |
| [The clinical and cost effectiveness of a virtual fracture clinic service: An interrupted time series analysis and before-and-after comparison](https://doi.org/10.1302/2046-3758.65.BJR-2017-0330.R1) (2017) | London hospital study (Bone Joint Res) | 2 | AI read the summary |
| [The clinician's guide to prevention and treatment of osteoporosis](https://doi.org/10.1007/s00198-021-05900-y) (2022) | BHOF | 2 | AI opened the full text |
| [2022 American College of Rheumatology/American Association of Hip and Knee Surgeons Guideline for the Perioperative Management of Antirheumatic Medication in Patients With Rheumatic Diseases Undergoing Elective Total Hip or Total Knee Arthroplasty](https://doi.org/10.1002/art.42140) (2022) | ACR/AAHKS | 1 | AI read the summary |
| [2023 ACC Expert Consensus Decision Pathway on Comprehensive Multidisciplinary Care for the Patient With Cardiac Amyloidosis: A Report of the American College of Cardiology Solution Set Oversight Committee](https://doi.org/10.1016/j.jacc.2022.11.022) (2023) | ACC | 1 | AI saw it only in search results |
| [2023 International Olympic Committee's (IOC) consensus statement on Relative Energy Deficiency in Sport (REDs)](https://doi.org/10.1136/bjsports-2023-106994) (2023) | International Olympic Committee | 1 | AI read the summary |
| [2025 Update to WikiGuidelines for the management of pyogenic osteomyelitis in adults](https://doi.org/10.1016/j.amjmed.2025.10.040) (2026) | WikiGuidelines | 1 | AI saw it only in search results |
| [A modified Delphi consensus statement on patellar instability: part II](https://doi.org/10.1302/0301-620x.105b12.bjj-2023-0110.r1) (2023) | International expert group | 1 | AI read the summary |
| [AAOS Appropriate Use Criteria Summary: Treatment of Mid-Shaft Clavicle Fractures](https://doi.org/10.5435/jaaos-d-26-00629) (2026) | AAOS | 1 | AI read the summary |
| [AAOS Clinical Practice Guideline Summary: Treatment of Metastatic Carcinoma and Myeloma of the Femur](https://doi.org/10.5435/jaaos-d-21-00888) (2023) | MSTS/ASCO/ASTRO/AAOS | 1 | AI read the summary |
| [ACFAS Clinical Consensus Statements: Hallux Rigidus](https://doi.org/10.1053/j.jfas.2024.07.006) (2024) | ACFAS | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Acute Hand and Wrist Trauma](https://doi.org/10.1016/j.jacr.2019.02.029) (2019) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Acute Shoulder Pain: 2024 Update](https://doi.org/10.1016/j.jacr.2025.02.015) (2025) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Chronic Hip Pain: 2022 Update](https://doi.org/10.1016/j.jacr.2023.02.019) (2023) | ACR (radiology) | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Chronic Shoulder Pain: 2022 Update](https://doi.org/10.1016/j.jacr.2023.02.017) (2023) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Delayed Fracture Healing](https://doi.org/10.1016/j.jacr.2026.11.015) (2026) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Soft Tissue Masses: 2022 Update](https://doi.org/10.1016/j.jacr.2023.02.009) (2023) | ACR (radiology) | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Suspected Osteomyelitis of the Foot in Patients With Diabetes Mellitus: 2025 Update](https://doi.org/10.1016/j.jacr.2025.08.031) (2025) | ACR | 1 | AI read the summary |
| [Academy of Orthopaedic Surgeons Clinical Practice Guideline Summary: Management of Acute Isolated Meniscal Pathology](https://doi.org/10.5435/jaaos-d-25-00135) (2025) | AAOS | 1 | AI read the summary |
| [American Academy of Orthopaedic Surgeons Appropriate Use Criteria: Case Study on Return to Play to Pre-injury Level Following Anterior Cruciate Ligament Injury](https://doi.org/10.5435/jaaos-d-24-01272) (2025) | AAOS | 1 | AI read the summary |
| [American Academy of Orthopaedic Surgeons Clinical Practice Guideline Summary Management of Osteoarthritis of the Hip](https://doi.org/10.5435/jaaos-d-24-00420) (2024) | AAOS | 1 | AI read the summary |
| [American Academy of Orthopaedic Surgeons Clinical Practice Guideline Summary for Limb Salvage or Early Amputation](https://doi.org/10.5435/jaaos-d-20-00188) (2021) | AAOS | 1 | AI read the summary |
| [American Academy of Orthopaedic Surgeons Clinical Practice Guideline Summary on the Treatment of Clavicle Fractures](https://doi.org/10.5435/jaaos-d-23-00472) (2023) | AAOS | 1 | AI read the summary |
| [American Academy of Orthopaedic Surgeons Technology Overview Summary: Platelet-Rich Plasma (PRP) for Knee Osteoarthritis](https://doi.org/10.5435/jaaos-d-23-00957) (2024) | AAOS | 1 | AI read the summary |
| [American Academy of Orthopaedic Surgeons/Major Extremity Trauma and Rehabilitation Consortium Appropriate Use Criteria: Pharmacologic, Physical, and Cognitive Pain Alleviation for Musculoskeletal Extremity/Pelvis Surgery](https://doi.org/10.5435/jaaos-d-23-00166) (2023) | AAOS/METRC | 1 | AI read the summary |
| [American Society of Hematology 2018 guidelines for management of venous thromboembolism: diagnosis of venous thromboembolism](https://doi.org/10.1182/bloodadvances.2018024828) (2018) | ASH | 1 | AI read the summary |
| [Arthroplasty Care Redesign Impacts the Predictive Accuracy of the Risk Assessment and Prediction Tool](https://doi.org/10.1016/j.arth.2019.06.035) (2019) | Single US institution cohort (J Arthroplasty) | 1 | AI read the summary |
| [Assessing Comparator Interventions in Trials in People With Plantar Heel Pain: A Scoping Review of Usual Care and Guideline Concordance](https://doi.org/10.2519/jospt.2026.14309) (2026) | J Orthop Sports Phys Ther (review of APTA guidance) | 1 | AI read the summary |
| [Assessment and treatment of nonsurgical thumb carpometacarpal joint osteoarthritis: A modified Delphi-based consensus paper of the American Society of Hand Therapists](https://doi.org/10.1016/j.jht.2023.08.008) (2023) | American Society of Hand Therapists | 1 | AI read the summary |
| [Best Practices and Current Care Concepts in Prehospital Care of the Spine-Injured Athlete in American Tackle Football March 2-3, 2019; Atlanta, GA](https://doi.org/10.4085/1062-6050-430-19) (2020) | Spine Injury in Sport Group | 1 | AI read the summary |
| [BoneView 1.1-US 510(k) K222176](https://www.accessdata.fda.gov/cdrh_docs/pdf22/K222176.pdf) (2023) | FDA | 1 | AI saw it only in search results |
| [Clinical Practice Guideline by the Pediatric Infectious Diseases Society (PIDS) and the Infectious Diseases Society of America (IDSA): 2023 Guideline on Diagnosis and Management of Acute Bacterial Arthritis in Pediatrics](https://doi.org/10.1093/jpids/piad089) (2024) | PIDS/IDSA | 1 | AI read the summary |
| [Clinical Practice Guideline for the Management of Asymptomatic Bacteriuria: 2019 Update by the Infectious Diseases Society of America](https://doi.org/10.1093/cid/ciy1121) (2019) | IDSA | 1 | AI read the summary |
| [Clinical consensus recommendations for the non-surgical treatment of children with Perthes' disease in the UK](https://doi.org/10.1302/0301-620x.106b5.bjj-2023-1283.r1) (2024) | British children's orthopedic experts | 1 | AI read the summary |
| [Clinical effectiveness of early surgical fixation versus cast immobilization for adults with a scaphoid waist fracture: five-year follow-up of the Scaphoid Waist Internal Fixation for Fractures Trial](https://doi.org/10.1302/0301-620x.108b1.bjj-2025-0122.r1) (2026) | Trial (Bone Joint J) | 1 | AI read the summary |
| [Consensus for the Indication of a Medializing Displacement Calcaneal Osteotomy in the Treatment of Progressive Collapsing Foot Deformity](https://doi.org/10.1177/1071100720950747) (2020) | Expert consensus (Foot Ankle Int) | 1 | AI read the summary |
| [Consensus on Indications for Isolated Subtalar Joint Fusion and Naviculocuneiform Fusions for Progressive Collapsing Foot Deformity](https://doi.org/10.1177/1071100720950738) (2020) | Expert consensus (Foot Ankle Int) | 1 | AI read the summary |
| [Consensus-Based Guidelines for Management of First-Time Patellar Dislocation in Adolescents](https://doi.org/10.1097/bpo.0000000000002616) (2024) | PRiSM | 1 | AI read the summary |
| [Considerations for Long-Term Suppression When Debridement, Antibiotics, and Implant Retention or No Surgery Performed](https://academic.oup.com/view-large/446456690) | Oxford Academic (table) | 1 | AI saw it only in search results |
| [Current consensus and clinical approach to fragility fractures of the pelvis: an international survey of expert opinion](https://doi.org/10.1097/oi9.0000000000000293) (2023) | International Orthopaedic Trauma Association survey | 1 | AI read the summary |
| [Effects of Orthogeriatric Care Models on Outcomes of Hip Fracture Patients: A Systematic Review and Meta-Analysis](https://doi.org/10.1007/s00223-021-00913-5) (2022) | Systematic review (Calcif Tissue Int) | 1 | AI read the summary |
| [Efficacy and safety of non-steroidal anti-inflammatory drugs (NSAIDs) for the treatment of acute pain after orthopedic trauma: a practice management guideline from the Eastern Association for the Surgery of Trauma and the Orthopedic Trauma Association](https://doi.org/10.1136/tsaco-2022-001056) (2023) | EAST/OTA | 1 | AI opened the full text |
| [Elbow Ulnar Collateral Ligament Tears: A Modified Consensus Statement](https://doi.org/10.1016/j.arthro.2022.12.033) (2023) | International expert group | 1 | AI read the summary |
| [Evaluating Young Children With Fractures for Child Abuse: Clinical Report](https://doi.org/10.1542/peds.2024-070074) (2025) | AAP | 1 | AI read the summary |
| [External Evaluation Reveals Reduced Performance of the PathFX Survival Model in 1018 Patients With Extremity Metastases](https://doi.org/10.1097/CORR.0000000000003955) (2026) | Clinical Orthopaedics and Related Research study | 1 | AI read the summary |
| [FDA approves drug for pediatric patients with most common form of dwarfism](https://www.fda.gov/drugs/news-events-human-drugs/fda-approves-drug-pediatric-patients-most-common-form-dwarfism) (2026) | FDA | 1 | AI saw it only in search results |
| [FDA approves pimicotinib symptomatic tenosynovial giant cell tumor](https://www.ons.org/publications-research/voice/news-views/11-2026/fda-approves-pimicotinib-symptomatic-tenosynovial-giant-cell-tumor) (2026) | FDA (reported by ONS) | 1 | AI saw it only in search results |
| [Guideline summary review: an evidence-based clinical guideline for the diagnosis and treatment of adults with neoplastic vertebral fractures](https://doi.org/10.1016/j.spinee.2025.03.019) (2025) | NASS | 1 | AI read the summary |
| [Guidelines in Practice: Pneumatic Tourniquet Safety](https://doi.org/10.1002/aorn.14425) (2025) | AORN | 1 | AI read the summary |
| [Hamstring Strain Injury in Athletes](https://doi.org/10.2519/jospt.2022.0301) (2022) | APTA (J Orthop Sports Phys Ther) | 1 | AI read the summary |
| [IWGDF/IDSA Guidelines on the Diagnosis and Treatment of Diabetes-related Foot Infections (IWGDF/IDSA 2023)](https://doi.org/10.1093/cid/ciad527) (2023) | IWGDF/IDSA | 1 | AI read the summary |
| [Intra-articular Hyaluronic Acid for Knee Osteoarthritis: Stabilizing Utilization Trends Amid Conflicting Clinical Practice Guidelines](https://doi.org/10.2106/jbjs.oa.25.00335) (2026) | JB JS Open Access (review of AAOS and VA/DoD guidance) | 1 | AI read the summary |
| [NURD 2.0: Prediction of tibial nonunion after intramedullary nail fixation at any time within 3 months after injury](https://doi.org/10.1016/j.injury.2020.12.024) (2021) | US trauma center cohort (Injury) | 1 | AI read the summary |
| [National Athletic Trainers' Association position statement: lightning safety for athletics and recreation](https://doi.org/10.4085/1062-6050-48.2.25) (2013) | NATA | 1 | AI read the summary |
| [National athletic trainers' association position statement: skin diseases](https://doi.org/10.4085/1062-6050-45.4.411) (2010) | NATA | 1 | AI read the summary |
| [Non-operative treatment of idiopathic scoliosis using physiotherapeutic scoliosis-specific exercises (PSSE): a state-of-the-art-review on behalf of scoliosis research society (SRS) comprehensive care committee](https://doi.org/10.1007/s43390-026-01576-8) (2026) | SRS | 1 | AI read the summary |
| [Patient-Reported and Functional Outcomes After Revision Amputation and Replantation of Digit Amputations: The FRANCHISE Multicenter International Retrospective Cohort Study](https://doi.org/10.1001/jamasurg.2019.0418) (2019) | Trial group (JAMA Surgery) | 1 | AI read the summary |
| [Perspective: Nordic perspective on the International Consensus Meeting, Istanbul, May 8-10, 2025](https://doi.org/10.2340/17453674.2026.46432) (2026) | Nordic Orthopaedic Federation on International Consensus Meeting | 1 | AI saw it only in search results |
| [Practice guidelines for the diagnosis and management of skin and soft tissue infections: 2014 update by the Infectious Diseases Society of America](https://doi.org/10.1093/cid/ciu444) (2014) | IDSA | 1 | AI read the summary |
| [Prediction of Postoperative Outcomes Following Hip Fracture Surgery: Independent Validation and Recalibration of the Nottingham Hip Fracture Score](https://doi.org/10.1016/j.jamda.2020.07.013) (2021) | Northumbria hip fracture cohort | 1 | AI read the summary |
| [Prehospital management of exertional heat stroke at sports competitions: International Olympic Committee Adverse Weather Impact Expert Working Group for the Olympic Games Tokyo 2020](https://doi.org/10.1136/bjsports-2020-103854) (2021) | IOC | 1 | AI read the summary |
| [Proceedings from the 2025 International Consensus Meeting on Orthopedic Infections: the definition of shoulder periprosthetic joint infection](https://doi.org/10.1016/j.jse.2026.09.016) (2026) | International Consensus Meeting | 1 | AI read the summary |
| [Review of the scientific rationale, development and validation of the International Olympic Committee Relative Energy Deficiency in Sport Clinical Assessment Tool: V.2 (IOC REDs CAT2)-by a subgroup of the IOC consensus on REDs](https://doi.org/10.1136/bjsports-2023-106914) (2023) | IOC | 1 | AI read the summary |
| [Safety Communications (list; Hintermann Series H3 Total Ankle Replacement update)](https://www.fda.gov/MedicalDevices/Safety/AlertsandNotices/) (2026) | FDA | 1 | AI saw it only in search results |
| [Screening for Osteoporosis to Prevent Fractures: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2024.27154) (2025) | USPSTF | 1 | AI read the summary |
| [Society of Interventional Radiology Clinical Practice Guideline for Inferior Vena Cava Filters in the Treatment of Patients with Venous Thromboembolic Disease: Developed in collaboration with the American College of Cardiology, American College of Chest Physicians, American College of Surgeons Committee on Trauma, American Heart Association, Society for Vascular Surgery, and Society for Vascular Medicine](https://doi.org/10.1016/j.jvir.2020.06.014) (2020) | SIR | 1 | AI read the summary |
| [Society of Interventional Radiology Position Statement on Genicular Artery Embolization for Symptomatic Knee Osteoarthritis](https://doi.org/10.1016/j.jvir.2026.108803) (2026) | SIR | 1 | AI read the summary |
| [Surgery versus cast immobilisation for adults with a bicortical fracture of the scaphoid waist (SWIFFT): a pragmatic, multicentre, open-label, randomised superiority trial](https://doi.org/10.1016/s0140-6736%2820%2930931-4) (2020) | Trial (Lancet) | 1 | AI read the summary |
| [The American College of Foot and Ankle Surgeons® Clinical Consensus Statement: Hallux Valgus](https://doi.org/10.1053/j.jfas.2021.08.011) (2022) | ACFAS | 1 | AI saw it only in search results |
| [The American Society of Shoulder and Elbow Therapists' consensus statement on rehabilitation following arthroscopic rotator cuff repair](https://doi.org/10.1016/j.jse.2015.12.018) (2016) | American Society of Shoulder and Elbow Therapists | 1 | AI read the summary |
| [The Rotator Cuff Healing Index: A New Scoring System to Predict Rotator Cuff Healing After Surgical Repair](https://doi.org/10.1177/0363546518810763) (2019) | Single-surgeon cohort (Am J Sports Med) | 1 | AI read the summary |
| [The evaluation of suspected child physical abuse](https://doi.org/10.1542/peds.2015-0356) (2015) | AAP | 1 | AI read the summary |
| [Ultrasonography of Superficial Soft-Tissue Masses: Society of Radiologists in Ultrasound Consensus Conference Statement](https://doi.org/10.1148/radiol.211101) (2022) | Society of Radiologists in Ultrasound | 1 | AI read the summary |
| [Which International Consensus Meeting Preoperative Minor Criteria is the Most Accurate Marker for the Diagnosis of Periprosthetic Joint Infection in Hip and Knee Arthroplasty?](https://doi.org/10.1016/j.arth.2021.06.030) (2021) | J Arthroplasty (test of 2018 consensus criteria) | 1 | AI read the summary |
| [Withholding of Hormone Replacement Therapy Prior to Total Joint Arthroplasty Surgery to Reduce the Risk of Postoperative Thromboembolic Events: Is It Justified?-A Systematic Review of Clinical Practice Guidelines](https://doi.org/10.1016/j.arth.2023.08.061) (2024) | J Arthroplasty (review of guidelines) | 1 | AI read the summary |

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Delay elective major surgery to treat anemia found at the preoperative visit? ([Anesthesia and pain](anesthesia-and-pain.md))
- Give tranexamic acid before major surgery to a patient with a past clot, stent or seizures? ([Anesthesia and pain](anesthesia-and-pain.md))
- Give an antibiotic before dental work because of a hip or knee replacement? ([Dental and oral health](dental-and-oral-health.md))
- Aspirate the hip or observe when a limping child might have a joint infection? ([Emergency medicine](emergency-medicine.md))
- Order CT angiography when pulses are normal after a dislocated knee is reduced? ([Emergency medicine](emergency-medicine.md))
- Send a child with a buckle fracture of the wrist home in a removable splint without clinic visits? ([Emergency medicine](emergency-medicine.md))
- Stop or switch the osteoporosis drug after an atypical thigh bone fracture? ([Endocrinology and diabetes](endocrinology-and-diabetes.md))
- Operate on a hip fracture in someone with advanced dementia or near the end of life? ([Geriatrics and palliative care](geriatrics-and-palliative-care.md))
- Start an osteoporosis drug before discharge after a hip fracture? ([Geriatrics and palliative care](geriatrics-and-palliative-care.md))
- Add rifampin for staph infection when the joint replacement is kept or exchanged in one stage? ([Infectious disease](infectious-disease.md))
- Add fusion to decompression for lumbar stenosis with a slipped vertebra? ([Neurosurgery and spine](neurosurgery-and-spine.md))
- Get an emergency spine MRI tonight for back pain with new bladder or saddle symptoms? ([Neurosurgery and spine](neurosurgery-and-spine.md))
- Operate for leg pain from a herniated lumbar disc after failed early treatment? ([Neurosurgery and spine](neurosurgery-and-spine.md))
- Operate for mild cervical myelopathy, or follow without surgery? ([Neurosurgery and spine](neurosurgery-and-spine.md))
- Operate tonight for confirmed cauda equina compression, or first thing in the morning? ([Neurosurgery and spine](neurosurgery-and-spine.md))
- Cover an open shin fracture with a flap within days, or keep cleaning and wait? ([Plastic surgery and burns](plastic-surgery-and-burns.md))
- Release the ulnar nerve at the elbow in place, or move it forward? ([Plastic surgery and burns](plastic-surgery-and-burns.md))
