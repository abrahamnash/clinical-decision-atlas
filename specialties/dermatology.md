# Dermatology

[← Oncology](oncology.md) · [All specialties](README.md) · [General surgery and trauma →](general-surgery-and-trauma.md)

[Studies, code and data for this specialty](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/landscape/specialties/dermatology.md)

**305 decisions across 62 clinical problems.** Open a problem to see its decisions, in order of care.

■ AI acts, a clinician checks samples: 4 · ● AI recommends, the clinician decides: 219 · ▲ AI informs, the clinician decides: 82

AI might help with 300 of these. The other 5 rest on human judgment.

> **Research only. No clinician has reviewed it. Never use it for patient care.** AI wrote it. Each decision says how far it has been checked.

<details>
<summary><b>Acne</b> (12)</summary>

**Order hormone tests for a child under 8 with acne?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Hormone tests plus bone age and endocrine referral / Treat the skin and recheck growth in months / Reassure and treat newborn-type acne
- *It depends on:* age in years, pubic hair or body odor, growth spurt, enlarged clitoris or penis, blood pressure, steroid or testosterone gel at home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Acne and Rosacea Society: pediatric acne
- <sub>`dermat-069`, checked by an AI acting as a specialist</sub>

**Add spironolactone or a contraceptive pill for a woman with acne on the jawline?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Spironolactone with reliable contraception / Combined contraceptive pill / Both together / Clascoterone cream instead
- *It depends on:* pregnancy plans, clot or migraine history, smoking and age over 35, blood pressure, kidney disease, irregular periods or excess hair
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: acne
- *Documents:* [Guidelines of care for the management of acne vulgaris](https://doi.org/10.1016/j.jaad.2023.12.017) (2024)
- <sub>`dermat-070`, checked by an AI acting as a specialist</sub>

**Give steroid tablets before isotretinoin for ulcerating or explosive nodular acne?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid first then low-dose isotretinoin / Low-dose isotretinoin and steroid together / Stop isotretinoin and give steroid alone for now / Inject the largest nodules only
- *It depends on:* crusted ulcers, fever or joint pain, flare after starting isotretinoin, chest and back involved, diabetes, pregnancy potential
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: acne
- <sub>`dermat-071`, checked by an AI acting as a specialist</sub>

**Start isotretinoin without waiting for more antibiotic failures?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start isotretinoin / Topicals plus oral antibiotic / Hormonal treatment
- *It depends on:* scarring, nodules, distress, pregnancy potential, depression history, liver tests and triglycerides
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: acne; FDA: isotretinoin label
- *Documents:* [Guidelines of care for the management of acne vulgaris](https://doi.org/10.1016/j.jaad.2023.12.017) (2024)
- <sub>`dermat-001`, checked by an AI acting as a specialist</sub>

**Which first cream combination for mild to moderate acne?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Benzoyl peroxide plus topical retinoid / Benzoyl peroxide, retinoid and topical antibiotic together / Benzoyl peroxide plus topical antibiotic / Azelaic acid or clascoterone when others irritate
- *It depends on:* blackheads or inflamed spots, pregnancy or plans, eczema or sensitive skin, dark marks after spots, chest or back involved, cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: acne
- *Documents:* [Guidelines of care for the management of acne vulgaris](https://doi.org/10.1016/j.jaad.2023.12.017) (2024)
- <sub>`dermat-072`, checked by an AI acting as a specialist</sub>

**Which treatment for bad acne in pregnancy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Azelaic acid or benzoyl peroxide cream / Add topical clindamycin / Short course of a pregnancy-safe oral antibiotic / Steroid injection of single nodules
- *It depends on:* trimester, nodules or scarring, isotretinoin or retinoid exposure this pregnancy, drug allergy, past creams, breastfeeding plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: acne
- <sub>`dermat-073`, checked by an AI acting as a specialist</sub>

**Which step when the isotretinoin pickup window has closed?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* repeat the test and reopen the window / reconfirm and dispense if rules allow / pause and restart at the next visit
- *It depends on:* pregnancy potential, date of last pregnancy test, window missed for the first or a later month, days without drug, contraception reliable, insurance delay
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: isotretinoin safety program
- *Documents:* [iPLEDGE Risk Evaluation and Mitigation Strategy (REMS)](https://www.fda.gov/drugs/postmarket-drug-safety-information-patients-and-providers/ipledge-risk-evaluation-and-mitigation-strategy-rems) (2026)
- <sub>`dermat-298`, draft</sub>

**Accept a home pregnancy test for the next month of isotretinoin?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Home test with a photo of the result / Laboratory or clinic test each month / Clinic test now and hold the drug if pregnancy is possible
- *It depends on:* before or during treatment, contraception used, late period or missed pills, trust in reported results, access to a laboratory, late prescription pickup
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: iPLEDGE isotretinoin safety program
- *Documents:* [iPLEDGE Risk Evaluation and Mitigation Strategy (REMS)](https://www.fda.gov/drugs/postmarket-drug-safety-information-patients-and-providers/ipledge-risk-evaluation-and-mitigation-strategy-rems) (2026)
- <sub>`dermat-074`, checked by an AI acting as a specialist</sub>

**Check potassium regularly in a woman taking spironolactone for acne?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No routine test in healthy young women / Test at the start and after dose changes / Test regularly throughout
- *It depends on:* age, kidney disease, heart failure, blood pressure drugs or potassium supplements, dose change, vomiting or diarrhea
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: acne; FDA: spironolactone label
- *Documents:* [Guidelines of care for the management of acne vulgaris](https://doi.org/10.1016/j.jaad.2023.12.017) (2024)
- <sub>`dermat-075`, checked by an AI acting as a specialist</sub>

**Stop isotretinoin when mood worsens during treatment?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and arrange same-day mental health assessment / Pause and review within days / Continue with mental health care and closer visits
- *It depends on:* suicidal thoughts, past depression or psychosis, timing against dose, sleep and school or work change, other stressors, acne severity
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: isotretinoin label; AAD: acne
- *Documents:* [Guidelines of care for the management of acne vulgaris](https://doi.org/10.1016/j.jaad.2023.12.017) (2024)
- <sub>`dermat-076`, checked by an AI acting as a specialist</sub>

**Stop the oral antibiotic for acne after a few months?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and keep topical treatment / Extend briefly with a stop date / Change to isotretinoin or hormonal treatment
- *It depends on:* months of use, response so far, topical treatment in place, scarring, pregnancy plans, side effects
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: acne
- *Documents:* [Guidelines of care for the management of acne vulgaris](https://doi.org/10.1016/j.jaad.2023.12.017) (2024)
- <sub>`dermat-002`, checked by an AI acting as a specialist</sub>

**Which blood tests, and how often, for a patient taking isotretinoin?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Lipids and liver tests at baseline and once at peak dose / Lipids and liver tests every month / Add blood count or muscle enzyme only for symptoms
- *It depends on:* baseline triglycerides, liver disease or alcohol use, diabetes or obesity, dose reached, muscle pain with heavy exercise, earlier abnormal result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: acne; FDA: isotretinoin label
- *Documents:* [Guidelines of care for the management of acne vulgaris](https://doi.org/10.1016/j.jaad.2023.12.017) (2024)
- <sub>`dermat-077`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Actinic keratosis</b> (4)</summary>

**Biopsy a rough scaly lower lip or treat the whole lip first?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Biopsy the worst area first / Cream to the whole lip / Photodynamic or laser treatment / Shave away the lip surface with the sample sent
- *It depends on:* sore or lump, weeks not healing, blurred lip edge, smoking, immune suppression, earlier lip treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: cutaneous squamous cell carcinoma
- <sub>`dermat-079`, checked by an AI acting as a specialist</sub>

**Leave actinic keratoses untreated in a frail older person?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Leave and return if a spot grows, bleeds or hurts / Treat only thick or sore spots / Treat the whole area
- *It depends on:* life expectancy, past squamous skin cancer, thick or sore spots, lip or ear site, immune suppression, distress from treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: actinic keratosis
- <sub>`dermat-261`, draft</sub>

**Treat the whole sun-damaged area, or freeze only the visible actinic keratoses?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Freeze single spots / Field cream / Photodynamic therapy / Freeze thick spots, then treat the whole area
- *It depends on:* number of spots, body site, thick or tender spots, prior squamous cancer, immune suppression, downtime accepted
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: actinic keratosis
- *Documents:* [Guidelines of care for the management of actinic keratosis](https://doi.org/10.1016/j.jaad.2021.02.082) (2021); [Canadian Expert Consensus Recommendations on the Use of Photodynamic Therapy in Actinic…](https://doi.org/10.1007/s13555-026-01949-x) (2026)
- <sub>`dermat-003`, checked by an AI acting as a specialist</sub>

**Which cream or light treatment for many actinic keratoses in one area?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fluorouracil with or without calcipotriene / Imiquimod / Tirbanibulin / Photodynamic therapy by lamp or daylight
- *It depends on:* face or scalp or arm site, thickness, days of redness accepted, able to follow a schedule, immune suppression, cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: actinic keratosis; FDA: tirbanibulin label
- *Documents:* [Guidelines of care for the management of actinic keratosis](https://doi.org/10.1016/j.jaad.2021.02.082) (2021); [Canadian Expert Consensus Recommendations on the Use of Photodynamic Therapy in Actinic…](https://doi.org/10.1007/s13555-026-01949-x) (2026)
- <sub>`dermat-080`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Atopic dermatitis</b> (16)</summary>

**Start daily moisturizer from birth in a baby at high risk of eczema?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Daily moisturizer from the first weeks / Moisturizer only if skin is dry / Usual bathing and early review if a rash appears
- *It depends on:* parent or sibling with eczema, dry skin, preterm birth, skin infection, food allergy in the family, cost and effort
- *AI:* ■ acts. Today: early research
- *Guidance to check:* AAP: atopic dermatitis
- <sub>`dermat-264`, draft</sub>

**Start antivirals at once for painful punched-out sores spreading over eczema?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start antiviral and send swab / Admit for intravenous antiviral plus eye review / Antiviral plus staph antibiotic when both are likely / Swab and recheck within hours
- *It depends on:* clustered uniform erosions, fever, sores near the eye, infant age, immune suppression, poor feeding
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: herpes simplex virus infection; AAAAI/ACAAI: atopic dermatitis
- <sub>`dermat-004`, checked by an AI acting as a specialist</sub>

**Which tests before changing drugs when an adult's presumed eczema fails good treatment?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Patch testing / Skin biopsy, with repeat if unclear / Blood tests for lymphoma or immune disease / Check adherence and change drug
- *It depends on:* age at first rash, childhood eczema or asthma, spread to sun-protected skin, new exposures or drugs, enlarged lymph nodes, scabies contacts
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: diagnostic testing in refractory atopic dermatitis
- *Documents:* [Guidelines for diagnostic testing in adults with presumed atopic dermatitis refractory to…](https://doi.org/10.1016/j.jaad.2026.07.039) (2026)
- <sub>`dermat-081`, checked by an AI acting as a specialist</sub>

**Is burning red skin after stopping a steroid cream withdrawal, or eczema coming back?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Stay off steroids with support and steroid-free drug / Restart a steroid and lower it slowly / Patch test for contact allergy / Start a systemic eczema drug
- *It depends on:* strength and months of steroid use, face or genital site, burning more than itch, sharp-edged redness, new products, original diagnosis
- *AI:* ● recommends. Today: early research
- *Guidance to check:* National Eczema Association: topical steroid withdrawal
- <sub>`dermat-082`, checked by an AI acting as a specialist</sub>

**Choose an oral JAK inhibitor over an injected biologic for severe adult eczema?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Injected biologic / Oral JAK inhibitor / Light therapy / Methotrexate or cyclosporine
- *It depends on:* age over 65, heart disease or stroke, clot history, smoking, past cancer, response to earlier systemic drug or biologic
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: atopic dermatitis; FDA: JAK inhibitor boxed warnings
- *Documents:* [Focused update: Guidelines of care for the management of atopic dermatitis in adults](https://doi.org/10.1016/j.jaad.2025.05.1386) (2025); [Guidelines of care for the management of atopic dermatitis in adults with phototherapy and…](https://doi.org/10.1016/j.jaad.2023.08.102) (2024)
- *Also faced in:* [Allergy and immunology](allergy-and-immunology.md)
- <sub>`dermat-006`, checked by an AI acting as a specialist</sub>

**Give antibiotics for weeping, crusted eczema?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stronger skin treatment without antibiotics / Add dilute bleach baths / Swab and give oral antibiotic / Admit for antibiotics by vein
- *It depends on:* fever or spreading redness, pus or yellow crust, painful punched-out sores, resistant staph history, body area, response to steroid cream
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: atopic dermatitis in children; AAAAI/ACAAI: atopic dermatitis
- *Documents:* [Guidelines of care for the management of atopic dermatitis in pediatric patients](https://doi.org/10.1016/j.jaad.2026.02.113) (2026); [Atopic dermatitis (eczema) guidelines: 2023 American Academy of Allergy, Asthma and…](https://doi.org/10.1016/j.anai.2023.11.009) (2024)
- <sub>`dermat-083`, checked by an AI acting as a specialist</sub>

**Start systemic treatment for a child whose eczema stays bad on creams?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Optimize creams and wet wraps / Start biologic / Oral JAK inhibitor from age 12 / Light therapy or methotrexate
- *It depends on:* age, sleep loss and school days missed, adherence to creams, body area and skin infections, asthma or eosinophilic disease, clot or heart risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: atopic dermatitis in children; AAAAI/ACAAI: atopic dermatitis
- *Documents:* [Guidelines of care for the management of atopic dermatitis in pediatric patients](https://doi.org/10.1016/j.jaad.2026.02.113) (2026)
- *Also faced in:* [Pediatrics and newborn care](pediatrics-and-newborn-care.md)
- <sub>`dermat-005`, checked by an AI acting as a specialist</sub>

**Which first treatment for eczema in a baby under two?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Moisturizer plus mild steroid cream / Calcineurin inhibitor or crisaborole for the face / Stronger steroid for a short burst on the body / Refer for food allergy or immune problem
- *It depends on:* face or body, severity and sleep loss, skin infection, growth, reaction to a food within hours, amount of cream used
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: atopic dermatitis in children
- *Documents:* [Guidelines of care for the management of atopic dermatitis in pediatric patients](https://doi.org/10.1016/j.jaad.2026.02.113) (2026)
- <sub>`dermat-084`, checked by an AI acting as a specialist</sub>

**Which rescue for a severe eczema flare that keeps the patient awake?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Wet wraps over steroid cream at home / Short hospital stay for skin care / Fast oral JAK inhibitor or cyclosporine / Brief oral steroid only as a bridge
- *It depends on:* infection or herpes excluded, body area, age, creams actually used, kidney function and blood pressure, long-term plan
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: atopic dermatitis; AAAAI/ACAAI: atopic dermatitis
- *Documents:* [Guidelines of care for the management of atopic dermatitis in pediatric patients](https://doi.org/10.1016/j.jaad.2026.02.113) (2026); [Guidelines of care for the management of atopic dermatitis in adults with phototherapy and…](https://doi.org/10.1016/j.jaad.2023.08.102) (2024); [Guidelines of care for the management of atopic dermatitis in adults with topical therapies](https://doi.org/10.1016/j.jaad.2022.12.029) (2023)
- <sub>`dermat-085`, checked by an AI acting as a specialist</sub>

**Which steroid-free cream when eczema returns each time the steroid cream stops?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Calcineurin inhibitor / Roflumilast, crisaborole or difamilast / Tapinarof / Ruxolitinib
- *It depends on:* age, face or skin fold sites, body area, stinging with past creams, infection or cancer history, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: atopic dermatitis; AAD: atopic dermatitis in children
- *Documents:* [Guidelines of care for the management of atopic dermatitis in pediatric patients](https://doi.org/10.1016/j.jaad.2026.02.113) (2026); [Focused update: Guidelines of care for the management of atopic dermatitis in adults](https://doi.org/10.1016/j.jaad.2025.05.1386) (2025); [Guidelines of care for the management of atopic dermatitis in adults with topical therapies](https://doi.org/10.1016/j.jaad.2022.12.029) (2023)
- <sub>`dermat-086`, checked by an AI acting as a specialist</sub>

**Which treatment for severe eczema during pregnancy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid cream plus narrowband light / Continue or start dupilumab / Cyclosporine with close checks / Short oral steroid course
- *It depends on:* trimester, drug in use at conception, body area, infection, blood pressure, effect on sleep and mood
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAD: atopic dermatitis; FDA: dupilumab label
- <sub>`dermat-087`, checked by an AI acting as a specialist</sub>

**Which amount of cream or ointment to prescribe until the next visit?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* small tube / enough for the measured area / large jar for moisturizer with a small tube of steroid
- *It depends on:* body area affected, age and size, times applied daily, weeks to the next visit, strength, past supply running out early
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: atopic dermatitis
- <sub>`dermat-299`, draft</sub>

**Add wet wraps or dilute bleach baths to creams for an eczema flare?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* wet wraps for a short set time / dilute bleach baths / creams and moisturizer only
- *It depends on:* weeping or repeated infection, skin splits that sting, age, steroid strength under the wrap, caregiver time, water and bath access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: atopic dermatitis
- *Documents:* [Guidelines of care for the management of atopic dermatitis in adults with topical therapies](https://doi.org/10.1016/j.jaad.2022.12.029) (2023)
- <sub>`dermat-300`, draft</sub>

**Continue the eczema biologic when red, sore eyes develop?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue with lubricating or allergy drops / Eye doctor visit with anti-inflammatory drops / Change to a drug with less eye trouble / Same-day eye care
- *It depends on:* vision change or light sensitivity, eye pain, past eye allergy, days of symptoms, contact lenses, skin response
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: dupilumab label; FDA: tralokinumab label
- <sub>`dermat-088`, checked by an AI acting as a specialist</sub>

**Hold an oral JAK inhibitor in an eczema patient for shingles or abnormal blood tests?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Hold and restart after recovery / Continue with treatment and repeat tests / Lower the dose / Stop for good and change to a biologic
- *It depends on:* extent of shingles, blood counts, liver enzymes, cholesterol, new clot or chest symptoms, pregnancy test
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: upadacitinib label; FDA: abrocitinib label
- <sub>`dermat-089`, checked by an AI acting as a specialist</sub>

**Which change when eczema is still active after about 16 weeks on a biologic?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue longer with better skin care / Switch biologic / Change to an oral JAK inhibitor / Recheck the diagnosis
- *It depends on:* doses missed, itch or rash as main problem, eye side effects, infection or contact allergy, heart and clot risk, first diagnosis certain
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: atopic dermatitis; FDA: nemolizumab label
- *Documents:* [Focused update: Guidelines of care for the management of atopic dermatitis in adults](https://doi.org/10.1016/j.jaad.2025.05.1386) (2025); [Guidelines of care for the management of atopic dermatitis in adults with phototherapy and…](https://doi.org/10.1016/j.jaad.2023.08.102) (2024)
- <sub>`dermat-090`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Autoimmune blistering disease</b> (11)</summary>

**Stop vancomycin when a hospital patient breaks out in tense blisters?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop, substitute and biopsy / Biopsy first while continuing under close watch / Stop and treat as Stevens-Johnson syndrome until proven otherwise
- *It depends on:* days since first dose, mouth or eye sores, skin detachment, infection being treated, other antibiotic choices, biopsy with immunofluorescence
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`dermat-091`, checked by an AI acting as a specialist</sub>

**Search for a hidden lymphoma when pemphigus-like mouth sores resist treatment?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT of chest, abdomen and pelvis plus special antibody tests / Repeat biopsy with immunofluorescence / Change pemphigus treatment and watch
- *It depends on:* severe lip and mouth sores, mixed rash types, breathlessness, weight loss or lymph nodes, antibody pattern, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`dermat-092`, checked by an AI acting as a specialist</sub>

**Test for pemphigoid in an older person with months of itch but no blisters?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Biopsy for immunofluorescence plus blood antibodies / Blood antibodies alone / Treat itch and recheck
- *It depends on:* age over 70, hives-like patches, dementia or stroke, new diabetes drug, eosinophil count, failed scabies treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`dermat-007`, checked by an AI acting as a specialist</sub>

**Accept a negative immunofluorescence biopsy when pemphigoid still looks likely?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat the biopsy beside a fresh lesion / Add blood antibody tests / Treat as pemphigoid while repeating tests / Look for another diagnosis
- *It depends on:* biopsy site and transport fluid, blood antibody result, routine biopsy findings, steroid use before biopsy, age, blisters or itch alone
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`dermat-270`, draft</sub>

**Start dapsone for dermatitis herpetiformis, or rely on a gluten-free diet?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Gluten-free diet plus dapsone / Gluten-free diet alone / Another sulfa drug or strong steroid cream with the diet
- *It depends on:* itch severity, G6PD level, blood count, heart or lung disease, celiac blood tests, ability to follow the diet
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: celiac disease; FDA: dapsone label
- <sub>`dermat-093`, checked by an AI acting as a specialist</sub>

**Start rituximab as first treatment for pemphigus vulgaris?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Rituximab plus steroid taper / Mycophenolate or azathioprine plus steroid / Steroid alone at first
- *It depends on:* mouth and skin area involved, hepatitis B status, active infection, vaccines due, pregnancy plans, steroid risks
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: rituximab label; International Bullous Diseases Consensus Group: pemphigus
- *Documents:* [Diagnosis and management of pemphigus: Recommendations of an international panel of experts](https://doi.org/10.1016/j.jaad.2018.02.021) (2020)
- <sub>`dermat-009`, checked by an AI acting as a specialist</sub>

**Start strong immune treatment early when pemphigoid scars the eyes, throat or genitals?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Urgent eye and throat exam plus rituximab-based treatment / Dapsone for mild mouth disease / Strong steroid gel with close watch / Add cyclophosphamide or immune globulin for fast vision loss
- *It depends on:* eye redness or lid scarring, hoarseness or trouble swallowing, speed of change, antibody type, cancer history, G6PD level
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: conjunctivitis
- <sub>`dermat-094`, checked by an AI acting as a specialist</sub>

**Which first treatment for bullous pemphigoid in a frail older person?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Strong steroid cream over whole body / Dupilumab with short steroid taper / Doxycycline / Oral steroid
- *It depends on:* body area blistered, diabetes, infection risk, who can apply cream, kidney function, use of a gliptin
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: dupilumab label
- *Documents:* [Transformative advances this year and beyond](https://www.dermatologytimes.com/view/transformative-advances-this-year-and-beyond) (2025)
- <sub>`dermat-008`, checked by an AI acting as a specialist</sub>

**Repeat rituximab for pemphigus on a schedule, or only when blisters return?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Scheduled maintenance infusions / Infuse again at relapse / Stop all treatment and watch
- *It depends on:* months since last course, pemphigus antibody level, early relapse signs, immunoglobulin level and infections, vaccines, steroid dose now
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: rituximab label
- *Documents:* [Diagnosis and management of pemphigus: Recommendations of an international panel of experts](https://doi.org/10.1016/j.jaad.2018.02.021) (2020)
- <sub>`dermat-095`, checked by an AI acting as a specialist</sub>

**Stop a gliptin when a person with diabetes develops pemphigoid?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and replace at once / Confirm by biopsy, then stop / Continue only if no safe replacement exists
- *It depends on:* biopsy and antibody results, months on the drug, blister severity, A1c, kidney function, other diabetes drug choices
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: sitagliptin label; FDA: linagliptin label
- <sub>`dermat-096`, checked by an AI acting as a specialist</sub>

**Which drug to add when bullous pemphigoid flares each time the steroid is lowered?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Dupilumab / Doxycycline / Methotrexate or mycophenolate / Rituximab or omalizumab
- *It depends on:* frailty, infections, diabetes, kidney and liver function, eosinophil or IgE level, dementia and help at home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: dupilumab label
- *Documents:* [Transformative advances this year and beyond](https://www.dermatologytimes.com/view/transformative-advances-this-year-and-beyond) (2025)
- <sub>`dermat-097`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Birthmarks and genetic skin disease</b> (6)</summary>

**Scan the spine and pelvis of a baby with a large hemangioma over the lower back or buttocks?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Ultrasound of spine and pelvis first / Spine and pelvis MRI / Ultrasound now, MRI later / No imaging for a small lesion off the midline
- *It depends on:* crosses the midline, size and segment pattern, skin dimple or tuft, age in weeks, leg movement or bowel and bladder signs, genital or anal changes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: infantile hemangiomas
- *Documents:* [Clinical Practice Guideline for the Management of Infantile Hemangiomas](https://doi.org/10.1542/peds.2018-3475) (2019)
- <sub>`dermat-098`, checked by an AI acting as a specialist</sub>

**Order a brain and spine MRI for a baby born with a giant mole?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI early while the baby can sleep through it / MRI only if signs appear / Neurology review and ultrasound first
- *It depends on:* expected adult size, number of small satellite moles, seizures or poor feeding, head size growth, age in months, need for sedation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* US pediatric dermatology expert group: congenital melanocytic nevi
- *Documents:* [Care of Congenital Melanocytic Nevi in Newborns and Infants: Review and Management…](https://doi.org/10.1542/peds.2021-051536) (2021)
- <sub>`dermat-244`, checked by an AI acting as a specialist</sub>

**Order gene tests for a toddler with six or more light brown spots and no other signs?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Test for neurofibromatosis and Legius genes now / Yearly skin, eye and growth checks / Refer to genetics to decide / Examine both parents first
- *It depends on:* number and size of spots, armpit or groin freckles, parent affected, eye exam, development, lumps or bowed leg
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: neurofibromatosis type 1 health supervision; ACMG: neurofibromatosis type 1
- *Documents:* [Revised diagnostic criteria for neurofibromatosis type 1 and Legius syndrome: an international…](https://doi.org/10.1038/s41436-021-01170-5) (2021)
- <sub>`dermat-099`, checked by an AI acting as a specialist</sub>

**Scan the brain of a well newborn with a port-wine birthmark on the forehead?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Eye doctor and neurologist without a scan / Early contrast MRI in selected babies / Scan at once if seizure or weakness appears
- *It depends on:* forehead or eyelid involved, one or both sides, seizures or weakness, eye pressure, anesthesia risk, family wish to know
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* US expert panel: Sturge-Weber syndrome
- *Documents:* [Consensus Statement for the Management and Treatment of Sturge-Weber Syndrome: Neurology,…](https://doi.org/10.1016/j.pediatrneurol.2021.04.013) (2021)
- <sub>`dermat-100`, checked by an AI acting as a specialist</sub>

**Start laser for a facial port-wine birthmark in infancy or wait?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Laser in infancy while awake / Laser under general anesthesia / Wait until the child can choose / No laser
- *It depends on:* age, size and site, eyelid involved, awake or anesthesia, skin tone, brain or eye disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* US expert panel: port-wine birthmarks in Sturge-Weber syndrome
- *Documents:* [Consensus Statement for the Management and Treatment of Port-Wine Birthmarks in Sturge-Weber…](https://doi.org/10.1001/jamadermatol.2020.4226) (2021)
- <sub>`dermat-101`, checked by an AI acting as a specialist</sub>

**Start retinoid tablets for a child with severe inherited scaling skin?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Moisturizers and bathing only / Retinoid cream on limited areas / Retinoid tablets with regular checks / Clinical trial
- *It depends on:* gene type, painful cracks or tight skin, overheating, bone growth, blood fats and liver tests, pregnancy potential
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Pediatric Dermatology Research Alliance: retinoids in ichthyosis
- *Documents:* [Consensus recommendations for the use of retinoids in ichthyosis and other disorders of…](https://doi.org/10.1111/pde.14408) (2021)
- <sub>`dermat-273`, draft</sub>

</details>

<details>
<summary><b>Cancer drug rash</b> (2)</summary>

**Start an antibiotic pill before an EGFR-blocking cancer drug causes its acne-like rash?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Doxycycline or minocycline with skin care from day one / Skin care and steroid cream alone / Wait and treat when rash appears
- *It depends on:* drug and expected rash rate, sun exposure, past antibiotic reactions, pregnancy, other drug interactions, wish to avoid visible rash
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Oncology Nursing Society: cancer treatment skin toxicity; NCCN: non-small cell lung cancer
- <sub>`dermat-102`, checked by an AI acting as a specialist</sub>

**Hold or lower a cancer drug when palms and soles turn red and painful?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue with urea cream, steroid cream and padding / Hold until better, then same dose / Hold, then lower the dose / Change drug
- *It depends on:* drug and dose, trouble walking or gripping, blisters or peeling, fever or infection, cure or control as aim, past dose cuts
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Oncology Nursing Society: cancer treatment skin toxicity; FDA: capecitabine label
- <sub>`dermat-276`, draft</sub>

</details>

<details>
<summary><b>Cellulitis and mimics</b> (2)</summary>

**Is a red swollen lower leg cellulitis, or a noninfectious mimic?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Start antibiotics / Elevate and compress without antibiotics / Dermatology review within a day / Leg vein ultrasound
- *It depends on:* one leg or both, age, white cell count, heart rate, fever, vein disease or swelling history
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* IDSA: skin and soft tissue infections
- *Documents:* [Practice guidelines for the diagnosis and management of skin and soft tissue infections: 2014…](https://doi.org/10.1093/cid/ciu444) (2014)
- <sub>`dermat-010`, checked by an AI acting as a specialist</sub>

**Stop antibiotics started for two red, scaly, swollen lower legs?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and start steroid cream plus compression once blood flow is safe / Finish a short course while treating swelling / Dermatology review before stopping
- *It depends on:* both legs, fever, white cell count, vein disease, itch or scale, response so far
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: Choosing Wisely redness of both lower legs; IDSA: skin and soft tissue infections
- <sub>`dermat-103`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Checkpoint inhibitor rash</b> (4)</summary>

**Which drug for psoriasis or pemphigoid set off by immunotherapy, so cancer treatment can go on?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Strong steroid cream with or without light / Apremilast or acitretin for psoriasis / Interleukin-23 blocker for psoriasis / Dupilumab or rituximab for pemphigoid
- *It depends on:* rash type on biopsy, body area, joint pain, cancer response and choices left, infection risk, bowel inflammation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: immune-related adverse events; NCCN: immunotherapy-related toxicities
- *Documents:* [Management of Immune-Related Adverse Events in Patients Treated With Immune Checkpoint…](https://doi.org/10.1200/jco.21.01440) (2021)
- <sub>`dermat-104`, checked by an AI acting as a specialist</sub>

**Which drug when itch or eczema from cancer immunotherapy persists on steroid cream?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Dupilumab / Omalizumab / Gabapentin or another itch drug / Short oral steroid course
- *It depends on:* itch score and sleep loss, eosinophil or IgE level, blisters or antibodies found, cancer response, kidney function, infection risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: immune-related adverse events; NCCN: immunotherapy-related toxicities
- *Documents:* [Management of Immune-Related Adverse Events in Patients Treated With Immune Checkpoint…](https://doi.org/10.1200/jco.21.01440) (2021)
- <sub>`dermat-105`, checked by an AI acting as a specialist</sub>

**Hold cancer immunotherapy when a widespread rash appears?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue with topical steroid / Hold and give oral steroid / Hold, admit and exclude Stevens-Johnson syndrome / Stop for good
- *It depends on:* body area involved, blisters or mouth sores, itch and sleep loss, cancer response, other new drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: immune-related adverse events; NCCN: immunotherapy-related toxicities
- *Documents:* [Management of Immune-Related Adverse Events in Patients Treated With Immune Checkpoint…](https://doi.org/10.1200/jco.21.01440) (2021)
- <sub>`dermat-011`, checked by an AI acting as a specialist</sub>

**Restart cancer immunotherapy after a severe rash has settled?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Restart the same drug with close checks / Restart one drug only after a combination / Stop for good
- *It depends on:* rash type, skin detachment or mouth sores, organ damage, steroid dose now, cancer response, other cancer treatments left
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: immune-related adverse events
- *Documents:* [Management of Immune-Related Adverse Events in Patients Treated With Immune Checkpoint…](https://doi.org/10.1200/jco.21.01440) (2021)
- <sub>`dermat-106`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Chronic itch and prurigo</b> (5)</summary>

**How far to test when itch lasts over six weeks and there is no rash?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Blood count, liver, kidney, sugar and thyroid tests / Add chest imaging and cancer checks led by symptoms / Skin biopsy for hidden pemphigoid / Treat first and retest if it lasts
- *It depends on:* age, weight loss or night sweats, new drugs, jaundice or known kidney disease, HIV or hepatitis risk, night or household itch
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Chronic Pruritus in Dermatological Practice: Recommendations from the SIDeMaST Skin Allergy…](https://doi.org/10.5826/dpc.16s2a7925) (2026)
- <sub>`dermat-107`, checked by an AI acting as a specialist</sub>

**Scan the neck for stubborn itch on the outer arms, or treat it as nerve itch?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Capsaicin or gabapentin without imaging / Neck MRI / Refer to neurology
- *It depends on:* relief from ice packs, sun exposure, neck pain, arm weakness or numbness, one or both sides, past neck injury
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`dermat-108`, checked by an AI acting as a specialist</sub>

**Start dupilumab or nemolizumab for prurigo nodularis, or treat with creams and light first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Steroid under wrap or injection plus light therapy / Dupilumab / Nemolizumab / Methotrexate or a nerve pain drug
- *It depends on:* number of nodules, itch and sleep scores, asthma or eczema, eye disease, kidney or liver cause found, treatments tried
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: dupilumab label; FDA: nemolizumab label
- *Documents:* [Practical approaches for diagnosis and management of prurigo nodularis: United States expert…](https://doi.org/10.1016/j.jaad.2020.07.025) (2021); [Swiss Practice Recommendations for Chronic Prurigo Including Prurigo Nodularis](https://doi.org/10.1111/ijd.70533) (2026)
- <sub>`dermat-109`, checked by an AI acting as a specialist</sub>

**Stop a suspect medicine first when an older person develops lasting itch?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Trial off the likeliest drug / Moisturizer and steroid cream first / Scrape or treat for scabies / Test for pemphigoid
- *It depends on:* start dates of each drug, opioid or blood pressure drug use, skin dryness, scabies in the home, burrows or hives-like patches, falls risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Chronic Pruritus in Dermatological Practice: Recommendations from the SIDeMaST Skin Allergy…](https://doi.org/10.5826/dpc.16s2a7925) (2026)
- <sub>`dermat-110`, checked by an AI acting as a specialist</sub>

**Which medicine for severe chronic itch when creams fail and no cause is found?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Gabapentin or pregabalin / Mirtazapine or another antidepressant / Dupilumab off label / Narrowband light therapy
- *It depends on:* kidney function, daytime sleepiness and falls risk, depression or poor sleep, opioid use, eosinophil count, light therapy access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Chronic Pruritus in Dermatological Practice: Recommendations from the SIDeMaST Skin Allergy…](https://doi.org/10.5826/dpc.16s2a7925) (2026)
- <sub>`dermat-111`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Common body rashes</b> (6)</summary>

**How far to test a person with new tender red shin lumps?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Throat test and chest X-ray / Add tuberculosis and regional fungus tests / Add bowel inflammation test / Biopsy if atypical or beyond six weeks
- *It depends on:* sore throat, cough or hilar nodes, diarrhea, new pill or drug, pregnancy, tuberculosis exposure or region with valley fever
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`dermat-112`, checked by an AI acting as a specialist</sub>

**Which tests for fragile blisters on the backs of sun-exposed hands?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Porphyrin tests plus iron, hepatitis C and HIV / Add biopsy for immunofluorescence / Stop a suspect drug and recheck / Lupus antibodies
- *It depends on:* alcohol or estrogen use, liver disease, excess facial hair, dialysis, new drugs, pain without blisters
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: porphyria
- <sub>`dermat-113`, checked by an AI acting as a specialist</sub>

**Stop creams and tablets first, or biopsy the rash today while on treatment?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* biopsy today / pause creams and biopsy at a set date / treat and biopsy only if it returns
- *It depends on:* strong steroid use in recent days, severity, rash likely to fade before the next visit, diagnosis that would change treatment, safe to pause, travel distance
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: skin biopsy
- <sub>`dermat-284`, draft</sub>

**Which spot to biopsy first when a rash has several ages and types of lesion?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* newest untouched lesion / edge of an older lesion / two sites for different tests
- *It depends on:* age of each lesion, scratching or crust, blister edge or nearby normal skin, site healing and scar risk, test planned, diagnoses in mind
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: skin biopsy
- <sub>`dermat-285`, draft</sub>

**Send a second skin sample for antibody staining or culture with this biopsy?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* standard sample only / add a sample for antibody staining / add a sterile sample for culture
- *It depends on:* blisters or erosions, purple spots, fever or immune suppression, ulcer or lump, right transport fluid on hand, chance to rebiopsy later
- *AI:* ■ acts. Today: early research
- *Guidance to check:* College of American Pathologists: specimen handling
- <sub>`dermat-286`, draft</sub>

**Give acyclovir or extra pregnancy checks for pityriasis rosea in early pregnancy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Syphilis test and symptom relief / Obstetric follow-up without drugs / Offer acyclovir after discussion
- *It depends on:* weeks pregnant, body area, fever or mouth sores, palms and soles involved, syphilis test, past pregnancy loss
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`dermat-114`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Contact dermatitis</b> (1)</summary>

**Which next treatment for hand eczema that a strong steroid cream has not cleared?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Delgocitinib cream / Hand light therapy / Oral retinoid or methotrexate / Biologic when atopic eczema is present
- *It depends on:* wet work, patch test results, fungus or psoriasis excluded, cracked or blistering type, pregnancy potential, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: delgocitinib cream label
- *Documents:* [FDA approves Anzupgo for teens with chronic hand eczema](https://www.healio.com/news/dermatology/20261214/fda-approves-anzupgo-for-teens-with-chronic-hand-eczema) (2026)
- <sub>`dermat-115`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cosmetic skin procedures</b> (2)</summary>

**Go ahead with laser treatment today on tanned skin or after a new drug?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* go ahead at planned settings / test spot first / postpone until the tan fades
- *It depends on:* recent sun or self-tanner, skin type, light-sensitizing drug, cold sore history, past scar or dark marks, device and settings
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Society for Laser Medicine and Surgery: laser safety
- <sub>`dermat-308`, draft</sub>

**Bring in tonight a patient who phones with pain or skin color change after filler?**

- *When:* Hand over and follow up · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* come in now for treatment / call an ambulance for sight or speech change / immediate photo or video check while staying on the line
- *It depends on:* white, blue or mottled skin, pain out of proportion, any change in sight, hours since injection, site injected, photo sent
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* American Society for Dermatologic Surgery: injectable filler complications
- <sub>`dermat-309`, draft</sub>

</details>

<details>
<summary><b>Cutaneous lupus</b> (4)</summary>

**How far to test for systemic lupus when a skin biopsy shows cutaneous lupus?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Antibodies with blood count and urine test / Add complement and kidney tests / Refer to rheumatology
- *It depends on:* rash subtype, joint pain, mouth ulcers, urine protein, blood counts, trigger drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR (rheumatology): systemic lupus erythematosus
- <sub>`dermat-061`, checked by an AI acting as a specialist</sub>

**Which next drug when cutaneous lupus stays active on hydroxychloroquine?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Check drug level, then add quinacrine / Methotrexate or mycophenolate / Anifrolumab or belimumab / Thalidomide-type drug or clinical trial
- *It depends on:* smoking, scarring discoid lesions, area and activity score, drug level or adherence, systemic disease, pregnancy potential
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR (rheumatology): systemic lupus erythematosus; FDA: anifrolumab label
- *Documents:* [2025 American College of Rheumatology (ACR) Guideline for the Treatment of Systemic Lupus…](https://doi.org/10.1002/art.43452) (2026)
- <sub>`dermat-062`, checked by an AI acting as a specialist</sub>

**Lower the hydroxychloroquine dose to protect the eyes when skin lupus is quiet?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Keep the dose within the weight limit / Lower slowly and watch the skin / Measure a blood level first / Change drug if the eye doctor confirms damage
- *It depends on:* dose for body weight, years of use, kidney function, tamoxifen use, latest eye test, past flares on a lower dose, blood drug level
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR/AAD/RDS/AAO: hydroxychloroquine and retinal toxicity
- *Documents:* [American College of Rheumatology, American Academy of Dermatology, Rheumatologic Dermatology…](https://doi.org/10.1002/art.41683) (2021)
- <sub>`dermat-116`, checked by an AI acting as a specialist</sub>

**Stop a suspect medicine when ring-shaped or scaly lupus rash appears in later life?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop or replace the drug and treat the skin / Continue the drug and start hydroxychloroquine / Test for systemic lupus before changing drugs
- *It depends on:* start dates of heartburn, blood pressure or fungal drugs, antibody pattern, organ symptoms, need for the drug, months since onset
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: omeprazole label; FDA: terbinafine label
- <sub>`dermat-117`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Dermatomyositis skin disease</b> (1)</summary>

**Which treatment for dermatomyositis that is active in the skin but not the muscles?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Sun protection plus hydroxychloroquine / Methotrexate or mycophenolate / Immune globulin by vein / Brepocitinib
- *It depends on:* itch and scalp involvement, skin ulcers or breathlessness, antibody type, cancer screening done, clot and heart risk, pregnancy potential
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: brepocitinib label; FDA: immune globulin label
- *Documents:* [FDA Approves First Oral Drug Indicated to Treat Dermatomyositis in Adults](https://www.fda.gov/news-events/press-announcements/fda-approves-first-oral-drug-indicated-treat-dermatomyositis-adults) (2026)
- <sub>`dermat-118`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Epidermolysis bullosa</b> (3)</summary>

**Transfer a newborn whose skin peels with handling, or keep and get remote advice?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transfer to a specialist center / Stay with remote expert advice and send gene test / Infection tests and antiviral or antibiotics while arranging transfer
- *It depends on:* area of raw skin, feeding and mouth sores, noisy breathing, fever or mother's herpes, tape and line needs, family history
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* International EB panel: neonatal epidermolysis bullosa
- *Documents:* [Neonatal epidermolysis bullosa: a clinical practice guideline](https://doi.org/10.1093/bjd/ljae006) (2024)
- <sub>`dermat-119`, checked by an AI acting as a specialist</sub>

**Biopsy a wound that has changed in a teenager with recessive dystrophic disease?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Biopsy several sites now / Photograph and recheck within weeks / Remove the whole area if anesthesia is planned
- *It depends on:* weeks unhealed, raised or very painful edge, past skin cancer, gene-treated site, anesthesia and airway risk, palliative goals
- *AI:* ● recommends. Today: early research
- *Guidance to check:* DEBRA International: squamous cell carcinoma in epidermolysis bullosa
- <sub>`dermat-120`, checked by an AI acting as a specialist</sub>

**Choose gene gel or gene-corrected skin sheets for dystrophic epidermolysis bullosa wounds?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Topical gene gel / Gene-corrected skin sheets / Birch bark gel / Dressings only
- *It depends on:* genetic subtype, wound size and age, skin cancer in wound, anesthesia risk, travel and home care ability
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: beremagene geperpavec label; FDA: prademagene zamikeracel label
- <sub>`dermat-014`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Erythema multiforme</b> (1)</summary>

**Give daily antiviral pills for erythema multiforme that keeps coming back?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Daily antiviral for months / Treat each attack with steroid cream or rinse / Change to another immune or anti-inflammatory drug when antivirals fail
- *It depends on:* attacks per year, cold sores before attacks, mouth or eye sores, kidney function, recent cough or new drug, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`dermat-271`, draft</sub>

</details>

<details>
<summary><b>Excess sweating and hair</b> (2)</summary>

**Which hormone tests for a woman with excess facial hair?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Testosterone first / Add adrenal and thyroid or prolactin tests / Urgent hormone tests plus ovary and adrenal imaging / No tests if mild with regular periods
- *It depends on:* speed of onset, deep voice or enlarged clitoris, irregular periods, hair score, drugs taken, age or menopause
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: hirsutism
- <sub>`dermat-121`, checked by an AI acting as a specialist</sub>

**Which next treatment when strong antiperspirant fails for armpit sweating?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Topical anticholinergic / Botulinum toxin injections / Oral glycopyrrolate or oxybutynin / Microwave treatment
- *It depends on:* age, glaucoma or trouble passing urine, sweating elsewhere, muscle disease, new drug or weight loss, cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* International Hyperhidrosis Society: armpit sweating; FDA: sofpironium label
- <sub>`dermat-122`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Fever with purple rash</b> (1)</summary>

**Give antibiotics before any tests to a patient with fever and a nonblanching purple rash?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotics now with blood cultures / Blood tests first under close watch / Treat for tick-borne infection as well
- *It depends on:* blood pressure, speed of spread, neck stiffness, tick exposure or region and season, age, vaccine history, platelet count if known
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: meningococcal disease; CDC: Rocky Mountain spotted fever
- *Documents:* [Diagnosis and Management of Tickborne Rickettsial Diseases: Rocky Mountain Spotted Fever and…](https://doi.org/10.15585/mmwr.rr6502a1) (2016)
- <sub>`dermat-015`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Filler injection injury</b> (1)</summary>

**Inject hyaluronidase now when skin turns white or mottled after a filler?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hyaluronidase now and repeat until color returns / Hyaluronidase plus emergency eye or stroke transfer / Emergency transfer when the filler cannot be dissolved
- *It depends on:* minutes since injection, filler type, severe pain, slow skin refill, vision change, weakness or speech trouble
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASDS: injectable filler adverse events; FDA: dermal fillers
- <sub>`dermat-266`, draft</sub>

</details>

<details>
<summary><b>Hair loss</b> (10)</summary>

**Treat scarring scalp hair loss the same day, before the biopsy result returns?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Biopsy and start anti-inflammatory treatment today / Biopsy and wait for the result / Swab and scrape for infection first, then biopsy
- *It depends on:* lost follicle openings, redness and scale around hairs, pustules or crusts, speed of loss, burning or tenderness, tight styles or chemicals
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`dermat-123`, checked by an AI acting as a specialist</sub>

**Biopsy the scalp in a woman with thinning hair before treating pattern hair loss?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Treat and photograph / Scalp biopsy / Blood tests first
- *It depends on:* loss of follicle openings, scalp pain or scale, pattern, speed of loss, hair care practices, iron and thyroid tests
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`dermat-017`, checked by an AI acting as a specialist</sub>

**Offer an oral JAK inhibitor for severe patchy hair loss to an adult with heart or clot risks?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid injections or contact immunotherapy / Another systemic drug such as dupilumab with eczema or low-dose oral minoxidil if the heart allows / JAK inhibitor only after specialist review finds the risks acceptable, with a review date / Wig and support without a drug
- *It depends on:* age over 65 and smoking, past heart attack or stroke, past clot or estrogen use, past cancer, serious infection or tuberculosis, eczema or other atopy, percent scalp loss and distress
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: JAK inhibitor boxed warnings; US expert panel: severe alopecia areata
- <sub>`dermat-259`, draft</sub>

**Give an oral JAK inhibitor off label to a child under 12 with near-total hair loss?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Topical steroid or contact immunotherapy / Off-label oral JAK inhibitor / Clinical trial / Wig, school support and no drug
- *It depends on:* age and weight, months of loss, distress or bullying, vaccines complete, growth and infections, family view of unknown risks
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: ritlecitinib label
- <sub>`dermat-124`, checked by an AI acting as a specialist</sub>

**Prescribe low-dose oral minoxidil to someone with heart disease or on blood pressure drugs?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Topical minoxidil instead / Oral minoxidil with blood pressure checks / Ask the heart specialist first / Avoid minoxidil
- *It depends on:* heart failure or pericardial disease, resting blood pressure, kidney disease, leg swelling, pregnancy plans, topical minoxidil tried
- *AI:* ● recommends. Today: early research
- *Guidance to check:* US expert group: minoxidil for hair loss; FDA: minoxidil tablet label
- *Documents:* [Low-Dose Oral Minoxidil Initiation for Patients With Hair Loss: An International Modified…](https://doi.org/10.1001/jamadermatol.2024.4593) (2025); [Summation and recommendations for the safe and effective use of topical and oral minoxidil](https://doi.org/10.1016/j.jaad.2025.04.016) (2025)
- <sub>`dermat-125`, checked by an AI acting as a specialist</sub>

**Start an oral JAK inhibitor for severe patchy hair loss in a teenager?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Oral JAK inhibitor / Steroid injections or creams / Contact immunotherapy / Wait and support
- *It depends on:* percent scalp loss, episode length, eyebrow loss, distress, infection and vaccine status, clot risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: baricitinib label; FDA: ritlecitinib label
- *Documents:* [FDA approval of Olumiant (baricitinib) for patients 12 and older with severe alopecia areata](https://investor.lilly.com/node/54961) (2026)
- <sub>`dermat-018`, checked by an AI acting as a specialist</sub>

**Which treatment for central scalp scarring hair loss in a Black woman?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Strong steroid cream or injections / Add an oral tetracycline-type drug / Add minoxidil once inflammation settles / Hydroxychloroquine or other systemic drug
- *It depends on:* itch or tenderness now, extent and years, biopsy result, pregnancy potential, braids or relaxers, diabetes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* US expert panel: central centrifugal cicatricial alopecia
- *Documents:* [Treatment for central centrifugal cicatricial alopecia-Delphi consensus recommendations](https://doi.org/10.1016/j.jaad.2023.12.073) (2024)
- <sub>`dermat-126`, checked by an AI acting as a specialist</sub>

**Keep taking finasteride for hair loss after low mood or sexual problems appear?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop and assess suicide risk / Stop and use minoxidil or a transplant / Continue with mood checks and a review date
- *It depends on:* suicidal thoughts, past depression, timing against start, partner pregnancy plans, prostate cancer screening, distress about hair
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: finasteride label
- <sub>`dermat-127`, checked by an AI acting as a specialist</sub>

**Lower or stop the JAK inhibitor once patchy hair loss has regrown?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Continue full dose / Lower the dose slowly / Stop and watch / Stop and use local treatment
- *It depends on:* months of full regrowth, length of first episode, past relapse, pregnancy plans, infection or clot event, patient fear of losing hair again
- *AI:* ● recommends. Today: early research
- *Guidance to check:* US expert panel: severe alopecia areata; FDA: JAK inhibitor boxed warnings
- *Documents:* [Delphi Consensus Statement on Treatment of Severe Alopecia Areata in US Adults](https://doi.org/10.1001/jamadermatol.2026.2336) (2026)
- <sub>`dermat-128`, checked by an AI acting as a specialist</sub>

**What next when severe patchy hair loss has not regrown after six months on a JAK inhibitor?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue at the highest labeled dose / Add oral minoxidil or steroid injections / Switch to another JAK inhibitor / Dupilumab if eczema is present
- *It depends on:* percent scalp loss now, length of current episode, missed doses, current dose, eczema, clot and heart risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* US expert panel: severe alopecia areata; FDA: baricitinib label
- *Documents:* [Delphi Consensus Statement on Treatment of Severe Alopecia Areata in US Adults](https://doi.org/10.1001/jamadermatol.2026.2336) (2026)
- <sub>`dermat-129`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hidradenitis suppurativa</b> (8)</summary>

**Biopsy a growing or painful area in long-standing buttock or perineal hidradenitis?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Deep biopsies from several sites now / MRI plus biopsy under anesthesia / Treat as a flare and biopsy if not better in two weeks
- *It depends on:* years of disease, new mass or ulcer, bleeding or foul drainage, smoking, HPV or immune suppression, biologic in use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD/HS Foundation: hidradenitis suppurativa
- <sub>`dermat-130`, checked by an AI acting as a specialist</sub>

**Lance, inject or leave a painful hidradenitis lump at an urgent visit?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid injection / Lance for pain relief with early dermatology follow-up / Deroof the lesion / Pain relief and warm compresses only
- *It depends on:* tense and ready to burst or firm, fever or spreading redness, single or many, past returns at the site, diabetes, pain level
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD/HS Foundation: hidradenitis suppurativa
- *Documents:* [Joint American Academy of Dermatology-Hidradenitis Suppurativa Foundation guidelines of care…](https://doi.org/10.1016/j.jaad.2026.08.125) (2026)
- <sub>`dermat-131`, checked by an AI acting as a specialist</sub>

**Operate on a draining hidradenitis tunnel, and how widely?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Deroof in the office / Wide excision with the biologic continued / Control inflammation first / No surgery
- *It depends on:* tunnel number and extent, body site, active inflammation, current biologic, smoking, wound care support
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAD/HS Foundation: hidradenitis suppurativa
- *Documents:* [Joint American Academy of Dermatology-Hidradenitis Suppurativa Foundation guidelines of care…](https://doi.org/10.1016/j.jaad.2026.08.125) (2026)
- <sub>`dermat-020`, checked by an AI acting as a specialist</sub>

**Start a biologic for a teenager whose hidradenitis is already scarring?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Biologic now / One limited antibiotic course first / Hormonal or metabolic treatment first / Local surgery plus creams
- *It depends on:* age and weight, tunnels, months of antibiotics, early puberty or obesity, inflammatory bowel disease, vaccines due
- *AI:* ● recommends. Today: early research
- *Guidance to check:* North American expert panel: hidradenitis suppurativa in special populations; FDA: adalimumab label
- *Documents:* [North American clinical practice guidelines for the medical management of hidradenitis…](https://doi.org/10.1016/j.jaad.2024.11.071) (2025)
- <sub>`dermat-132`, checked by an AI acting as a specialist</sub>

**Start a biologic for hidradenitis now, or try another antibiotic course first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start biologic / Short antibiotic course as a bridge to a biologic / Another antibiotic course alone / Spironolactone or other hormonal treatment
- *It depends on:* abscess and nodule count, tunnels and scars, flares per month, antibiotics tried, inflammatory bowel disease, heart failure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD/HS Foundation: hidradenitis suppurativa
- *Documents:* [Joint American Academy of Dermatology-Hidradenitis Suppurativa Foundation guidelines of care…](https://doi.org/10.1016/j.jaad.2026.08.125) (2026)
- <sub>`dermat-019`, checked by an AI acting as a specialist</sub>

**Which biologic first for moderate to severe hidradenitis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Adalimumab / Secukinumab / Bimekizumab / Infliximab
- *It depends on:* inflammatory bowel disease, heart failure or nerve demyelination, hepatitis B and tuberculosis tests, draining tunnels, psoriasis or arthritis, weight
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD/HS Foundation: hidradenitis suppurativa; FDA: bimekizumab label
- *Documents:* [Joint American Academy of Dermatology-Hidradenitis Suppurativa Foundation guidelines of care…](https://doi.org/10.1016/j.jaad.2026.08.125) (2026)
- <sub>`dermat-133`, checked by an AI acting as a specialist</sub>

**Continue a biologic for hidradenitis through pregnancy?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue throughout / Stop in the third trimester / Switch to certolizumab / Stop and use creams, safe antibiotics or minor surgery
- *It depends on:* drug and placental transfer, trimester, flares off treatment, infection risk, infant live vaccine plans, breastfeeding
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* North American expert panel: hidradenitis suppurativa in special populations
- *Documents:* [North American clinical practice guidelines for the medical management of hidradenitis…](https://doi.org/10.1016/j.jaad.2024.11.071) (2025)
- <sub>`dermat-134`, checked by an AI acting as a specialist</sub>

**What next when hidradenitis stays active on the first biologic?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Raise the dose or shorten the interval / Switch to another biologic class / Off-label oral JAK inhibitor or clinical trial / Keep the biologic and operate on tunnels
- *It depends on:* months on treatment, first loss or no response, drug level or antibodies, tunnels that need surgery, clot and heart risk, bowel disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD/HS Foundation: hidradenitis suppurativa
- *Documents:* [Joint American Academy of Dermatology-Hidradenitis Suppurativa Foundation guidelines of care…](https://doi.org/10.1016/j.jaad.2026.08.125) (2026)
- <sub>`dermat-135`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Infantile hemangioma</b> (3)</summary>

**Send a baby with a hemangioma to a specialist within days, or recheck in clinic?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Specialist visit within days / Specialist photo review first / Recheck in clinic within weeks / Reassure
- *It depends on:* age in weeks, near eye or nose or lip or diaper area, size, fast growth, open sore, number of lesions
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAP: infantile hemangiomas
- *Documents:* [The Infantile Hemangioma Referral Score: A Validated Tool for Physicians](https://doi.org/10.1542/peds.2019-1628) (2020); [Clinical Practice Guideline for the Management of Infantile Hemangiomas](https://doi.org/10.1542/peds.2018-3475) (2019)
- <sub>`dermat-265`, draft</sub>

**Start a baby's propranolol in hospital or in the clinic?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* clinic start with checks after the first doses / short hospital stay / home start with a teaching plan for a low-risk baby
- *It depends on:* age corrected for early birth, weight, heart or breathing problem, low blood sugar risk, home support, airway or large facial lesion
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: infantile hemangiomas
- *Documents:* [Clinical Practice Guideline for the Management of Infantile Hemangiomas](https://doi.org/10.1542/peds.2018-3475) (2019)
- <sub>`dermat-306`, draft</sub>

**Skip today's propranolol when a baby with a hemangioma is ill or feeding poorly?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* give with a feed / skip until feeding well / skip and come in now
- *It depends on:* feeds taken, vomiting, wheeze, hours since last feed, drowsy or cold baby, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: infantile hemangiomas
- *Documents:* [Clinical Practice Guideline for the Management of Infantile Hemangiomas](https://doi.org/10.1542/peds.2018-3475) (2019)
- <sub>`dermat-307`, draft</sub>

</details>

<details>
<summary><b>Itch or rash in pregnancy</b> (1)</summary>

**Measure bile acids or take a skin biopsy for severe itch in late pregnancy?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Bile acids plus liver tests / Biopsy for immunofluorescence / Both when blisters or navel rash are present / Treat symptoms and repeat bile acids if itch lasts
- *It depends on:* weeks pregnant, palm and sole itch, visible rash or blisters, navel involved, past affected pregnancy, liver tests
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SMFM: intrahepatic cholestasis of pregnancy
- *Documents:* [Society for Maternal-Fetal Medicine Consult Series #53: Intrahepatic cholestasis of pregnancy:…](https://doi.org/10.1016/j.ajog.2020.11.002) (2021); [Guideline No. 452: Diagnosis and Management of Intrahepatic Cholestasis of Pregnancy](https://doi.org/10.1016/j.jogc.2024.102618) (2024)
- <sub>`dermat-021`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Leg skin changes</b> (2)</summary>

**Biopsy a hard, tender, tapered lower leg that looks like fat-layer scarring from vein disease?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No biopsy, compress and scan the veins / Deep narrow biopsy at the edge / Treat as cellulitis only if fever or fast spread
- *It depends on:* vein scan result, arterial flow, one or both legs, fever or spreading nodules, response to compression, poor healing risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`dermat-136`, checked by an AI acting as a specialist</sub>

**Start a blood thinner for painful livedoid ankle ulcers?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Direct oral anticoagulant / Injected heparin / Aspirin or pentoxifylline / Immune globulin after failure
- *It depends on:* biopsy result, inherited or antiphospholipid clotting tests, bleeding risk, kidney function, pregnancy, severe pain
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Long-Term Efficacy of Guideline-Followed Treatment in Patients with Livedoid Vasculopathy: A…](https://doi.org/10.1177/21621918251395013) (2026)
- <sub>`dermat-137`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Leg ulcer</b> (3)</summary>

**Biopsy a leg ulcer that has not shrunk after several weeks of good care?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Biopsy edge and base now / Continue four more weeks and measure / Refer to dermatology or wound clinic for biopsy
- *It depends on:* weeks of compression, rolled or raised edge, unusual site or pain, past skin cancer or radiation, purple undermined edge, arterial flow
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SVS/AVF: venous leg ulcers; WOCN: venous leg ulcers
- <sub>`dermat-138`, checked by an AI acting as a specialist</sub>

**Apply strong compression to a leg ulcer before arterial blood flow is checked?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Measure ankle or toe pressure then compress / Light compression while awaiting the test / Vascular referral before any compression
- *It depends on:* ankle pressure ratio, foot pulses, diabetes, heart failure, ulcer site, rest pain
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SVS/AVF: venous leg ulcers; WOCN: venous leg ulcers
- <sub>`dermat-022`, checked by an AI acting as a specialist</sub>

**Give antibiotics for a weeping leg ulcer with a positive swab?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No antibiotic, clean and compress / Antiseptic dressing for a short time / Oral antibiotic after a deep tissue culture / Hospital if spreading or unwell
- *It depends on:* spreading redness or fever, new pain or smell, swab or tissue sample, diabetes, bone exposed, days of worsening
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SVS/AVF: venous leg ulcers; IDSA: skin and soft tissue infections
- <sub>`dermat-139`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Lichen planus and lichen sclerosus</b> (4)</summary>

**Biopsy a thick, sore or ulcerated patch in an adult woman's vulvar lichen sclerosus?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Biopsy now / Strongest steroid ointment for a few weeks, then biopsy if it stays / Refer to a vulvar specialist clinic
- *It depends on:* weeks unhealed, thick white or raised area, response to correct steroid use, age, past vulvar precancer, bleeding or lump
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: vulvar skin disorders
- *Documents:* [Diagnosis and Management of Vulvar Skin Disorders: ACOG Practice Bulletin, Number 224](https://doi.org/10.1097/aog.0000000000003944) (2020)
- <sub>`dermat-140`, checked by an AI acting as a specialist</sub>

**Circumcise a man with foreskin lichen sclerosus, or continue strong steroid cream?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Strongest steroid cream for longer / Calcineurin inhibitor cream / Circumcision with tissue sent to pathology / Biopsy first
- *It depends on:* months of correct cream use, tight foreskin, urine stream, sore or lump suspicious for cancer, sexual pain, patient wish
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`dermat-141`, checked by an AI acting as a specialist</sub>

**Which treatment for widespread, nail-damaging or scalp lichen planus?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Strong steroid cream or injection / Narrowband light therapy / Short oral or muscle steroid course / Acitretin, methotrexate or a JAK inhibitor
- *It depends on:* scarring of nail or scalp, body area, mouth or genital disease, suspect drug, liver disease, pregnancy potential
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`dermat-142`, checked by an AI acting as a specialist</sub>

**Keep a child on steroid cream for genital lichen sclerosus once symptoms settle?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Regular low-frequency steroid cream / Change to calcineurin inhibitor cream / Stop and treat flares only
- *It depends on:* skin color and scarring now, itch or constipation, past relapse, how the cream is applied, puberty stage, concern about abuse
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NASPAG: lichen sclerosus
- <sub>`dermat-143`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Light therapy</b> (4)</summary>

**Lower, hold or restart the light dose after missed sessions or a burn?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Repeat the last dose / Lower the dose / Hold until redness clears / Start again from the first dose
- *It depends on:* days since last session, redness and pain, last dose given, skin type, new light-sensitizing drug, lamp type
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD/NPF: psoriasis phototherapy
- <sub>`dermat-274`, draft</sub>

**Prescribe a home light unit for psoriasis, or clinic visits?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home unit with guided dosing / Clinic sessions / Start in clinic, then move home
- *It depends on:* distance and work hours, able to follow a schedule, past skin cancer, light-sensitizing drugs, body area, insurance cover
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD/NPF: psoriasis phototherapy
- *Documents:* [Home- vs Office-Based Narrowband UV-B Phototherapy for Patients With Psoriasis: The LITE…](https://doi.org/10.1001/jamadermatol.2024.3897) (2024)
- <sub>`dermat-275`, draft</sub>

**Which starting light dose: by skin type or by a test patch?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* start by skin type / do a test patch first / start at the lowest step because of a drug
- *It depends on:* skin type and past burns, light-sensitizing drugs, disease treated, staff and machine available, body site, past light treatment record
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD/NPF: psoriasis phototherapy
- <sub>`dermat-304`, draft</sub>

**End this course of light therapy, or keep going?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop now / taper to fewer sessions / continue with a review date / switch treatment
- *It depends on:* percent clear, sessions so far, plateau over recent weeks, burns or new itch, lifetime total, travel burden
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD/NPF: psoriasis phototherapy
- <sub>`dermat-305`, draft</sub>

</details>

<details>
<summary><b>Melanoma</b> (19)</summary>

**Offer inherited gene testing to a person with melanoma in the family?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Refer for genetic counseling and a gene panel / Test the affected relative first / Skin exams without gene testing
- *It depends on:* number of relatives with melanoma, pancreatic cancer in family, own number of melanomas, age at first melanoma, kidney or eye or mesothelioma tumors, affected relative alive
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: melanoma; NCCN: cutaneous melanoma
- *Documents:* [Guidelines of care for the management of primary cutaneous melanoma](https://doi.org/10.1016/j.jaad.2018.08.055) (2019)
- <sub>`dermat-144`, checked by an AI acting as a specialist</sub>

**Which biopsy method for a large flat facial lesion that may be melanoma?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Full removal with narrow margin / Broad deep shave / Partial biopsy of the most worrying areas
- *It depends on:* lesion size, body site, darkest or thickest area, cosmetic impact, suspected invasion
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: melanoma; NCCN: cutaneous melanoma
- *Documents:* [Guidelines of care for the management of primary cutaneous melanoma](https://doi.org/10.1016/j.jaad.2018.08.055) (2019)
- <sub>`dermat-023`, checked by an AI acting as a specialist</sub>

**Get an expert second read on an ambiguous mole biopsy before treating it?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Expert skin pathology review / Expert review plus gene tests / Remove the rest, then review again / Treat on current report
- *It depends on:* pathologist's certainty, patient age, partial or full sample, special stain and gene test results, clinical photo mismatch
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: melanoma; NCCN: cutaneous melanoma
- *Documents:* [Guidelines of care for the management of primary cutaneous melanoma](https://doi.org/10.1016/j.jaad.2018.08.055) (2019); [Evaluation and Surgical Management of Pediatric Cutaneous Melanoma and Atypical Spitz and…](https://doi.org/10.1200/jco.24.01154) (2025)
- <sub>`dermat-024`, checked by an AI acting as a specialist</sub>

**Do a sentinel node biopsy for melanoma in a frail older person?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Sentinel node biopsy with the wide excision / Wide excision plus node ultrasound follow-up / Wide excision and exams only
- *It depends on:* Breslow depth and ulceration, life expectancy, fitness for drug treatment if positive, anesthesia risk, swollen nodes on exam or ultrasound, patient wishes
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASCO/SSO: sentinel lymph node biopsy in melanoma; NCCN: cutaneous melanoma
- *Documents:* [Sentinel Lymph Node Biopsy and Management of Regional Lymph Nodes in Melanoma: American…](https://doi.org/10.1245/s10434-017-6267-7) (2018); [Expert Recommendations for the Diagnosis, Management and Follow-Up of Atypical Melanocytic…](https://doi.org/10.5826/dpc.16s2a8293) (2026)
- <sub>`dermat-145`, checked by an AI acting as a specialist</sub>

**Order a gene expression risk test on a newly removed early melanoma?**

- *When:* Risk and prognosis · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Skip the test and use stage / Order before deciding on sentinel node biopsy / Order after to help set follow-up
- *It depends on:* Breslow depth and ulceration, sentinel node plan or result, stage, patient age, would the result change care, cost to patient
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: melanoma; NCCN: cutaneous melanoma
- *Documents:* [Guidelines of care for the management of primary cutaneous melanoma](https://doi.org/10.1016/j.jaad.2018.08.055) (2019); [Expert Consensus on the Use of Prognostic Gene Expression Profiling Tests for the Management…](https://doi.org/10.1007/s13555-022-00709-x) (2022)
- <sub>`dermat-146`, checked by an AI acting as a specialist</sub>

**Is relapse risk high enough for drugs after surgery when the sentinel node deposit is tiny?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Node ultrasound and exams without drugs / Anti-PD-1 for one year / BRAF-targeted pills if the tumor has the change
- *It depends on:* deposit size, Breslow depth and ulceration, number of positive nodes, BRAF status, autoimmune disease, view of lasting side effects
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: systemic therapy for melanoma; NCCN: cutaneous melanoma
- *Documents:* [Systemic Therapy for Melanoma: ASCO Guideline Update](https://doi.org/10.1200/jco.23.01136) (2023)
- <sub>`dermat-263`, draft</sub>

**Amputate the digit or save it for melanoma under the nail?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove the whole nail unit and graft / Partial amputation of the digit / Repeat biopsy or expert review first
- *It depends on:* Breslow depth, bone invasion, which finger or toe, pigment on surrounding skin, hand use at work, biopsy sample quality
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: cutaneous melanoma
- *Documents:* [Experience-based recommendations for the diagnosis and management of early-stage nail unit…](https://doi.org/10.1111/jdv.70790) (2026)
- <sub>`dermat-147`, checked by an AI acting as a specialist</sub>

**Cut out lentigo maligna or use cream or radiation in a frail older person?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Staged or Mohs excision / Imiquimod cream / Radiation / Watch with photos and exams
- *It depends on:* invasion found on biopsy, sample size taken, lesion size and face site, life expectancy, able to use cream and attend visits, patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAD: melanoma; NCCN: cutaneous melanoma
- *Documents:* [Guidelines of care for the management of primary cutaneous melanoma](https://doi.org/10.1016/j.jaad.2018.08.055) (2019)
- <sub>`dermat-148`, checked by an AI acting as a specialist</sub>

**Do sentinel node biopsy for melanoma during pregnancy or wait until after birth?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Wide excision and node biopsy now / Excision now and node biopsy after birth / Excision now with node ultrasound only
- *It depends on:* weeks pregnant, Breslow depth and ulceration, local or general anesthesia, tracer without blue dye available, node ultrasound result, patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAD: melanoma; NCCN: cutaneous melanoma
- *Documents:* [Expert Recommendations for the Diagnosis, Management and Follow-Up of Atypical Melanocytic…](https://doi.org/10.5826/dpc.16s2a8293) (2026)
- <sub>`dermat-149`, checked by an AI acting as a specialist</sub>

**Offer immunotherapy after surgery for a thick node-negative melanoma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Observation with imaging / Adjuvant anti-PD-1 for one year / Clinical trial
- *It depends on:* Breslow depth, ulceration, age, autoimmune disease, organ transplant, patient view of lasting side effects
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: cutaneous melanoma; ASCO: systemic therapy for melanoma
- *Documents:* [Systemic Therapy for Melanoma: ASCO Guideline Update](https://doi.org/10.1200/jco.23.01136) (2023)
- <sub>`dermat-027`, checked by an AI acting as a specialist</sub>

**Operate again after a biopsy shows an atypical Spitz tumor in a child?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No more surgery if fully removed / Re-excise with a small margin / Expert review and gene tests first / Treat as melanoma
- *It depends on:* biopsy edges clear or not, melanoma favored or not, gene fusion results, child's age, lesion size and site, expert agreement
- *AI:* ● recommends. Today: early research
- *Guidance to check:* COG: pediatric melanocytic tumors
- *Documents:* [Evaluation and Surgical Management of Pediatric Cutaneous Melanoma and Atypical Spitz and…](https://doi.org/10.1200/jco.24.01154) (2025)
- <sub>`dermat-150`, checked by an AI acting as a specialist</sub>

**Remove the remaining nodes or watch them after a positive sentinel node in melanoma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Regular node ultrasound without more surgery / Regular node ultrasound plus drug treatment / Full node removal
- *It depends on:* size of deposit in node, number of positive nodes, spread outside node capsule, able to attend ultrasound visits, immune suppression, head and neck site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO/SSO: sentinel lymph node biopsy in melanoma; NCCN: cutaneous melanoma
- *Documents:* [Sentinel Lymph Node Biopsy and Management of Regional Lymph Nodes in Melanoma: American…](https://doi.org/10.1245/s10434-017-6267-7) (2018)
- <sub>`dermat-151`, checked by an AI acting as a specialist</sub>

**Take a standard margin, a narrower one, or use staged surgery for a primary melanoma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Standard-margin excision / Narrower margin to save function / Staged or Mohs surgery
- *It depends on:* Breslow depth, in situ or invasive, body site, ill-defined edges, function at risk, sentinel node plan
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: melanoma; NCCN: cutaneous melanoma
- *Documents:* [Guidelines of care for the management of primary cutaneous melanoma](https://doi.org/10.1016/j.jaad.2018.08.055) (2019)
- <sub>`dermat-025`, checked by an AI acting as a specialist</sub>

**Which first treatment for melanoma spots in the skin between the scar and the nodes?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Immunotherapy, then surgery if removable / Surgery alone for few spots / Inject talimogene virus into spots / Limb infusion with chemotherapy
- *It depends on:* number and size of spots, all removable or not, new spots per month, node or distant spread, past immunotherapy, organ transplant or autoimmune disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: systemic therapy for melanoma; NCCN: cutaneous melanoma
- *Documents:* [Systemic Therapy for Melanoma: ASCO Guideline Update](https://doi.org/10.1200/jco.23.01136) (2023)
- <sub>`dermat-152`, checked by an AI acting as a specialist</sub>

**Which treatment for advanced melanoma that has grown despite anti-PD-1 immunotherapy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ipilimumab-based combination / BRAF-targeted drugs / Cell therapy with lifileucel / Tumor-injected virus plus nivolumab
- *It depends on:* BRAF status, brain metastases, injectable tumors, performance status, speed of growth, prior immune side effects
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: cutaneous melanoma; FDA: vusolimogene oderparepvec label
- *Documents:* [Systemic Therapy for Melanoma: ASCO Guideline Update](https://doi.org/10.1200/jco.23.01136) (2023); [FDA grants accelerated approval to vusolimogene oderparepvec-wtpg in combination with…](https://www.ons.org/publications-research/voice/news-views/08-2026/fda-grants-accelerated-approval-vusolimogene-oderparepvec-wtpg-combination-nivolumab-melanoma) (2026)
- <sub>`dermat-063`, checked by an AI acting as a specialist</sub>

**Add circulating tumor DNA blood tests to scans after melanoma surgery?**

- *When:* Hand over and follow up · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Exams and scans alone / Add serial blood tests to scans / Test only within a trial
- *It depends on:* disease stage, known tumor mutation to track, on drug treatment or not, last scan result, what a positive test would change, patient anxiety
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: cutaneous melanoma
- <sub>`dermat-153`, checked by an AI acting as a specialist</sub>

**Advise delaying pregnancy after melanoma treatment?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* No delay for early disease / Wait through the highest relapse risk period / Wait until drugs have cleared and discuss egg freezing
- *It depends on:* stage, time since treatment ended, immunotherapy or targeted drug use, age and fertility, latest scan, patient wishes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAD: melanoma
- *Documents:* [Guidelines of care for the management of primary cutaneous melanoma](https://doi.org/10.1016/j.jaad.2018.08.055) (2019)
- <sub>`dermat-154`, checked by an AI acting as a specialist</sub>

**Move to yearly skin exams after an early melanoma, or keep them closer together?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Exam every three to six months / Yearly exam plus self-checks / Yearly exam plus total body photos
- *It depends on:* stage and Breslow depth, years since surgery, number of atypical moles, second melanoma, family history, skill at self-checks
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: cutaneous melanoma; AAD: melanoma
- *Documents:* [Guidelines of care for the management of primary cutaneous melanoma](https://doi.org/10.1016/j.jaad.2018.08.055) (2019)
- <sub>`dermat-155`, checked by an AI acting as a specialist</sub>

**Order routine scans after melanoma surgery when the patient has no symptoms?**

- *When:* Hand over and follow up · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Clinical exams only / Exams plus node ultrasound / Regular CT or PET plus brain MRI
- *It depends on:* disease stage, time since surgery, current drug treatment, node findings, kidney function, patient anxiety
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: cutaneous melanoma; AAD: melanoma
- *Documents:* [Guidelines of care for the management of primary cutaneous melanoma](https://doi.org/10.1016/j.jaad.2018.08.055) (2019)
- <sub>`dermat-028`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Melasma</b> (2)</summary>

**Add tranexamic acid tablets for melasma that resists creams?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Tranexamic acid tablets for a limited course / Stop the estrogen pill and strengthen sun protection / Chemical peel or microneedling / Laser as a last resort
- *It depends on:* clot or stroke history, estrogen pill or patch, smoking, pregnancy, kidney disease, migraine with aura
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Pigmentary Disorders Society: melasma; FDA: tranexamic acid label
- *Documents:* [Delphi consensus on melasma management by international experts and pigmentary disorders…](https://doi.org/10.1111/jdv.70066) (2026)
- <sub>`dermat-156`, checked by an AI acting as a specialist</sub>

**Continue hydroquinone for melasma beyond three months?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and maintain with azelaic acid or a retinoid / Use in cycles with breaks / Continue daily under supervision / Biopsy new darkening
- *It depends on:* response so far, months of use, new blue-gray darkening, skin tone, pregnancy, unsupervised products from abroad
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Pigmentary Disorders Society: melasma; FDA: hydroquinone combination cream label
- *Documents:* [Delphi consensus on melasma management by international experts and pigmentary disorders…](https://doi.org/10.1111/jdv.70066) (2026)
- <sub>`dermat-157`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Merkel cell carcinoma</b> (5)</summary>

**Do sentinel node biopsy and whole-body imaging before treating a new Merkel cell carcinoma?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Sentinel node biopsy plus PET-CT / Imaging only then radiation to nodes / Excision alone
- *It depends on:* tumor size, palpable nodes, head and neck site, immune suppression, polyomavirus antibody status, fitness for surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: Merkel cell carcinoma
- *Documents:* [Merkel Cell Carcinoma, Version 1.2018, NCCN Clinical Practice Guidelines in Oncology](https://doi.org/10.6004/jnccn.2018.0055) (2018)
- <sub>`dermat-064`, checked by an AI acting as a specialist</sub>

**Give a year of immunotherapy after surgery for Merkel cell carcinoma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surveillance after surgery and any radiation / Pembrolizumab after surgery and any radiation / Clinical trial
- *It depends on:* stage and node spread, radiation planned or not, organ transplant, autoimmune disease, age and fitness, patient view of side effects
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: Merkel cell carcinoma
- *Documents:* [EA6174/STAMP Clinical Trial Results Summary](https://ecog-acrin.org/wp-content/uploads/2026/01/EA6174_ClinTrialResultsSumm_EA-Web_v.12Dec2025.pdf) (2025)
- <sub>`dermat-158`, checked by an AI acting as a specialist</sub>

**Give radiation after excision of a Merkel cell carcinoma, and to which sites?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Radiation to tumor bed / Radiation to tumor bed and node basin / Radiation to node basin only / Observation
- *It depends on:* tumor size, margin status, lymphovascular invasion, sentinel node result, immune suppression, head and neck site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: Merkel cell carcinoma
- *Documents:* [Merkel Cell Carcinoma, Version 1.2018, NCCN Clinical Practice Guidelines in Oncology](https://doi.org/10.6004/jnccn.2018.0055) (2018)
- <sub>`dermat-065`, checked by an AI acting as a specialist</sub>

**Which first treatment for Merkel cell carcinoma that cannot be removed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Immunotherapy such as avelumab, pembrolizumab or retifanlimab / Radiation alone / Immunotherapy plus radiation / Chemotherapy if immunotherapy is unsafe
- *It depends on:* spread to nodes or organs, organ transplant or blood cancer, active autoimmune disease, painful or bleeding tumor, growth speed, fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: Merkel cell carcinoma; FDA: avelumab label
- *Documents:* [NCCN Guidelines® Insights: Merkel Cell Carcinoma, Version 1.2024](https://doi.org/10.6004/jnccn.2024.0002) (2024); [Merkel Cell Carcinoma, Version 1.2018, NCCN Clinical Practice Guidelines in Oncology](https://doi.org/10.6004/jnccn.2018.0055) (2018)
- <sub>`dermat-159`, checked by an AI acting as a specialist</sub>

**Follow Merkel cell carcinoma with blood tests as well as scans?**

- *When:* Hand over and follow up · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Virus antibody test every few months if positive at first / Circulating tumor DNA plus scans / Scans and exams alone
- *It depends on:* virus antibody level at diagnosis, stage, months since treatment, tumor DNA found at baseline, immune suppression, kidney function for contrast
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: Merkel cell carcinoma
- *Documents:* [Merkel Cell Carcinoma, Version 1.2018, NCCN Clinical Practice Guidelines in Oncology](https://doi.org/10.6004/jnccn.2018.0055) (2018)
- <sub>`dermat-160`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Morphea</b> (1)</summary>

**Start methotrexate for morphea that crosses a joint or marks a child's face or scalp?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Methotrexate with a steroid bridge / Light therapy / Strong steroid or calcipotriene cream alone / Watch inactive disease with photos
- *It depends on:* linear or plaque type, joint movement or limb length, face or scalp line, new or spreading lesions, age, eye or nerve symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CARRA: juvenile localized scleroderma
- <sub>`dermat-161`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Necrotizing soft tissue infection</b> (1)</summary>

**Call a surgeon tonight for skin infection with pain out of proportion?**

- *When:* Triage · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Antibiotics and surgical exploration now / Antibiotics, surgeon at bedside and urgent CT if stable / Antibiotics with marked edges and hourly recheck when signs are weak
- *It depends on:* pain beyond the redness, speed of spread, dusky skin or blisters, blood pressure and lactate, diabetes or immune suppression, crackling
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: skin and soft tissue infections
- *Documents:* [Practice guidelines for the diagnosis and management of skin and soft tissue infections: 2014…](https://doi.org/10.1093/cid/ciu444) (2014); [Necrotizing soft-tissue infections survival guide in adult patients: A position statement by…](https://doi.org/10.1097/ta.0000000000004833) (2026)
- <sub>`dermat-029`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>New skin referral</b> (3)</summary>

**Which slot does a new dermatology referral need: this week, within weeks, routine or advice only?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* urgent slot this week / visit within weeks / routine visit / written advice to the referrer
- *It depends on:* suspected melanoma or fast growth, fever or skin pain, photo quality, immune suppression, age under one year, effect on sleep or work
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: teledermatology; American Telemedicine Association: teledermatology practice
- <sub>`dermat-278`, draft</sub>

**Ask for better photos before answering a remote skin consult, or work with what came?**

- *When:* Triage · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* answer now / ask for set replacement views / book an in-person visit without delay
- *It depends on:* focus and lighting, close-up and wide views, scale or dermoscopy image, body site shown, history supplied, urgency suggested
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Telemedicine Association: teledermatology practice
- <sub>`dermat-279`, draft</sub>

**Who gets a canceled dermatology slot tomorrow?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* offer to the most urgent waiting patient / offer to a fitting surgery or biopsy patient / open it for same-day calls
- *It depends on:* suspected cancer, biopsy or surgery pending, flare severity, weeks waited, can come at short notice, visit length needed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`dermat-280`, draft</sub>

</details>

<details>
<summary><b>Newborn with blisters</b> (1)</summary>

**Start intravenous antivirals in a newborn with blisters before results return?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Full tests plus antiviral now / Swab and observe in hospital / Reassure benign newborn rash
- *It depends on:* age in days, clustered blisters, fever or low temperature, mother's herpes history, feeding and tone, liver tests
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: neonatal herpes simplex infection
- <sub>`dermat-030`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Numbing medicine</b> (1)</summary>

**Give more numbing medicine when several skin sites are treated in one visit?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* continue within the safe limit / dilute the solution / split the work over two visits
- *It depends on:* body weight, drug and epinephrine content, amount already injected, liver or heart disease, sites still to do, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: office-based local anesthesia
- <sub>`dermat-292`, draft</sub>

</details>

<details>
<summary><b>Prescription requests</b> (2)</summary>

**Is the record complete enough to meet the insurer's rules for a skin biologic?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* submit now / add missing scores or records first / ask for an exception / peer-to-peer call
- *It depends on:* diagnosis and body area recorded, past drugs with dates, photos or severity score, infection tests done, insurer's step list, sites such as hands or genitals
- *AI:* ■ acts. Today: early research
- *Guidance to check:* AAD: prior authorization
- <sub>`dermat-302`, draft</sub>

**Refill a strong steroid cream by message, or see the patient first?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* refill a limited supply / refill and book a visit / see first and offer a milder cream
- *It depends on:* months since last exam, body site, tubes used since then, skin thinning or spreading rash, child or pregnancy, diagnosis proven
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: topical corticosteroid safety
- <sub>`dermat-301`, draft</sub>

</details>

<details>
<summary><b>Psoriasis</b> (19)</summary>

**Refer a person with psoriasis and joint pain to rheumatology?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer to rheumatology / X-rays and blood tests first / Rescreen at next visit
- *It depends on:* morning stiffness, swollen joints or fingers, heel pain, nail changes, back pain, screening questionnaire score
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAD/NPF: psoriasis comorbidities; ACR (rheumatology)/NPF: psoriatic arthritis
- *Documents:* [Joint AAD-NPF guidelines of care for the management and treatment of psoriasis with awareness…](https://doi.org/10.1016/j.jaad.2018.11.058) (2019)
- <sub>`dermat-031`, checked by an AI acting as a specialist</sub>

**Check heart risk in the skin clinic for a person with moderate to severe psoriasis?**

- *When:* Risk and prognosis · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Measure in clinic and start treatment / Measure and send results to primary care / Ask primary care to do all of it / Refer to preventive cardiology
- *It depends on:* age, blood pressure, cholesterol, A1c or glucose, smoking, body area affected
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD/NPF: psoriasis comorbidities; ACC/AHA: primary prevention of cardiovascular disease
- *Documents:* [Joint AAD-NPF guidelines of care for the management and treatment of psoriasis with awareness…](https://doi.org/10.1016/j.jaad.2018.11.058) (2019); [Using Guidelines of Care to Lower Cardiovascular Risk in Patients with Psoriasis](https://doi.org/10.1016/j.det.2024.02.008) (2024)
- <sub>`dermat-162`, checked by an AI acting as a specialist</sub>

**Start a biologic for psoriasis when a blood test shows past hepatitis B?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start and repeat virus DNA and liver tests / Start with antiviral prevention / Liver specialist first / Use light therapy or acitretin instead
- *It depends on:* surface antigen, core antibody, virus DNA level, liver enzymes, planned drug class, other immune suppression
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: hepatitis B reactivation; AASLD: hepatitis B
- *Documents:* [AGA Clinical Practice Guideline on the Prevention and Treatment of Hepatitis B Virus…](https://doi.org/10.1053/j.gastro.2024.11.008) (2025)
- <sub>`dermat-163`, checked by an AI acting as a specialist</sub>

**Test for tuberculosis before or during an interleukin-17 or interleukin-23 blocker?**

- *When:* Risk and prognosis · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No routine test, only ask about risk / Baseline test only / Test at baseline and after new exposure / Chest X-ray and specialist review for a positive test
- *It depends on:* past tuberculosis or known exposure, country of birth or long travel, other immune suppression, earlier test results, drug class, insurer rule
- *AI:* ● recommends. Today: early research
- *Guidance to check:* National Psoriasis Foundation/International Psoriasis Council: tuberculosis testing; FDA: risankizumab label
- *Documents:* [Joint position statement from the National Psoriasis Foundation Medical Board and the…](https://doi.org/10.1016/j.jaad.2025.11.033) (2026)
- <sub>`dermat-033`, checked by an AI acting as a specialist</sub>

**Start a biologic for severe psoriasis in a person treated for cancer in recent years?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Light therapy, acitretin or apremilast first / Interleukin-17 or interleukin-23 blocker with oncologist agreement / Creams only until relapse risk falls
- *It depends on:* cancer type and stage, years since treatment ended, relapse risk, cancer drugs now, psoriasis severity and joint disease, oncologist's view
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAD/NPF: psoriasis biologics
- <sub>`dermat-258`, draft</sub>

**Move from creams to an injected biologic, an oral targeted drug or light therapy for psoriasis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stay on better creams / Light therapy / Injected biologic / Oral targeted drug or methotrexate
- *It depends on:* body area, scalp or palm or genital sites, joint disease, inflammatory bowel disease, infection risk, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD/NPF: psoriasis treatment; FDA: icotrokinra label
- *Documents:* [Joint AAD-NPF guidelines of care for the management and treatment of psoriasis with biologics](https://doi.org/10.1016/j.jaad.2018.11.057) (2019); [Icotyde (icotrokinra) Receives FDA Approval for Moderate-to-Severe Plaque Psoriasis](https://www.consultant360.com/fda-alerts/icotyde-icotrokinra-receives-fda-approval-moderate-severe-plaque-psoriasis) (2026)
- <sub>`dermat-032`, checked by an AI acting as a specialist</sub>

**Treat sudden drop-like psoriasis after a sore throat, or let it clear?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid or vitamin D cream while waiting / Narrowband light therapy / Antibiotic for proven strep plus skin treatment / Systemic drug if it lasts for months
- *It depends on:* recent strep test, body area, earlier plaque psoriasis, days since onset, light therapy access, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD/NPF: psoriasis phototherapy; AAD/NPF: psoriasis in children
- <sub>`dermat-164`, checked by an AI acting as a specialist</sub>

**Which class of biologic should come first for widespread plaque psoriasis?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Interleukin-23 blocker / Interleukin-17 blocker / TNF inhibitor / Interleukin-12 and 23 blocker
- *It depends on:* psoriatic arthritis, inflammatory bowel disease, heart failure or multiple sclerosis, repeated yeast infections, weight, dosing visits the patient can manage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD/NPF: psoriasis biologics
- *Documents:* [Joint AAD-NPF guidelines of care for the management and treatment of psoriasis with biologics](https://doi.org/10.1016/j.jaad.2018.11.057) (2019)
- <sub>`dermat-165`, checked by an AI acting as a specialist</sub>

**Which pill for psoriasis when the patient does not want injections?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Icotrokinra / Deucravacitinib / Apremilast / Methotrexate
- *It depends on:* psoriatic arthritis, pregnancy plans, liver disease or alcohol use, depression or weight loss, kidney function, past infections
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: icotrokinra label; FDA: deucravacitinib label
- *Documents:* [Icotyde (icotrokinra) Receives FDA Approval for Moderate-to-Severe Plaque Psoriasis](https://www.consultant360.com/fda-alerts/icotyde-icotrokinra-receives-fda-approval-moderate-severe-plaque-psoriasis) (2026)
- <sub>`dermat-166`, checked by an AI acting as a specialist</sub>

**Which treatment for psoriasis of the genitals or skin folds?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Mild steroid cream for a short course / Calcineurin inhibitor cream / Roflumilast or tapinarof cream / Oral targeted drug or biologic
- *It depends on:* pain or sexual distress, yeast infection excluded, earlier steroid use and skin thinning, psoriasis elsewhere, age, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD/NPF: psoriasis topical treatment; FDA: roflumilast cream label
- *Documents:* [Joint AAD-NPF Guidelines of care for the management and treatment of psoriasis with topical…](https://doi.org/10.1016/j.jaad.2020.07.087) (2021); [Considerations for Genital Psoriasis Care Across Age Groups: A Modified Delphi Consensus…](https://doi.org/10.1007/s40257-026-01035-0) (2026)
- <sub>`dermat-167`, checked by an AI acting as a specialist</sub>

**Which whole-body treatment for a child or teenager with widespread psoriasis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Narrowband light therapy / Methotrexate / Biologic approved for the child's age / Icotrokinra from age 12
- *It depends on:* age and weight, body area, joint pain, school distress, light clinic within reach, vaccines due
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD/NPF: psoriasis in children; FDA: icotrokinra label
- *Documents:* [Translating the 2019 AAD-NPF Guidelines of Care for the Management of Psoriasis in Pediatric…](https://doi.org/10.12788/cutis.0115) (2020); [Icotyde (icotrokinra) Receives FDA Approval for Moderate-to-Severe Plaque Psoriasis](https://www.consultant360.com/fda-alerts/icotyde-icotrokinra-receives-fda-approval-moderate-severe-plaque-psoriasis) (2026)
- <sub>`dermat-168`, checked by an AI acting as a specialist</sub>

**Stop, swap or keep the usual medicines that may be driving this psoriasis flare?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* keep the drug and treat the skin / ask the prescriber about a swap / stop the drug with the prescriber's agreement
- *It depends on:* new beta blocker, lithium or malaria drug, recent steroid tablets, timing of the flare, need for the drug, safe substitute, other triggers such as infection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD/NPF: psoriasis
- <sub>`dermat-303`, draft</sub>

**Hold the psoriasis drug before an operation?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue without a break / Time surgery for the end of a dose interval / Hold and restart once the wound heals
- *It depends on:* risk level of the surgery, drug class, last dose date, past wound infections, diabetes or smoking, severity off treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* National Psoriasis Foundation: perioperative management
- *Documents:* [Full Guidelines-From the Medical Board of the National Psoriasis Foundation: Perioperative…](https://doi.org/10.1016/j.jaad.2024.03.008) (2024)
- <sub>`dermat-169`, checked by an AI acting as a specialist</sub>

**Pause the psoriasis drug so that a vaccine can be given?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Vaccinate with no pause / Skip methotrexate briefly around the vaccine / Stop the biologic before and after a live vaccine / Decline the live vaccine
- *It depends on:* live or nonlive vaccine, drug and its half-life, outbreak or travel date, past flares off treatment, age, other immune suppression
- *AI:* ● recommends. Today: early research
- *Guidance to check:* National Psoriasis Foundation: vaccination; CDC: adult immunization
- *Documents:* [Vaccination recommendations for adults receiving biologics and oral therapies for psoriasis…](https://doi.org/10.1016/j.jaad.2023.12.070) (2024)
- <sub>`dermat-170`, checked by an AI acting as a specialist</sub>

**Continue a biologic through pregnancy in a woman with severe psoriasis?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue throughout / Stop in late pregnancy / Switch to certolizumab / Stop and use light therapy
- *It depends on:* drug and placental transfer, trimester, past flares off treatment, joint disease, infant live vaccine plans
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAD/NPF: psoriasis biologics; ACR (rheumatology): reproductive health in rheumatic diseases
- *Documents:* [Joint AAD-NPF guidelines of care for the management and treatment of psoriasis with biologics](https://doi.org/10.1016/j.jaad.2018.11.057) (2019)
- <sub>`dermat-035`, checked by an AI acting as a specialist</sub>

**Space out or stop a biologic after a year or more of clear skin?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep the standard schedule / Lengthen the dose interval / Stop and restart at first return
- *It depends on:* months fully clear, drug class, psoriatic arthritis, how fast past flares came, drug antibodies risk, patient wish and cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD/NPF: psoriasis biologics
- *Documents:* [Joint AAD-NPF guidelines of care for the management and treatment of psoriasis with biologics](https://doi.org/10.1016/j.jaad.2018.11.057) (2019)
- <sub>`dermat-171`, checked by an AI acting as a specialist</sub>

**Stop an interleukin-17 blocker when lasting diarrhea or rectal bleeding starts?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and refer to gastroenterology / Hold while stool tests are run / Continue and recheck if mild and infection found / Change to a drug that treats both
- *It depends on:* weeks of symptoms, blood in stool, weight loss, stool calprotectin, stool infection tests, family bowel disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: secukinumab label; FDA: ixekizumab label
- <sub>`dermat-172`, checked by an AI acting as a specialist</sub>

**Switch biologic when psoriasis returns after months of clear skin?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add cream or light therapy / Shorten dose interval / Add methotrexate / Switch class
- *It depends on:* time on drug, missed doses, weight, new joint pain, infection or new trigger drug, drug level if available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD/NPF: psoriasis biologics
- *Documents:* [Joint AAD-NPF guidelines of care for the management and treatment of psoriasis with biologics](https://doi.org/10.1016/j.jaad.2018.11.057) (2019)
- <sub>`dermat-034`, checked by an AI acting as a specialist</sub>

**Which liver check for a patient on long-term methotrexate for psoriasis?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Regular blood tests with fibrosis score / Liver stiffness scan / Liver specialist and possible biopsy / Change drug instead of testing further
- *It depends on:* liver enzymes over time, diabetes, obesity, alcohol use, years on methotrexate, blood fibrosis score
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAD/NPF: psoriasis nonbiologic systemic drugs
- <sub>`dermat-173`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pyoderma gangrenosum</b> (2)</summary>

**Is a fast-growing painful ulcer pyoderma gangrenosum rather than infection?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Biopsy and cultures first / Start steroid or cyclosporine / Surgical debridement for infection
- *It depends on:* undermined purple edge, worse after surgery, bowel disease or arthritis, culture and biopsy result, sepsis signs
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* Local policy
- *Also faced in:* [Plastic surgery and burns](plastic-surgery-and-burns.md)
- <sub>`dermat-036`, checked by an AI acting as a specialist</sub>

**Which first drug once pyoderma gangrenosum is the working diagnosis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Strong steroid cream or injection for a small ulcer / Oral steroid / Cyclosporine / TNF inhibitor alone or with a steroid
- *It depends on:* ulcer size and speed, bowel disease or arthritis, infection excluded, kidney function and blood pressure, diabetes, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`dermat-174`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Rare skin tumors</b> (5)</summary>

**Biopsy a spreading bruise-like patch on an older person's scalp or face now?**

- *When:* Triage · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Several deep biopsies this week / Recheck in one to two weeks / Imaging first
- *It depends on:* no injury recalled, weeks of spread, lumps or bleeding, past radiation, blood thinner use, swelling around the eyes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: soft tissue sarcoma
- <sub>`dermat-175`, checked by an AI acting as a specialist</sub>

**How widely to search for internal cancer in extramammary Paget disease?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Tests matched to the body site / Colonoscopy, urine test and body CT / Age-based screening only
- *It depends on:* perianal or vulvar or penoscrotal site, invasion depth, bowel or urine symptoms, last cancer screening, age, swollen nodes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* US expert panel: extramammary Paget disease
- *Documents:* [Evidence-Based Clinical Practice Guidelines for Extramammary Paget Disease](https://doi.org/10.1001/jamaoncol.2021.7148) (2022); [Recommended guidelines for screening for underlying malignancy in extramammary Paget's disease…](https://doi.org/10.1016/j.jaad.2024.07.1531) (2025)
- <sub>`dermat-176`, checked by an AI acting as a specialist</sub>

**Test for Lynch syndrome in a person with a sebaceous skin tumor?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Stain the tumor for repair proteins first / Go straight to blood gene testing / Family history only
- *It depends on:* age, eyelid or body site, number of sebaceous tumors, own bowel or womb cancer, family cancers, transplant or immune drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: genetic and familial colorectal cancer
- *Documents:* [Genetic/Familial High-Risk Assessment guidelines](https://www.nccn.org)
- <sub>`dermat-177`, checked by an AI acting as a specialist</sub>

**Which surgery for a dermatofibrosarcoma: Mohs, wide excision, or drug first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Mohs or full-margin surgery / Wide excision with delayed closure / Imatinib to shrink it first / Surgery, then radiation if margins stay positive
- *It depends on:* site and size, fixed to muscle or bone, high-grade sarcoma change, earlier surgery, PDGFB gene fusion, wound closure possible
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: dermatofibrosarcoma protuberans
- *Documents:* [Dermatofibrosarcoma Protuberans, Version 1.2025, NCCN Clinical Practice Guidelines In Oncology](https://doi.org/10.6004/jnccn.2025.0001) (2025)
- <sub>`dermat-178`, checked by an AI acting as a specialist</sub>

**Which treatment for Kaposi sarcoma after an organ transplant?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lower immune suppression / Switch to sirolimus / Switch to sirolimus plus local treatment / Add chemotherapy for organ disease
- *It depends on:* organ transplanted, rejection risk, number of skin spots, mouth or gut or lung disease, current drugs, HIV test result
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: Kaposi sarcoma; AST: herpesvirus 8
- <sub>`dermat-179`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Red skin over whole body</b> (4)</summary>

**Admit an adult with redness over most of the body or sudden sheets of pustules?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Admit now / Same-day dermatology review / Treat at home with next-day check
- *It depends on:* temperature, blood pressure, fluid and sodium loss, recent steroid withdrawal, new drugs, age and heart disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAD/NPF: psoriasis treatment; FDA: spesolimab label
- <sub>`dermat-037`, checked by an AI acting as a specialist</sub>

**Hold steroid tablets until biopsies are taken in whole-body redness of unknown cause?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Biopsy several sites first with creams only / Biopsy today, then treat / Treat a likely drug reaction at once / Add blood tests for Sezary cells
- *It depends on:* enlarged lymph nodes, islands of clear skin, thick palms, new drugs, blood flow cytometry, too unwell to wait
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: primary cutaneous lymphomas
- <sub>`dermat-180`, checked by an AI acting as a specialist</sub>

**Give spesolimab now for a flare of generalized pustular psoriasis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Spesolimab by vein / Cyclosporine or infliximab / Add acitretin or methotrexate for a slower flare / Supportive care while infection is excluded
- *It depends on:* fever, new pustules over large areas, blood infection excluded, kidney and calcium tests, steroid just stopped, pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: spesolimab label
- *Documents:* [Management of Chronic Generalized Pustular Psoriasis: A Review and Expert Opinion](https://doi.org/10.1177/24755303251318976) (2025)
- <sub>`dermat-181`, checked by an AI acting as a specialist</sub>

**Which fast treatment when most of the skin turns red from known psoriasis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cyclosporine / Infliximab or an interleukin-17 blocker / Interleukin-23 blocker / Wet wraps and steroid cream while tests return
- *It depends on:* infection or steroid withdrawal, heart and kidney function, blood pressure, tuberculosis and hepatitis results, joint disease, pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAD/NPF: psoriasis biologics; AAD/NPF: psoriasis nonbiologic systemic drugs
- *Documents:* [Joint AAD-NPF guidelines of care for the management and treatment of psoriasis with biologics](https://doi.org/10.1016/j.jaad.2018.11.057) (2019)
- <sub>`dermat-182`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Ringworm and nail fungus</b> (7)</summary>

**Treat ring-shaped genital or face rash as sexually spread ringworm before culture returns?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Oral terbinafine now plus culture and partner check / Culture and sexual infection tests first / Antifungal cream only
- *It depends on:* sex partner with rash, travel, pain or pustules, steroid cream used, HIV or mpox or herpes risk, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: antifungal-resistant ringworm
- <sub>`dermat-183`, checked by an AI acting as a specialist</sub>

**Order culture or resistance testing when ringworm fails standard tablets?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat scraping and culture / Send for resistance testing / Change drug while waiting
- *It depends on:* weeks of treatment, steroid cream use, travel to South Asia, body area, household spread, first scraping result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: antifungal-resistant ringworm
- <sub>`dermat-038`, checked by an AI acting as a specialist</sub>

**Prove fungus in the laboratory before prescribing tablets for thick yellow nails?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Nail clipping for stain or culture first / Treat on appearance / Treat with nail lacquer while waiting
- *It depends on:* psoriasis or nail injury, foot scaling, number of nails, liver disease, drug interactions, past negative tests
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: Choosing Wisely nail fungus
- <sub>`dermat-184`, checked by an AI acting as a specialist</sub>

**Start an oral antifungal for a child's scaly patchy hair loss before the culture returns?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Oral terbinafine and send culture / Oral griseofulvin and send culture / Wait for culture result
- *It depends on:* broken hairs or black dots, neck nodes, boggy tender swelling, age, pet or household contact, microscope result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: tinea capitis
- <sub>`dermat-039`, checked by an AI acting as a specialist</sub>

**Switch to itraconazole for widespread ringworm that terbinafine has not cleared?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Itraconazole for a long course / Longer or higher-dose terbinafine / Send resistance test and use creams meanwhile
- *It depends on:* resistance test or species, dose and weeks taken, heart failure, statin or blood thinner use, pregnancy, steroid cream use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: antifungal-resistant ringworm
- <sub>`dermat-185`, checked by an AI acting as a specialist</sub>

**Treat proven nail fungus with tablets in an older person with diabetes or poor circulation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Oral terbinafine / Nail lacquer or solution / Regular nail trimming and foot care only / No treatment
- *It depends on:* foot pain or past cellulitis, liver tests, drug interactions, heart failure, loss of protective sensation, wish for treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: terbinafine tablet label
- <sub>`dermat-186`, checked by an AI acting as a specialist</sub>

**Let a child or athlete with ringworm go to school or sport today?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* stay with the lesion covered / stay off contact sport for a set time / ask public health or the trainer to check the group
- *It depends on:* site can be covered, treatment started and when, contact sport, scalp involved, number of cases in the group, sport rules
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: ringworm; National Federation of State High School Associations: skin infections
- <sub>`dermat-311`, draft</sub>

</details>

<details>
<summary><b>Rosacea</b> (3)</summary>

**Send a person with rosacea and gritty red eyes to an eye doctor, or treat first?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lid cleaning and lubricants first / Add an oral tetracycline-type drug / Eye doctor within days / Same-day eye review
- *It depends on:* vision change, light sensitivity or pain, one eye or both, contact lenses, child or adult, response to lid cleaning
- *AI:* ● recommends. Today: early research
- *Guidance to check:* National Rosacea Society: rosacea; AAO: blepharitis
- <sub>`dermat-187`, checked by an AI acting as a specialist</sub>

**Stop steroid cream at once or taper it for a bumpy rash around the mouth?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop all face creams and wait / Stop and use a nonsteroid cream / Step down to a weak steroid first / Stop and give an oral tetracycline-type drug
- *It depends on:* steroid strength and months used, inhaler or toothpaste contact, eyes or nose involved, child under 8, pregnancy, severity
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`dermat-188`, checked by an AI acting as a specialist</sub>

**Which treatment for rosacea: creams, oral drugs or laser?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Topical ivermectin, metronidazole or azelaic acid / Oral doxycycline, minocycline or low-dose isotretinoin / Brimonidine or oxymetazoline for redness / Laser or light for vessels
- *It depends on:* bumps and pustules or redness only, visible vessels, nose thickening, eye symptoms, pregnancy potential, prior treatments
- *AI:* ● recommends. Today: early research
- *Guidance to check:* National Rosacea Society: rosacea
- <sub>`dermat-066`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Scabies</b> (5)</summary>

**Treat all contacts at once when one care home resident has scabies?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat case and close contacts / Treat whole unit / Confirm by scraping first
- *It depends on:* confirmed mites, crusted form, number of itchy residents and staff, shared care, pregnancy, infants at home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: scabies
- *Documents:* [Clinical Care of Scabies](https://www.cdc.gov/scabies/hcp/clinical-care/index.html); [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021)
- <sub>`dermat-040`, checked by an AI acting as a specialist</sub>

**Which scabies treatment for a baby under two months old?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Sulfur ointment / Permethrin cream off label / Specialist review before treating
- *It depends on:* age in weeks and weight, preterm birth, scalp and face involved, infected sores, feeding and fever, mother's treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: scabies; AAP: scabies
- *Documents:* [Clinical Care of Scabies](https://www.cdc.gov/scabies/hcp/clinical-care/index.html)
- <sub>`dermat-189`, checked by an AI acting as a specialist</sub>

**Admit a person with crusted scabies for treatment, or treat at home or in the care home?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hospital isolation with cream plus repeated ivermectin / Same combined treatment in a single room with staff precautions / Home treatment with daily nurse visits
- *It depends on:* body area crusted, fever or cracked infected skin, HIV or steroid use, who can apply cream daily, shared living, liver disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: scabies
- *Documents:* [Clinical Care of Scabies](https://www.cdc.gov/scabies/hcp/clinical-care/index.html)
- <sub>`dermat-190`, checked by an AI acting as a specialist</sub>

**Is itch a month after scabies treatment ongoing infestation or an after-effect?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Steroid cream and wait / Scrape or look with a skin scope again / Treat again with all contacts
- *It depends on:* new burrows, scraping or skin scope result, contacts still itchy, treatment steps missed, irritation from repeated creams, lumps on genitals
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: scabies
- *Documents:* [STI Treatment Guidelines: Ectoparasitic Infections](https://www.cdc.gov/std/treatment-guidelines/ectoparasitic.htm)
- <sub>`dermat-191`, checked by an AI acting as a specialist</sub>

**Repeat permethrin or change drug when scabies persists after treatment?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat permethrin correctly with all contacts / Oral ivermectin / Permethrin plus ivermectin / Spinosad
- *It depends on:* how cream was applied, contacts treated, weeks since treatment, new burrows, mites seen again, pregnancy or weight under 15 kg
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: scabies
- *Documents:* [Clinical Care of Scabies](https://www.cdc.gov/scabies/hcp/clinical-care/index.html); [STI Treatment Guidelines: Ectoparasitic Infections](https://www.cdc.gov/std/treatment-guidelines/ectoparasitic.htm)
- <sub>`dermat-192`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Seborrheic and other benign growths</b> (4)</summary>

**Scan a soft lump that looks like a lipoma before removing it?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Ultrasound first / MRI and sarcoma team before any cutting / Remove without a scan / Leave alone without a scan
- *It depends on:* size over five centimeters, growth, deep or fixed, pain, thigh or shoulder site, many lumps in family
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: soft tissue sarcoma; ACR: soft tissue masses
- *Documents:* [ACR Appropriateness Criteria® Soft Tissue Masses: 2022 Update](https://doi.org/10.1016/j.jacr.2023.02.009) (2023); [Ultrasonography of Superficial Soft-Tissue Masses: Society of Radiologists in Ultrasound…](https://doi.org/10.1148/radiol.211101) (2022)
- <sub>`dermat-193`, checked by an AI acting as a specialist</sub>

**Search for an internal cancer when many seborrheic keratoses appear suddenly?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Reassure and update usual screening / Add tests guided by symptoms / Endoscopy and body CT
- *It depends on:* weeks of onset, itch, dark velvety skin folds, weight loss or gut symptoms, last cancer screening, recent drug or eczema flare
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`dermat-194`, checked by an AI acting as a specialist</sub>

**Inject, drain or remove a red swollen skin cyst?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid injection and warm packs / Cut and drain now, remove later / Remove whole cyst now / Leave alone and plan removal
- *It depends on:* pus pocket felt, days of swelling, fever or spreading redness, face or back site, past flares, diabetes or immune suppression
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: skin and soft tissue infections; AAD: Choosing Wisely
- *Documents:* [Practice guidelines for the diagnosis and management of skin and soft tissue infections: 2014…](https://doi.org/10.1093/cid/ciu444) (2014)
- <sub>`dermat-195`, checked by an AI acting as a specialist</sub>

**Remove a bleeding pyogenic granuloma during pregnancy or wait until after birth?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Pressure and wait for birth / Shave and cautery with the sample sent / Timolol or silver nitrate first
- *It depends on:* bleeding amount, gum or finger site, weeks pregnant, doubt about the diagnosis, trouble eating, blood count
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`dermat-196`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Seborrheic dermatitis</b> (1)</summary>

**Which next treatment for face or scalp flaking that returns after antifungal shampoo?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antifungal cream or shampoo on a schedule / Short course of weak steroid / Roflumilast foam / Calcineurin inhibitor cream
- *It depends on:* age, face or scalp or chest, hair type and washing routine, HIV or Parkinson disease, steroid use so far, psoriasis or ringworm excluded
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: roflumilast foam label
- <sub>`dermat-272`, draft</sub>

</details>

<details>
<summary><b>Severe drug rash</b> (9)</summary>

**Admit a patient with many blistering fixed drug spots as if it were Stevens-Johnson syndrome?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Admit and give full supportive care / Stop drug with strong steroid cream and next-day review / Add cyclosporine or steroid in hospital
- *It depends on:* percent of skin detached, mouth or eye involvement, same sites as before, age, fever, days since the drug
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`dermat-197`, checked by an AI acting as a specialist</sub>

**Admit a patient with rash, fever and facial swelling weeks after starting a new drug?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Admit and stop drug / Stop drug with tests today and next-day review / Stop drug and seek infection
- *It depends on:* drug start date, eosinophil count, liver and kidney tests, lymph nodes, breathlessness or chest pain, blood pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* International DRESS expert consensus: drug reaction with eosinophilia
- *Documents:* [Management of Adult Patients With Drug Reaction With Eosinophilia and Systemic Symptoms: A…](https://doi.org/10.1001/jamadermatol.2023.4450) (2024)
- *Also faced in:* [Allergy and immunology](allergy-and-immunology.md)
- <sub>`dermat-041`, checked by an AI acting as a specialist</sub>

**Is sudden fever with tiny pustules a drug reaction or pustular psoriasis?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Stop the drug and use steroid cream / Biopsy and culture, treat within the day / Start pustular psoriasis treatment
- *It depends on:* days since a new antibiotic, past psoriasis, skin fold start, blood neutrophils and calcium, recent steroid withdrawal, biopsy features
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`dermat-198`, checked by an AI acting as a specialist</sub>

**Which organ tests beyond liver and kidney for a drug rash with eosinophilia?**

- *When:* Risk and prognosis · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat basic blood and urine tests / Add ECG, troponin and heart ultrasound / Add herpesvirus blood tests / Add chest imaging and pancreas tests
- *It depends on:* chest pain or breathlessness, blood pressure, culprit drug, eosinophil count, belly pain, headache or confusion
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* International DRESS expert consensus: drug reaction with eosinophilia
- *Documents:* [Management of Adult Patients With Drug Reaction With Eosinophilia and Systemic Symptoms: A…](https://doi.org/10.1001/jamadermatol.2023.4450) (2024)
- <sub>`dermat-199`, checked by an AI acting as a specialist</sub>

**Move a patient with drug rash and eosinophilia to intensive care or a transplant center?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Intensive care here / Transfer to a liver transplant center / Ward care with daily organ tests and set triggers to move
- *It depends on:* clotting test and bilirubin, confusion, troponin and heart ultrasound, blood pressure, oxygen level, urine output
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* International DRESS expert consensus: drug reaction with eosinophilia
- <sub>`dermat-262`, draft</sub>

**Treat drug rash with eosinophilia with strong creams alone, or whole-body steroids?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Strong steroid cream with repeat blood tests / Oral steroid with slow taper over weeks to months / Steroid by vein for severe organ damage / Cyclosporine when steroids are unsafe
- *It depends on:* liver enzymes, creatinine, heart or lung involvement, blood counts, infection excluded, body area
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* International DRESS expert consensus: drug reaction with eosinophilia
- *Documents:* [Management of Adult Patients With Drug Reaction With Eosinophilia and Systemic Symptoms: A…](https://doi.org/10.1001/jamadermatol.2023.4450) (2024)
- <sub>`dermat-200`, checked by an AI acting as a specialist</sub>

**Which step when a drug rash with eosinophilia flares as steroids are lowered?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Raise the steroid and taper slower / Treat reactivated virus / Add cyclosporine, a JAK inhibitor or an interleukin-5 blocker / Look for a second culprit drug
- *It depends on:* new fever, liver or heart tests, herpesvirus level, newly started drugs, steroid dose at flare, infection signs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* International DRESS expert consensus: drug reaction with eosinophilia
- *Documents:* [Management of Adult Patients With Drug Reaction With Eosinophilia and Systemic Symptoms: A…](https://doi.org/10.1001/jamadermatol.2023.4450) (2024)
- <sub>`dermat-201`, checked by an AI acting as a specialist</sub>

**Repeat blood tests and skin checks daily, or in a few days, for a new widespread drug rash?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* daily checks / repeat in a few days / call only if warning signs appear
- *It depends on:* fever or facial swelling, liver tests and eosinophils today, skin pain or blisters, suspect drug still given, days since onset, home support
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Society of Dermatology Hospitalists: drug reactions
- <sub>`dermat-283`, draft</sub>

**Which late checks after recovery from a drug rash with eosinophilia?**

- *When:* Hand over and follow up · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Thyroid and sugar tests over the next months / Add heart or kidney follow-up when they were involved / Tests only if symptoms appear
- *It depends on:* weeks since recovery, steroid taper finished, thyroid tests, blood sugar, family autoimmune disease, organs affected in the attack
- *AI:* ● recommends. Today: early research
- *Guidance to check:* International DRESS expert consensus: drug reaction with eosinophilia
- *Documents:* [Management of Adult Patients With Drug Reaction With Eosinophilia and Systemic Symptoms: A…](https://doi.org/10.1001/jamadermatol.2023.4450) (2024)
- <sub>`dermat-202`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Shingles</b> (4)</summary>

**Send in a person with shingles who develops confusion, severe headache or weakness?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency brain imaging and spinal fluid with intravenous acyclovir / Stroke call and vessel imaging / Same-day clinic review for mild headache alone
- *It depends on:* mental state, new face or limb weakness, forehead rash, immune suppression, days since rash, fever or stiff neck
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: encephalitis; CDC: shingles
- *Documents:* [The management of encephalitis: clinical practice guidelines by the Infectious Diseases…](https://doi.org/10.1086/589747) (2008)
- <sub>`dermat-203`, checked by an AI acting as a specialist</sub>

**Swab a blistering rash called shingles that keeps coming back in the same place?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Swab for herpes simplex and chickenpox virus / Treat as shingles without testing / Swab plus HIV test
- *It depends on:* site on buttock or genitals, number of episodes, months between, immune suppression, HIV status, blisters fresh enough
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: shingles
- <sub>`dermat-204`, checked by an AI acting as a specialist</sub>

**Add a nerve pain drug to antivirals in the first days of shingles?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Simple pain relief only / Add gabapentin or pregabalin / Add a low-dose tricyclic / Short opioid course
- *It depends on:* pain score, age over 60, kidney function, falls or confusion risk, opioid or sedative use, days since rash
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`dermat-205`, checked by an AI acting as a specialist</sub>

**Start an antiviral for shingles when the rash is more than three days old?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Oral antiviral now / Pain care without an antiviral / Admit for intravenous antiviral when widespread or immune suppressed
- *It depends on:* days since rash began, new blisters still forming, age, immune suppression, face or eye or ear site, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: shingles
- <sub>`dermat-206`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Shingles near the eye</b> (1)</summary>

**Get same-day eye review for shingles on the forehead or nose?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antiviral plus same-day eye review / Antiviral plus eye visit in days / Admit for intravenous antiviral
- *It depends on:* nose tip sores, red eye, vision change, light sensitivity, days since rash, immune suppression
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: shingles
- <sub>`dermat-042`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Skin basal and squamous cancer</b> (26)</summary>

**Start nicotinamide tablets for a person who keeps getting sun-related skin cancers?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Nicotinamide plus sun protection / Sun protection and field cream only / Acitretin for very high cancer counts
- *It depends on:* cancers in the past few years, organ transplant or not, kidney function, heart disease, able to take daily tablets, field treatment already done
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: squamous cell skin cancer
- <sub>`dermat-078`, checked by an AI acting as a specialist</sub>

**Start preventive drugs in a transplant recipient who keeps getting squamous skin cancers?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Change immunosuppression with transplant team / Start acitretin / Field treatment plus frequent exams
- *It depends on:* cancers per year, organ transplanted, rejection risk, kidney and liver function, lipids, pregnancy potential
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAD: cutaneous squamous cell carcinoma; NCCN: squamous cell skin cancer
- *Documents:* [Consensus-Based Recommendations on the Prevention of Squamous Cell Carcinoma in Solid Organ…](https://doi.org/10.1001/jamadermatol.2021.3180) (2021)
- <sub>`dermat-043`, checked by an AI acting as a specialist</sub>

**Which patients should get the earliest Mohs surgery dates?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* next open date / within the usual wait / later date with a recheck for growth
- *It depends on:* tumor type and growth speed, site on the central face, immune suppression, nerve symptoms, bleeding or pain, weeks already waited
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American College of Mohs Surgery: Mohs surgery
- <sub>`dermat-289`, draft</sub>

**Biopsy a crusted leg spot in an older person before treating it?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Shave or punch biopsy first / Curettage with the sample sent / Freeze or cream, biopsy if it persists
- *It depends on:* tenderness, weeks of growth, thick base, number of similar spots, leg swelling or poor circulation, past squamous cancer
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: cutaneous squamous cell carcinoma
- *Documents:* [Guidelines of care for the management of cutaneous squamous cell carcinoma](https://doi.org/10.1016/j.jaad.2017.10.007) (2018)
- <sub>`dermat-207`, checked by an AI acting as a specialist</sub>

**Order an MRI for a face squamous cancer that has invaded nerves?**

- *When:* Risk and prognosis · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI of the face nerves and skull base / CT of face and nodes / Both MRI and CT / No scan, close exams
- *It depends on:* nerve width under the microscope, numbness or weakness or pain, named nerve nearby, recurrent tumor, depth, MRI safety and kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: squamous cell skin cancer
- *Documents:* [Consensus Guidelines for Staging and Surveillance Imaging in Cutaneous Squamous Cell Carcinoma](https://doi.org/10.1001/jamadermatol.2026.2163) (2026)
- <sub>`dermat-208`, checked by an AI acting as a specialist</sub>

**Stage the lymph nodes in high-risk squamous skin cancer when none are felt?**

- *When:* Risk and prognosis · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Exam only / Ultrasound or CT of nodes / Sentinel node biopsy
- *It depends on:* tumor diameter, depth, nerve invasion, poor differentiation, ear or lip site, immune suppression
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAD: cutaneous squamous cell carcinoma; NCCN: squamous cell skin cancer
- *Documents:* [Consensus Guidelines for Staging and Surveillance Imaging in Cutaneous Squamous Cell Carcinoma](https://doi.org/10.1001/jamadermatol.2026.2163) (2026); [Guidelines of care for the management of cutaneous squamous cell carcinoma](https://doi.org/10.1016/j.jaad.2017.10.007) (2018)
- <sub>`dermat-044`, checked by an AI acting as a specialist</sub>

**Is a new transplant recipient's skin cancer risk high enough for a full skin exam this year?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Exam this year / Exam in the next few years / Sun protection and self-checks, exam if something changes
- *It depends on:* past skin cancer, skin tone and ancestry, age at transplant, sex, heart or lung transplant, years since transplant
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* International Immunosuppression and Transplant Skin Cancer Collaborative: skin cancer screening
- *Documents:* [Skin Cancer Surveillance Program for Solid Organ Transplant Recipients](https://doi.org/10.1001/jamadermatol.2025.3890) (2025)
- <sub>`dermat-256`, draft</sub>

**Order a gene expression test to judge spread risk in a high-risk squamous skin cancer?**

- *When:* Risk and prognosis · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Use stage or a clinical risk calculator alone / Order before deciding on radiation / Order to set the scan and visit schedule
- *It depends on:* tumor diameter and depth, nerve invasion, poor differentiation, immune suppression, clear margins, would the result change care
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: squamous cell skin cancer
- *Documents:* [Evaluating the Clinical Efficacy, Utility, and Role of the 40-Gene Expression Profiling Test…](https://doi.org/10.36849/JDD.9901) (2026)
- <sub>`dermat-257`, draft</sub>

**Add immunotherapy after surgery and radiation for high-risk squamous skin cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Close follow-up / Adjuvant cemiplimab / Clinical trial
- *It depends on:* spread beyond node capsule, number of nodes, nerve invasion, recurrence, organ transplant, autoimmune disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: squamous cell skin cancer; FDA: cemiplimab label
- *Documents:* [Nonsurgical skin cancer care: new approvals, news report](https://www.hcplive.com/view/nonsurgical-skin-cancer-care-new-approvals-todd-schlesinger-md) (2026)
- <sub>`dermat-048`, checked by an AI acting as a specialist</sub>

**Add radiation after clear-margin removal of a high-risk squamous skin cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Follow-up without radiation / Radiation to tumor bed / Radiation to tumor bed and nodes
- *It depends on:* depth and diameter, thickest nerve invaded, bone invasion, poor differentiation, immune suppression, recurrent tumor
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASTRO: basal and squamous cell skin cancer; NCCN: squamous cell skin cancer
- *Documents:* [Definitive and Postoperative Radiation Therapy for Basal and Squamous Cell Cancers of the…](https://doi.org/10.1016/j.prro.2019.10.014) (2020); [US-Based Delphi Consensus Study on Adjuvant Radiation Therapy in Node-Negative Cutaneous…](https://doi.org/10.1016/j.ijrobp.2026.09.022) (2026)
- <sub>`dermat-209`, checked by an AI acting as a specialist</sub>

**Give immunotherapy before surgery for a large but removable squamous skin cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgery first, then radiation if needed / Short course of cemiplimab, then surgery / Clinical trial
- *It depends on:* stage and node spread, loss of eye or ear or nerve expected, growth speed, organ transplant, autoimmune disease or blood cancer, fitness for delay
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: squamous cell skin cancer
- <sub>`dermat-210`, checked by an AI acting as a specialist</sub>

**Give immunotherapy for advanced squamous skin cancer to a kidney transplant recipient?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cemiplimab or pembrolizumab with adjusted transplant drugs / Cetuximab / Radiation alone / Symptom-focused care
- *It depends on:* kidney function and dialysis wishes, rejection history, current transplant drugs, tumor growth and symptoms, radiation possible, other organ transplanted
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: squamous cell skin cancer; FDA: cemiplimab label
- <sub>`dermat-211`, checked by an AI acting as a specialist</sub>

**Go ahead with skin cancer surgery when a person with dementia resists care?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Surgery under local anesthetic with a familiar carer / Surgery with sedation / Radiation or cream / Wound and symptom care only
- *It depends on:* legal decision maker, earlier stated wishes, pain or bleeding, squamous or basal type, life expectancy, able to lie still
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* NCCN: older adult oncology
- *Documents:* [Recommendations of the International Society of Geriatric Oncology on skin cancer management…](https://doi.org/10.1016/j.jgo.2023.101502) (2023)
- <sub>`dermat-212`, checked by an AI acting as a specialist</sub>

**Leave a slow-growing basal cell cancer untreated in a frail older person?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Watch and treat symptoms / Quick office removal / Imiquimod cream for a superficial tumor / Short-course radiation
- *It depends on:* life expectancy, symptoms, site near eye or nose, growth rate, dementia, patient and family wishes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAD: basal cell carcinoma; NCCN: basal cell skin cancer
- *Documents:* [Recommendations of the International Society of Geriatric Oncology on skin cancer management…](https://doi.org/10.1016/j.jgo.2023.101502) (2023)
- <sub>`dermat-047`, checked by an AI acting as a specialist</sub>

**Operate again when a skin cancer reaches the edge of the removed skin?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Mohs or full-margin surgery / Repeat standard excision / Radiation if more surgery is not possible / Watch a low-risk basal cell cancer
- *It depends on:* basal or squamous type, growth pattern, deep or side edge, body site, nerve invasion, wound already closed with a flap
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: cutaneous squamous cell carcinoma; ASTRO: basal and squamous cell skin cancer
- *Documents:* [Definitive and Postoperative Radiation Therapy for Basal and Squamous Cell Cancers of the…](https://doi.org/10.1016/j.prro.2019.10.014) (2020); [US-Based Delphi Consensus Study on Adjuvant Radiation Therapy in Node-Negative Cutaneous…](https://doi.org/10.1016/j.ijrobp.2026.09.022) (2026)
- <sub>`dermat-213`, checked by an AI acting as a specialist</sub>

**Refer a basal or squamous skin cancer for Mohs surgery, or do a standard excision?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Standard excision / Mohs surgery / Curettage / Radiation
- *It depends on:* body site, tumor size, recurrent or new, growth pattern under microscope, nerve invasion, immune suppression
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: basal cell carcinoma; AAD: cutaneous squamous cell carcinoma
- *Documents:* [Guidelines of care for the management of basal cell carcinoma](https://doi.org/10.1016/j.jaad.2017.10.006) (2018); [Guidelines of care for the management of cutaneous squamous cell carcinoma](https://doi.org/10.1016/j.jaad.2017.10.007) (2018)
- <sub>`dermat-045`, checked by an AI acting as a specialist</sub>

**Remove a fast-growing crater-like skin nodule or wait for it to shrink?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Excise it whole / Curettage with the sample sent / Biopsy, then inject methotrexate or fluorouracil / Biopsy, then watch for a few weeks
- *It depends on:* weeks since onset, still growing, size and site, immune suppression, many nodules or family history, BRAF or immunotherapy drug use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: cutaneous squamous cell carcinoma
- <sub>`dermat-214`, checked by an AI acting as a specialist</sub>

**Start a hedgehog inhibitor for many basal cell cancers in Gorlin syndrome?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove or treat tumors one by one / Hedgehog inhibitor with planned breaks / Creams and photodynamic therapy across the skin
- *It depends on:* new tumors per year, tumors near eyes or nose, past surgeries, pregnancy plans for either partner, child still growing, tolerance of side effects
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: basal cell skin cancer; FDA: vismodegib and sonidegib labels
- *Documents:* [Developing expert consensus for the use of hedgehog inhibitors in basal cell nevus syndrome](https://doi.org/10.1007/s00403-024-03157-z) (2024)
- <sub>`dermat-215`, checked by an AI acting as a specialist</sub>

**Treat a low-risk superficial basal cell cancer without cutting it out?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Curettage or excision / Topical cream / Photodynamic therapy
- *It depends on:* confirmed subtype, body site, lesion size, immune suppression, scar concern, ability to finish home treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: basal cell carcinoma; FDA: aminolevulinic acid gel label
- *Documents:* [Guidelines of care for the management of basal cell carcinoma](https://doi.org/10.1016/j.jaad.2017.10.006) (2018); [FDA Approves Ameluz Red Light PDT for Superficial Basal Cell Carcinoma, news report](https://www.dermatologytimes.com/view/fda-approves-ameluz-red-light-pdt-for-superficial-basal-cell-carcinoma) (2026)
- <sub>`dermat-046`, checked by an AI acting as a specialist</sub>

**Which treatment for a basal or squamous skin cancer too advanced for surgery alone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Immunotherapy, alone or before surgery / Hedgehog inhibitor for basal cell cancer / Radiation / Extensive surgery with reconstruction
- *It depends on:* tumor type, resectability, function or eye at risk, organ transplant, autoimmune disease, frailty
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: basal cell skin cancer; NCCN: squamous cell skin cancer
- *Documents:* [Guidelines of care for the management of basal cell carcinoma](https://doi.org/10.1016/j.jaad.2017.10.006) (2018); [Guidelines of care for the management of cutaneous squamous cell carcinoma](https://doi.org/10.1016/j.jaad.2017.10.007) (2018); [Definitive and Postoperative Radiation Therapy for Basal and Squamous Cell Cancers of the…](https://doi.org/10.1016/j.prro.2019.10.014) (2020); [FDA Approves Updated Cosibelimab Label in Cutaneous Squamous Cell Carcinoma, news report](https://www.cancernetwork.com/view/fda-approves-updated-cosibelimab-label-in-cutaneous-squamous-cell-carcinoma) (2025)
- <sub>`dermat-049`, checked by an AI acting as a specialist</sub>

**Which treatment for squamous cancer confined to the top skin layer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fluorouracil or imiquimod cream / Curettage and cautery / Excision or Mohs surgery / Photodynamic therapy
- *It depends on:* genital or finger or face site, lesion size, hair follicle involvement, poor leg healing, immune suppression, able to use cream
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: cutaneous squamous cell carcinoma; NCCN: squamous cell skin cancer
- *Documents:* [Guidelines of care for the management of cutaneous squamous cell carcinoma](https://doi.org/10.1016/j.jaad.2017.10.007) (2018)
- <sub>`dermat-216`, checked by an AI acting as a specialist</sub>

**Which Mohs surgery patient should start first today?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* largest or most complex first / frailest first / group by room and laboratory flow
- *It depends on:* expected number of layers, size of repair, blood thinner or device, diabetes or frailty, travel and escort, shared closure with another surgeon
- *AI:* ■ acts. Today: early research
- *Guidance to check:* Local policy
- <sub>`dermat-290`, draft</sub>

**Change voriconazole in a transplant recipient who develops squamous skin cancers?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch to posaconazole or isavuconazole / Stop if no longer needed / Continue with sun protection and close skin exams
- *It depends on:* months on voriconazole, fungus treated or prevented, sunburn-like rash, number of skin cancers, other antifungal options, tacrolimus level
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: voriconazole label
- <sub>`dermat-217`, checked by an AI acting as a specialist</sub>

**Stop or space out a hedgehog inhibitor when cramps and taste loss set in?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue with cramp and nutrition care / Planned drug breaks / Stop, then watch or remove or radiate what is left / Switch to cemiplimab
- *It depends on:* tumor response so far, weight loss, cramp severity, months on drug, one tumor or Gorlin syndrome, surgery now possible
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: basal cell skin cancer; FDA: vismodegib and sonidegib labels
- <sub>`dermat-218`, checked by an AI acting as a specialist</sub>

**Space out skin exams after treatment of a basal or squamous skin cancer?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Exam every three to six months / Yearly exam / Self-checks and visit when something changes
- *It depends on:* basal or squamous type, risk features, number of past cancers, immune suppression, years since the last cancer, frailty
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: basal cell carcinoma; AAD: cutaneous squamous cell carcinoma
- *Documents:* [Guidelines of care for the management of basal cell carcinoma](https://doi.org/10.1016/j.jaad.2017.10.006) (2018); [Guidelines of care for the management of cutaneous squamous cell carcinoma](https://doi.org/10.1016/j.jaad.2017.10.007) (2018)
- <sub>`dermat-219`, checked by an AI acting as a specialist</sub>

**Scan regularly after a squamous skin cancer is removed when spread risk is high?**

- *When:* Hand over and follow up · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Skin and node exams only / Node ultrasound every few months / CT or PET-CT every few months for a set period
- *It depends on:* stage and predicted spread risk, nerve invasion, immune suppression, head and neck site, radiation given, kidney function for contrast
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* NCCN: squamous cell skin cancer
- *Documents:* [Consensus Guidelines for Staging and Surveillance Imaging in Cutaneous Squamous Cell Carcinoma](https://doi.org/10.1001/jamadermatol.2026.2163) (2026); [Personalised decision making to predict absolute metastatic risk in cutaneous squamous cell…](https://doi.org/10.1016/j.eclinm.2023.102150) (2023)
- <sub>`dermat-277`, draft</sub>

</details>

<details>
<summary><b>Skin biopsy results</b> (4)</summary>

**Accept this biopsy report when it does not fit what the skin looked like?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* accept and treat / ask the pathologist to re-review with photos / take a new deeper sample
- *It depends on:* clinical diagnosis and photo, sample depth and size, lesion only partly sampled, pathologist given the history, lesion changing, treatment riding on it
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Society of Dermatopathology: clinicopathologic correlation
- <sub>`dermat-297`, draft</sub>

**Which step when a skin biopsy result has not come back on time?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* call the laboratory and trace the sample / wait for special stains with a set date / tell the patient and rebiopsy
- *It depends on:* days since biopsy, suspected melanoma, proof that the laboratory received it, courier log, patient contact details, scar still visible
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: biopsy tracking; Joint Commission: critical test results
- <sub>`dermat-294`, draft</sub>

**Which step when a patient with a skin cancer result cannot be reached?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* try other numbers and the portal / certified letter and referring doctor / home visit or welfare contact
- *It depends on:* cancer type and thickness, number and kind of contact attempts, emergency contact on file, referring doctor, interpreter need, housing
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`dermat-295`, draft</sub>

**Give a melanoma result by phone today, by portal message or at a visit?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* phone today with a visit booked / early in-person or video visit / portal message only if the patient chose it
- *It depends on:* patient's stated wish, thickness and next steps, result already visible online, support at home, language or hearing need, days to the next slot
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAD: melanoma; HHS: patient access to test results
- <sub>`dermat-296`, draft</sub>

</details>

<details>
<summary><b>Skin procedures in children</b> (1)</summary>

**Use numbing cream, sedation or anesthesia for a frightened child's skin biopsy or removal?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* numbing cream with distraction / sedation by a trained team / general anesthesia / wait until older
- *It depends on:* child's age, size and site of the lesion, past procedure distress, parent's view, urgency, heart or airway disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: sedation of children for procedures
- <sub>`dermat-293`, draft</sub>

</details>

<details>
<summary><b>Skin surgery</b> (11)</summary>

**See tonight a patient whose wound bleeds or swells after skin surgery?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Timed firm pressure and call back / See tonight to open and stop bleeding / Send to the emergency department
- *It depends on:* bleeding after 20 minutes of pressure, tight painful swelling, near eye or neck, vision change or trouble breathing, blood thinner, flap or graft
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`dermat-220`, checked by an AI acting as a specialist</sub>

**Is a surgical wound infection likely enough to plan an early nurse check?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* routine stitch visit / phone or photo check in days / early nurse visit
- *It depends on:* site below the knee or in the groin, flap or graft, length of surgery, diabetes or immune suppression, smoking, home wound care ability
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American College of Mohs Surgery: Mohs surgery
- <sub>`dermat-312`, draft</sub>

**Let a skin surgery wound heal by itself or close it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Heal open with dressings / Stitch side to side / Local flap / Skin graft
- *It depends on:* hollow or raised site, width and depth, bare bone or cartilage, lower leg swelling, able to do dressings, smoking
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`dermat-221`, checked by an AI acting as a specialist</sub>

**Continue blood thinners through skin cancer surgery?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue all / Hold briefly with prescriber agreement / Delay surgery
- *It depends on:* drug and reason, recent stent or stroke, flap or graft planned, kidney function, INR, past bleeding
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACCP: perioperative antithrombotic therapy
- *Documents:* [Perioperative Management of Antithrombotic Therapy: An American College of Chest Physicians…](https://doi.org/10.1016/j.chest.2022.07.025) (2022)
- <sub>`dermat-050`, checked by an AI acting as a specialist</sub>

**Give an antibiotic before skin cancer surgery?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No antibiotic / One dose by mouth before surgery / Antibiotic in the incision / Treat infection first and delay
- *It depends on:* leg or groin or lip or nose site, flap or graft planned, heart valve or recent joint replacement, immune suppression, infected or open tumor, drug allergy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: infective endocarditis prevention
- *Documents:* [Antibiotic Prophylaxis for Dermatologic Surgery. Part 1: Indications, Guidelines, and Special…](https://doi.org/10.1016/j.jaad.2026.09.053) (2026)
- <sub>`dermat-222`, checked by an AI acting as a specialist</sub>

**Use numbing medicine with epinephrine for surgery on a finger or toe?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lidocaine with epinephrine / Plain lidocaine with a tourniquet / Plain long-acting block
- *It depends on:* digit circulation, Raynaud or vessel disease, digit infection, past digit injury, length of surgery, tourniquet planned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: local anesthesia in office surgery
- <sub>`dermat-223`, checked by an AI acting as a specialist</sub>

**Which cautery method for skin surgery on a person with a pacemaker or defibrillator?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Heat cautery without current / Two-point cautery in short bursts / Usual cautery with pad placed away from device / Call the device team first
- *It depends on:* pacemaker or defibrillator, depends on pacing, distance from device, bleeding expected, last device check, nerve or brain stimulator
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HRS: perioperative device management
- <sub>`dermat-224`, checked by an AI acting as a specialist</sub>

**Go ahead with skin cancer surgery when the biopsy site cannot be found for certain?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* go ahead after photo and patient agree / call the referrer and delay / rebiopsy the likely site
- *It depends on:* photo or map from the biopsy day, patient and referrer agreement, scar or dermoscopy clue, tumor type, other nearby scars, time since biopsy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Joint Commission: universal protocol for wrong-site surgery; American College of Mohs Surgery: biopsy site identification
- <sub>`dermat-287`, draft</sub>

**Go ahead with today's planned skin surgery when blood pressure is high or the patient feels unwell?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* go ahead / rest and recheck, then decide / postpone and arrange same-day medical care
- *It depends on:* blood pressure reading and repeat, chest pain or breathlessness, missed tablets, size and site of surgery, blood thinner use, tumor urgency
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Society for Dermatologic Surgery: office surgery safety
- <sub>`dermat-288`, draft</sub>

**Close the Mohs wound today, or bring the patient back for a delayed repair?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* repair today / dress and repair within days / let it heal by itself
- *It depends on:* margins clear yet, wound size and site, graft bed quality, patient tired or unwell, time of day, specialist surgeon needed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American College of Mohs Surgery: Mohs surgery
- <sub>`dermat-291`, draft</sub>

**Start antibiotics for a red, sore wound a few days after skin surgery?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Culture and start antibiotics / Open, drain and culture / Stop ointment and tape and treat as allergy / Remove a stitch and recheck in two days
- *It depends on:* days since surgery, pus or fever, itch or pain, tape or ointment used, spread of redness, flap or graft or joint replacement
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: skin and soft tissue infections
- *Documents:* [Practice guidelines for the diagnosis and management of skin and soft tissue infections: 2014…](https://doi.org/10.1093/cid/ciu444) (2014)
- <sub>`dermat-225`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Skin T-cell lymphoma</b> (8)</summary>

**Give antibiotics now when skin lymphoma suddenly turns red, weepy and painful?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Swab and start antistaph tablets / Admit for blood cultures and intravenous antibiotics / Swab, antiseptic baths and recheck next day
- *It depends on:* fever or low blood pressure, broken skin area, past resistant staph, blood involvement, white cell count, central line
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: primary cutaneous lymphomas
- <sub>`dermat-226`, checked by an AI acting as a specialist</sub>

**Rebiopsy a long-standing eczema-like rash to look for T-cell lymphoma?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Several biopsies after stopping creams / Several biopsies plus clone tests and blood flow cytometry / Continue eczema treatment and recheck early
- *It depends on:* years of rash, starting age, sun-protected sites, several treatments failed, earlier biopsy result, enlarged nodes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: primary cutaneous lymphomas
- *Documents:* [Cutaneous T-cell lymphomas and dupilumab for atopic dermatitis: A systematic review and expert…](https://doi.org/10.1111/jdv.70407) (2026)
- <sub>`dermat-051`, checked by an AI acting as a specialist</sub>

**Scan for node or organ spread when mycosis fungoides is first diagnosed?**

- *When:* Risk and prognosis · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Skin and node exam with blood tests only / Add CT or PET-CT / Add scan plus biopsy of an enlarged node
- *It depends on:* skin area covered, plaques or tumors, enlarged nodes, lymphoma cells in blood, large-cell change, hair follicle type
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: primary cutaneous lymphomas
- <sub>`dermat-260`, draft</sub>

**Refer for donor stem cell transplant in advanced skin lymphoma, and how soon?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer now while in response / Try another drug first, then refer / Continue disease control without transplant
- *It depends on:* stage and blood involvement, response to current drug, age and fitness, donor available, time since mogamulizumab, number of past drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: primary cutaneous lymphomas; FDA: mogamulizumab label
- *Documents:* [Management of advanced mycosis fungoides and Sézary Syndrome: International Recommendations…](https://doi.org/10.1002/hem3.70505) (2026); [FDA approves treatment for two rare types of non-Hodgkin lymphoma (mogamulizumab)](https://www.fda.gov/news-events/press-announcements/fda-approves-treatment-two-rare-types-non-hodgkin-lymphoma) (2018)
- <sub>`dermat-227`, checked by an AI acting as a specialist</sub>

**Which drug next when mycosis fungoides grows despite a first body-wide drug?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Brentuximab vedotin / Mogamulizumab / Denileukin diftitox / Romidepsin
- *It depends on:* CD30 level on biopsy, blood involvement, tumors or nodes, numb hands or feet, large-cell change, donor transplant planned
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: primary cutaneous lymphomas; FDA: denileukin diftitox label
- *Documents:* [Management of advanced mycosis fungoides and Sézary Syndrome: International Recommendations…](https://doi.org/10.1002/hem3.70505) (2026); [FDA approves immunotherapy for relapsed or refractory cutaneous T-cell lymphoma (denileukin…](https://ascopost.com/articles/2024/08-august/fda-approves-immunotherapy-for-relapsed-or-refractory-ctcl/) (2024); [FDA approves treatment for two rare types of non-Hodgkin lymphoma (mogamulizumab)](https://www.fda.gov/news-events/press-announcements/fda-approves-treatment-two-rare-types-non-hodgkin-lymphoma) (2018)
- <sub>`dermat-228`, checked by an AI acting as a specialist</sub>

**Which first body-wide treatment for Sezary syndrome?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Photopheresis alone / Photopheresis plus interferon or bexarotene / Mogamulizumab / Low-dose methotrexate
- *It depends on:* number of lymphoma cells in blood, node disease, itch and skin infection, access to photopheresis, heart and thyroid and lipid tests, transplant candidate
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: primary cutaneous lymphomas; US Cutaneous Lymphoma Consortium: Sezary syndrome
- *Documents:* [Management of advanced mycosis fungoides and Sézary Syndrome: International Recommendations…](https://doi.org/10.1002/hem3.70505) (2026)
- <sub>`dermat-229`, checked by an AI acting as a specialist</sub>

**Which first skin treatment for early patches of mycosis fungoides?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Strong steroid cream / Nitrogen mustard gel / Ultraviolet light therapy / Low-dose radiation for one or few spots
- *It depends on:* body area covered, patches or plaques, hair follicle type, skin tone, access to light therapy, pregnancy plans or child
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: primary cutaneous lymphomas; US Cutaneous Lymphoma Consortium: mycosis fungoides
- *Documents:* [ISCL/EORTC-CLTG/USCLC recommendations for the diagnosis, staging and treatment of early-stage…](https://doi.org/10.1093/bjd/ljaf198) (2025); [NCCN Guidelines Insights: Primary Cutaneous Lymphomas, Version 2.2020](https://doi.org/10.6004/jnccn.2020.0022) (2020)
- <sub>`dermat-230`, checked by an AI acting as a specialist</sub>

**Stop dupilumab when eczema spreads or changes on it?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and take several biopsies / Take biopsies while continuing / Continue and treat as eczema with early recheck
- *It depends on:* eczema starting after age 40, new plaques or thick skin, swollen nodes, months on dupilumab, past biopsy and clone result, sun-protected sites
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: primary cutaneous lymphomas
- *Documents:* [Cutaneous T-cell lymphomas and dupilumab for atopic dermatitis: A systematic review and expert…](https://doi.org/10.1111/jdv.70407) (2026)
- <sub>`dermat-231`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Skin vasculitis</b> (3)</summary>

**Treat branching purple or black skin patches as a clotting emergency tonight?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Blood cultures and antibiotics now / Stop heparin or warfarin and change blood thinner / Urgent biopsy plus clotting tests / Admit with hourly skin checks
- *It depends on:* recent heparin or warfarin, platelet count and clotting tests, fever or low blood pressure, kidney failure, cocaine use, past clots or lupus
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: heparin-induced thrombocytopenia
- <sub>`dermat-233`, checked by an AI acting as a specialist</sub>

**How widely to test an adult with palpable purple spots on the legs?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Urine and kidney tests, then watch / Add skin biopsy / Add autoimmune and hepatitis tests / Admit for organ involvement
- *It depends on:* urine blood and protein, blood pressure, fever, new drugs, joint or belly pain, numbness or weakness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`dermat-052`, checked by an AI acting as a specialist</sub>

**Which biopsy, and how soon, for new raised purple spots on the legs?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Biopsy a fresh spot plus a second for immunofluorescence / One routine biopsy / Deep biopsy for net-like or ulcerated lesions / No biopsy when the cause is clear and mild
- *It depends on:* age of the newest spot, belly or joint pain, urine blood or protein, net-like or dark centers, earlier biopsy result, fever
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`dermat-234`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Stevens-Johnson syndrome</b> (8)</summary>

**Protect the airway early in Stevens-Johnson syndrome with severe mouth and throat sores?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Intubate now / Look with a scope, then decide / Watch in intensive care with repeat checks
- *It depends on:* hoarse voice or noisy breathing, oxygen level, percent of skin detached, throat seen by scope, secretions, planned transfer distance
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Society of Dermatology Hospitalists: Stevens-Johnson syndrome supportive care
- *Documents:* [Society of Dermatology Hospitalists supportive care guidelines for the management of…](https://doi.org/10.1016/j.jaad.2020.02.066) (2020); [Managing respiratory complications in Stevens-Johnson Syndrome and Toxic Epidermal Necrolysis](https://doi.org/10.1111/ijd.15888) (2022)
- <sub>`dermat-235`, checked by an AI acting as a specialist</sub>

**Stop every nonessential drug now for a new rash with skin pain or mouth sores?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop all nonessential recent drugs / Stop the likeliest culprit and substitute essential drugs
- *It depends on:* start date of each drug, skin tenderness, eye or mouth or genital sores, fever, target or dusky spots, drug alternatives
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Society of Dermatology Hospitalists: Stevens-Johnson syndrome supportive care
- *Documents:* [Society of Dermatology Hospitalists supportive care guidelines for the management of…](https://doi.org/10.1016/j.jaad.2020.02.066) (2020)
- <sub>`dermat-053`, checked by an AI acting as a specialist</sub>

**Get eye and genital exams on day one of Stevens-Johnson syndrome without symptoms there?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Eye and genital specialist exams today / Eye exam today and bedside genital check / Transfer where both are available
- *It depends on:* eye redness or membranes, able to report pain, sedated or ventilated, genital sores or painful urination, sex and age, specialist on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Society of Dermatology Hospitalists: Stevens-Johnson syndrome supportive care
- *Documents:* [Society of Dermatology Hospitalists supportive care guidelines for the management of…](https://doi.org/10.1016/j.jaad.2020.02.066) (2020)
- <sub>`dermat-236`, checked by an AI acting as a specialist</sub>

**Is a child's severe mouth, eye and genital sore rash from infection or from a drug?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Admit, test and treat for Mycoplasma / Stop all suspect drugs and treat as Stevens-Johnson syndrome / Do both until tests return / Add a short steroid course
- *It depends on:* recent cough or fever, drugs in the past two months, little skin involved, lung X-ray or swab, eye damage, ability to drink
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: Mycoplasma pneumoniae infection
- <sub>`dermat-237`, checked by an AI acting as a specialist</sub>

**Is the chance of death in toxic epidermal necrolysis high enough to discuss limits of care now?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Full burn or intensive care, talk again in days / Time-limited trial of intensive care with an agreed review / Comfort-focused care if it fits the person's wishes
- *It depends on:* age, percent of skin detached, heart rate, blood urea and bicarbonate and glucose, cancer, dialysis, known wishes
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* Society of Dermatology Hospitalists: Stevens-Johnson syndrome supportive care
- *Documents:* [SCORTEN and Alternative Models for Predicting In-Hospital Mortality in Stevens-Johnson…](https://doi.org/10.1111/ijd.70790) (2026)
- <sub>`dermat-255`, draft</sub>

**Add an immune drug to supportive care for toxic epidermal necrolysis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Supportive care alone / Cyclosporine / Etanercept / Steroid with or without immune globulin
- *It depends on:* days since onset, still progressing, active infection, kidney function, percent detached, HIV
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Also faced in:* [Plastic surgery and burns](plastic-surgery-and-burns.md)
- <sub>`dermat-055`, checked by an AI acting as a specialist</sub>

**Which unit should care for a patient with widespread skin loss from a drug tonight?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* burn center now / intensive care here with skin and eye teams / stabilize here, then transfer
- *It depends on:* skin surface detached and rate of spread, airway or breathing, age and heart or kidney disease, local wound and eye care skills, travel risk, blood infection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Society of Dermatology Hospitalists: Stevens-Johnson supportive care; American Burn Association: burn center referral
- *Documents:* [Society of Dermatology Hospitalists supportive care guidelines for the management of…](https://doi.org/10.1016/j.jaad.2020.02.066) (2020)
- <sub>`dermat-282`, draft</sub>

**Which follow-up to book when a Stevens-Johnson syndrome survivor goes home?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Eye clinic within weeks plus dermatology / Add gynecology or urology, lung and mental health visits / Primary care with return instructions
- *It depends on:* eye damage in hospital, genital sores, breathlessness, low mood or nightmares, culprit drug list given, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Society of Dermatology Hospitalists: Stevens-Johnson syndrome supportive care
- *Documents:* [Society of Dermatology Hospitalists supportive care guidelines for the management of…](https://doi.org/10.1016/j.jaad.2020.02.066) (2020)
- <sub>`dermat-238`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Sun-related rash</b> (1)</summary>

**Send a person with a repeated sun rash for light testing, or treat first?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Treat with sun protection and steroid cream first / Lupus antibodies and porphyrin tests / Light and photopatch testing / Stop a suspect drug and recheck
- *It depends on:* minutes or hours to onset, fading over summer, drugs and sunscreens used, rash under clothing, lupus signs, pain without rash
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`dermat-268`, draft</sub>

</details>

<details>
<summary><b>Suspicious skin lesion</b> (11)</summary>

**Add total body photos to skin exams for a person with many moles?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Skin exams alone / Total body photos plus exams / Total body photos plus serial dermoscopy
- *It depends on:* number of moles, atypical moles, past or family melanoma, skin type, number of past harmless biopsies, access to imaging clinic
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: cutaneous melanoma
- <sub>`dermat-239`, checked by an AI acting as a specialist</sub>

**Enroll a person at raised risk of melanoma in regular full skin exams?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Regular dermatologist exams / One baseline exam then self-checks / No routine exams
- *It depends on:* prior melanoma, number of moles, atypical moles, family history, immune suppression, sunburn or tanning bed history
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* USPSTF: skin cancer screening; NCCN: cutaneous melanoma
- *Documents:* [Screening for Skin Cancer: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2023.4342) (2023)
- <sub>`dermat-056`, checked by an AI acting as a specialist</sub>

**Bring a patient in after a photo-only referral, or give treatment advice from the photos?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Advise from photos / Routine visit / Urgent visit / Ask for better photos
- *It depends on:* image quality, lesion or rash, possible cancer, skin tone, distance to clinic, symptoms such as fever or pain
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Telemedicine Association: teledermatology; AAD: teledermatology
- <sub>`dermat-057`, checked by an AI acting as a specialist</sub>

**See a transplant recipient with a new skin growth within two weeks?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Visit within two weeks / Photo review first, then set the visit / Next routine transplant skin visit
- *It depends on:* time since transplant, growth speed, pain or bleeding, past skin cancer, organ and drugs taken, head or neck site
- *AI:* ● recommends. Today: early research
- *Guidance to check:* International Immunosuppression and Transplant Skin Cancer Collaborative: visit triage
- *Documents:* [Dermatology Scheduling Triage of Transplant Patients and Transplant Candidates to Improve…](https://doi.org/10.3389/ti.2025.14711) (2025)
- <sub>`dermat-240`, checked by an AI acting as a specialist</sub>

**Biopsy a child's dark nail streak or watch it?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Photo and dermoscopy every few months / Nail matrix biopsy / Pediatric skin expert review
- *It depends on:* age, single or many nails, change in width or color, whole nail involved, pigment on nail fold, nail splitting
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`dermat-241`, checked by an AI acting as a specialist</sub>

**Biopsy a mole that changes during pregnancy, or recheck it?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Biopsy now under local anesthetic / Dermoscopy recheck within weeks / Reassure when change is only stretching
- *It depends on:* new color or border change, even stretching with the belly, bleeding or nodule, dermoscopy pattern, past melanoma, weeks pregnant
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: melanoma
- *Documents:* [Expert Recommendations for the Diagnosis, Management and Follow-Up of Atypical Melanocytic…](https://doi.org/10.5826/dpc.16s2a8293) (2026)
- <sub>`dermat-242`, checked by an AI acting as a specialist</sub>

**Biopsy a new pink or blue skin nodule now, or treat it as a cyst or boil first?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Full-depth biopsy within days / Dermoscopy by an expert this week / Treat and recheck within two weeks
- *It depends on:* weeks of growth, firm and raised, bleeding, age, past melanoma or immune suppression, vessels seen on dermoscopy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: melanoma; NCCN: Merkel cell carcinoma
- <sub>`dermat-243`, checked by an AI acting as a specialist</sub>

**Biopsy an atypical mole now, or watch it with repeat dermoscopy?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Biopsy now / Repeat dermoscopy in about three months / Return to routine exams
- *It depends on:* dermoscopy pattern, change since last photo, lesion size, body site, prior melanoma, differs from other moles
- *AI:* ● recommends. Today: authorized product, such as Nevisense
- *Guidance to check:* AAD: melanoma; NCCN: cutaneous melanoma
- <sub>`dermat-058`, checked by an AI acting as a specialist</sub>

**Biopsy the nail matrix for a dark streak in one nail?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Nail matrix biopsy / Photograph and recheck / Reassure
- *It depends on:* age, streak width and color change, pigment on nail fold, nail splitting, single or many nails, injury
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: cutaneous melanoma
- *Documents:* [Experience-based recommendations for the diagnosis and management of early-stage nail unit…](https://doi.org/10.1111/jdv.70790) (2026)
- <sub>`dermat-059`, checked by an AI acting as a specialist</sub>

**Biopsy a spot that an AI tool flags but the clinician thinks is harmless?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Biopsy / Expert dermoscopy review / Photo and recheck in about three months / Trust the exam and reassure
- *It depends on:* tool's cleared use, skin tone, body site, dermoscopy findings, history of change, past skin cancer
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: augmented intelligence
- <sub>`dermat-245`, checked by an AI acting as a specialist</sub>

**Cut wider or watch when a mole with atypia reaches the biopsy edge?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Re-excise with a small margin / Watch with photos when no pigment remains / Expert second read first
- *It depends on:* grade of atypia, pigment still visible, pathologist's worry about melanoma, partial or full sample, past melanoma, body site
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Melanoma Prevention Working Group: dysplastic nevi
- <sub>`dermat-246`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Sweet syndrome</b> (1)</summary>

**How far to search for blood cancer after a biopsy shows Sweet syndrome?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Blood count, smear and usual cancer screening / Add bone marrow exam / Add UBA1 gene test in an older man / Stop a suspect drug and repeat counts
- *It depends on:* anemia or low platelets, age and sex, large red cells, growth factor or other new drug, recent infection or pregnancy, bowel disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`dermat-269`, draft</sub>

</details>

<details>
<summary><b>Syphilis rash</b> (1)</summary>

**Is a rash on the trunk, palms and soles secondary syphilis that should be treated today?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Send blood tests and treat today / Test and await results / Test, treat and arrange spinal fluid or eye exam
- *It depends on:* palm and sole spots, recent genital sore, sexual exposure, HIV status, pregnancy, eye or hearing or nerve symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: syphilis
- <sub>`dermat-067`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Undiagnosed inpatient rash</b> (2)</summary>

**Transfer an inpatient with a severe unexplained rash, or manage with remote dermatology advice?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop suspect drugs at once and transfer now to a burn or dermatology center / Stop suspect drugs, same-day remote advice and biopsy here / Stop suspect drugs, next-day remote advice when stable with no danger signs
- *It depends on:* skin pain and percent of skin detached, mouth or eye sores, fever or unstable vital signs, new drugs in the past 8 weeks, organ tests, immune suppression, photo quality and biopsy on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAD: teledermatology
- <sub>`dermat-267`, draft</sub>

**Which hospital rash should the consulting dermatologist see first?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* see within hours / see today / answer with photos and advice first
- *It depends on:* skin pain or blisters, fever, mouth or eye involvement, purple or black areas, new drug in recent weeks, immune suppression
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Society of Dermatology Hospitalists: inpatient dermatology consultation
- <sub>`dermat-281`, draft</sub>

</details>

<details>
<summary><b>Vitiligo</b> (3)</summary>

**Offer grafting for vitiligo patches that no longer respond to cream and light?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cell or tissue grafting plus light therapy / Try a JAK inhibitor first / Another course of targeted light / Camouflage and no more treatment
- *It depends on:* months without new spots, segmental or not, body site, new spots at injury sites, keloid history, JAK treatment tried
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Canadian expert panel: vitiligo
- *Documents:* [Canadian Consensus Guidelines for the Management of Vitiligo](https://doi.org/10.1007/s13555-025-01402-5) (2025)
- <sub>`dermat-247`, checked by an AI acting as a specialist</sub>

**Start a systemic drug for spreading vitiligo, or stay with cream and light therapy?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Topical JAK inhibitor or steroid cream plus light therapy / Oral JAK inhibitor / Short oral steroid pulses plus light therapy / Camouflage and no treatment
- *It depends on:* speed of spread, body area, face involved, age, segmental pattern, clot and infection risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: ruxolitinib cream label; FDA: upadacitinib label
- *Documents:* [Canadian Consensus Guidelines for the Management of Vitiligo](https://doi.org/10.1007/s13555-025-01402-5) (2025); [7 Dermatology Headlines You Missed in November 2026](https://www.hcplive.com/view/7-dermatology-headlines-you-missed-november-2026) (2026)
- <sub>`dermat-060`, checked by an AI acting as a specialist</sub>

**Which cream for new facial vitiligo in a young child?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Tacrolimus or pimecrolimus / Short course of steroid cream / Ruxolitinib cream, off label if under 12 / Add light therapy
- *It depends on:* age, eyelids involved, body area, speed of spread, eczema, steroid cream already used
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: ruxolitinib cream label; Canadian expert panel: vitiligo
- *Documents:* [Canadian Consensus Guidelines for the Management of Vitiligo](https://doi.org/10.1007/s13555-025-01402-5) (2025)
- <sub>`dermat-248`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Warts and molluscum</b> (7)</summary>

**Call child protection for genital or anal warts in a young child?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Report to child protection now / Same-week child abuse specialist exam, then decide / Treat and follow when age and history explain it
- *It depends on:* child's age, what the child says, behavior change, other injuries or infections, warts on caregivers or at birth, caregivers present
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: child sexual abuse evaluation; CDC: sexual assault or abuse of children
- <sub>`dermat-249`, checked by an AI acting as a specialist</sub>

**Biopsy molluscum-like bumps in a person with advanced HIV before treating them?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Biopsy with fungal culture and blood cryptococcal antigen today / Treat as molluscum and start HIV drugs / Admit for full infection tests
- *It depends on:* CD4 count, fever or headache, cough, how fast bumps appeared, travel or region, HIV drugs taken
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: opportunistic infections in HIV
- <sub>`dermat-250`, checked by an AI acting as a specialist</sub>

**Leave, freeze or treat with acid an ordinary hand or foot wart?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Salicylic acid at home / Freeze with liquid nitrogen / Both together / Leave alone and recheck
- *It depends on:* age and pain tolerance, months present, pain on walking, number, diabetes or poor circulation, immune suppression
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: common warts
- <sub>`dermat-251`, checked by an AI acting as a specialist</sub>

**Prescribe a home cream or do an office procedure for external genital warts?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home imiquimod, podofilox or sinecatechins / Office freezing or acid / Surgical removal / Wait and watch
- *It depends on:* site and size, number, pregnancy, ability to see and reach warts, HIV or immune suppression, doubtful or pigmented look
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: human papillomavirus and anogenital warts
- *Documents:* [STI treatment guidelines wall chart](https://www.CDC.gov/std/treatment-guidelines/wall-chart.pdf)
- <sub>`dermat-252`, checked by an AI acting as a specialist</sub>

**Remove genital warts during pregnancy or wait until after birth?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Freezing or office acid / Surgical removal / Wait until after birth
- *It depends on:* trimester, size and bleeding, blockage of the birth canal, discomfort, past treatment, HIV status
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: human papillomavirus and anogenital warts
- <sub>`dermat-253`, checked by an AI acting as a specialist</sub>

**Treat molluscum in a child, or wait for it to clear?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Wait and treat surrounding eczema / Cantharidin in the office / Berdazimer gel at home / Scrape or freeze a few
- *It depends on:* age, number and sites, eczema around bumps, eyelid or genital sites, bacterial infection, school or family distress
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: molluscum contagiosum; FDA: berdazimer gel label
- <sub>`dermat-254`, checked by an AI acting as a specialist</sub>

**Repeat freezing for a wart, space it out, or stop after several sessions?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* repeat in a few weeks / change method / stop and watch / biopsy
- *It depends on:* sessions so far and response, blister or pain last time, site and nerve nearby, age, darker skin at risk of marks, diagnosis still sure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: warts
- <sub>`dermat-310`, draft</sub>

</details>

## Documents behind this page

163 of 305 decisions name a document. When one of these changes, the decisions that use it need another look.

<details>
<summary>See all 108 documents</summary>

| Document | From | Decisions | How far AI read it |
| :--- | :--- | ---: | :--- |
| [Guidelines of care for the management of primary cutaneous melanoma](https://doi.org/10.1016/j.jaad.2018.08.055) (2019) | AAD | 9 | AI read the summary |
| [Guidelines of care for the management of acne vulgaris](https://doi.org/10.1016/j.jaad.2023.12.017) (2024) | AAD | 7 | AI read the summary |
| [Guidelines of care for the management of cutaneous squamous cell carcinoma](https://doi.org/10.1016/j.jaad.2017.10.007) (2018) | AAD | 6 | AI read the summary |
| [Joint AAD-NPF guidelines of care for the management and treatment of psoriasis with biologics](https://doi.org/10.1016/j.jaad.2018.11.057) (2019) | AAD/NPF | 6 | AI read the summary |
| [Guidelines of care for the management of atopic dermatitis in pediatric patients](https://doi.org/10.1016/j.jaad.2026.02.113) (2026) | American Academy of Dermatology | 5 | AI read the summary |
| [Joint American Academy of Dermatology-Hidradenitis Suppurativa Foundation guidelines of care for the management of hidradenitis suppurativa](https://doi.org/10.1016/j.jaad.2026.08.125) (2026) | AAD/HS Foundation | 5 | AI read the summary |
| [Management of Adult Patients With Drug Reaction With Eosinophilia and Systemic Symptoms: A Delphi-Based International Consensus](https://doi.org/10.1001/jamadermatol.2023.4450) (2024) | International Delphi expert consensus | 5 | AI read the summary |
| [Society of Dermatology Hospitalists supportive care guidelines for the management of Stevens-Johnson syndrome/toxic epidermal necrolysis in adults](https://doi.org/10.1016/j.jaad.2020.02.066) (2020) | Society of Dermatology Hospitalists | 5 | AI read the summary |
| [Clinical Care of Scabies](https://www.cdc.gov/scabies/hcp/clinical-care/index.html) | CDC | 4 | AI saw it only in search results |
| [Clinical Practice Guideline for the Management of Infantile Hemangiomas](https://doi.org/10.1542/peds.2018-3475) (2019) | AAP | 4 | AI read the summary |
| [Guidelines of care for the management of basal cell carcinoma](https://doi.org/10.1016/j.jaad.2017.10.006) (2018) | AAD | 4 | AI read the summary |
| [Management of Immune-Related Adverse Events in Patients Treated With Immune Checkpoint Inhibitor Therapy: ASCO Guideline Update](https://doi.org/10.1200/jco.21.01440) (2021) | ASCO | 4 | AI read the summary |
| [Merkel Cell Carcinoma, Version 1.2018, NCCN Clinical Practice Guidelines in Oncology](https://doi.org/10.6004/jnccn.2018.0055) (2018) | NCCN | 4 | AI read the summary |
| [Practice guidelines for the diagnosis and management of skin and soft tissue infections: 2014 update by the Infectious Diseases Society of America](https://doi.org/10.1093/cid/ciu444) (2014) | IDSA | 4 | AI read the summary |
| [Systemic Therapy for Melanoma: ASCO Guideline Update](https://doi.org/10.1200/jco.23.01136) (2023) | ASCO | 4 | AI read the summary |
| [Canadian Consensus Guidelines for the Management of Vitiligo](https://doi.org/10.1007/s13555-025-01402-5) (2025) | Canadian expert panel | 3 | AI read the summary |
| [Chronic Pruritus in Dermatological Practice: Recommendations from the SIDeMaST Skin Allergy Study Group](https://doi.org/10.5826/dpc.16s2a7925) (2026) | Italian dermatology society group | 3 | AI read the summary |
| [Consensus Guidelines for Staging and Surveillance Imaging in Cutaneous Squamous Cell Carcinoma](https://doi.org/10.1001/jamadermatol.2026.2163) (2026) | US multidisciplinary Delphi panel | 3 | AI read the summary |
| [Definitive and Postoperative Radiation Therapy for Basal and Squamous Cell Cancers of the Skin: Executive Summary of an American Society for Radiation Oncology Clinical Practice Guideline](https://doi.org/10.1016/j.prro.2019.10.014) (2020) | ASTRO | 3 | AI read the summary |
| [Expert Recommendations for the Diagnosis, Management and Follow-Up of Atypical Melanocytic Lesions and Melanoma in Special Populations](https://doi.org/10.5826/dpc.16s2a8293) (2026) | GIDO (Italy) | 3 | AI read the summary |
| [Focused update: Guidelines of care for the management of atopic dermatitis in adults](https://doi.org/10.1016/j.jaad.2025.05.1386) (2025) | American Academy of Dermatology | 3 | AI read the summary |
| [Guidelines of care for the management of atopic dermatitis in adults with phototherapy and systemic therapies](https://doi.org/10.1016/j.jaad.2023.08.102) (2024) | American Academy of Dermatology | 3 | AI read the summary |
| [Guidelines of care for the management of atopic dermatitis in adults with topical therapies](https://doi.org/10.1016/j.jaad.2022.12.029) (2023) | American Academy of Dermatology | 3 | AI read the summary |
| [Icotyde (icotrokinra) Receives FDA Approval for Moderate-to-Severe Plaque Psoriasis](https://www.consultant360.com/fda-alerts/icotyde-icotrokinra-receives-fda-approval-moderate-severe-plaque-psoriasis) (2026) | Consultant360 (FDA approval news) | 3 | AI saw it only in search results |
| [Management of advanced mycosis fungoides and Sézary Syndrome: International Recommendations for systemic treatments and allogeneic hematopoietic cell transplantation from the European Hematology Association, the EORTC Cutaneous Lymphoma Tumours Group, the International Society for Cutaneous Lymphoma, and the Lymphoma Working Party of the EBMT](https://doi.org/10.1002/hem3.70505) (2026) | EHA, EORTC, ISCL and EBMT | 3 | AI read the summary |
| [Canadian Expert Consensus Recommendations on the Use of Photodynamic Therapy in Actinic Keratosis](https://doi.org/10.1007/s13555-026-01949-x) (2026) | Canadian expert panel | 2 | AI read the summary |
| [Cutaneous T-cell lymphomas and dupilumab for atopic dermatitis: A systematic review and expert consensus](https://doi.org/10.1111/jdv.70407) (2026) | International expert panel | 2 | AI read the summary |
| [Delphi Consensus Statement on Treatment of Severe Alopecia Areata in US Adults](https://doi.org/10.1001/jamadermatol.2026.2336) (2026) | US expert panel | 2 | AI read the summary |
| [Delphi consensus on melasma management by international experts and pigmentary disorders society](https://doi.org/10.1111/jdv.70066) (2026) | Pigmentary Disorders Society | 2 | AI read the summary |
| [Diagnosis and management of pemphigus: Recommendations of an international panel of experts](https://doi.org/10.1016/j.jaad.2018.02.021) (2020) | International panel of experts (met at AAD) | 2 | AI read the summary |
| [Evaluation and Surgical Management of Pediatric Cutaneous Melanoma and Atypical Spitz and Non-Spitz Melanocytic Tumors (Melanocytomas): A Report From Children's Oncology Group](https://doi.org/10.1200/jco.24.01154) (2025) | COG | 2 | AI read the summary |
| [Experience-based recommendations for the diagnosis and management of early-stage nail unit melanoma](https://doi.org/10.1111/jdv.70790) (2026) | International expert panel | 2 | AI read the summary |
| [FDA approves treatment for two rare types of non-Hodgkin lymphoma (mogamulizumab)](https://www.fda.gov/news-events/press-announcements/fda-approves-treatment-two-rare-types-non-hodgkin-lymphoma) (2018) | FDA | 2 | AI saw it only in search results |
| [Guidelines of care for the management of actinic keratosis](https://doi.org/10.1016/j.jaad.2021.02.082) (2021) | AAD | 2 | AI read the summary |
| [Joint AAD-NPF guidelines of care for the management and treatment of psoriasis with awareness and attention to comorbidities](https://doi.org/10.1016/j.jaad.2018.11.058) (2019) | AAD/NPF | 2 | AI read the summary |
| [North American clinical practice guidelines for the medical management of hidradenitis suppurativa in special patient populations](https://doi.org/10.1016/j.jaad.2024.11.071) (2025) | North American expert panel | 2 | AI read the summary |
| [Recommendations of the International Society of Geriatric Oncology on skin cancer management in older patients](https://doi.org/10.1016/j.jgo.2023.101502) (2023) | SIOG | 2 | AI read the summary |
| [STI Treatment Guidelines: Ectoparasitic Infections](https://www.cdc.gov/std/treatment-guidelines/ectoparasitic.htm) | CDC | 2 | AI saw it only in search results |
| [Sentinel Lymph Node Biopsy and Management of Regional Lymph Nodes in Melanoma: American Society of Clinical Oncology and Society of Surgical Oncology Clinical Practice Guideline Update](https://doi.org/10.1245/s10434-017-6267-7) (2018) | ASCO and SSO | 2 | AI read the summary |
| [Transformative advances this year and beyond](https://www.dermatologytimes.com/view/transformative-advances-this-year-and-beyond) (2025) | Dermatology Times (FDA approval news) | 2 | AI saw it only in search results |
| [US-Based Delphi Consensus Study on Adjuvant Radiation Therapy in Node-Negative Cutaneous Squamous Cell Carcinoma](https://doi.org/10.1016/j.ijrobp.2026.09.022) (2026) | US Delphi panel | 2 | AI read the summary |
| [iPLEDGE Risk Evaluation and Mitigation Strategy (REMS)](https://www.fda.gov/drugs/postmarket-drug-safety-information-patients-and-providers/ipledge-risk-evaluation-and-mitigation-strategy-rems) (2026) | FDA | 2 | AI saw it only in search results |
| [2025 American College of Rheumatology (ACR) Guideline for the Treatment of Systemic Lupus Erythematosus](https://doi.org/10.1002/art.43452) (2026) | ACR (rheumatology) | 1 | AI opened the full text |
| [7 Dermatology Headlines You Missed in November 2026](https://www.hcplive.com/view/7-dermatology-headlines-you-missed-november-2026) (2026) | HCPLive (news) | 1 | AI saw it only in search results |
| [ACR Appropriateness Criteria® Soft Tissue Masses: 2022 Update](https://doi.org/10.1016/j.jacr.2023.02.009) (2023) | ACR (radiology) | 1 | AI read the summary |
| [AGA Clinical Practice Guideline on the Prevention and Treatment of Hepatitis B Virus Reactivation in At-Risk Individuals](https://doi.org/10.1053/j.gastro.2024.11.008) (2025) | AGA | 1 | AI read the summary |
| [American College of Rheumatology, American Academy of Dermatology, Rheumatologic Dermatology Society, and American Academy of Ophthalmology 2020 Joint Statement on Hydroxychloroquine Use With Respect to Retinal Toxicity](https://doi.org/10.1002/art.41683) (2021) | ACR, AAD, Rheumatologic Dermatology Society and AAO | 1 | AI read the summary |
| [Antibiotic Prophylaxis for Dermatologic Surgery. Part 1: Indications, Guidelines, and Special Populations](https://doi.org/10.1016/j.jaad.2026.09.053) (2026) | JAAD review | 1 | AI read the summary |
| [Atopic dermatitis (eczema) guidelines: 2023 American Academy of Allergy, Asthma and Immunology/American College of Allergy, Asthma and Immunology Joint Task Force on Practice Parameters GRADE- and Institute of Medicine-based recommendations](https://doi.org/10.1016/j.anai.2023.11.009) (2024) | AAAAI/ACAAI Joint Task Force | 1 | AI read the summary |
| [Care of Congenital Melanocytic Nevi in Newborns and Infants: Review and Management Recommendations](https://doi.org/10.1542/peds.2021-051536) (2021) | Pediatric dermatology expert group | 1 | AI read the summary |
| [Consensus Statement for the Management and Treatment of Port-Wine Birthmarks in Sturge-Weber Syndrome](https://doi.org/10.1001/jamadermatol.2020.4226) (2021) | US expert panel | 1 | AI read the summary |
| [Consensus Statement for the Management and Treatment of Sturge-Weber Syndrome: Neurology, Neuroimaging, and Ophthalmology Recommendations](https://doi.org/10.1016/j.pediatrneurol.2021.04.013) (2021) | US expert panel | 1 | AI read the summary |
| [Consensus recommendations for the use of retinoids in ichthyosis and other disorders of cornification in children and adolescents](https://doi.org/10.1111/pde.14408) (2021) | Pediatric Dermatology Research Alliance | 1 | AI read the summary |
| [Consensus-Based Recommendations on the Prevention of Squamous Cell Carcinoma in Solid Organ Transplant Recipients: A Delphi Consensus Statement](https://doi.org/10.1001/jamadermatol.2021.3180) (2021) | International Delphi panel | 1 | AI read the summary |
| [Considerations for Genital Psoriasis Care Across Age Groups: A Modified Delphi Consensus Initiative from the Genital Psoriasis Wellness Consortium](https://doi.org/10.1007/s40257-026-01035-0) (2026) | Genital Psoriasis Wellness Consortium | 1 | AI read the summary |
| [Dermatofibrosarcoma Protuberans, Version 1.2025, NCCN Clinical Practice Guidelines In Oncology](https://doi.org/10.6004/jnccn.2025.0001) (2025) | NCCN | 1 | AI read the summary |
| [Dermatology Scheduling Triage of Transplant Patients and Transplant Candidates to Improve Early Diagnosis and Prevention of Skin Cancer: International Immunosuppression and Transplant Skin Cancer Collaborative Expert Consensus Recommendations](https://doi.org/10.3389/ti.2025.14711) (2025) | ITSCC | 1 | AI read the summary |
| [Developing expert consensus for the use of hedgehog inhibitors in basal cell nevus syndrome](https://doi.org/10.1007/s00403-024-03157-z) (2024) | Expert panel | 1 | AI saw it only in search results |
| [Diagnosis and Management of Tickborne Rickettsial Diseases: Rocky Mountain Spotted Fever and Other Spotted Fever Group Rickettsioses, Ehrlichioses, and Anaplasmosis - United States](https://doi.org/10.15585/mmwr.rr6502a1) (2016) | CDC | 1 | AI read the summary |
| [Diagnosis and Management of Vulvar Skin Disorders: ACOG Practice Bulletin, Number 224](https://doi.org/10.1097/aog.0000000000003944) (2020) | ACOG | 1 | AI read the summary |
| [EA6174/STAMP Clinical Trial Results Summary](https://ecog-acrin.org/wp-content/uploads/2026/01/EA6174_ClinTrialResultsSumm_EA-Web_v.12Dec2025.pdf) (2025) | ECOG-ACRIN | 1 | AI saw it only in search results |
| [Evaluating the Clinical Efficacy, Utility, and Role of the 40-Gene Expression Profiling Test in Assessing Prognosis of Cutaneous Squamous Cell Carcinoma: An Expert Consensus Panel](https://doi.org/10.36849/JDD.9901) (2026) | Expert consensus panel | 1 | AI read the summary |
| [Evidence-Based Clinical Practice Guidelines for Extramammary Paget Disease](https://doi.org/10.1001/jamaoncol.2021.7148) (2022) | International expert panel | 1 | AI read the summary |
| [Expert Consensus on the Use of Prognostic Gene Expression Profiling Tests for the Management of Cutaneous Melanoma: Consensus from the Skin Cancer Prevention Working Group](https://doi.org/10.1007/s13555-022-00709-x) (2022) | Skin Cancer Prevention Working Group | 1 | AI read the summary |
| [FDA Approves Ameluz Red Light PDT for Superficial Basal Cell Carcinoma, news report](https://www.dermatologytimes.com/view/fda-approves-ameluz-red-light-pdt-for-superficial-basal-cell-carcinoma) (2026) | FDA | 1 | AI saw it only in search results |
| [FDA Approves First Oral Drug Indicated to Treat Dermatomyositis in Adults](https://www.fda.gov/news-events/press-announcements/fda-approves-first-oral-drug-indicated-treat-dermatomyositis-adults) (2026) | FDA | 1 | AI saw it only in search results |
| [FDA Approves Updated Cosibelimab Label in Cutaneous Squamous Cell Carcinoma, news report](https://www.cancernetwork.com/view/fda-approves-updated-cosibelimab-label-in-cutaneous-squamous-cell-carcinoma) (2025) | FDA | 1 | AI saw it only in search results |
| [FDA approval of Olumiant (baricitinib) for patients 12 and older with severe alopecia areata](https://investor.lilly.com/node/54961) (2026) | Eli Lilly (company release) | 1 | AI saw it only in search results |
| [FDA approves Anzupgo for teens with chronic hand eczema](https://www.healio.com/news/dermatology/20261214/fda-approves-anzupgo-for-teens-with-chronic-hand-eczema) (2026) | Healio (FDA approval news) | 1 | AI saw it only in search results |
| [FDA approves immunotherapy for relapsed or refractory cutaneous T-cell lymphoma (denileukin diftitox-cxdl), news report](https://ascopost.com/articles/2024/08-august/fda-approves-immunotherapy-for-relapsed-or-refractory-ctcl/) (2024) | FDA | 1 | AI saw it only in search results |
| [FDA grants accelerated approval to vusolimogene oderparepvec-wtpg in combination with nivolumab for melanoma, news report](https://www.ons.org/publications-research/voice/news-views/08-2026/fda-grants-accelerated-approval-vusolimogene-oderparepvec-wtpg-combination-nivolumab-melanoma) (2026) | FDA | 1 | AI saw it only in search results |
| [Full Guidelines-From the Medical Board of the National Psoriasis Foundation: Perioperative management of systemic immunomodulatory agents in patients with psoriasis and psoriatic arthritis](https://doi.org/10.1016/j.jaad.2024.03.008) (2024) | National Psoriasis Foundation | 1 | AI read the summary |
| [Genetic/Familial High-Risk Assessment guidelines](https://www.nccn.org) | NCCN | 1 | AI saw it only in search results |
| [Guideline No. 452: Diagnosis and Management of Intrahepatic Cholestasis of Pregnancy](https://doi.org/10.1016/j.jogc.2024.102618) (2024) | SOGC | 1 | AI read the summary |
| [Guidelines for diagnostic testing in adults with presumed atopic dermatitis refractory to treatment](https://doi.org/10.1016/j.jaad.2026.07.039) (2026) | American Academy of Dermatology | 1 | AI read the summary |
| [Home- vs Office-Based Narrowband UV-B Phototherapy for Patients With Psoriasis: The LITE Randomized Clinical Trial](https://doi.org/10.1001/jamadermatol.2024.3897) (2024) | LITE trial investigators | 1 | AI read the summary |
| [ISCL/EORTC-CLTG/USCLC recommendations for the diagnosis, staging and treatment of early-stage paediatric mycosis fungoides: a modified Delphi consensus. Part two: treatment](https://doi.org/10.1093/bjd/ljaf198) (2025) | ISCL, EORTC and USCLC | 1 | AI read the summary |
| [Joint AAD-NPF Guidelines of care for the management and treatment of psoriasis with topical therapy and alternative medicine modalities for psoriasis severity measures](https://doi.org/10.1016/j.jaad.2020.07.087) (2021) | AAD/NPF | 1 | AI read the summary |
| [Joint position statement from the National Psoriasis Foundation Medical Board and the International Psoriasis Council on routine testing for latent tuberculosis infection prior to and during treatment of psoriasis patients with interleukin 17 or interleukin 23 inhibitors](https://doi.org/10.1016/j.jaad.2025.11.033) (2026) | National Psoriasis Foundation and International Psoriasis Council | 1 | AI read the summary |
| [Long-Term Efficacy of Guideline-Followed Treatment in Patients with Livedoid Vasculopathy: A Single-Center Study](https://doi.org/10.1177/21621918251395013) (2026) | University of Muenster | 1 | AI read the summary |
| [Low-Dose Oral Minoxidil Initiation for Patients With Hair Loss: An International Modified Delphi Consensus Statement](https://doi.org/10.1001/jamadermatol.2024.4593) (2025) | International expert panel | 1 | AI read the summary |
| [Management of Chronic Generalized Pustular Psoriasis: A Review and Expert Opinion](https://doi.org/10.1177/24755303251318976) (2025) | Journal of Psoriasis and Psoriatic Arthritis (expert opinion) | 1 | AI read the summary |
| [Managing respiratory complications in Stevens-Johnson Syndrome and Toxic Epidermal Necrolysis](https://doi.org/10.1111/ijd.15888) (2022) | International Journal of Dermatology (review) | 1 | AI read the summary |
| [NCCN Guidelines Insights: Primary Cutaneous Lymphomas, Version 2.2020](https://doi.org/10.6004/jnccn.2020.0022) (2020) | NCCN | 1 | AI read the summary |
| [NCCN Guidelines® Insights: Merkel Cell Carcinoma, Version 1.2024](https://doi.org/10.6004/jnccn.2024.0002) (2024) | NCCN | 1 | AI read the summary |
| [Necrotizing soft-tissue infections survival guide in adult patients: A position statement by the Global Alliance for Infections in Surgery](https://doi.org/10.1097/ta.0000000000004833) (2026) | Global Alliance for Infections in Surgery | 1 | AI read the summary |
| [Neonatal epidermolysis bullosa: a clinical practice guideline](https://doi.org/10.1093/bjd/ljae006) (2024) | International EB panel | 1 | AI read the summary |
| [Nonsurgical skin cancer care: new approvals, news report](https://www.hcplive.com/view/nonsurgical-skin-cancer-care-new-approvals-todd-schlesinger-md) (2026) | FDA | 1 | AI saw it only in search results |
| [Perioperative Management of Antithrombotic Therapy: An American College of Chest Physicians Clinical Practice Guideline](https://doi.org/10.1016/j.chest.2022.07.025) (2022) | CHEST | 1 | AI read the summary |
| [Personalised decision making to predict absolute metastatic risk in cutaneous squamous cell carcinoma: development and validation of a clinico-pathological model](https://doi.org/10.1016/j.eclinm.2023.102150) (2023) | EClinicalMedicine (validation study) | 1 | AI read the summary |
| [Practical approaches for diagnosis and management of prurigo nodularis: United States expert panel consensus](https://doi.org/10.1016/j.jaad.2020.07.025) (2021) | United States expert panel | 1 | AI read the summary |
| [Recommended guidelines for screening for underlying malignancy in extramammary Paget's disease based on anatomic subtype](https://doi.org/10.1016/j.jaad.2024.07.1531) (2025) | Expert panel | 1 | AI read the summary |
| [Revised diagnostic criteria for neurofibromatosis type 1 and Legius syndrome: an international consensus recommendation](https://doi.org/10.1038/s41436-021-01170-5) (2021) | International NF1 consensus group | 1 | AI read the summary |
| [SCORTEN and Alternative Models for Predicting In-Hospital Mortality in Stevens-Johnson Syndrome and Toxic Epidermal Necrolysis: A Systematic Review and Meta-Analysis](https://doi.org/10.1111/ijd.70790) (2026) | International Journal of Dermatology (systematic review) | 1 | AI read the summary |
| [STI treatment guidelines wall chart](https://www.CDC.gov/std/treatment-guidelines/wall-chart.pdf) | CDC | 1 | AI saw it only in search results |
| [Screening for Skin Cancer: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2023.4342) (2023) | USPSTF | 1 | AI read the summary |
| [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021) | CDC | 1 | AI opened the full text |
| [Skin Cancer Surveillance Program for Solid Organ Transplant Recipients](https://doi.org/10.1001/jamadermatol.2025.3890) (2025) | Kaiser Permanente Northern California (cohort study) | 1 | AI read the summary |
| [Society for Maternal-Fetal Medicine Consult Series #53: Intrahepatic cholestasis of pregnancy: Replaces Consult #13, April 2011](https://doi.org/10.1016/j.ajog.2020.11.002) (2021) | SMFM | 1 | AI read the summary |
| [Summation and recommendations for the safe and effective use of topical and oral minoxidil](https://doi.org/10.1016/j.jaad.2025.04.016) (2025) | US hair expert group | 1 | AI read the summary |
| [Swiss Practice Recommendations for Chronic Prurigo Including Prurigo Nodularis](https://doi.org/10.1111/ijd.70533) (2026) | International Journal of Dermatology (Swiss experts) | 1 | AI read the summary |
| [The Infantile Hemangioma Referral Score: A Validated Tool for Physicians](https://doi.org/10.1542/peds.2019-1628) (2020) | Pediatrics (validation study) | 1 | AI read the summary |
| [The management of encephalitis: clinical practice guidelines by the Infectious Diseases Society of America](https://doi.org/10.1086/589747) (2008) | IDSA | 1 | AI read the summary |
| [Translating the 2019 AAD-NPF Guidelines of Care for the Management of Psoriasis in Pediatric Patients](https://doi.org/10.12788/cutis.0115) (2020) | Cutis (review of AAD/NPF guideline) | 1 | AI read the summary |
| [Treatment for central centrifugal cicatricial alopecia-Delphi consensus recommendations](https://doi.org/10.1016/j.jaad.2023.12.073) (2024) | US expert panel | 1 | AI read the summary |
| [Ultrasonography of Superficial Soft-Tissue Masses: Society of Radiologists in Ultrasound Consensus Conference Statement](https://doi.org/10.1148/radiol.211101) (2022) | Society of Radiologists in Ultrasound | 1 | AI read the summary |
| [Using Guidelines of Care to Lower Cardiovascular Risk in Patients with Psoriasis](https://doi.org/10.1016/j.det.2024.02.008) (2024) | Dermatologic Clinics (review) | 1 | AI read the summary |
| [Vaccination recommendations for adults receiving biologics and oral therapies for psoriasis and psoriatic arthritis: Delphi consensus from the medical board of the National Psoriasis Foundation](https://doi.org/10.1016/j.jaad.2023.12.070) (2024) | National Psoriasis Foundation | 1 | AI read the summary |

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Inject, embolize, operate or use a drug for a painful vascular malformation? ([Heart, chest and vascular surgery](heart-chest-and-vascular-surgery.md))
- Order an HLA gene test before starting carbamazepine or allopurinol? ([Medication safety and care transitions](medication-safety-and-care-transitions.md))
- Biopsy painful skin lesions for calciphylaxis, or treat on clinical signs? ([Nephrology](nephrology.md))
- Do a sentinel node biopsy for a thin melanoma? ([Oncology](oncology.md))
- Start propranolol for a baby's hemangioma, or watch it? ([Pediatrics and newborn care](pediatrics-and-newborn-care.md))
- Treat this burn as deep and unlikely to heal within three weeks on its own? ([Plastic surgery and burns](plastic-surgery-and-burns.md))
- Refer, biopsy or watch a skin lesion that looks suspicious for cancer? ([Primary care and prevention](primary-care-and-prevention.md))
- Order a wide cancer search in an adult with new dermatomyositis? ([Rheumatology](rheumatology.md))
