# Nutrition and obesity medicine

[← Medication safety and care transitions](medication-safety-and-care-transitions.md) · [All specialties](README.md) · [Hospital flow and scheduling →](hospital-flow-and-scheduling.md)

[Studies, code and data for this specialty](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/landscape/specialties/nutrition-and-obesity-medicine.md)

**306 decisions across 37 clinical problems.** Open a problem to see its decisions, in order of care.

■ AI acts, a clinician checks samples: 5 · ● AI recommends, the clinician decides: 183 · ▲ AI informs, the clinician decides: 118

AI might help with 279 of these. The other 27 rest on human judgment.

> **Research only. No clinician has reviewed it. Never use it for patient care.** AI wrote it. Each decision says how far it has been checked.

<details>
<summary><b>Adult malnutrition</b> (17)</summary>

**Call the dietitian today after a positive malnutrition screen at admission?**

- *When:* Triage · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Full dietitian assessment today / Start supplements and reassess / Rescreen later in the stay
- *It depends on:* recent weight loss, poor appetite, body mass index, illness severity, expected stay, swallowing problem
- *AI:* ■ acts. Today: validated tools
- *Guidance to check:* ASPEN: nutrition screening and assessment in adults
- <sub>`nutrit-001`, checked by an AI acting as a specialist</sub>

**Send an outpatient with cancer to a dietitian after a positive malnutrition screen?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Dietitian visit before treatment starts / Supplements and advice now with rescreen each cycle / Combined dietitian, speech and symptom clinic visit
- *It depends on:* screening score, weight loss, tumor site, treatment planned, swallowing or bowel symptoms, treatment goals
- *AI:* ■ acts. Today: validated tools
- *Guidance to check:* ASPEN: malnutrition screening in oncology outpatients
- *Documents:* [Malnutrition risk screening in adult oncology outpatients: An ASPEN systematic review and…](https://doi.org/10.1002/jpen.2688) (2024)
- <sub>`nutrit-073`, checked by an AI acting as a specialist</sub>

**Which ward patients should the dietitian see first today?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* See those starting tube or vein feeding first / See by predicted malnutrition risk / Give a standard plan by phone and visit tomorrow
- *It depends on:* days without adequate food, recent weight loss, refeeding risk, surgery date, new tube or vein feeding order, discharge planned today
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASPEN: Malnutrition screening
- <sub>`nutrit-274`, draft</sub>

**Order a three-day food count, or act on poor intake today?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Record intake for up to three days / Start supplements today / Call the dietitian now for a feeding plan
- *It depends on:* meals left uneaten, weight trend, days already poor, staff able to record, discharge date, tube feeding being considered
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: Adult malnutrition
- <sub>`nutrit-276`, draft</sub>

**Diagnose malnutrition when weight is normal or high but muscle looks low?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Diagnose now and start treatment / Measure muscle first / No diagnosis, rescreen on a set date
- *It depends on:* weight lost and over how long, food intake, muscle mass by exam scan or calf size, inflammation or chronic disease, fluid swelling, grip strength
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Global Leadership Initiative on Malnutrition: diagnosis of malnutrition; ASPEN: malnutrition criteria in adults
- *Documents:* [GLIM consensus approach to diagnosis of malnutrition: A 5-year update](https://doi.org/10.1002/jpen.2756) (2025)
- <sub>`nutrit-074`, checked by an AI acting as a specialist</sub>

**Delay major elective surgery to treat malnutrition first?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Go ahead with nutrition support / Delay for oral or tube feeding / Delay for intravenous nutrition
- *It depends on:* weight loss, muscle loss, food intake, cancer timing, operation risk, inflammation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: Strong for Surgery nutrition; ASPEN: appropriate use of parenteral nutrition
- *Documents:* [2027 American Society of Anesthesiologists Practice Advisory for Preoperative Assessment and…](https://doi.org/10.1097/aln.0000000000006371) (2027)
- <sub>`nutrit-002`, checked by an AI acting as a specialist</sub>

**Trust a recorded weight that jumped overnight, or weigh the patient again?**

- *When:* Risk and prognosis · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Weigh again on a zeroed scale / Accept it as fluid change / Use the last reliable weight until rechecked
- *It depends on:* bed or standing scale, linens and equipment on the bed, fluid given, swelling, past weights, drug doses based on weight
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISMP: Accurate patient weights
- <sub>`nutrit-278`, draft</sub>

**Choose a standard or a specialty formula for an adult starting tube feeding?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Standard formula / Energy-dense formula for a fluid limit / Peptide-based formula for poor absorption / Kidney or diabetes formula
- *It depends on:* kidney function and potassium, glucose control, fluid limit, diarrhea or poor absorption, pancreatitis or short bowel, wounds
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: nutrition support in critically ill adults; ACG: nutrition therapy in hospitalized adults
- <sub>`nutrit-075`, checked by an AI acting as a specialist</sub>

**Offer a drug for appetite and weight loss in advanced cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Dietitian counseling alone / Low-dose olanzapine / Short course of progesterone analog or steroid
- *It depends on:* appetite, weight loss, cancer type, expected survival, sedation risk, clot risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: cancer cachexia
- *Documents:* [Cancer Cachexia: ASCO Guideline Rapid Recommendation Update](https://doi.org/10.1200/jco.23.01280) (2023)
- <sub>`nutrit-060`, checked by an AI acting as a specialist</sub>

**Pause planned weight loss when a patient with obesity becomes malnourished or loses muscle?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Pause weight loss and rebuild with protein and exercise / Continue slowly with protein and strength training / Continue as planned with close checks
- *It depends on:* speed of weight loss, muscle strength, obesity drug or surgery, food intake, acute illness, planned operation that needs a lower weight
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: standards of care in overweight and obesity
- *Documents:* [Pharmacologic treatment of obesity in adults: Standards of care in overweight and obesity](https://doi.org/10.1136/bmjdrc-2025-005729) (2026)
- <sub>`nutrit-076`, checked by an AI acting as a specialist</sub>

**Start tube feeding when a ward patient keeps eating less than half of meals?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Food changes plus supplements / Nose tube feeding / Overnight tube feeding with daytime meals
- *It depends on:* days of poor intake, malnutrition severity, swallowing safety, nausea, expected recovery, patient wishes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: nutrition therapy in hospitalized adults
- <sub>`nutrit-003`, checked by an AI acting as a specialist</sub>

**Which next step when a dialysis patient keeps losing weight despite diet advice?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Oral supplements during dialysis / Tube feeding / Intravenous nutrition during dialysis / Treat dialysis dose or illness first
- *It depends on:* recent weight and muscle loss, albumin trend with inflammation, food intake, dialysis dose, depression or stomach symptoms, access type
- *AI:* ● recommends. Today: early research
- *Guidance to check:* KDOQI: nutrition in chronic kidney disease
- *Documents:* [KDOQI Clinical Practice Guideline for Nutrition in CKD: 2020 Update](https://doi.org/10.1053/j.ajkd.2020.05.006) (2020)
- <sub>`nutrit-077`, checked by an AI acting as a specialist</sub>

**Which help when a patient on a nutrition plan runs out of food each month?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Link to benefits and food programs / Prescribe delivered medical meals or produce / Change the plan and risky diabetes drugs to fit uneven meals
- *It depends on:* diabetes drugs that cause low sugar, malnutrition or pregnancy, children at home, benefits already used, cooking space, coverage for meals
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: standards of care in diabetes
- <sub>`nutrit-265`, draft</sub>

**Lift a diabetic, low-salt or soft diet order when a ward patient barely eats?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Move to a regular diet / Ease one limit only / Keep the limit and add supplements
- *It depends on:* amount eaten, reason for the limit, glucose and fluid status, swallow test result, patient's food wishes, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Academy of Nutrition and Dietetics: Individualized diets
- <sub>`nutrit-277`, draft</sub>

**Who gets the one free helper at mealtime on a busy ward?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Help the person who cannot feed themselves / Stagger meal times so all get help / Ask family or trained volunteers / Seat several patients together
- *It depends on:* able to lift and cut food, choking risk, confusion, amount eaten yesterday, family present, pressure wounds
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`nutrit-275`, draft</sub>

**Let a malnourished inpatient eat tonight when a fasting test is postponed again?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Eat now and fast later / Clear fluids only while waiting / Stay fasting for a firm slot / Go ahead without the test
- *It depends on:* hours already without food, new time of the test, sedation planned, diabetes drugs, malnutrition severity, urgency of the test
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: enteral nutrition safe practices; ASA: preoperative fasting
- <sub>`nutrit-078`, checked by an AI acting as a specialist</sub>

**Continue oral supplements after a malnourished patient leaves the hospital?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue with a dietitian review date / Change to fortified food and snacks / Stop at discharge with a weight check
- *It depends on:* malnutrition severity, food intake at discharge, frailty, taste and tolerance, cost and coverage, home support
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: transitions of care in nutrition
- <sub>`nutrit-079`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Adult obesity</b> (10)</summary>

**Refer an adult with obesity to an intensive behavior program, or counsel in clinic?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Intensive multi-session program / Dietitian-led nutrition therapy / Clinic counseling with set follow-up / Program plus an obesity medicine from the start
- *It depends on:* body mass index, weight-related illness, readiness, past attempts, program access, work schedule
- *AI:* ● recommends. Today: early research
- *Guidance to check:* USPSTF: behavioral weight loss interventions in adults; ADA: standards of care in overweight and obesity
- <sub>`nutrit-004`, checked by an AI acting as a specialist</sub>

**Offer weight-gain prevention counseling to a midlife woman whose weight is still healthy?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Brief food and activity counseling now / Program with several visits / Track weight without counseling
- *It depends on:* weight trend, age and menopause stage, activity, diabetes in the family or past pregnancy, eating disorder history, sleep and mood
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Women's Preventive Services Initiative: preventing obesity in midlife women
- *Documents:* [Preventing Obesity in Midlife Women: A Recommendation From the Women's Preventive Services…](https://doi.org/10.7326/M22-0252) (2022)
- <sub>`nutrit-262`, draft</sub>

**Refer an adult with obesity since early childhood for gene testing?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Gene panel now / Genetics or obesity specialist referral first / Treat as common obesity without testing
- *It depends on:* age at onset, constant hunger, family history, vision or kidney problems, extra fingers or toes, learning difficulty
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: standards of care in overweight and obesity
- *Documents:* [Screening, Diagnosis, Evaluation, and Staging of Obesity in Adults: Standards of Care in…](https://doi.org/10.1136/bmjdrc-2026-006247) (2026)
- <sub>`nutrit-080`, checked by an AI acting as a specialist</sub>

**Diagnose obesity from waist size when the body mass index is only in the overweight range?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Diagnose obesity and plan treatment / Measure body fat by scan or bioimpedance first / Record overweight and recheck in a year
- *It depends on:* body mass index, waist-to-height ratio, Asian background, muscular build, age, weight-related illness
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ADA: standards of care in overweight and obesity
- *Documents:* [Screening, Diagnosis, Evaluation, and Staging of Obesity in Adults: Standards of Care in…](https://doi.org/10.1136/bmjdrc-2026-006247) (2026)
- <sub>`nutrit-081`, checked by an AI acting as a specialist</sub>

**Aim for weight loss or for strength alone in an adult over 65 with obesity and weak muscles?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Strength training and protein with stable weight / Slow weight loss plus strength training / Weight loss medicine plus strength training and protein
- *It depends on:* walking speed, grip strength, falls, weight-related illness, protein intake, life expectancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: standards of care in overweight and obesity
- *Documents:* [Pharmacologic treatment of obesity in adults: Standards of care in overweight and obesity](https://doi.org/10.1136/bmjdrc-2025-005729) (2026)
- <sub>`nutrit-082`, checked by an AI acting as a specialist</sub>

**Treat obesity actively now, or watch, when it has caused no illness yet?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start active weight treatment now / Prevent further gain with yearly checks / Treat now only if tests or family history show high risk
- *It depends on:* stage of weight-related harm, body mass index and waist, blood pressure glucose and lipids, family history of diabetes, fitness, patient wishes
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ADA: standards of care in overweight and obesity
- *Documents:* [Screening, Diagnosis, Evaluation, and Staging of Obesity in Adults: Standards of Care in…](https://doi.org/10.1136/bmjdrc-2026-006247) (2026); [Edmonton Obesity Staging System: association with weight history and mortality risk](https://doi.org/10.1139/h11-058) (2011)
- <sub>`nutrit-254`, draft</sub>

**Change a long-term drug that is causing weight gain?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch to a drug with less weight gain / Keep it and add weight treatment / Taper with the prescriber
- *It depends on:* drug and start date, amount gained, stability of the treated illness, available alternatives, withdrawal risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: standards of care in overweight and obesity
- *Documents:* [Pharmacologic treatment of obesity in adults: Standards of care in overweight and obesity](https://doi.org/10.1136/bmjdrc-2025-005729) (2026)
- <sub>`nutrit-005`, checked by an AI acting as a specialist</sub>

**Start an obesity medicine after birth, or wait until breastfeeding ends?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Diet and activity program until breastfeeding ends / Start medicine now if not breastfeeding, with contraception / Agree an earlier end to breastfeeding because of serious illness
- *It depends on:* breastfeeding plans, months since birth, contraception, body mass index, diabetes, low mood
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: standards of care in overweight and obesity
- *Documents:* [Pharmacologic treatment of obesity in adults: Standards of care in overweight and obesity](https://doi.org/10.1136/bmjdrc-2025-005729) (2026)
- <sub>`nutrit-083`, checked by an AI acting as a specialist</sub>

**Which eating plan suits an adult with obesity who wants to start with diet alone?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Moderate calorie cut with a dietitian / Medically supervised very low calorie meal replacements / Time-restricted eating / Low carbohydrate or Mediterranean pattern
- *It depends on:* diabetes drugs, gout or gallstones, eating disorder history, kidney disease, past diets, cooking skill and food budget
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AACE: obesity care; Academy of Nutrition and Dietetics: adult weight management
- <sub>`nutrit-084`, checked by an AI acting as a specialist</sub>

**Raise weight again when a patient has asked not to discuss it?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Treat today's problem and ask again at a later visit / Ask permission once more because of a new weight-related illness / Offer care aimed at health with no weight goal
- *It depends on:* reason for today's visit, patient's stated wish, illness made worse by weight, past weight stigma, eating disorder history
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ADA: weight stigma and bias standards of care
- *Documents:* [Screening, Diagnosis, Evaluation, and Staging of Obesity in Adults: Standards of Care in…](https://doi.org/10.1136/bmjdrc-2026-006247) (2026); [Weight stigma and bias: standards of care in overweight and obesity-2025](https://doi.org/10.1136/bmjdrc-2025-004962) (2025)
- <sub>`nutrit-085`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Avoidant restrictive eating</b> (6)</summary>

**Admit a child with avoidant restrictive eating for tube feeding, or treat as an outpatient?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Outpatient family or feeding therapy with supplements / Day program with supervised meals / Admit for meal support and monitoring / Admit for nose tube feeding
- *It depends on:* percent of median weight, heart rate, electrolytes, fluid refusal, speed of weight loss, family ability
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SAHM: restrictive eating disorders; APA: eating disorders
- *Documents:* [Medical Management of Restrictive Eating Disorders in Adolescents and Young Adults](https://doi.org/10.1016/j.jadohealth.2022.08.006) (2022); [The American Psychiatric Association Practice Guideline for the Treatment of Patients With…](https://doi.org/10.1176/appi.ajp.23180001) (2023)
- <sub>`nutrit-061`, checked by an AI acting as a specialist</sub>

**Which tests are needed for a child who eats very few foods and is losing weight?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Growth review, pulse, ECG, blood count, electrolytes and vitamin levels / Add celiac and gut tests / Add swallow study
- *It depends on:* growth curve, foods accepted, fear of choking or vomiting, autism or sensory traits, body image concern, gut symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SAHM: restrictive eating disorders; AAP: eating disorders in children and adolescents
- *Documents:* [Medical Management of Restrictive Eating Disorders in Adolescents and Young Adults](https://doi.org/10.1016/j.jadohealth.2022.08.006) (2022)
- <sub>`nutrit-062`, checked by an AI acting as a specialist</sub>

**Treat a child's food refusal as avoidant eating, anorexia or a food allergy?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Start avoidant eating care / Start anorexia care with family-based treatment / Test for allergy or gullet disease first
- *It depends on:* fear of weight gain, fear of choking or vomiting, texture and smell limits, hives or vomiting after foods, age at onset, weight and growth
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APA: eating disorders; AAP: eating disorders in children and adolescents
- *Documents:* [The American Psychiatric Association Practice Guideline for the Treatment of Patients With…](https://doi.org/10.1176/appi.ajp.23180001) (2023)
- <sub>`nutrit-086`, checked by an AI acting as a specialist</sub>

**Add a drug when therapy alone is not helping avoidant restrictive eating?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue therapy without a drug / Treat anxiety with an antidepressant / Try mirtazapine or cyproheptadine for appetite / Lower or change the stimulant
- *It depends on:* anxiety or depression, appetite level, stimulant use, weight trend, ECG and other drugs, child's age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`nutrit-087`, checked by an AI acting as a specialist</sub>

**Treat for scurvy or vitamin A loss before results in a child on a very narrow diet?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Start vitamin C and a multivitamin before results / Urgent eye review plus vitamin A treatment / Wait for levels with early review
- *It depends on:* foods accepted, gum bleeding, leg pain or refusal to walk, night vision or eye signs, autism, vitamin levels pending
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`nutrit-063`, checked by an AI acting as a specialist</sub>

**Which therapy for a child or teenager with avoidant restrictive eating?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Family-based treatment adapted for this disorder / Cognitive behavior therapy with food exposure / Feeding therapy with occupational or speech therapist
- *It depends on:* main driver such as fear or low appetite or texture, age, autism, weight deficit, tube or supplement dependence, parent availability
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SAHM: restrictive eating disorders
- *Documents:* [Medical Management of Restrictive Eating Disorders in Adolescents and Young Adults](https://doi.org/10.1016/j.jadohealth.2022.08.006) (2022)
- <sub>`nutrit-088`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Care of large body size</b> (1)</summary>

**Order a wide bed, lift and large chair before this patient arrives, or use standard kit?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Order rated equipment before arrival / Use standard kit within its limits / Move to a room with a ceiling lift
- *It depends on:* weight and hip width, able to stand, equipment weight limits, procedure planned, skin breakdown, delivery time
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`nutrit-293`, draft</sub>

</details>

<details>
<summary><b>Child undernutrition</b> (6)</summary>

**Admit an infant with poor weight gain, or manage with a feeding plan at home?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home feeding plan with weekly weights / Admit for observed feeding and tests / Admit plus child protection referral
- *It depends on:* weight-for-length, speed of weight loss, dehydration, feeding observation, safety concerns at home, failed outpatient plan
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP/NASPGHAN: faltering weight diagnosis and management; AAP: medical neglect
- *Documents:* [Clinical Practice Guideline for Diagnosis and Management of Faltering Weight](https://doi.org/10.1542/peds.2025-075764) (2026); [Recognizing and Responding to Medical Neglect: Clinical Report](https://doi.org/10.1542/peds.2026-079368) (2026)
- <sub>`nutrit-064`, checked by an AI acting as a specialist</sub>

**Treat a severely wasted child at home with ready-to-use food, or in hospital?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home treatment with therapeutic food and weekly checks / Hospital care with cautious feeding / Day clinic with supervised feeds
- *It depends on:* age under six months, appetite test, swelling of the feet, fever or dehydration, low glucose, family able to return weekly
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`nutrit-089`, checked by an AI acting as a specialist</sub>

**Judge weight on a cerebral palsy chart or a standard chart in a child with cerebral palsy?**

- *When:* Risk and prognosis · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Follow a standard chart plus skinfolds / Follow a cerebral palsy chart by movement level / Start a feeding review despite a normal chart line
- *It depends on:* movement level, tube fed or not, skinfold or arm size, length measured by segments, pressure wounds, infections in the past year
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAP: medical home care for cerebral palsy
- *Documents:* [Providing a Primary Care Medical Home for Children and Youth With Cerebral Palsy](https://doi.org/10.1542/peds.2022-060055) (2022)
- <sub>`nutrit-090`, checked by an AI acting as a specialist</sub>

**Start tube feeding when a poorly growing child cannot take enough by mouth?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Longer trial of supplements with feeding therapy / Nose tube for a set period / Stomach tube when need is long term
- *It depends on:* months of supplements tried, z-score trend, swallow safety, mealtime stress, cause of poor intake, expected time needed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: pediatric malnutrition indicators
- <sub>`nutrit-091`, checked by an AI acting as a specialist</sub>

**Which drink for a young child who cannot have cow's milk?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Keep breast milk or suitable formula / Fortified soy drink after age one / Other plant drink with protein from food
- *It depends on:* age under or over one year, growth, protein and calcium from food, cow's milk allergy or soy allergy, vegan household, past nut reaction
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NASPGHAN: plant-based milks
- *Documents:* [North American Society for Pediatric Gastroenterology, Hepatology, and Nutrition Position…](https://doi.org/10.1097/mpg.0000000000002799) (2020)
- <sub>`nutrit-092`, checked by an AI acting as a specialist</sub>

**Start weaning a child from tube feeding?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Cut feeds slowly at home with weight checks / Intensive weaning program / Keep the tube and build oral skills
- *It depends on:* growth reserve, safe swallow, reason for tube gone, hunger cues, fluid needs, planned surgery or illness season
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`nutrit-093`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Childhood obesity</b> (10)</summary>

**Refer a child under 6 with obesity to a family program, or guide the family in clinic?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Family behavior program / Clinic advice with short-interval visits / Endocrine or genetics referral for early severe obesity
- *It depends on:* age, percent above the 95th percentile, parent weight, sweet drinks and screen time, sleep, food insecurity
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: childhood obesity evaluation and treatment
- *Documents:* [Clinical Practice Guideline for the Evaluation and Treatment of Children and Adolescents With…](https://doi.org/10.1542/peds.2022-060640) (2023)
- <sub>`nutrit-094`, checked by an AI acting as a specialist</sub>

**Retest or start a liver workup when a child with obesity has raised liver enzymes?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat in weeks to months with lifestyle change / Test for other liver diseases now / Refer to a liver specialist / Order liver ultrasound or stiffness test
- *It depends on:* liver enzyme level, months raised, age, spleen size, jaundice, medicines, family liver disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NASPGHAN: fatty liver disease in children
- <sub>`nutrit-095`, checked by an AI acting as a specialist</sub>

**Which blood tests are due for a child with overweight or obesity?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Lipids, liver enzyme and glucose together / Lipids alone in a younger child / Add thyroid or cortisol tests when growth is slow / No tests now; recheck with growth
- *It depends on:* age 10 or older, body mass index percentile, family history, dark skin folds, blood pressure, height growth
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: childhood obesity evaluation and treatment; Endocrine Society: pediatric obesity
- *Documents:* [Clinical Practice Guideline for the Evaluation and Treatment of Children and Adolescents With…](https://doi.org/10.1542/peds.2022-060640) (2023); [Pediatric Obesity-Assessment, Treatment, and Prevention: An Endocrine Society Clinical…](https://doi.org/10.1210/jc.2016-2573) (2017)
- <sub>`nutrit-096`, checked by an AI acting as a specialist</sub>

**Aim for weight loss or steady weight while a child with obesity grows?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Hold weight steady as height increases / Gradual weight loss with supervision / Health habit goals with no weight target
- *It depends on:* age, growth left, body mass index percentile, weight-related illness, eating behavior, family wishes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: childhood obesity evaluation and treatment
- *Documents:* [Clinical Practice Guideline for the Evaluation and Treatment of Children and Adolescents With…](https://doi.org/10.1542/peds.2022-060640) (2023)
- <sub>`nutrit-097`, checked by an AI acting as a specialist</sub>

**Act on fast weight gain in a baby who is not yet overweight, or keep routine checks?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Feeding and sleep coaching now / Extra growth checks / Routine well-child checks
- *It depends on:* rise across weight percentiles, birth weight, preterm catch-up growth, parent obesity, formula volume and feeding cues, sleep
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: prevention of childhood obesity
- <sub>`nutrit-261`, draft</sub>

**Delay weight-loss surgery until a teenager finishes growing or puberty?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Proceed now at a pediatric center / Medicine first with a set review date / Wait until growth is complete
- *It depends on:* puberty stage, growth left, severity of obesity, diabetes, sleep apnea or fatty liver, medicine response, family support
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASMBS: pediatric bariatric surgery
- *Documents:* [ASMBS pediatric metabolic and bariatric surgery guidelines, 2018](https://doi.org/10.1016/j.soard.2018.03.019) (2018)
- <sub>`nutrit-098`, checked by an AI acting as a specialist</sub>

**Offer obesity medicine off label to a child aged 6 to 11 with severe obesity?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Intensive family program alone / GLP-1 drug off label in a specialist clinic / Gene testing first for a targeted drug / Clinical trial
- *It depends on:* body mass index percentile, weight-related illness, program tried, gene result, growth, family wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: childhood obesity evaluation and treatment
- *Documents:* [Clinical Practice Guideline for the Evaluation and Treatment of Children and Adolescents With…](https://doi.org/10.1542/peds.2022-060640) (2023); [Pharmacotherapy in childhood obesity: Key points from the 2023 AAP clinical practice guideline](https://doi.org/10.1016/j.sempedsurg.2026.151608) (2026)
- <sub>`nutrit-099`, checked by an AI acting as a specialist</sub>

**Offer weight-loss surgery to a teenager with an intellectual disability?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Offer with caregiver support and ethics review / Obesity medicine and structured meals first / Treat the gene or hormone cause first and do not operate
- *It depends on:* understanding and assent, caregiver reliability, cause of obesity, weight-related illness, vitamin and food routine, legal decision maker
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASMBS: pediatric bariatric surgery
- *Documents:* [ASMBS pediatric metabolic and bariatric surgery guidelines, 2018](https://doi.org/10.1016/j.soard.2018.03.019) (2018)
- <sub>`nutrit-100`, checked by an AI acting as a specialist</sub>

**Which obesity medicine should be offered to a teenager?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Semaglutide / Liraglutide or phentermine-topiramate / Tirzepatide off label / Behavior treatment without medicine
- *It depends on:* age, body mass index percentile, type 2 diabetes, pregnancy risk, thyroid cancer history, disordered eating
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: childhood obesity evaluation and treatment
- *Documents:* [Clinical Practice Guideline for the Evaluation and Treatment of Children and Adolescents With…](https://doi.org/10.1542/peds.2022-060640) (2023); [Pharmacotherapy in childhood obesity: Key points from the 2023 AAP clinical practice guideline](https://doi.org/10.1016/j.sempedsurg.2026.151608) (2026)
- <sub>`nutrit-006`, checked by an AI acting as a specialist</sub>

**Pause weight-loss treatment when a teenager begins to restrict food or purge?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Pause and assess for an eating disorder / Continue at a slower pace with close checks / Refer to an eating disorder clinic
- *It depends on:* speed of weight loss, purging, pulse, mood, body image worry, lost periods
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: preventing obesity and eating disorders in adolescents; SAHM: restrictive eating disorders
- *Documents:* [Medical Management of Restrictive Eating Disorders in Adolescents and Young Adults](https://doi.org/10.1016/j.jadohealth.2022.08.006) (2022)
- <sub>`nutrit-007`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Choosing weight-loss surgery</b> (12)</summary>

**Order an upper endoscopy before weight-loss surgery in a patient without symptoms?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Endoscopy for every patient / Endoscopy only with symptoms or risk factors / Swallow X-ray instead / No test before surgery
- *It depends on:* planned operation, reflux or acid drug use, Barrett's risk, ulcer or stomach cancer risk, age, past stomach surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASMBS: endoscopy before and after bariatric surgery
- *Documents:* [ASMBS position statement on the rationale for performance of upper gastrointestinal endoscopy…](https://doi.org/10.1016/j.soard.2021.03.007) (2021)
- <sub>`nutrit-101`, checked by an AI acting as a specialist</sub>

**Delay weight-loss surgery to treat a risk that can be changed?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Proceed as planned / Delay for treatment and recheck / Choose treatment without surgery
- *It depends on:* smoking, substance use, unstable mental illness, binge eating, diabetes control, sleep apnea treatment
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASMBS: psychosocial evaluation before surgery; AACE: perioperative care of bariatric surgery patients
- *Documents:* [Clinical practice guidelines for the perioperative nutrition, metabolic, and nonsurgical…](https://doi.org/10.1016/j.soard.2019.10.025) (2020)
- <sub>`nutrit-008`, checked by an AI acting as a specialist</sub>

**Operate locally, send to a high-volume center, or avoid surgery when predicted risk is high?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Operate locally after treating risks / Send to a high-volume center / Obesity medicine or endoscopic procedure instead
- *It depends on:* calculator risk of death or serious complication, body mass index, heart lung and kidney disease, walking ability, past clot, local ICU support
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASMBS: indications for metabolic and bariatric surgery
- *Documents:* [2022 American Society for Metabolic and Bariatric Surgery (ASMBS) and International Federation…](https://doi.org/10.1016/j.soard.2022.08.013) (2022); [Validation and improvement of a highly predictive bariatric surgery mortality risk calculator…](https://doi.org/10.1016/j.soard.2020.02.011) (2020)
- <sub>`nutrit-255`, draft</sub>

**Is lasting diabetes remission likely enough to choose a bypass over a sleeve?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Gastric bypass / Sleeve gastrectomy / Duodenal switch type operation
- *It depends on:* years with diabetes, number of diabetes drugs, insulin use, A1c, reflux, surgical risk
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASMBS: indications for metabolic and bariatric surgery; ADA: standards of care in diabetes
- *Documents:* [Individualized Metabolic Surgery Score: Procedure Selection Based on Diabetes Severity](https://doi.org/10.1097/SLA.0000000000002407) (2017)
- <sub>`nutrit-256`, draft</sub>

**Is early trouble unlikely enough to plan same-day discharge after sleeve surgery?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Plan same-day discharge with next-day contact / Plan an overnight stay / Decide on the day by set criteria
- *It depends on:* age, kidney disease, reflux, sleep apnea, distance from hospital and help at home, drinking and pulse after surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Risk Factors for Readmission After Same-Day Discharge Sleeve Gastrectomy: a Metabolic and…](https://doi.org/10.1007/s11695-022-05919-y) (2022)
- <sub>`nutrit-257`, draft</sub>

**Do weight-loss surgery before, with or after repair of a large belly wall hernia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Weight-loss surgery first, repair later / Both in one operation / Repair the hernia first / Medicine to lose weight, then repair
- *It depends on:* hernia size and symptoms, bowel at risk, body mass index, smoking, past mesh, bypass or sleeve planned
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASMBS/Americas Hernia Society: bariatric surgery and hernia surgery
- *Documents:* [American Society for Metabolic and Bariatric Surgery and American Hernia Society consensus…](https://doi.org/10.1016/j.soard.2018.07.005) (2018)
- <sub>`nutrit-102`, checked by an AI acting as a specialist</sub>

**Offer an endoscopic weight-loss procedure instead of surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Endoscopic sleeve / Temporary stomach balloon / Surgery / Obesity medicine, alone or with the procedure
- *It depends on:* body mass index, surgical risk, prior stomach surgery, hiatal hernia size, drug response, patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASGE: endoscopic bariatric and metabolic therapies; ASMBS: endoscopic weight-loss procedures
- *Documents:* [American Society for Gastrointestinal Endoscopy-European Society of Gastrointestinal Endoscopy…](https://doi.org/10.1055/a-2292-2494) (2024); [American Society for Metabolic and Bariatric Surgery review of endobariatric procedures](https://doi.org/10.1016/j.soard.2025.10.001) (2026)
- <sub>`nutrit-011`, checked by an AI acting as a specialist</sub>

**Offer surgery to an adult over 65 with severe obesity?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer for surgery after frailty assessment / Obesity medicine with strength training / Endoscopic procedure / Focus on function without weight treatment
- *It depends on:* frailty and walking speed, heart and lung disease, diabetes, muscle mass, drug response, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASMBS: indications for metabolic and bariatric surgery; ASMBS: surgery in Medicare and Medicaid patients
- *Documents:* [2022 American Society for Metabolic and Bariatric Surgery (ASMBS) and International Federation…](https://doi.org/10.1016/j.soard.2022.08.013) (2022); [ASMBS statement on metabolic and bariatric surgery for beneficiaries of Centers for Medicare…](https://doi.org/10.1016/j.soard.2023.09.013) (2023)
- <sub>`nutrit-103`, checked by an AI acting as a specialist</sub>

**Plan one operation or two stages for a body mass index above 60?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Sleeve first, then a second operation / Single full operation / Medicine or balloon first, then surgery
- *It depends on:* body mass index, heart and lung disease, fat distribution, liver size, response to medicine, mobility
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASMBS: indications for metabolic and bariatric surgery
- *Documents:* [2022 American Society for Metabolic and Bariatric Surgery (ASMBS) and International Federation…](https://doi.org/10.1016/j.soard.2022.08.013) (2022)
- <sub>`nutrit-104`, checked by an AI acting as a specialist</sub>

**Refer for weight-loss surgery now, or treat with medicine first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Refer for surgery now / Medicine first with a review date / Medicine as a bridge to surgery
- *It depends on:* body mass index, type 2 diabetes, other weight-related illness, surgical risk, drug response, patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASMBS: indications for metabolic and bariatric surgery; ADA: standards of care in diabetes
- *Documents:* [Pharmacologic treatment of obesity in adults: Standards of care in overweight and obesity](https://doi.org/10.1136/bmjdrc-2025-005729) (2026); [2022 American Society for Metabolic and Bariatric Surgery (ASMBS) and International Federation…](https://doi.org/10.1016/j.soard.2022.08.013) (2022)
- <sub>`nutrit-009`, checked by an AI acting as a specialist</sub>

**Which weight-loss operation suits this patient?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Sleeve gastrectomy / Gastric bypass / One-anastomosis gastric bypass / Duodenal switch type operation
- *It depends on:* reflux or Barrett's esophagus, diabetes severity, body mass index, anti-inflammatory drug need, bowel disease, follow-up reliability
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASMBS: indications for metabolic and bariatric surgery; AACE: perioperative care of bariatric surgery patients
- *Documents:* [2022 American Society for Metabolic and Bariatric Surgery (ASMBS) and International Federation…](https://doi.org/10.1016/j.soard.2022.08.013) (2022); [Clinical practice guidelines for the perioperative nutrition, metabolic, and nonsurgical…](https://doi.org/10.1016/j.soard.2019.10.025) (2020); [American Society for Metabolic and Bariatric Surgery position statement on one-anastomosis…](https://doi.org/10.1016/j.soard.2023.11.003) (2024)
- <sub>`nutrit-010`, checked by an AI acting as a specialist</sub>

**Submit for surgery approval now, or finish a missing step first?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Submit now / Book the missing visit first / Ask for a waiver with a doctor-to-doctor call
- *It depends on:* body mass index history, diet program months recorded, mental health visit, sleep test, smoking result, plan rules
- *AI:* ■ acts. Today: early research
- *Guidance to check:* ASMBS: Insurance-mandated weight loss
- <sub>`nutrit-295`, draft</sub>

</details>

<details>
<summary><b>Diabetes and triglyceride diet</b> (2)</summary>

**Offer a diet program aimed at remission of type 2 diabetes?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Low-calorie meal replacement program / Whole-food plant-rich program with close support / Usual diabetes care with weight-loss drug or surgery
- *It depends on:* years since diagnosis, insulin use, body mass index, eating disorder history, gallstones or kidney disease, dietitian support
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American College of Lifestyle Medicine: diet for type 2 diabetes remission; ADA: standards of care in diabetes
- *Documents:* [Dietary Interventions to Treat Type 2 Diabetes in Adults with a Goal of Remission: An Expert…](https://doi.org/10.1177/15598276221087624) (2022)
- <sub>`nutrit-105`, checked by an AI acting as a specialist</sub>

**Which drug change before a person with diabetes starts a very low carbohydrate diet?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cut insulin or sulfonylurea doses / Stop the SGLT2 drug and cut insulin as needed / Choose a moderate carbohydrate plan instead
- *It depends on:* insulin or sulfonylurea use, SGLT2 drug use, past ketoacidosis, diabetes type, kidney function, pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: standards of care in diabetes; FDA: SGLT2 inhibitor label
- <sub>`nutrit-106`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Early problems after weight-loss surgery</b> (13)</summary>

**Treat poor drinking after weight-loss surgery at an infusion visit or readmit?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Clinic fluids with thiamine and next-day call / Emergency department with CT / Direct readmission to the surgical team
- *It depends on:* days since surgery, pulse, temperature, belly pain, urine output, vomiting
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASMBS: gastric bypass care pathway after surgery
- *Documents:* [American Society for Metabolic and Bariatric Surgery: postoperative care pathway guidelines…](https://doi.org/10.1016/j.soard.2025.01.005) (2025)
- <sub>`nutrit-109`, checked by an AI acting as a specialist</sub>

**Reoperate without imaging for fast heart rate and pain days after weight-loss surgery?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Return to the operating room now / CT chest and abdomen first / Diagnostic laparoscopy when imaging is normal but signs persist
- *It depends on:* heart rate, fever, breathing rate, pain, blood pressure, days since surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASMBS: leak after bariatric surgery
- <sub>`nutrit-012`, checked by an AI acting as a specialist</sub>

**Is return to hospital for dehydration likely enough to book an early fluid visit?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Book a fluid visit within days / Phone check in two days / Keep the routine visit
- *It depends on:* fluid drunk before discharge, nausea, operation type, past emergency visits, kidney function, distance from hospital
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASMBS: Postoperative care pathway
- <sub>`nutrit-290`, draft</sub>

**Dilate a narrowed stomach join when vomiting starts weeks after gastric bypass?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Endoscopy with dilation, after thiamine and fluids / Treat the ulcer first and rescope / Surgical revision after repeated dilations fail
- *It depends on:* weeks since surgery, solids or liquids refused, ulcer seen, smoking, fluid balance, eye or balance signs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AACE: perioperative care of bariatric surgery patients; ASGE: endoscopy in bariatric surgery patients
- *Documents:* [Clinical practice guidelines for the perioperative nutrition, metabolic, and nonsurgical…](https://doi.org/10.1016/j.soard.2019.10.025) (2020)
- <sub>`nutrit-110`, checked by an AI acting as a specialist</sub>

**Drain the bypassed stomach or reoperate for blockage days after gastric bypass?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reoperate now and vent the stomach / Needle or tube drainage by imaging, then operate / Nose tube and close watch for partial blockage
- *It depends on:* swollen upper belly, hiccups, fast pulse, CT stomach size, site of blockage, blood pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`nutrit-111`, checked by an AI acting as a specialist</sub>

**Reoperate, scope or transfuse and watch for bleeding on the first night after surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Return to the operating room / Endoscopy with the surgeon present / Transfuse, hold the anticoagulant and monitor in ICU
- *It depends on:* pulse and blood pressure trend, hemoglobin fall, vomited or passed blood, drain output, anticoagulant, operation type
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASMBS: gastric bypass care pathway after surgery
- *Documents:* [American Society for Metabolic and Bariatric Surgery: postoperative care pathway guidelines…](https://doi.org/10.1016/j.soard.2025.01.005) (2025)
- <sub>`nutrit-112`, checked by an AI acting as a specialist</sub>

**Which thiamine route and setting when vomiting follows weight-loss surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hospital IV thiamine now / Same-day clinic injection with next-day review / Oral thiamine with early review if vomiting has settled
- *It depends on:* days of vomiting, eye movements, walking balance, confusion, missed vitamins, recent glucose infusion
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASMBS: nutrition for the surgical weight loss patient
- *Documents:* [American Society for Metabolic and Bariatric Surgery Integrated Health Nutritional Guidelines…](https://doi.org/10.1016/j.soard.2016.12.018) (2017); [ASMBS literature review &amp; clinical guidelines on prevention, diagnosis, and treatment of…](https://doi.org/10.1016/j.soard.2025.03.009) (2025)
- <sub>`nutrit-013`, checked by an AI acting as a specialist</sub>

**Which treatment for a portal vein clot found weeks after sleeve surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Heparin in hospital, then an anticoagulant / Add catheter clot removal / Surgery for dying bowel plus heparin
- *It depends on:* bowel wall damage on CT, lactate, clot extent, bleeding risk, clotting disorder, ability to swallow
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASLD: vascular liver disorders; ASMBS: clot prevention after bariatric surgery
- *Documents:* [The American Society for Metabolic and Bariatric Surgery (ASMBS) updated position statement on…](https://doi.org/10.1016/j.soard.2021.10.023) (2022)
- <sub>`nutrit-113`, checked by an AI acting as a specialist</sub>

**Which treatment for a staple line leak after sleeve surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgical washout and drain / Drain by imaging plus antibiotics / Endoscopic stent or internal drain / Combine drainage with feeding below the leak
- *It depends on:* days since surgery, blood pressure and infection signs, contained collection or free leak, narrowing below the leak, nutrition
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASMBS: leak after bariatric surgery
- <sub>`nutrit-114`, checked by an AI acting as a specialist</sub>

**Remove a stomach balloon early when vomiting or belly pain follows placement?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fluids, nausea drugs and thiamine with early review / Urgent X-ray or CT, then decide / Endoscopic removal now / Surgery for a tear or blockage
- *It depends on:* days since placement, belly swelling or rigidity, fluids kept down, upper belly pain with raised lipase, balloon size on X-ray, acid drug taken
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: liquid-filled stomach balloon safety warnings; ASMBS: endoscopic weight-loss procedures
- <sub>`nutrit-266`, draft</sub>

**Move from liquids to pureed food this week after weight-loss surgery?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Move to the next food stage / Stay on liquids longer / Go back a stage and arrange review
- *It depends on:* days since surgery, fluid drunk daily, vomiting, protein taken, operation type, pain or fever
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AACE/TOS/ASMBS/OMA/ASA: Care around bariatric procedures
- *Documents:* [Clinical practice guidelines for the perioperative nutrition, metabolic, and nonsurgical…](https://doi.org/10.1016/j.soard.2019.10.025) (2020)
- <sub>`nutrit-291`, draft</sub>

**Continue clot prevention at home after weight-loss surgery?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop at discharge / Continue injections at home / Continue an oral anticoagulant at home
- *It depends on:* prior clot, body mass index, operation length, immobility, bleeding, kidney function
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASMBS: clot prevention after bariatric surgery
- *Documents:* [The American Society for Metabolic and Bariatric Surgery (ASMBS) updated position statement on…](https://doi.org/10.1016/j.soard.2021.10.023) (2022)
- <sub>`nutrit-014`, checked by an AI acting as a specialist</sub>

**Which diabetes drugs to send home after weight-loss surgery?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Metformin alone with home glucose checks / Lower-dose basal insulin / No diabetes drug with a glucose plan / Continue full basal plan in type 1 diabetes
- *It depends on:* insulin dose before surgery, glucose in hospital, C-peptide or type 1 diabetes, kidney function, food intake, SGLT2 drug
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AACE: perioperative care of bariatric surgery patients; ASMBS: gastric bypass care pathway after surgery
- *Documents:* [Clinical practice guidelines for the perioperative nutrition, metabolic, and nonsurgical…](https://doi.org/10.1016/j.soard.2019.10.025) (2020); [American Society for Metabolic and Bariatric Surgery: postoperative care pathway guidelines…](https://doi.org/10.1016/j.soard.2025.01.005) (2025)
- <sub>`nutrit-115`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Eating disorder medical care</b> (19)</summary>

**Screen a teenager or adult who has no warning signs for an eating disorder?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Use a short questionnaire / Ask only when weight, growth or mood raises concern / Track weight and growth without screening questions
- *It depends on:* age and sex, weight or growth change, recent dieting, sport or job that prizes leanness, depression or anxiety, access to treatment
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* USPSTF: eating disorder screening in adolescents and adults
- *Documents:* [Screening for Eating Disorders in Adolescents and Adults: US Preventive Services Task Force…](https://doi.org/10.1001/jama.2022.1806) (2022)
- <sub>`nutrit-116`, checked by an AI acting as a specialist</sub>

**Admit an underweight patient with restrictive eating for heart monitoring?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Medical ward with heart monitoring / Day program with frequent medical checks / Outpatient care with weekly checks
- *It depends on:* heart rate, blood pressure change on standing, electrolytes, ECG, percent of median weight, food refusal
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SAHM: restrictive eating disorders; APA: eating disorders
- *Documents:* [Medical Management of Restrictive Eating Disorders in Adolescents and Young Adults](https://doi.org/10.1016/j.jadohealth.2022.08.006) (2022); [The American Psychiatric Association Practice Guideline for the Treatment of Patients With…](https://doi.org/10.1176/appi.ajp.23180001) (2023)
- <sub>`nutrit-015`, checked by an AI acting as a specialist</sub>

**Empty the stomach at once for sudden belly swelling and pain after a binge?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stomach tube and urgent CT / Call surgery now for suspected tear or dead stomach wall / Stomach tube with close observation
- *It depends on:* belly rigidity, blood pressure and lactate, time since the binge, able to vomit, CT or x-ray signs, recent refeeding
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`nutrit-117`, checked by an AI acting as a specialist</sub>

**Order heart and blood tests when an eating disorder is suspected at normal weight?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* ECG, electrolytes and standing vital signs / Eating disorder interview with set follow-up / Tests for bowel or thyroid disease too
- *It depends on:* recent weight loss, fainting, vomiting or laxative use, pulse, lost periods, screening answers
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APA: eating disorders; AAP: eating disorders in children and adolescents
- *Documents:* [Medical Management of Restrictive Eating Disorders in Adolescents and Young Adults](https://doi.org/10.1016/j.jadohealth.2022.08.006) (2022); [The American Psychiatric Association Practice Guideline for the Treatment of Patients With…](https://doi.org/10.1176/appi.ajp.23180001) (2023)
- <sub>`nutrit-016`, checked by an AI acting as a specialist</sub>

**Treat a boy or man's weight loss as an eating disorder, or look for another disease first?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Start eating disorder care and medical checks / Add tests for bowel, thyroid, diabetes and cancer causes / Do both when the story is unclear
- *It depends on:* muscle-building or leanness goals, exercise amount, supplement or steroid use, bowel symptoms or fever, vomiting after meals, glucose and thyroid results
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SAHM: restrictive eating disorders
- *Documents:* [Medical Management of Restrictive Eating Disorders in Adolescents and Young Adults](https://doi.org/10.1016/j.jadohealth.2022.08.006) (2022)
- <sub>`nutrit-118`, checked by an AI acting as a specialist</sub>

**Give a fluid bolus for low blood pressure and slow pulse in severe anorexia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Food and drink with heart monitoring / Small slow IV fluid with repeat checks / Treat as sepsis or bleeding with senior help
- *It depends on:* usual blood pressure, lactate and skin perfusion, vomiting or bleeding, fever or infection signs, phosphate, swelling or heart failure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Academy for Eating Disorders: medical care standards
- <sub>`nutrit-119`, checked by an AI acting as a specialist</sub>

**Give sugar by mouth or by vein for a low glucose in severe anorexia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Food or drink with repeat glucose checks / IV glucose with thiamine and electrolyte checks / Continuous tube feeding overnight after correction
- *It depends on:* glucose level, alertness, percent of median weight, thiamine given, phosphate, able to eat safely
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Academy for Eating Disorders: medical care standards
- <sub>`nutrit-120`, checked by an AI acting as a specialist</sub>

**Replace low potassium by vein or by mouth in a patient who purges?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Oral potassium / IV potassium with heart monitoring / Oral potassium plus careful IV fluid
- *It depends on:* potassium level, ECG, magnesium, dehydration, kidney function, ongoing vomiting
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APA: eating disorders; Academy for Eating Disorders: medical care standards
- *Documents:* [The American Psychiatric Association Practice Guideline for the Treatment of Patients With…](https://doi.org/10.1176/appi.ajp.23180001) (2023)
- <sub>`nutrit-018`, checked by an AI acting as a specialist</sub>

**Stop a psychiatric drug when the ECG shows a long QT in a patient with an eating disorder?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Correct electrolytes and repeat the ECG / Stop or switch the drug and correct electrolytes / Admit for heart monitoring while doing both
- *It depends on:* corrected QT, potassium and magnesium, vomiting or laxative use, fainting, other drugs that prolong QT, danger if the drug stops
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APA: eating disorders; Academy for Eating Disorders: medical care standards
- *Documents:* [The American Psychiatric Association Practice Guideline for the Treatment of Patients With…](https://doi.org/10.1176/appi.ajp.23180001) (2023)
- <sub>`nutrit-121`, checked by an AI acting as a specialist</sub>

**Tube feed a patient with anorexia who refuses to eat?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Supported meals and supplements / Nose tube with agreement or parent permission / Seek legal authority to treat
- *It depends on:* medical danger, decision capacity, age, parent permission, legal status, past response
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* APA: eating disorders; SAHM: restrictive eating disorders
- *Documents:* [Medical Management of Restrictive Eating Disorders in Adolescents and Young Adults](https://doi.org/10.1016/j.jadohealth.2022.08.006) (2022); [The American Psychiatric Association Practice Guideline for the Treatment of Patients With…](https://doi.org/10.1176/appi.ajp.23180001) (2023)
- <sub>`nutrit-017`, checked by an AI acting as a specialist</sub>

**Which feeding route when fast weight loss has squeezed the duodenum shut?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Small liquid meals with side-lying after eating / Tube placed past the squeeze / IV nutrition / Surgery when feeding fails
- *It depends on:* vomiting after meals, CT angle and stomach size, potassium, percent weight lost, tolerance of liquids, refeeding risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`nutrit-122`, checked by an AI acting as a specialist</sub>

**Which treatment for swelling after a patient stops vomiting, laxatives or diuretics?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Explain, limit salt and wait / Short course of spironolactone / Stop or slow IV saline and correct potassium
- *It depends on:* blood pressure, bicarbonate and potassium, speed of weight gain, recent IV saline, kidney and heart function, fear of relapse from swelling
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Academy for Eating Disorders: medical care standards
- <sub>`nutrit-123`, checked by an AI acting as a specialist</sub>

**Keep raising calories when liver tests rise during refeeding for anorexia?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Keep raising calories and repeat tests / Hold calories at this level and get an ultrasound / Test for drug, viral and other liver causes
- *It depends on:* enzyme level at admission and trend, INR and glucose, weight trend, calorie rate, acetaminophen or alcohol use, liver ultrasound
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Academy for Eating Disorders: medical care standards
- <sub>`nutrit-124`, checked by an AI acting as a specialist</sub>

**Tell a patient with an eating disorder today's weight, or weigh without showing it?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Show and talk it through / Weigh facing away from the scale / Tell parents only, with the teenager's knowledge
- *It depends on:* patient's wish, stage of treatment, distress after past weigh-ins, age and parents' role, therapist's plan
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* APA: Eating disorders
- <sub>`nutrit-298`, draft</sub>

**Which step next when a patient in an eating disorder program leaves half the meal?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Coach for more time / Give a supplement to replace the rest / Offer tube feeding under the agreed plan
- *It depends on:* share left, minutes allowed, recent weight trend, fainting or slow pulse, refusal or fullness, treatment agreement
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SAHM: Restrictive eating disorders
- <sub>`nutrit-299`, draft</sub>

**Start one-to-one watching after meals and in the bathroom, or lighter checks?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* One-to-one watching for a set time / Group rest time after meals / Timed checks with the door ajar
- *It depends on:* vomiting or hidden exercise seen, low potassium, self-harm risk, weight not rising, trust and dignity, staff on shift
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* APA: Eating disorders
- <sub>`nutrit-300`, draft</sub>

**Clear an athlete with an eating disorder to return to training?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* No training until medically stable / Limited training under a written plan / Full training with regular checks
- *It depends on:* heart rate and ECG, weight trend, stress fracture or low bone density, periods or testosterone, meal plan followed, compulsive exercise
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* IOC: relative energy deficiency in sport; SAHM: restrictive eating disorders
- *Documents:* [Medical Management of Restrictive Eating Disorders in Adolescents and Young Adults](https://doi.org/10.1016/j.jadohealth.2022.08.006) (2022); [2023 International Olympic Committee's (IOC) consensus statement on Relative Energy Deficiency…](https://doi.org/10.1136/bjsports-2023-106994) (2023)
- <sub>`nutrit-125`, checked by an AI acting as a specialist</sub>

**Discharge at medical stability, or keep in hospital until target weight, in a teenager with anorexia?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Discharge to family-based treatment once stable / Step down to a day or residential program / Stay for more weight gain
- *It depends on:* vital signs overnight and electrolytes, suicide risk, percent of median weight, meals finished without a tube, family able to lead meals, wait for outpatient therapy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SAHM: restrictive eating disorders
- *Documents:* [Medical Management of Restrictive Eating Disorders in Adolescents and Young Adults](https://doi.org/10.1016/j.jadohealth.2022.08.006) (2022)
- <sub>`nutrit-126`, checked by an AI acting as a specialist</sub>

**Which level of care should follow medical stabilization for an eating disorder?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Outpatient family-based or individual therapy / Day or intensive outpatient program / Residential or psychiatric unit
- *It depends on:* vital signs, weight progress, meal supervision need, suicide risk, family ability, past relapse
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APA: eating disorders; SAHM: restrictive eating disorders
- *Documents:* [Medical Management of Restrictive Eating Disorders in Adolescents and Young Adults](https://doi.org/10.1016/j.jadohealth.2022.08.006) (2022); [The American Psychiatric Association Practice Guideline for the Treatment of Patients With…](https://doi.org/10.1176/appi.ajp.23180001) (2023)
- <sub>`nutrit-019`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Eating disorder treatment</b> (8)</summary>

**Aim to regain weight in atypical anorexia when current weight is normal or high?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Regain toward earlier weight / Hold weight and restore regular eating first / Reassess target every few months
- *It depends on:* percent and speed of weight lost, pulse and blood pressure, lost periods, earlier growth curve, thoughts about food, obesity-related illness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SAHM: restrictive eating disorders
- *Documents:* [Medical Management of Restrictive Eating Disorders in Adolescents and Young Adults](https://doi.org/10.1016/j.jadohealth.2022.08.006) (2022)
- <sub>`nutrit-127`, checked by an AI acting as a specialist</sub>

**Set a teenager's target weight from past growth, or from the median for age?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Set it from past growth curve / Start with the median and adjust / Use return of periods or puberty progress as the guide
- *It depends on:* earlier growth curve, age at puberty, pubertal stage, weight when periods stopped, parents' heights, still growing
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SAHM: restrictive eating disorders
- *Documents:* [Medical Management of Restrictive Eating Disorders in Adolescents and Young Adults](https://doi.org/10.1016/j.jadohealth.2022.08.006) (2022)
- <sub>`nutrit-128`, checked by an AI acting as a specialist</sub>

**Is relapse risk low enough to space out visits after weight is restored in anorexia?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Space out visits with a written relapse plan / Keep frequent visits with weights / Add a day program or more therapy
- *It depends on:* body mass index at end of treatment, depression, binge or purge pattern, months since discharge, motivation, family support
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APA: eating disorders
- *Documents:* [An overview and investigation of relapse predictors in anorexia nervosa: A systematic review…](https://doi.org/10.1002/eat.24059) (2024)
- <sub>`nutrit-260`, draft</sub>

**Shift goals toward comfort and function in severe long-lasting anorexia?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* New trial of full treatment / Harm reduction with medical checks / Palliative care and second opinion
- *It depends on:* illness duration, treatments tried, decision capacity, depression, medical risk, family views
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* APA: eating disorders
- *Documents:* [The American Psychiatric Association Practice Guideline for the Treatment of Patients With…](https://doi.org/10.1176/appi.ajp.23180001) (2023)
- <sub>`nutrit-021`, checked by an AI acting as a specialist</sub>

**Treat binge eating with therapy, medicine or both?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Focused talking therapy / Lisdexamfetamine / Antidepressant / Therapy plus medicine
- *It depends on:* binge frequency, purging, heart disease, stimulant misuse risk, depression, therapy access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APA: eating disorders; FDA: lisdexamfetamine label
- *Documents:* [The American Psychiatric Association Practice Guideline for the Treatment of Patients With…](https://doi.org/10.1176/appi.ajp.23180001) (2023)
- <sub>`nutrit-020`, checked by an AI acting as a specialist</sub>

**Which care plan for a pregnant patient with an active eating disorder?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Joint obstetric and eating disorder clinic / Day program with obstetric checks / Hospital admission for unstable signs
- *It depends on:* weight gain and week of pregnancy, vomiting or laxative use, potassium and ECG, baby's growth, mood and suicide risk, current drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APA: eating disorders
- *Documents:* [The American Psychiatric Association Practice Guideline for the Treatment of Patients With…](https://doi.org/10.1176/appi.ajp.23180001) (2023)
- <sub>`nutrit-129`, checked by an AI acting as a specialist</sub>

**Step up care when early weight gain is slow in family-based treatment?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add intensive parent coaching / Move to a day program / Admit for medical or mental health danger / Change to individual therapy
- *It depends on:* weight gain over first weeks, pulse and electrolytes, parent agreement at meals, hidden exercise or vomiting, suicidal thoughts, siblings and home strain
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APA: eating disorders; AAP: eating disorders in children and adolescents
- *Documents:* [The American Psychiatric Association Practice Guideline for the Treatment of Patients With…](https://doi.org/10.1176/appi.ajp.23180001) (2023)
- <sub>`nutrit-130`, checked by an AI acting as a specialist</sub>

**Who gets the next open bed on an eating disorder unit?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Offer to the most medically unstable / Offer to the person for whom home care has failed / Send to another region or day program meanwhile
- *It depends on:* pulse and blood pressure, rate of weight loss, suicide risk, age limits of the unit, failure of day care, days waiting in hospital
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APA: Eating disorders
- <sub>`nutrit-301`, draft</sub>

</details>

<details>
<summary><b>Feeding in gut disease</b> (4)</summary>

**Feed by gut or by vein when a bowel-to-skin fistula leaks heavily?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Feed by gut and watch output / Intravenous nutrition with little by mouth / Feed into the bowel below the fistula / Gut plus intravenous feeding
- *It depends on:* daily output, fistula site and bowel below it, sepsis control, fluid and electrolytes, malnutrition, skin care
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: enterocutaneous fistula nutrition
- <sub>`nutrit-131`, checked by an AI acting as a specialist</sub>

**Feed by mouth, small bowel tube or vein in long-lasting gut paralysis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Small low fiber meals and liquids / Trial of small bowel tube, with stomach venting / Home intravenous nutrition / Stop opioids and treat overgrowth first
- *It depends on:* weight loss, vomiting, response to small meals and gut drugs, opioid use, bacterial overgrowth, line infection history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: appropriate use of parenteral nutrition
- <sub>`nutrit-132`, checked by an AI acting as a specialist</sub>

**Use liquid nutrition before bowel surgery in a malnourished adult with Crohn's disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Liquid nutrition for weeks, then operate / Intravenous nutrition when gut is blocked / Operate now and feed after
- *It depends on:* weight loss, abscess or fistula, narrowing, steroid dose, urgency of surgery, tolerance of formula
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: diet and nutrition in inflammatory bowel disease
- *Documents:* [AGA Clinical Practice Update on Diet and Nutritional Therapies in Patients With Inflammatory…](https://doi.org/10.1053/j.gastro.2023.11.303) (2024)
- <sub>`nutrit-133`, checked by an AI acting as a specialist</sub>

**Which step next when a chyle leak continues on a very low fat diet?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue the diet with medium-chain fat / Rest the gut with intravenous nutrition / Add octreotide / Close the leak by catheter or surgery
- *It depends on:* daily drain volume, days of leak, weight and albumin loss, infection risk, leak site, cause such as surgery or lymphoma
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: appropriate use of parenteral nutrition
- <sub>`nutrit-134`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Feeding tube placement</b> (11)</summary>

**Check a child's new nose feeding tube by stomach acid test or by X-ray?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Acid test of stomach fluid / X-ray before first use / Acid test first, X-ray when unclear / Remove the tube and place it again
- *It depends on:* acid-lowering drugs, hard or blind placement, breathing tube or weak cough, test result unclear, past X-ray exposure, coughing or oxygen drop
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPEN: enteral nutrition safe practices
- *Documents:* [ASPEN Safe Practices for Enteral Nutrition Therapy (Formula: see text)](https://doi.org/10.1177/0148607116673053) (2017)
- <sub>`nutrit-264`, draft</sub>

**Reposition a new nose or mouth feeding tube based on its tip position on x-ray?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Leave the tube in place / Advance or pull back and repeat x-ray / Remove and place again
- *It depends on:* tip site, side port site, airway path, diaphragm crossing, image quality, patient symptoms
- *AI:* ● recommends. Today: authorized product, such as Critical Care Suite with Enteric Tube Positioning AI Algorithm
- *Guidance to check:* ASPEN: enteral nutrition safe practices
- *Documents:* [ASPEN Safe Practices for Enteral Nutrition Therapy (Formula: see text)](https://doi.org/10.1177/0148607116673053) (2017)
- <sub>`nutrit-022`, checked by an AI acting as a specialist</sub>

**Is survival likely long enough to place a gastrostomy during this hospital stay?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Place the gastrostomy now / Keep a nose tube and review in weeks / Careful hand feeding with comfort goals
- *It depends on:* age, albumin, C-reactive protein, active infection, cause of poor swallowing, patient wishes
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AGA: endoscopic enteral access; ASGE: gastrostomy feeding tubes
- *Documents:* [Predicting 30-day mortality following PEG insertion: External validation of the Sheffield…](https://doi.org/10.1016/j.clnesp.2021.01.032) (2021)
- <sub>`nutrit-258`, draft</sub>

**Feed into the small bowel instead of the stomach?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stomach feeding / Small bowel tube / Stomach feeding with a motility drug
- *It depends on:* aspiration risk, vomiting, stomach emptying, pancreatitis, prior surgery, tube placement skill
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: nutrition support in critically ill adults; ACG: nutrition therapy in hospitalized adults
- <sub>`nutrit-023`, checked by an AI acting as a specialist</sub>

**Place a gastrostomy by endoscope, by imaging or by surgery after past stomach or bowel surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Endoscopic with a safe window confirmed / Imaging-guided / Laparoscopic or open / Direct small bowel tube
- *It depends on:* type of past surgery, colon or liver over the stomach on CT, sedation and airway risk, throat or esophagus blockage, other operation planned, local skill
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASGE: gastrostomy feeding tubes; AGA: endoscopic enteral access
- *Documents:* [American Society for Gastrointestinal Endoscopy guideline on gastrostomy feeding tubes:…](https://doi.org/10.1016/j.gie.2024.08.044) (2025); [Choosing the Ideal Endoscopic Enteral Access Method: AGA Practice Update (news report)](https://mdedge.com/content/choosing-ideal-endoscopic-enteral-access-method-aga-practice-update)
- <sub>`nutrit-135`, checked by an AI acting as a specialist</sub>

**Place a gastrostomy in a patient with ascites?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep a nose tube and treat the ascites / Drain the fluid, then place with stomach fixed to the wall / Avoid a tube and agree comfort goals
- *It depends on:* cause and amount of ascites, cirrhosis severity, infection of the fluid, expected survival, how well a nose tube is tolerated, blood clotting
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: endoscopic enteral access; ASGE: enteral access
- *Documents:* [Choosing the Ideal Endoscopic Enteral Access Method: AGA Practice Update (news report)](https://mdedge.com/content/choosing-ideal-endoscopic-enteral-access-method-aga-practice-update)
- <sub>`nutrit-136`, checked by an AI acting as a specialist</sub>

**Secure a nose feeding tube with a bridle when the patient keeps pulling it out?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Tape again with a sitter or mitts / Nasal bridle / Gastrostomy / Pause tube feeding and review goals
- *It depends on:* number of times pulled out, delirium, facial or nose injury, expected weeks of feeding, consent or surrogate view, bleeding risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: endoscopic enteral access
- *Documents:* [Choosing the Ideal Endoscopic Enteral Access Method: AGA Practice Update (news report)](https://mdedge.com/content/choosing-ideal-endoscopic-enteral-access-method-aga-practice-update)
- <sub>`nutrit-137`, checked by an AI acting as a specialist</sub>

**Stop a blood thinner or antiplatelet drug before a gastrostomy?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue the antiplatelet drug / Hold the anticoagulant briefly / Delay the tube until the drug can be stopped safely / Keep a nose tube
- *It depends on:* drug name, reason and clot risk, recent stent or stroke, kidney function, clotting tests, urgency of the tube
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASGE: gastrostomy feeding tubes; ASGE: antithrombotic drugs in endoscopy
- *Documents:* [American Society for Gastrointestinal Endoscopy guideline on gastrostomy feeding tubes:…](https://doi.org/10.1016/j.gie.2024.08.044) (2025)
- <sub>`nutrit-138`, checked by an AI acting as a specialist</sub>

**Which feeding tube suits an adult who needs weeks to months of support?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep a nose tube / Endoscopic gastrostomy / Imaging-guided or surgical gastrostomy / Small bowel feeding tube
- *It depends on:* expected duration, aspiration risk, prior stomach surgery, ascites, blood thinner use, sedation risk and patient goals
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASGE: gastrostomy feeding tubes; AGA: endoscopic enteral access
- *Documents:* [American Society for Gastrointestinal Endoscopy guideline on gastrostomy feeding tubes:…](https://doi.org/10.1016/j.gie.2024.08.044) (2025); [Choosing the Ideal Endoscopic Enteral Access Method: AGA Practice Update (news report)](https://mdedge.com/content/choosing-ideal-endoscopic-enteral-access-method-aga-practice-update)
- <sub>`nutrit-024`, checked by an AI acting as a specialist</sub>

**Start feeding within hours of a new endoscopic gastrostomy, or wait until next day?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start feeds within hours / Give drugs only, feed later today / Wait until next day and re-examine
- *It depends on:* belly exam and pain, ease of placement, bleeding, slow stomach emptying or vomiting, vasopressor use, urgent drugs due
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASGE: gastrostomy feeding tubes; AGA: endoscopic enteral access
- *Documents:* [American Society for Gastrointestinal Endoscopy guideline on gastrostomy feeding tubes:…](https://doi.org/10.1016/j.gie.2024.08.044) (2025); [Choosing the Ideal Endoscopic Enteral Access Method: AGA Practice Update (news report)](https://mdedge.com/content/choosing-ideal-endoscopic-enteral-access-method-aga-practice-update)
- <sub>`nutrit-139`, checked by an AI acting as a specialist</sub>

**Run tube feeds all day, overnight or as separate meals?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Continuous pump feeding / Overnight pump feeding / Separate meal-size feeds into the stomach
- *It depends on:* tube tip in stomach or bowel, aspiration risk, vomiting or diarrhea, insulin timing, therapy and sleep schedule, help at home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: enteral nutrition safe practices
- *Documents:* [ASPEN Safe Practices for Enteral Nutrition Therapy (Formula: see text)](https://doi.org/10.1177/0148607116673053) (2017)
- <sub>`nutrit-268`, draft</sub>

</details>

<details>
<summary><b>Feeding tube problems</b> (12)</summary>

**Accept stomach fluid as proof of position after a child's gastrostomy is replaced, or image it?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Use after stomach fluid is confirmed / Contrast X-ray / Ultrasound by a trained clinician / Hold feeds and call the placing team
- *It depends on:* age of the tract, hard or bloody replacement, fluid seen or not, pain or fever, tube came out by force, local ultrasound skill
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPEN: balloon gastrostomy tube replacement in children
- *Documents:* [Guidelines for replacement of a balloon gastrostomy tube in infants and pediatric patients:…](https://doi.org/10.1002/jpen.70080) (2026); [Replacement of dislodged pediatric balloon gastrostomy tubes: Translating American Society for…](https://doi.org/10.1002/ncp.70215) (2026)
- <sub>`nutrit-140`, checked by an AI acting as a specialist</sub>

**Look for a drug, an infection or the formula when diarrhea starts on tube feeding?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Remove sorbitol drugs and laxatives first / Test for C. difficile / Add fiber or change formula / Look for fat malabsorption or bowel disease
- *It depends on:* recent antibiotics, liquid drugs with sorbitol, laxatives, fever and white cells, stool number and volume, formula and rate
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: nutrition support in critically ill adults; IDSA: Clostridioides difficile infection
- <sub>`nutrit-141`, checked by an AI acting as a specialist</sub>

**Scan, operate or only stop feeds when a tense belly follows small bowel feeding in shock?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop feeds and call surgery now / Stop feeds and get urgent CT / Stop feeds, decompress and recheck within hours
- *It depends on:* vasopressor dose, lactate trend, belly exam, feed type and rate, gas in bowel wall on X-ray, goals of care
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: nutrition support in critically ill adults; ASPEN: nutrition support in critically ill adults
- <sub>`nutrit-142`, checked by an AI acting as a specialist</sub>

**Stop feeds and scan for pain, fever or leaking after a new gastrostomy?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop feeds and get CT now / Stop feeds and call surgery / Loosen the disc and treat local infection
- *It depends on:* days since placement, belly exam, fever, tube movement, outer disc tightness, skin redness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: endoscopic enteral access; ASGE: enteral access
- *Documents:* [Choosing the Ideal Endoscopic Enteral Access Method: AGA Practice Update (news report)](https://mdedge.com/content/choosing-ideal-endoscopic-enteral-access-method-aga-practice-update)
- <sub>`nutrit-025`, checked by an AI acting as a specialist</sub>

**Replace a gastrostomy that fell out at the bedside, or call for help?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Replace at the bedside / Hold the tract open and call the placing team / Replace, then confirm position with ultrasound or contrast study
- *It depends on:* age of the tract, time since it fell out, tube type, past difficult change, pain, bleeding
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPEN: balloon gastrostomy tube replacement in children; AGA: endoscopic enteral access
- *Documents:* [Guidelines for replacement of a balloon gastrostomy tube in infants and pediatric patients:…](https://doi.org/10.1002/jpen.70080) (2026); [Replacement of dislodged pediatric balloon gastrostomy tubes: Translating American Society for…](https://doi.org/10.1002/ncp.70215) (2026)
- <sub>`nutrit-026`, checked by an AI acting as a specialist</sub>

**Switch from commercial formula to blended food through the feeding tube?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stay on commercial formula / Home-blended food / Ready-made whole food formula / Mix of formula and blended food
- *It depends on:* tube size and tip site, tract maturity, immune status, formula intolerance, food safety at home, dietitian support
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: blenderized tube feedings
- *Documents:* [Blenderized tube feedings: Practice recommendations from the American Society for Parenteral…](https://doi.org/10.1002/ncp.11055) (2023)
- <sub>`nutrit-143`, checked by an AI acting as a specialist</sub>

**Which removal method when the inner disc of a gastrostomy is buried in the stomach wall?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pull out by outside traction / Free it by endoscope / Surgical removal / Leave in place when frail and symptom free
- *It depends on:* depth on scope or scan, abscess or peritonitis, whether feed still flows, tube type, bleeding risk, continued need for a tube
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASGE: enteral access; AGA: endoscopic enteral access
- *Documents:* [Choosing the Ideal Endoscopic Enteral Access Method: AGA Practice Update (news report)](https://mdedge.com/content/choosing-ideal-endoscopic-enteral-access-method-aga-practice-update)
- <sub>`nutrit-144`, checked by an AI acting as a specialist</sub>

**Change tube feeding when the patient vomits or has a swollen belly?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Slow the rate / Add a motility drug / Move to small bowel feeding / Stop feeds and image the abdomen
- *It depends on:* vomiting, belly exam, bowel movements, opioid use, vasopressor dose, tube site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPEN: nutrition support in critically ill adults
- <sub>`nutrit-027`, checked by an AI acting as a specialist</sub>

**Move feeding past the stomach after repeated aspiration pneumonia on a gastrostomy?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Head up plus slower continuous feeds / Extend the tube into the small bowel / Direct small bowel tube / Treat saliva and review goals
- *It depends on:* reflux of feed seen, saliva aspiration, head position, rate and bolus size, slow stomach emptying, life goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: endoscopic enteral access; ASPEN: enteral nutrition safe practices
- *Documents:* [Choosing the Ideal Endoscopic Enteral Access Method: AGA Practice Update (news report)](https://mdedge.com/content/choosing-ideal-endoscopic-enteral-access-method-aga-practice-update)
- <sub>`nutrit-145`, checked by an AI acting as a specialist</sub>

**Unblock a clogged feeding tube at the bedside, or replace it?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Warm water flush / Enzyme or mechanical declogger / Replace the tube / Give urgent drugs by another route first
- *It depends on:* tube type and tip site, time blocked, what was given last, tract age, urgent drugs due, difficulty of last placement
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: enteral nutrition safe practices
- *Documents:* [ASPEN Safe Practices for Enteral Nutrition Therapy (Formula: see text)](https://doi.org/10.1177/0148607116673053) (2017)
- <sub>`nutrit-146`, checked by an AI acting as a specialist</sub>

**Which step first when feed leaks around a gastrostomy and the skin is red?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Adjust disc and balloon with skin barrier / Add antibiotics for spreading infection / Treat stomach pressure or acid / Remove briefly or move the tube site
- *It depends on:* age of the tract, disc tightness, balloon volume, pus or spreading redness, stomach pressure from constipation or slow emptying, tube size
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASGE: enteral access; AGA: endoscopic enteral access
- *Documents:* [Choosing the Ideal Endoscopic Enteral Access Method: AGA Practice Update (news report)](https://mdedge.com/content/choosing-ideal-endoscopic-enteral-access-method-aga-practice-update)
- <sub>`nutrit-147`, checked by an AI acting as a specialist</sub>

**Send a patient home on new tube feeding, or to a skilled nursing facility?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with supplies and nurse visits / Skilled nursing facility / Stay until stable and trained
- *It depends on:* feeds tolerated at goal rate, caregiver training, refeeding risk, tube type and who replaces it, home safety, coverage for formula and pump
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: transitions of care in nutrition
- <sub>`nutrit-273`, draft</sub>

</details>

<details>
<summary><b>Gastrostomy care</b> (1)</summary>

**Replace a balloon gastrostomy on a set date, or only when it fails?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Replace on a planned date / Check balloon water weekly and wait / Teach the family and keep a spare
- *It depends on:* months in place, balloon water loss, leaking, age, distance from hospital, trained caregiver and spare at home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: Balloon gastrostomy replacement
- <sub>`nutrit-287`, draft</sub>

</details>

<details>
<summary><b>Home nutrition support</b> (3)</summary>

**Bring in a child on continuous feeds when the home pump fails overnight?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Feed by gravity or small syringe feeds / Send a spare pump tonight / Go to the emergency department now
- *It depends on:* longest safe fast, metabolic disease, glucose meter at home, spare pump, gravity feeding taught, drowsiness
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`nutrit-307`, draft</sub>

**Which backup when home intravenous nutrition supplies do not arrive tonight?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Arrange emergency delivery / Run home fluids already supplied / Come to hospital for fluids tonight
- *It depends on:* days of supply left, output from gut, can drink, past low glucose, delivery time promised, local hospital stock
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASPEN: Home parenteral nutrition
- <sub>`nutrit-306`, draft</sub>

**Who acts on abnormal blood results from a patient on home intravenous nutrition?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Nutrition team changes the next bag / Infusion pharmacist calls the prescriber today / Send to the emergency department
- *It depends on:* how abnormal, symptoms, next bag already mixed, who ordered the test, on-call doctor named
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPEN: Home parenteral nutrition
- <sub>`nutrit-308`, draft</sub>

</details>

<details>
<summary><b>ICU nutrition</b> (8)</summary>

**Start intravenous nutrition in a critically ill child in the first week when tube feeding fails?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Wait through the first week with vitamins and glucose / Start early because of malnutrition or young age / Try small bowel feeding first
- *It depends on:* age and newborn status, malnutrition at entry, days without feeding, bowel function, glucose level, line infection risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPEN: nutrition support in critically ill children; SCCM: nutrition support in critically ill children
- <sub>`nutrit-148`, checked by an AI acting as a specialist</sub>

**Aim for higher or standard protein in ICU when the kidneys work normally?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Standard protein / Higher protein from the start / Build up over the first week, then higher
- *It depends on:* illness phase, muscle mass, burns or trauma or open wounds, liver failure, urea trend, planned rehabilitation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: nutrition support in critically ill adults
- *Documents:* [Guidelines for the provision of nutrition support therapy in the adult critically ill patient:…](https://doi.org/10.1002/jpen.2267) (2022)
- <sub>`nutrit-149`, checked by an AI acting as a specialist</sub>

**How to meet calorie needs when a baby is on tight fluids after heart surgery?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Concentrate the milk or formula / Continuous tube feeds / Add intravenous nutrition / Loosen the fluid limit with diuretics
- *It depends on:* fluid allowance, blood pressure support and lactate, bowel blood flow risk, chest drain type, vocal cord injury, weight trend
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPEN: nutrition support in critically ill children; SCCM: nutrition support in critically ill children
- <sub>`nutrit-150`, checked by an AI acting as a specialist</sub>

**Measure energy use with a breathing-gas test in ICU, or estimate it from weight?**

- *When:* Dose and deliver · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Weight-based estimate / Gas test at the bedside / Estimate now, test if stay is long or weight misleading
- *It depends on:* days in ICU, oxygen level and air leaks, body mass index extremes, amputation or fluid overload, dialysis or heart-lung support, long stay
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: nutrition support in critically ill adults; SCCM: nutrition support in critically ill adults
- <sub>`nutrit-151`, checked by an AI acting as a specialist</sub>

**Raise calories and protein once a long-stay ICU patient starts to recover?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Raise targets and keep the tube beside meals / Meals and supplements only / Hold targets until measured energy use
- *It depends on:* vasopressors stopped, inflammation falling, food intake after extubation, weakness, days since target was met, planned rehabilitation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: nutrition support in critically ill adults
- <sub>`nutrit-152`, checked by an AI acting as a specialist</sub>

**Start tube feeding on the first day in a critically ill child?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start small feeds now / Wait and reassess within the day / Small bowel feeding
- *It depends on:* blood pressure support, lactate, bowel exam, planned procedures, breathing support, prior nutrition
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPEN: nutrition support in critically ill children; SCCM: nutrition support in critically ill children
- <sub>`nutrit-030`, checked by an AI acting as a specialist</sub>

**Use fewer calories with extra protein for a critically ill patient with obesity?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fewer calories with high protein / Usual calories by adjusted weight / Match a bedside gas test
- *It depends on:* body mass index, kidney and liver function, measured energy use, ICU day, wound or burn, muscle mass
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: nutrition support in critically ill adults; SCCM: nutrition support in critically ill adults
- <sub>`nutrit-153`, checked by an AI acting as a specialist</sub>

**Check stomach residual volumes routinely in a ventilated patient on tube feeds?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No routine checks, watch for symptoms / Check only with high risk or symptoms / Scheduled checks with a high threshold
- *It depends on:* vomiting, belly swelling, vasopressor dose, recent gut surgery, opioid and sedative use, unit protocol
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: nutrition support in critically ill adults; SCCM: nutrition support in critically ill adults
- <sub>`nutrit-154`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Infant feeding problems</b> (8)</summary>

**Use ready-to-feed formula instead of powder for a high-risk baby?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Ready-to-feed liquid formula / Powder made with hot water then cooled / Usual powder preparation for a low-risk baby
- *It depends on:* age under two months, preterm birth, weak immunity, clean water access, cost, able to use hot water safely
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Cronobacter prevention in infants
- <sub>`nutrit-155`, checked by an AI acting as a specialist</sub>

**Which step for a baby who was fed a recalled powdered formula?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Change formula and teach the parents warning signs / Same-day exam / Admit and call the infant botulism treatment program
- *It depends on:* brand and lot, days since last feed, constipation, weak cry or suck, droopy eyelids or floppiness, breathing effort
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: infant formula botulism outbreaks; CDC: infant botulism
- *Documents:* [Outbreak Investigation of Infant Botulism: Powdered Infant Formula (June 2026)](https://www.fda.gov/food/outbreaks-foodborne-illness/outbreak-investigation-infant-botulism-powdered-infant-formula-june-2026) (2026); [Infant Botulism Outbreak Linked to Powdered Infant Formula, June 2026](https://www.cdc.gov/botulism/outbreaks-investigations/infant-formula-june-2026/index.html) (2026); [Outbreak Investigation of Infant Botulism: Infant Formula (November 2025)](https://www.fda.gov/food/outbreaks-foodborne-illness/outbreak-investigation-infant-botulism-infant-formula-november-2025) (2025)
- <sub>`nutrit-156`, checked by an AI acting as a specialist</sub>

**Offer a drug to raise a low breast milk supply?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lactation help and more frequent emptying / Metoclopramide short course / Domperidone where legal after a heart check / Accept mixed feeding
- *It depends on:* baby's weight gain, latch and pumping frequency, retained placenta or thyroid disease, mother's ECG and heart disease, depression history, drug interactions
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ABM: drugs to raise milk supply; FDA: domperidone warning
- *Documents:* [The transfer of drugs and therapeutics into human breast milk: an update on selected topics](https://doi.org/10.1542/peds.2013-1985) (2013)
- *Also faced in:* [Medication safety and care transitions](medication-safety-and-care-transitions.md)
- <sub>`nutrit-157`, checked by an AI acting as a specialist</sub>

**Thicken feeds for a baby who spits up often or coughs while feeding?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Smaller paced feeds and upright holding / Rice or oat cereal or ready-thickened formula / Swallow study before any thickener
- *It depends on:* preterm birth, weight gain, swallow study result, breast or formula fed, thickener type, constipation or bowel disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: thickening products in infants; NASPGHAN: gastroesophageal reflux in infants and children
- <sub>`nutrit-158`, checked by an AI acting as a specialist</sub>

**Which formula for a formula-fed baby with proven cow's milk allergy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Broken-down milk protein formula / Amino acid formula / Soy formula after six months / Broken-down rice protein formula
- *It depends on:* reaction type and severity, growth, age, soy reaction, failed formula already, cost and coverage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CPS: cow's milk protein allergy
- <sub>`nutrit-159`, checked by an AI acting as a specialist</sub>

**Which substitute when a family cannot get the baby's usual formula?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Another brand of the same type / Prescription special formula through supplier or clinic / Banked donor milk or more breastfeeding
- *It depends on:* age, usual formula type, milk allergy or metabolic disease, preterm birth, growth, coverage or food program rules
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: infant formula supply; AAP: infant formula shortage advice
- <sub>`nutrit-160`, checked by an AI acting as a specialist</sub>

**Sign the WIC form for a special formula, or try standard formula first?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Sign with the diagnosis and end date / Try the standard formula first / Refer to a dietitian before signing
- *It depends on:* diagnosis, growth, reaction to standard formula, formulas already tried, state list, weeks requested
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* USDA: WIC food packages
- <sub>`nutrit-310`, draft</sub>

**Use or throw away expressed milk that was thawed or left out?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Use it now / Chill and use within the allowed time / Discard it
- *It depends on:* hours out, fresh or thawed, partly used bottle, room temperature, preterm or sick baby, other milk available
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* CDC: Breast milk handling and storage
- <sub>`nutrit-309`, draft</sub>

</details>

<details>
<summary><b>Inpatient meals and diet orders</b> (1)</summary>

**Hold the meal tray or send a safe tray when the allergy record is unclear?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Send a tray free of the named food / Hold briefly and ask the patient or family / Ask the pharmacist or allergist to clarify the record
- *It depends on:* reaction described, food named, allergy list against diet order, patient able to confirm, family reachable, hours since last meal
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`nutrit-279`, draft</sub>

</details>

<details>
<summary><b>Intestinal failure</b> (14)</summary>

**Treat confusion with acidosis in short bowel as D-lactic acidosis before the level returns?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Treat now with bicarbonate, no sugar by gut and gut antibiotics, plus thiamine / Send the level and look for sepsis or drugs first / Dialysis if severe
- *It depends on:* colon still joined, high sugar meal, acid gap with normal lactate, slurred speech or unsteady walk, thiamine status, sepsis signs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: short bowel syndrome
- <sub>`nutrit-161`, checked by an AI acting as a specialist</sub>

**Is a baby with short bowel likely to wean locally, or is an intestinal rehabilitation center needed now?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer to the center now / Share care with the center / Stay local with a set review date
- *It depends on:* remaining bowel length, ileocecal valve, direct bilirubin, share of feeds tolerated by gut, line infections, distance and family support
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* NASPGHAN: pediatric intestinal failure
- *Documents:* [Early Predictors of Enteral Autonomy in Pediatric Intestinal Failure Resulting From Short…](https://doi.org/10.1002/jpen.1691) (2019)
- <sub>`nutrit-259`, draft</sub>

**Change the fat emulsion when a child on intravenous nutrition develops jaundice?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fish oil emulsion / Mixed oil emulsion / Less soybean oil / Increase gut feeding
- *It depends on:* direct bilirubin, age, weeks of treatment, feeds tolerated, fatty acid levels, line infections
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: parenteral nutrition-associated liver disease; FDA: fish oil emulsion label
- *Documents:* [ASPEN lipid injectable emulsion safety recommendations part 2: Neonate and pediatric…](https://doi.org/10.1002/ncp.10778) (2021)
- <sub>`nutrit-032`, checked by an AI acting as a specialist</sub>

**How to keep vein access when the usual central veins are blocked in intestinal failure?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reopen the vein and place a line / Use an unusual route by a specialist / Anticoagulate and keep the working line / Refer for transplant
- *It depends on:* scan of remaining veins, face or arm swelling, clot age, bowel autonomy hopes, liver disease, anticoagulant use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: intestinal failure
- <sub>`nutrit-162`, checked by an AI acting as a specialist</sub>

**Offer bowel lengthening to a child with short bowel and a widened segment?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue feeding and drug treatment / Lengthening or tapering operation / Teduglutide first / Transplant assessment
- *It depends on:* bowel width, progress in weaning, bacterial overgrowth, liver disease, remaining length, response to teduglutide
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NASPGHAN: pediatric intestinal failure; FDA: teduglutide label
- <sub>`nutrit-163`, checked by an AI acting as a specialist</sub>

**Refer for intestine transplant assessment?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer now / Specialist intestinal rehabilitation first / Continue home intravenous nutrition with review
- *It depends on:* liver disease, lost vein sites, repeated line sepsis, dehydration admissions, remaining bowel, quality of life
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: intestinal failure
- *Documents:* [AGA Clinical Practice Update on Management of Short Bowel Syndrome: Expert Review](https://gastro.org/?p=70169) (2022)
- <sub>`nutrit-034`, checked by an AI acting as a specialist</sub>

**Rejoin the small bowel to the colon in a patient with an end stoma and short bowel?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Rejoin once stable / Wait and improve nutrition first / Keep the stoma
- *It depends on:* colon length and health, months since surgery, nutrition and sepsis, fistula or scar tissue, stool control, line problems
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: short bowel syndrome
- *Documents:* [AGA Clinical Practice Update on Management of Short Bowel Syndrome: Expert Review](https://gastro.org/?p=70169) (2022)
- <sub>`nutrit-164`, checked by an AI acting as a specialist</sub>

**Remove or save the line when a home intravenous nutrition patient has a bloodstream infection?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove the line / Keep it with antibiotics plus antibiotic lock / Exchange the line
- *It depends on:* blood pressure, organism, tunnel infection, clot, remaining vein sites, past infections
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: intravascular catheter infection; ASPEN: home parenteral nutrition
- *Documents:* [Clinical practice guidelines for the diagnosis and management of intravascular…](https://doi.org/10.1086/599376) (2009)
- <sub>`nutrit-033`, checked by an AI acting as a specialist</sub>

**Start teduglutide in a patient with short bowel who needs intravenous support?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Improve diet and antidiarrheal drugs first / Start teduglutide / Refer for bowel surgery
- *It depends on:* cancer history, bowel polyps, bowel narrowing, time since surgery, weekly intravenous volume, heart failure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: short bowel syndrome; FDA: teduglutide label
- *Documents:* [AGA Clinical Practice Update on Management of Short Bowel Syndrome: Expert Review](https://gastro.org/?p=70169) (2022)
- <sub>`nutrit-031`, checked by an AI acting as a specialist</sub>

**Which drug to add when stool or stoma output stays high in short bowel?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Raise or retime loperamide / Add codeine or diphenoxylate / Acid blocker in the first months / Octreotide for severe losses
- *It depends on:* output volume, remaining bowel and colon, months since surgery, loperamide dose and ECG, gallstones, infection excluded
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: short bowel syndrome; FDA: loperamide label
- *Documents:* [AGA Clinical Practice Update on Management of Short Bowel Syndrome: Expert Review](https://gastro.org/?p=70169) (2022)
- <sub>`nutrit-165`, checked by an AI acting as a specialist</sub>

**Which fluid plan for thirst and dehydration with a high-output small bowel stoma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Salt and sugar solution with less plain water / Add home IV fluid on set days / Admit for IV fluid and drug review
- *It depends on:* stoma volume, urine volume and sodium, plain water intake, kidney function, remaining bowel, blood pressure on standing
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: short bowel syndrome
- *Documents:* [AGA Clinical Practice Update on Management of Short Bowel Syndrome: Expert Review](https://gastro.org/?p=70169) (2022)
- <sub>`nutrit-166`, checked by an AI acting as a specialist</sub>

**Which plan to prevent oxalate kidney stones in short bowel with the colon in place?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Calcium with meals and low oxalate, low fat diet / Add citrate and more fluid / Add a bile acid binder / Refer to kidney specialist for falling eGFR
- *It depends on:* urine oxalate and citrate, urine volume, fat in stool, calcium intake, past stones, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: medical management of kidney stones
- *Documents:* [Medical Management of Kidney Stones: AUA Guideline (2026) Part I: Evaluation of Patients With…](https://doi.org/10.1097/ju.0000000000005227) (2026)
- <sub>`nutrit-167`, checked by an AI acting as a specialist</sub>

**Cut a night of home intravenous nutrition, or hold the schedule?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drop one night / Lower volume each night / Hold and recheck / Replace a night with fluid only
- *It depends on:* urine volume and sodium, weight trend, oral intake, stool output, electrolytes, teduglutide use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: short bowel syndrome; ASPEN: home parenteral nutrition
- *Documents:* [AGA Clinical Practice Update on Management of Short Bowel Syndrome: Expert Review](https://gastro.org/?p=70169) (2022)
- <sub>`nutrit-168`, checked by an AI acting as a specialist</sub>

**Stop teduglutide when polyps, gallbladder trouble or fluid overload appears?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue after polyp removal with repeat scope / Pause and treat the problem / Stop for good
- *It depends on:* polyp type and removal, new cancer, gallstone or pancreas symptoms, heart failure, cut in infusion volume, patient wishes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: teduglutide label; AGA: short bowel syndrome
- *Documents:* [AGA Clinical Practice Update on Management of Short Bowel Syndrome: Expert Review](https://gastro.org/?p=70169) (2022)
- <sub>`nutrit-169`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Intravenous nutrition</b> (18)</summary>

**Send a patient on home intravenous nutrition to hospital now for new fever or chills?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Nearest emergency department now for cultures and antibiotics / Direct admission to the intestinal failure team / Urgent same-day exam and cultures with the infusion held
- *It depends on:* temperature, chills during the infusion, blood pressure and alertness, line site, age and immune state, distance from hospital
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: intravascular catheter infection; ASPEN: home parenteral nutrition
- <sub>`nutrit-263`, draft</sub>

**Which step first when liver tests rise in an adult on intravenous nutrition?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Look for sepsis, drugs and bile blockage / Cut calories or glucose / Give more by gut / Change or lower the fat emulsion
- *It depends on:* pattern of liver tests, weeks of treatment, calorie and glucose load, sepsis, other liver-harming drugs, bile duct dilation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: parenteral nutrition-associated liver disease; AGA: short bowel syndrome
- *Documents:* [AGA Clinical Practice Update on Management of Short Bowel Syndrome: Expert Review](https://gastro.org/?p=70169) (2022)
- <sub>`nutrit-170`, checked by an AI acting as a specialist</sub>

**Add a preventive lock solution after repeated line infections on home intravenous nutrition?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Retrain line care and keep saline / Ethanol lock / Taurolidine-based lock obtained off label / Antibiotic lock
- *It depends on:* infections per year, organisms, line material, alcohol or drug reaction risk, line care technique, product access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: intravascular catheter infection; ASPEN: home parenteral nutrition
- <sub>`nutrit-171`, checked by an AI acting as a specialist</sub>

**Start intravenous nutrition now in a ward patient who cannot be fed by gut?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start central intravenous nutrition / Short-term feeding by arm vein / Retry tube feeding / Wait and reassess daily
- *It depends on:* days without food, malnutrition severity, expected gut recovery, infection, line access, electrolytes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: appropriate use of parenteral nutrition; ACG: nutrition therapy in hospitalized adults
- <sub>`nutrit-035`, checked by an AI acting as a specialist</sub>

**Which fat emulsion for an adult starting intravenous nutrition?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Soybean oil / Mixed oil with fish oil / Olive and soybean oil / Hold fat for now because of very high triglycerides
- *It depends on:* expected length of treatment, ICU or surgery, liver tests, triglyceride level, egg soy or fish allergy, product supply
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: lipid injectable emulsions; ASPEN: nutrition support in critically ill adults
- *Documents:* [Guidelines for the provision of nutrition support therapy in the adult critically ill patient:…](https://doi.org/10.1002/jpen.2267) (2022); [ASPEN Lipid Injectable Emulsion Safety Recommendations, Part 1: Background and Adult…](https://doi.org/10.1002/ncp.10496) (2020)
- <sub>`nutrit-172`, checked by an AI acting as a specialist</sub>

**Move intravenous nutrition from all day to overnight only?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stay on all-day infusion / Shorten the hours in steps / Shorten and add tapering rates for glucose swings
- *It depends on:* stable glucose and electrolytes, heart and kidney function, liver tests, daytime therapy, sleep and urine at night, home plan
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: home parenteral nutrition
- <sub>`nutrit-173`, checked by an AI acting as a specialist</sub>

**Who gets fat emulsion first when supply runs short?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Keep full supply for babies and long-term patients / Give reduced or less frequent fat to adults / Switch to another approved or imported product
- *It depends on:* age, days without fat, essential fatty acid risk, glucose tolerance, gut intake, home or hospital patient
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPEN: lipid injectable emulsion shortage; FDA: drug shortages
- *Documents:* [2025 Parenteral Nutrition Product Shortage Recommendations: Lipid Injectable Emulsions](https://nutritioncare.org/wp-content/uploads/2024/12/PN-Lipid-Injectable-Emulsion-Product-Shortage-Considerations-2025.pdf) (2025)
- <sub>`nutrit-174`, checked by an AI acting as a specialist</sub>

**Use a ready-made bag or a custom mix for adult intravenous nutrition?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ready-made multi-chamber bag / Ready-made bag plus separate electrolytes and vitamins / Custom mix by the pharmacy
- *It depends on:* kidney or liver failure, electrolyte swings, fluid limit, expected days of treatment, protein need, pharmacy mixing capacity
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: parenteral nutrition safety
- <sub>`nutrit-269`, draft</sub>

**Release this intravenous nutrition order, or call about its calcium and phosphate?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Release as written / Call to change calcium or phosphate / Give one of them separately
- *It depends on:* calcium and phosphate amounts, amino acid content, final volume, temperature and line type, baby or adult, drugs sharing the line
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: Parenteral nutrition safety
- <sub>`nutrit-302`, draft</sub>

**Make a late custom bag, use a ready-made bag or wait when the order misses the cutoff?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Make the late custom bag / Hang a suitable ready-made bag / Run dextrose until tomorrow
- *It depends on:* glucose and electrolytes today, line type, newborn or adult, hours without nutrition, pharmacy staff tonight
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* ASPEN: Parenteral nutrition safety
- <sub>`nutrit-303`, draft</sub>

**Draw blood from the nutrition line, or use another site?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Draw from a vein / Use a separate channel after stopping and flushing / Combine tests into one daily draw
- *It depends on:* free line channel, vein access elsewhere, infection history, test needed, intestinal failure, clotted line before
- *AI:* ● recommends. Today: early research
- *Guidance to check:* INS: Infusion therapy standards
- <sub>`nutrit-305`, draft</sub>

**Cut or change the fat emulsion when triglycerides rise?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue and repeat the level / Lower the fat dose / Change the fat product / Pause fat briefly
- *It depends on:* triglyceride level, sample timing, propofol use, pancreatitis, sepsis, days on fat emulsion
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: lipid injectable emulsions; FDA: lipid injectable emulsion label
- *Documents:* [ASPEN Lipid Injectable Emulsion Safety Recommendations, Part 1: Background and Adult…](https://doi.org/10.1002/ncp.10496) (2020)
- <sub>`nutrit-036`, checked by an AI acting as a specialist</sub>

**Hang tonight's intravenous nutrition when a central line infection is suspected?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Hold the bag and give a glucose drip by another vein / Continue by a separate line / Hold, take cultures and remove the line now
- *It depends on:* blood pressure, shaking chills with infusion, positive cultures, other vein access, glucose level, dependence on the infusion
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: intravascular catheter infection; ASPEN: parenteral nutrition safety
- <sub>`nutrit-175`, checked by an AI acting as a specialist</sub>

**Start a glucose drip when intravenous nutrition stops without warning?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Glucose drip at once with frequent checks / Check glucose and watch / Restart with a fresh bag through a safe line / Cut insulin and feed by gut
- *It depends on:* insulin in the bag or given separately, current glucose, infant or liver failure, hours stopped, other feeding, vein access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPEN: parenteral nutrition safety
- <sub>`nutrit-176`, checked by an AI acting as a specialist</sub>

**Stop, halve or continue intravenous nutrition as gut feeding improves?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop once gut feeding covers most needs / Halve and review daily / Continue in full until intake is reliable
- *It depends on:* percent of needs met by gut, days sustained, stool or stoma losses, weight trend, line problems, glucose lowering drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: appropriate use of parenteral nutrition
- <sub>`nutrit-177`, checked by an AI acting as a specialist</sub>

**Which change first when glucose runs high on intravenous nutrition?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cut the glucose in the bag / Add regular insulin to the bag / Separate insulin infusion or injections / Treat infection or lower steroids
- *It depends on:* glucose range, diabetes and home insulin, steroid use, infection, glucose load in the bag, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: hyperglycemia in adults on nutrition support; ADA: diabetes care in the hospital
- <sub>`nutrit-178`, checked by an AI acting as a specialist</sub>

**Order blood chemistry daily or twice a week on intravenous nutrition?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Daily / Two or three times a week / Weekly at home when stable
- *It depends on:* days since start, refeeding risk, last results stable, kidney function, glucose, small blood volume in a baby
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: Parenteral nutrition safety
- <sub>`nutrit-304`, draft</sub>

**Send a patient home on new intravenous nutrition?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with infusion service / Skilled nursing facility / Stay until stable and trained
- *It depends on:* stable electrolytes, caregiver training, home safety, line type, coverage, follow-up team
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: home parenteral nutrition
- <sub>`nutrit-037`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Ketogenic diet for epilepsy</b> (2)</summary>

**Which feeding plan when a child on a ketogenic diet is too ill to eat?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ketogenic formula by tube / Glucose-free fluids for a short gap / Ketogenic IV nutrition in a specialist unit / Stop the diet for now
- *It depends on:* glucose and ketones, acid level, reason for the diet, days without food, propofol use, tube or line access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* International Ketogenic Diet Study Group: diet therapy for epilepsy
- *Documents:* [Optimal clinical management of children receiving dietary therapies for epilepsy: Updated…](https://doi.org/10.1002/epi4.12225) (2018); [Optimal clinical management of children receiving ketogenic parenteral nutrition: a clinical…](https://doi.org/10.1111/dmcn.14306) (2020)
- <sub>`nutrit-107`, checked by an AI acting as a specialist</sub>

**Continue a child's ketogenic diet for epilepsy after a few months, or stop it?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue and review at intervals / Adjust the ratio or diet type / Wean slowly back to usual food
- *It depends on:* seizure count change, months on the diet, growth, kidney stones, cholesterol, alertness and drugs reduced
- *AI:* ● recommends. Today: early research
- *Guidance to check:* International Ketogenic Diet Study Group: diet therapy for epilepsy
- *Documents:* [Optimal clinical management of children receiving dietary therapies for epilepsy: Updated…](https://doi.org/10.1002/epi4.12225) (2018)
- <sub>`nutrit-108`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Kidney and liver disease diet</b> (5)</summary>

**Add a late evening snack or a protein supplement for a thin patient with cirrhosis?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Late evening snack and early breakfast / Snack plus oral supplement drinks / Overnight tube feeding when intake stays low
- *It depends on:* muscle loss, hours without food overnight, diabetes, protein eaten per day, nausea or ascites, appetite
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASLD: malnutrition in cirrhosis
- *Documents:* [Malnutrition, Frailty, and Sarcopenia in Patients With Cirrhosis: 2021 Practice Guidance by…](https://doi.org/10.1002/hep.32049) (2021)
- <sub>`nutrit-179`, checked by an AI acting as a specialist</sub>

**Lift a protein limit in late kidney disease when the patient is losing muscle?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Lift the limit and raise calories / Keep the limit but add calories / Lower protein with keto acid tablets under a dietitian
- *It depends on:* weight and grip strength trend, calorie intake, eGFR slope, diabetes, acid level, dialysis plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* KDOQI: nutrition in chronic kidney disease
- *Documents:* [KDOQI Clinical Practice Guideline for Nutrition in CKD: 2020 Update](https://doi.org/10.1053/j.ajkd.2020.05.006) (2020)
- <sub>`nutrit-180`, checked by an AI acting as a specialist</sub>

**Place a nose feeding tube in a patient with cirrhosis and esophageal varices?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Place a thin tube and watch for bleeding / Delay after recent banding / Supplement drinks with a short review date
- *It depends on:* recent bleeding or banding, days of poor intake, alertness, INR and platelets, ascites, able to drink supplements
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASLD: malnutrition in cirrhosis
- *Documents:* [Malnutrition, Frailty, and Sarcopenia in Patients With Cirrhosis: 2021 Practice Guidance by…](https://doi.org/10.1002/hep.32049) (2021)
- <sub>`nutrit-181`, checked by an AI acting as a specialist</sub>

**Which protein plan for a patient with hepatic encephalopathy?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Full protein in small frequent meals / Shift toward plant and dairy protein / Full protein by tube when not safe to eat
- *It depends on:* muscle loss, current protein intake, trigger found and treated, meat tolerance, swallowing safety, lactulose response
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASLD: malnutrition in cirrhosis
- *Documents:* [Malnutrition, Frailty, and Sarcopenia in Patients With Cirrhosis: 2021 Practice Guidance by…](https://doi.org/10.1002/hep.32049) (2021)
- <sub>`nutrit-182`, checked by an AI acting as a specialist</sub>

**Relax the salt limit for a patient with cirrhosis and ascites who is barely eating?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Relax the limit and watch the fluid / Keep the limit with dietitian recipes / Keep the limit and add supplement drinks
- *It depends on:* daily calories, weight and muscle loss, ascites control and taps per month, blood sodium, diuretic dose, transplant plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASLD: malnutrition in cirrhosis
- *Documents:* [Malnutrition, Frailty, and Sarcopenia in Patients With Cirrhosis: 2021 Practice Guidance by…](https://doi.org/10.1002/hep.32049) (2021)
- <sub>`nutrit-183`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Late problems after weight-loss surgery</b> (20)</summary>

**Give ursodiol to prevent gallstones after weight-loss surgery?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ursodiol for the first months / No drug and scan only for symptoms / Gallbladder removal when stones cause symptoms
- *It depends on:* gallbladder in place, stones already present, operation type, speed of weight loss, pill burden, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AACE: perioperative care of bariatric surgery patients
- *Documents:* [Clinical practice guidelines for the perioperative nutrition, metabolic, and nonsurgical…](https://doi.org/10.1016/j.soard.2019.10.025) (2020)
- <sub>`nutrit-184`, checked by an AI acting as a specialist</sub>

**Use home glucose checks or the sugar drink test for gestational diabetes after gastric bypass?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Home glucose checks for a week / Glucose sensor for a set period / Sugar drink test if tolerated after a sleeve
- *It depends on:* operation type, dumping symptoms, weeks pregnant, first-visit A1c, past gestational diabetes, low sugars
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: bariatric surgery and pregnancy
- <sub>`nutrit-185`, checked by an AI acting as a specialist</sub>

**Which nutrient levels explain anemia or numbness years after weight-loss surgery?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Iron, B12 and folate tests / Add copper, zinc and thiamine levels / Give thiamine first, then full panel and nerve specialist referral
- *It depends on:* operation type, supplement use, vomiting or poor intake, blood count, walking or eye problems, zinc intake
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASMBS: nutrition for the surgical weight loss patient
- *Documents:* [American Society for Metabolic and Bariatric Surgery Integrated Health Nutritional Guidelines…](https://doi.org/10.1016/j.soard.2016.12.018) (2017)
- <sub>`nutrit-038`, checked by an AI acting as a specialist</sub>

**Operate or scan for cramping belly pain months to years after gastric bypass?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* CT with contrast now / Diagnostic laparoscopy despite a normal CT / Watch in hospital with surgical review after a normal CT
- *It depends on:* pain pattern, vomiting, weight lost, pregnancy, lactate, CT signs of twisted bowel vessels
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASMBS: internal hernia after gastric bypass; ACR: suspected small bowel obstruction imaging appropriateness
- *Documents:* [American Society for Metabolic and Bariatric Surgery literature review on prevention,…](https://doi.org/10.1016/j.soard.2023.03.019) (2023)
- <sub>`nutrit-065`, checked by an AI acting as a specialist</sub>

**Add a drug for low sugars after meals following gastric bypass?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Meal plan with glucose sensor / Add acarbose / Refer for second-line drug or feeding tube
- *It depends on:* sugar during symptoms, timing after meals, response to diet, fainting, other causes checked, driving
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AACE: perioperative care of bariatric surgery patients
- *Documents:* [Clinical practice guidelines for the perioperative nutrition, metabolic, and nonsurgical…](https://doi.org/10.1016/j.soard.2019.10.025) (2020)
- <sub>`nutrit-039`, checked by an AI acting as a specialist</sub>

**Allow aspirin or an anti-inflammatory drug after gastric bypass?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Avoid and use another pain treatment / Low-dose aspirin with an acid drug for clear heart benefit / Short course with an acid drug
- *It depends on:* reason for the drug, heart stent or stroke, ulcer history, smoking, operation type, other pain options
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASMBS: marginal ulcer prevention
- *Documents:* [American Society for Metabolic and Bariatric Surgery literature review on risk factors,…](https://doi.org/10.1016/j.soard.2024.10.013) (2025)
- <sub>`nutrit-186`, checked by an AI acting as a specialist</sub>

**Convert a sleeve to a bypass for reflux that acid drugs do not control?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Convert to gastric bypass / Repair the hiatal hernia or dilate a narrowing / Stronger acid drug and repeat testing
- *It depends on:* endoscopy and Barrett's, hiatal hernia, sleeve narrowing or twist, acid test, weight regained, surgical risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASMBS: reoperative bariatric surgery
- *Documents:* [A literature review on reoperative metabolic and bariatric surgery for chronic complications:…](https://doi.org/10.1016/j.soard.2026.05.004) (2026)
- <sub>`nutrit-187`, checked by an AI acting as a specialist</sub>

**Empty the gastric band now for a patient who cannot swallow liquids?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Empty the band at the bedside now / Empty it and get urgent X-ray or CT / Emergency surgery for slip with dying stomach
- *It depends on:* hours of vomiting, belly or chest pain, fever, last band fill, X-ray band angle, pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASMBS: reoperative bariatric surgery
- *Documents:* [A literature review on reoperative metabolic and bariatric surgery for chronic complications:…](https://doi.org/10.1016/j.soard.2026.05.004) (2026)
- <sub>`nutrit-188`, checked by an AI acting as a specialist</sub>

**Lengthen the bowel limb for severe protein loss after a malabsorptive operation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* High-protein diet and enzymes / Tube or intravenous feeding first, then revise / Surgical lengthening or reversal
- *It depends on:* albumin and swelling, muscle loss, stool number, protein intake, enzyme trial, infection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASMBS: reoperative bariatric surgery
- *Documents:* [A literature review on reoperative metabolic and bariatric surgery for chronic complications:…](https://doi.org/10.1016/j.soard.2026.05.004) (2026)
- <sub>`nutrit-189`, checked by an AI acting as a specialist</sub>

**Revise the join when an ulcer after gastric bypass does not heal?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue acid drug and remove causes / Endoscopic repair or foreign body removal / Surgical revision / Test for a gastrin-making tumor
- *It depends on:* smoking test, anti-inflammatory use, opened-capsule acid drug taken, fistula to the old stomach, pouch size, nutrition
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASMBS: marginal ulcer treatment
- *Documents:* [ASMBS literature review on the treatment of marginal ulcers after metabolic and bariatric…](https://doi.org/10.1016/j.soard.2024.10.003) (2025)
- <sub>`nutrit-190`, checked by an AI acting as a specialist</sub>

**Treat weight regain after surgery with medicine, or consider a revision?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add an obesity medicine / Endoscopic repair / Surgical revision / Behavior and diet program first
- *It depends on:* percent regained, original operation, reflux, imaging of anatomy, eating pattern, nutrient status
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASMBS: weight recurrence after bariatric surgery
- *Documents:* [American Society for Metabolic and Bariatric Surgery statement on the treatment options for…](https://doi.org/10.1016/j.soard.2026.04.002) (2026)
- <sub>`nutrit-040`, checked by an AI acting as a specialist</sub>

**Change long-acting tablets to another form after gastric bypass?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Immediate-release or liquid form / Keep the tablet and check levels or effect / Patch, injection or other route
- *It depends on:* drug and whether levels can be measured, operation type, symptom control, months since surgery, tablet coating
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASMBS: gastric bypass care pathway after surgery
- *Documents:* [American Society for Metabolic and Bariatric Surgery: postoperative care pathway guidelines…](https://doi.org/10.1016/j.soard.2025.01.005) (2025)
- *Also faced in:* [Medication safety and care transitions](medication-safety-and-care-transitions.md)
- <sub>`nutrit-191`, checked by an AI acting as a specialist</sub>

**Give a bone drug by vein instead of by mouth after gastric bypass?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Correct vitamin D and calcium first / Intravenous bone drug / Injected bone drug / Oral drug when the operation keeps normal passage
- *It depends on:* bone density or fracture, vitamin D and calcium levels, parathyroid level, ulcer history, kidney function, dental plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASMBS: bone changes after bariatric surgery
- *Documents:* [Metabolic bone changes after bariatric surgery: 2020 update, American Society for Metabolic…](https://doi.org/10.1016/j.soard.2020.09.031) (2021)
- <sub>`nutrit-192`, checked by an AI acting as a specialist</sub>

**Replace low vitamins by mouth, injection or vein years after bypass or duodenal switch?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Higher-dose pills with repeat levels / Injection or infusion now / Water-mixing vitamin forms plus a pancreas enzyme trial
- *It depends on:* which nutrient is low, severity, night vision or nerve signs, operation type, pills taken, diarrhea
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASMBS: nutrition for the surgical weight loss patient
- *Documents:* [American Society for Metabolic and Bariatric Surgery Integrated Health Nutritional Guidelines…](https://doi.org/10.1016/j.soard.2016.12.018) (2017)
- <sub>`nutrit-193`, checked by an AI acting as a specialist</sub>

**Schedule endoscopy years after sleeve surgery in a patient without symptoms?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Endoscopy at a set year for everyone / Endoscopy only for symptoms or acid drug use / Earlier repeat endoscopy because of Barrett's risk
- *It depends on:* years since surgery, reflux before surgery, past endoscopy findings, acid drug use, family esophagus cancer, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASMBS: endoscopy before and after bariatric surgery
- *Documents:* [ASMBS position statement on the rationale for performance of upper gastrointestinal endoscopy…](https://doi.org/10.1016/j.soard.2021.03.007) (2021)
- <sub>`nutrit-194`, checked by an AI acting as a specialist</sub>

**Stop or extend the stomach acid drug some months after gastric bypass?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop after the first months / Extend because of ulcer risk / Endoscopy before stopping
- *It depends on:* months since surgery, smoking, anti-inflammatory or steroid use, past ulcer, reflux, bone density
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASMBS: marginal ulcer prevention
- *Documents:* [American Society for Metabolic and Bariatric Surgery literature review on risk factors,…](https://doi.org/10.1016/j.soard.2024.10.013) (2025)
- <sub>`nutrit-195`, checked by an AI acting as a specialist</sub>

**Which step when drinking rises in the years after gastric bypass?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Counseling with an early recheck / Medicine for alcohol use plus addiction referral / Hospital care with IV thiamine for withdrawal or confusion
- *It depends on:* drinks per week, past withdrawal or seizures, liver tests, vomiting or poor intake, confusion or unsteady walking, suicidal thoughts
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASMBS: alcohol use before and after bariatric surgery
- <sub>`nutrit-271`, draft</sub>

**Agree to try for pregnancy soon after weight-loss surgery, or wait?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Wait with reliable contraception / Try now with extra nutrient and growth checks
- *It depends on:* months since surgery, weight stability, nutrient levels, age and fertility, contraception method, operation type
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACOG: bariatric surgery and pregnancy; ASMBS: nutrition for the surgical weight loss patient
- *Documents:* [American Society for Metabolic and Bariatric Surgery Integrated Health Nutritional Guidelines…](https://doi.org/10.1016/j.soard.2016.12.018) (2017)
- <sub>`nutrit-041`, checked by an AI acting as a specialist</sub>

**Keep yearly checks at the surgery center, or hand over to primary care, two years after surgery?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hand over with a written lab and supplement plan / Share care with yearly center visits / Stay with the center after bypass or switch operations
- *It depends on:* operation type, nutrient levels, weight regained, reflux or ulcer, pregnancy plans, travel and missed visits
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AACE: perioperative care of bariatric surgery patients
- *Documents:* [Clinical practice guidelines for the perioperative nutrition, metabolic, and nonsurgical…](https://doi.org/10.1016/j.soard.2019.10.025) (2020)
- <sub>`nutrit-272`, draft</sub>

**Phone, mail or ask primary care when yearly vitamin tests are overdue after surgery?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Mail or message a lab order / Phone those at high risk first / Ask primary care to draw them at a booked visit
- *It depends on:* operation type, years since tests, past low levels, pregnancy plans, numbness or anemia, still seen by surgeon
- *AI:* ■ acts. Today: early research
- *Guidance to check:* ASMBS: Micronutrients after bariatric surgery
- <sub>`nutrit-292`, draft</sub>

</details>

<details>
<summary><b>Nutrition around surgery</b> (4)</summary>

**Add an immune-boosting formula before or after major cancer surgery?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Immune formula before and after / After surgery only / Standard high-protein supplement / Usual food when well nourished
- *It depends on:* cancer site and operation, malnutrition, radiation before surgery, sepsis now, diabetes, cost and taste
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: nutrition in head and neck cancer; American Society for Enhanced Recovery: nutrition in surgery
- *Documents:* [Guidelines for nutrition in adults with head and neck cancer: The American Society for…](https://doi.org/10.1002/jpen.70067) (2026)
- <sub>`nutrit-196`, checked by an AI acting as a specialist</sub>

**Place a small bowel feeding tube during major upper gut surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No tube, early oral intake / Surgical small bowel tube / Nose to small bowel tube
- *It depends on:* operation planned, malnutrition, leak risk, chemotherapy planned after, past bowel surgery, expected days without food
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: perioperative nutrition; American Society for Enhanced Recovery: nutrition in surgery
- <sub>`nutrit-197`, checked by an AI acting as a specialist</sub>

**Give a sugar drink shortly before surgery to a patient with diabetes?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Sugar drink with glucose checks / Water or sugar-free clear fluid only / No drink because the stomach empties slowly
- *It depends on:* type of diabetes, morning glucose and A1c, insulin or incretin drug, slow stomach emptying, length of surgery, time until surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASA: preoperative fasting; American Society for Enhanced Recovery: preoperative carbohydrate
- *Documents:* [2023 American Society of Anesthesiologists Practice Guidelines for Preoperative Fasting:…](https://doi.org/10.1097/aln.0000000000004381) (2023)
- <sub>`nutrit-198`, checked by an AI acting as a specialist</sub>

**Let a patient eat on the first day after bowel surgery, or wait for bowel movement?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Normal food within a day / Clear fluid then food as tolerated / Nothing by mouth until swelling settles
- *It depends on:* nausea or vomiting, belly swelling, type and level of join, opioid use, emergency surgery, vasopressors
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCRS: enhanced recovery; SAGES: enhanced recovery
- *Documents:* [Clinical practice guidelines for enhanced recovery after colon and rectal surgery from the…](https://doi.org/10.1007/s00464-022-09758-x) (2023)
- <sub>`nutrit-199`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Nutrition in pregnancy</b> (4)</summary>

**Add iodine or choline to a prenatal vitamin?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Keep the current prenatal vitamin / Switch to one containing iodine / Add separate choline or iodine
- *It depends on:* iodine and choline on the label, iodized salt and dairy intake, vegan diet, egg intake, thyroid disease, seaweed use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: dietary supplements in pregnancy; ATA: thyroid disease in pregnancy
- *Documents:* [Dietary Supplements and Life Stages: Pregnancy - Health Professional Fact Sheet](https://ods.od.nih.gov/factsheets/Pregnancy-HealthProfessional/) (2026); [Multivitamin/mineral Supplements - Health Professional Fact Sheet](https://ods.od.nih.gov/factsheets/MVMS-HealthProfessional/) (2026); [Iodine - Health Professional Fact Sheet](https://ods.od.nih.gov/factsheets/Iodine) (2026)
- <sub>`nutrit-200`, checked by an AI acting as a specialist</sub>

**Which nutrient plan for pregnancy after weight-loss surgery?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Full nutrient panel each trimester with added supplements / Prenatal vitamin with iron and B12 checks / Joint care with the surgical nutrition team
- *It depends on:* operation type, months since surgery, supplements taken, blood count and ferritin, vomiting, baby's growth
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: bariatric surgery and pregnancy; ASMBS: nutrition for the surgical weight loss patient
- *Documents:* [American Society for Metabolic and Bariatric Surgery Integrated Health Nutritional Guidelines…](https://doi.org/10.1016/j.soard.2016.12.018) (2017)
- <sub>`nutrit-201`, checked by an AI acting as a specialist</sub>

**Aim for less weight gain than the standard range in pregnancy with severe obesity?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Standard range for obesity / Smaller gain with growth scans and a dietitian / Focus on diet quality without a weight goal
- *It depends on:* obesity class, baby's growth, diabetes or high blood pressure, weight change so far, eating disorder history, past weight-loss surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: weight gain during pregnancy
- <sub>`nutrit-202`, checked by an AI acting as a specialist</sub>

**Tube feeding or IV nutrition when severe pregnancy vomiting keeps causing weight loss?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* New drug plan and supplements first / Tube into the stomach or small bowel / IV nutrition when tube feeding fails
- *It depends on:* weight lost, drugs already tried, phosphate and potassium, thiamine given, clot or line infection risk, patient tolerance of a tube
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: nausea and vomiting of pregnancy
- *Documents:* [ACOG Practice Bulletin No. 189: Nausea And Vomiting Of Pregnancy](https://doi.org/10.1097/aog.0000000000002456) (2018)
- <sub>`nutrit-203`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Nutrition near the end of life</b> (5)</summary>

**Agree a time-limited trial of tube feeding after a severe stroke?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Nose tube trial with a review date / Gastrostomy with a review date / Comfort feeding without a tube
- *It depends on:* expected recovery, prior wishes, age and frailty, swallowing test, surrogate, who will review and when
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASPEN: ethics of artificial nutrition and hydration; AHA/ASA: palliative and end-of-life care in stroke
- *Documents:* [Ethical Aspects of Artificially Administered Nutrition and Hydration: An ASPEN Position Paper](https://doi.org/10.1002/ncp.10633) (2021)
- <sub>`nutrit-204`, checked by an AI acting as a specialist</sub>

**Give fluid by drip when a dying patient's family asks for it?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Mouth care and sips without a drip / Short trial of fluid with a stop date / Fluid under the skin at home
- *It depends on:* expected days of life, thirst or dry mouth, drug toxicity or delirium, swelling or chest secretions, patient wishes, faith and culture
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAHPM: artificial nutrition and hydration near the end of life; ASPEN: ethics of artificial nutrition and hydration
- *Documents:* [Ethical Aspects of Artificially Administered Nutrition and Hydration: An ASPEN Position Paper](https://doi.org/10.1002/ncp.10633) (2021)
- <sub>`nutrit-205`, checked by an AI acting as a specialist</sub>

**Offer home intravenous nutrition when cancer blocks the bowel?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Time-limited trial with stop points / Comfort feeding without intravenous nutrition / Venting tube with fluids by choice
- *It depends on:* expected survival, performance status, treatment options left, symptom burden, home support, patient goals
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASPEN: appropriate use of parenteral nutrition; ASCO: cancer cachexia
- *Documents:* [Cancer Cachexia: ASCO Guideline Rapid Recommendation Update](https://doi.org/10.1200/jco.23.01280) (2023)
- <sub>`nutrit-042`, checked by an AI acting as a specialist</sub>

**Stop tube feeding in lasting unconsciousness when the family disagrees?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Continue while ethics team meets / Stop as the patient's wishes direct / Time-limited continuation with expert reassessment / Seek a court ruling
- *It depends on:* written wishes, legal surrogate, certainty and duration of the diagnosis, hidden awareness testing, state law, faith views
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASPEN: ethics of artificial nutrition and hydration; AAN: disorders of consciousness
- *Documents:* [Ethical Aspects of Artificially Administered Nutrition and Hydration: An ASPEN Position Paper](https://doi.org/10.1002/ncp.10633) (2021)
- <sub>`nutrit-206`, checked by an AI acting as a specialist</sub>

**Stop tube or intravenous nutrition that no longer meets the patient's goals?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Continue with a review date and clear stop points / Cut down volume or days to ease symptoms / Stop with comfort care
- *It depends on:* patient wishes, expected survival, symptoms, benefit so far, surrogate views, faith needs
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASPEN: ethics of artificial nutrition and hydration; AAHPM: artificial nutrition near the end of life
- *Documents:* [Ethical Aspects of Artificially Administered Nutrition and Hydration: An ASPEN Position Paper](https://doi.org/10.1002/ncp.10633) (2021)
- <sub>`nutrit-043`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Obesity medicine safety</b> (14)</summary>

**Admit after a large GLP-1 overdose drawn up from a vial?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Admit for fluids and repeated glucose checks / Observe in emergency, then discharge if eating / Home with poison center follow-up calls
- *It depends on:* dose taken and drug, hours since dose, vomiting, glucose, insulin or sulfonylurea use, child or self-harm
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: unapproved GLP-1 products for weight loss
- <sub>`nutrit-207`, checked by an AI acting as a specialist</sub>

**Send in a patient on a GLP-1 drug who cannot keep fluids down?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency department now for fluids and blood tests / Same-day clinic with kidney tests / Home fluids, hold drugs and call back tomorrow
- *It depends on:* hours without fluids, urine output, dizziness, belly pain, kidney disease, diuretic, ACE inhibitor or SGLT2 drug
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: semaglutide label; FDA: tirzepatide label
- <sub>`nutrit-208`, checked by an AI acting as a specialist</sub>

**Which urgent test comes first for severe abdominal pain on a GLP-1 drug?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Lipase plus gallbladder ultrasound / CT abdomen and pelvis / Lipase alone with repeat exam
- *It depends on:* pain site, vomiting, fever, jaundice, gallstone history, bowel movements
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: semaglutide label; ACG: acute pancreatitis
- <sub>`nutrit-044`, checked by an AI acting as a specialist</sub>

**Decline a GLP-1 drug for a person of normal weight who wants to be thinner?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Decline and screen for an eating disorder / Continue it as maintenance after past obesity / Offer nutrition and body image support
- *It depends on:* body mass index and waist, weight-related illness, eating disorder screen, past obesity now treated, body image worry
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* APA: eating disorders; FDA: semaglutide label
- *Documents:* [The American Psychiatric Association Practice Guideline for the Treatment of Patients With…](https://doi.org/10.1176/appi.ajp.23180001) (2023)
- <sub>`nutrit-209`, checked by an AI acting as a specialist</sub>

**Give a GLP-1 drug when a relative had thyroid cancer of unknown type?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Get the pathology or gene result first / Use a medicine without this warning / Start when papillary or follicular type is confirmed
- *It depends on:* relative's cancer type, relative's gene result, adrenal tumors in the family, neck lump, other medicines available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: standards of care in overweight and obesity; FDA: semaglutide label
- *Documents:* [Pharmacologic treatment of obesity in adults: Standards of care in overweight and obesity](https://doi.org/10.1136/bmjdrc-2025-005729) (2026)
- <sub>`nutrit-210`, checked by an AI acting as a specialist</sub>

**Start a GLP-1 drug in someone who has had an optic nerve stroke or sees with one eye?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Choose a treatment outside this drug class / Get an eye specialist's opinion first / Start after a shared decision with stop-and-call advice
- *It depends on:* past optic nerve stroke, vision in the other eye, optic disc shape, sleep apnea, heart disease benefit, other options
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: GLP-1 drug labels, optic nerve warning
- *Documents:* [6 GLP-1 safety actions the FDA took in 2026](https://www.beckershospitalreview.com/glp-1s/6-glp-1-safety-actions-the-fda-took-in-2026/) (2026)
- <sub>`nutrit-211`, checked by an AI acting as a specialist</sub>

**Start a GLP-1 drug in someone with slow stomach emptying or severe constipation?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Avoid it and use another treatment / Treat the bowel problem first, then start low / Order a stomach emptying test before deciding
- *It depends on:* stomach emptying test, vomiting, opioid or anticholinergic drugs, past bowel blockage, diabetes duration, weight-related illness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: standards of care in overweight and obesity; FDA: tirzepatide label
- *Documents:* [Pharmacologic treatment of obesity in adults: Standards of care in overweight and obesity](https://doi.org/10.1136/bmjdrc-2025-005729) (2026)
- <sub>`nutrit-212`, checked by an AI acting as a specialist</sub>

**Start a GLP-1 weight-loss drug after past pancreatitis?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start once the cause is fixed, with warning advice / Choose another medicine or surgery / Get pancreas specialist advice first
- *It depends on:* cause of the attack, gallbladder removed, triglyceride level, alcohol use, time since attack, attack while on a GLP-1 drug
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: semaglutide label; FDA: tirzepatide label
- <sub>`nutrit-213`, checked by an AI acting as a specialist</sub>

**Start an obesity medicine in an adult who binges, purges or has had anorexia?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Treat the eating disorder first / Start with shared eating disorder care / Lisdexamfetamine for binge eating with therapy / Avoid appetite drugs altogether
- *It depends on:* current binge or purge pattern, lowest past weight, electrolytes, mood, body mass index, eating disorder team
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APA: eating disorders; ADA: standards of care in overweight and obesity
- *Documents:* [Pharmacologic treatment of obesity in adults: Standards of care in overweight and obesity](https://doi.org/10.1136/bmjdrc-2025-005729) (2026); [The American Psychiatric Association Practice Guideline for the Treatment of Patients With…](https://doi.org/10.1176/appi.ajp.23180001) (2023)
- <sub>`nutrit-214`, checked by an AI acting as a specialist</sub>

**Add vitamins, test nutrients or cut the dose when intake becomes very low on an obesity medicine?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Multivitamin and dietitian review / Test nutrient levels, then replace / Lower the dose until eating recovers / Give thiamine now for vomiting or nerve signs
- *It depends on:* daily calories and protein, vomiting, hair loss, numbness, percent weight lost, past weight-loss surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: standards of care in overweight and obesity
- *Documents:* [Pharmacologic treatment of obesity in adults: Standards of care in overweight and obesity](https://doi.org/10.1136/bmjdrc-2025-005729) (2026)
- <sub>`nutrit-215`, checked by an AI acting as a specialist</sub>

**Continue a GLP-1 drug after a gallstone attack during fast weight loss?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Pause until the gallbladder is removed / Remove the gallbladder and resume at a slower pace / Stop and choose another treatment
- *It depends on:* gallbladder still in place, infection or duct stone, surgery date, speed of weight loss, benefit so far
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: semaglutide label; FDA: tirzepatide label
- <sub>`nutrit-216`, checked by an AI acting as a specialist</sub>

**Stop the obesity medicine when low mood or suicidal thoughts appear?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Same-day risk assessment and continue the GLP-1 drug / Same-day risk assessment and stop naltrexone-bupropion or topiramate / Emergency psychiatric care for immediate danger
- *It depends on:* suicidal plan or intent, which drug, mood history, start date, recent life events, antidepressant use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: GLP-1 drug suicide warning removal; FDA: naltrexone-bupropion label
- *Documents:* [FDA Requests Removal of Suicidal Behavior and Ideation Warning from Glucagon-Like Peptide-1…](https://www.fda.gov/drugs/drug-safety-communications/fda-requests-removal-suicidal-behavior-and-ideation-warning-glucagon-peptide-1-receptor-agonist-glp) (2026)
- <sub>`nutrit-217`, checked by an AI acting as a specialist</sub>

**Switch, test first or keep supervising when a patient injects an online peptide such as retatrutide?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop and start an approved medicine / Stop and check kidney, liver, glucose and ECG first / Keep under review with safety tests if the patient will not stop
- *It depends on:* product and source, dose and mixing method, vomiting or fast pulse, injection site infection, shared needles, reason for use
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* FDA: unapproved GLP-1 products for weight loss
- <sub>`nutrit-218`, checked by an AI acting as a specialist</sub>

**Check strength or body composition during fast weight loss on an obesity medicine?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Grip and chair-rise tests / Body scan for muscle and fat / No test; protein and strength training for everyone
- *It depends on:* age, speed of weight loss, falls or slow walking, protein intake, strength training, past muscle loss
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: standards of care in overweight and obesity
- <sub>`nutrit-270`, draft</sub>

</details>

<details>
<summary><b>Obesity medicines</b> (18)</summary>

**Choose a daily GLP-1 tablet instead of a weekly injection?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Weekly injection / Orforglipron tablet / Semaglutide tablet
- *It depends on:* needle fear, morning fasting routine, weight loss needed, interacting drugs, stomach symptoms, cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: orforglipron label; FDA: semaglutide label
- *Documents:* [clinician.nejm.org (search result gave no article title)](https://clinician.nejm.org/CLINdwNA60014) (2026)
- <sub>`nutrit-048`, checked by an AI acting as a specialist</sub>

**Restart a GLP-1 drug after weight-loss surgery, or wait?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Wait until weight loss levels off / Restart early for diabetes or poor response / Do not restart; review anatomy and eating first
- *It depends on:* months since surgery, weight loss so far, food and fluid intake, diabetes, vitamin levels, vomiting
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASMBS: obesity medicines in bariatric surgery patients
- *Documents:* [American Society for Metabolic and Bariatric Surgery statement on the treatment options for…](https://doi.org/10.1016/j.soard.2026.04.002) (2026); [Literature review on antiobesity medication use for metabolic and bariatric surgery patients…](https://doi.org/10.1016/j.soard.2022.07.002) (2022)
- <sub>`nutrit-219`, checked by an AI acting as a specialist</sub>

**Start an obesity medicine now, or use lifestyle treatment first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Medicine plus lifestyle treatment / Lifestyle treatment first / Surgery referral, with or without medicine
- *It depends on:* body mass index, weight-related illness, past attempts, pregnancy plans, eating disorder history, coverage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: standards of care in overweight and obesity; AACE: obesity care
- *Documents:* [Pharmacologic treatment of obesity in adults: Standards of care in overweight and obesity](https://doi.org/10.1136/bmjdrc-2025-005729) (2026); [Joint TOS/OMA/OAC Expert Guidance Statement on the Pharmacological Management of United States…](https://doi.org/10.1002/oby.70164) (2026)
- <sub>`nutrit-046`, checked by an AI acting as a specialist</sub>

**Which obesity medicine should be tried first given the patient's other illnesses?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Semaglutide / Tirzepatide / Semaglutide with cagrilintide / Oral drug such as orforglipron or phentermine-topiramate
- *It depends on:* heart disease, sleep apnea, fatty liver, type 2 diabetes, thyroid cancer history, weight loss needed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: standards of care in overweight and obesity; FDA: semaglutide and cagrilintide label
- *Documents:* [Pharmacologic treatment of obesity in adults: Standards of care in overweight and obesity](https://doi.org/10.1136/bmjdrc-2025-005729) (2026); [Joint TOS/OMA/OAC Expert Guidance Statement on the Pharmacological Management of United States…](https://doi.org/10.1002/oby.70164) (2026); [American Association of Clinical Endocrinology Consensus Statement: Algorithm for the…](https://doi.org/10.1016/j.eprac.2025.07.017) (2025); [FDA approves Glemway, a combination of two peptides, for treatment of obesity](https://www.healio.com/news/endocrinology/20261218/fda-approves-glemway-a-combination-of-two-peptides-for-treatment-of-obesity) (2026)
- <sub>`nutrit-047`, checked by an AI acting as a specialist</sub>

**Which older weight-loss pill is safe when a GLP-1 drug cannot be used?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Phentermine-topiramate / Naltrexone-bupropion / Orlistat / No pill; intensive program or surgery referral
- *It depends on:* opioid use, seizures, uncontrolled blood pressure or heart disease, glaucoma, chance of pregnancy, kidney stones
- *AI:* ● recommends. Today: early research
- *Guidance to check:* TOS/OMA: medicines for overweight and obesity; ADA: standards of care in overweight and obesity
- *Documents:* [Pharmacologic treatment of obesity in adults: Standards of care in overweight and obesity](https://doi.org/10.1136/bmjdrc-2025-005729) (2026); [Joint TOS/OMA/OAC Expert Guidance Statement on the Pharmacological Management of United States…](https://doi.org/10.1002/oby.70164) (2026)
- <sub>`nutrit-220`, checked by an AI acting as a specialist</sub>

**Does this person meet the health plan's rules for an obesity medicine?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Submit with the needed records / Apply under another approved use that truly fits / Appeal / Use a covered alternative
- *It depends on:* plan type, body mass index before treatment, linked illnesses, past programs recorded, other approved uses, refusal reason
- *AI:* ■ acts. Today: early research
- *Guidance to check:* CMS: Coverage of weight-loss medicines
- <sub>`nutrit-294`, draft</sub>

**Hold, lower or continue the dose when vomiting follows a GLP-1 dose increase?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Stay at the current dose / Step back one dose / Pause and look for a complication
- *It depends on:* fluid intake, kidney function, abdominal pain, time since dose change, speed of weight loss, diabetes drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: standards of care in overweight and obesity; FDA: semaglutide label
- *Documents:* [Pharmacologic treatment of obesity in adults: Standards of care in overweight and obesity](https://doi.org/10.1136/bmjdrc-2025-005729) (2026)
- <sub>`nutrit-049`, checked by an AI acting as a specialist</sub>

**Restart at the same dose or step back after missed weekly weight-loss injections?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Resume the same dose / Step back one or more doses / Start again from the lowest dose
- *It depends on:* number of doses missed, previous dose, vomiting at earlier doses, reason for the gap, diabetes, supply
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: semaglutide label; FDA: tirzepatide label
- <sub>`nutrit-221`, checked by an AI acting as a specialist</sub>

**Restart low or at a matched dose when switching between weekly weight-loss injections?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Start at the lowest dose / Start at a middle dose matched to the old one / Matched dose plus a cut in insulin or sulfonylurea
- *It depends on:* current dose and time on it, days since last dose, past vomiting, reason for the switch, diabetes drugs, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: tirzepatide label; FDA: semaglutide label
- <sub>`nutrit-222`, checked by an AI acting as a specialist</sub>

**Give another injection when the weekly pen leaked or misfired?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Skip and give the next dose on time / Call the pharmacist or maker before any repeat / Ask for a replacement pen and teaching
- *It depends on:* amount seen leaking, pen window or click, days to next dose, side effects lately, diabetes control, spare pen
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* FDA: GLP-1 drug labeling
- <sub>`nutrit-297`, draft</sub>

**Change treatment when weight loss stalls on an obesity medicine?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Raise to a higher approved dose / Switch medicine / Add a second medicine / Refer for surgery
- *It depends on:* percent weight lost, time at full dose, missed doses, weight-gaining drugs, side effects, remaining illness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: standards of care in overweight and obesity; AACE: obesity care
- *Documents:* [Pharmacologic treatment of obesity in adults: Standards of care in overweight and obesity](https://doi.org/10.1136/bmjdrc-2025-005729) (2026)
- <sub>`nutrit-050`, checked by an AI acting as a specialist</sub>

**Continue phentermine beyond the short period on its label?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop at the labeled limit / Continue off label with blood pressure checks / Switch to a medicine approved for long-term use
- *It depends on:* weight lost so far, blood pressure and pulse, heart disease, stimulant misuse history, state prescribing law, other drugs available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: standards of care in overweight and obesity; FDA: phentermine label
- *Documents:* [Pharmacologic treatment of obesity in adults: Standards of care in overweight and obesity](https://doi.org/10.1136/bmjdrc-2025-005729) (2026)
- <sub>`nutrit-223`, checked by an AI acting as a specialist</sub>

**Continue, reduce or stop an obesity medicine after goal weight is reached?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue the same dose / Lower to a maintenance dose / Lengthen the time between doses / Stop with a weight regain plan
- *It depends on:* weight-related illness, past regain, side effects, muscle strength, cost, patient wishes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: standards of care in overweight and obesity
- *Documents:* [Pharmacologic treatment of obesity in adults: Standards of care in overweight and obesity](https://doi.org/10.1136/bmjdrc-2025-005729) (2026)
- <sub>`nutrit-051`, checked by an AI acting as a specialist</sub>

**Hold a GLP-1 drug before elective surgery or sedated endoscopy?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue with a liquid diet the day before / Hold for one dosing interval with a glucose plan / Continue and check the stomach by ultrasound on the day
- *It depends on:* dose increase phase, nausea vomiting or bloating, weekly or daily drug, diabetes control, slow stomach emptying or bowel disease, type of anesthesia
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASA: GLP-1 drugs before anesthesia; ASMBS: GLP-1 drugs around surgery
- *Documents:* [Most patients can continue diabetes, weight loss GLP-1 drugs before surgery, those at highest…](https://www.eurekalert.org/news-releases/1063110) (2024); [AGA Rapid Clinical Practice Update on the Management of Patients Taking GLP-1 Receptor…](https://doi.org/10.1016/j.cgh.2023.11.002) (2024); [American Society for Gastrointestinal Endoscopy position statement on periendoscopic…](https://doi.org/10.1016/j.gie.2024.10.057) (2025)
- *Also faced in:* [Gastroenterology and liver](gastroenterology-and-liver.md)
- <sub>`nutrit-224`, checked by an AI acting as a specialist</sub>

**Move a patient from a compounded GLP-1 product to an approved one?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch to an approved product / Confirm the pharmacy and medical need / Stop and use another weight treatment
- *It depends on:* pharmacy source, stated dose, reason for compounding, side effects, allergy, cost
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* FDA: unapproved GLP-1 products for weight loss
- *Documents:* [Pharmacologic treatment of obesity in adults: Standards of care in overweight and obesity](https://doi.org/10.1136/bmjdrc-2025-005729) (2026)
- <sub>`nutrit-052`, checked by an AI acting as a specialist</sub>

**Stop an older weight-loss pill when early weight loss is small?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Raise the dose and recheck in weeks / Stop, with a taper if topiramate is included / Switch to a stronger medicine
- *It depends on:* percent weight lost at three to four months, dose reached, missed doses, side effects, seizure risk on stopping
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: phentermine-topiramate label; FDA: naltrexone-bupropion label
- *Documents:* [Pharmacologic treatment of obesity in adults: Standards of care in overweight and obesity](https://doi.org/10.1136/bmjdrc-2025-005729) (2026)
- <sub>`nutrit-225`, checked by an AI acting as a specialist</sub>

**Which step after a positive pregnancy test in a patient taking an obesity medicine?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop the drug and give usual pregnancy care / Stop and arrange a detailed scan after topiramate exposure / Replace it with insulin when it was treating diabetes
- *It depends on:* drug name, weeks pregnant, type 2 diabetes, last dose date, vomiting, folic acid use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: standards of care in overweight and obesity; FDA: phentermine-topiramate label
- *Documents:* [Pharmacologic treatment of obesity in adults: Standards of care in overweight and obesity](https://doi.org/10.1136/bmjdrc-2025-005729) (2026)
- <sub>`nutrit-226`, checked by an AI acting as a specialist</sub>

**See a person monthly, or every three months, after starting an obesity medicine?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Monthly while the dose rises / Every three months when stable / Remote check-ins with early visit triggers
- *It depends on:* dose still rising, vomiting or poor intake, diabetes drugs at risk of lows, kidney disease, past eating disorder, remote weights
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA Obesity Association: Drug treatment of obesity
- <sub>`nutrit-296`, draft</sub>

</details>

<details>
<summary><b>Preterm nutrition</b> (9)</summary>

**Start intravenous nutrition on the first day for a very preterm baby?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Full intravenous nutrition from the first hours / Starter amino acid and glucose fluid then build up / Early milk feeds with plain fluids
- *It depends on:* birth weight, gestational age, growth restriction, line access, blood sugar, expected time to full feeds
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: parenteral nutrition in preterm infants
- *Documents:* [Guidelines for parenteral nutrition in preterm infants: The American Society for Parenteral…](https://doi.org/10.1002/jpen.2550) (2023)
- <sub>`nutrit-053`, checked by an AI acting as a specialist</sub>

**Increase milk feeds in a very preterm baby today, or hold steady?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Increase feeds / Keep the same volume / Stop feeds and examine for bowel injury
- *It depends on:* belly exam, vomiting, breathing pauses, stool, blood pressure drugs, feeding volume
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPEN: nutrition for infants at risk of necrotizing enterocolitis
- <sub>`nutrit-055`, checked by an AI acting as a specialist</sub>

**Return stoma output to the lower bowel in a baby after bowel surgery?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Feed output into the lower stoma / Adjust milk and add sodium without it / Close the stoma early / Longer IV nutrition
- *It depends on:* stoma output and sodium loss, weight gain, lower bowel open on contrast study, weeks since surgery, planned closure date, staff able to do it
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`nutrit-227`, checked by an AI acting as a specialist</sub>

**Start iron drops early, or wait, in a preterm baby fed human milk?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start in the first weeks once feeds are established / Start at about one month / Delay and check ferritin after transfusions
- *It depends on:* birth weight, age in weeks, transfusions given, ferritin, fortifier or formula iron content, erythropoietin use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: iron deficiency in infants and young children
- *Documents:* [Prevention, Screening, Diagnosis, and Treatment of Iron Deficiency and Iron Deficiency Anemia…](https://doi.org/10.1542/peds.2026-077414) (2026)
- <sub>`nutrit-228`, checked by an AI acting as a specialist</sub>

**Start milk early in a growth-restricted preterm baby whose cord blood flow was absent or reversed?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Small human milk feeds in the first day or two / Wait a few days with IV nutrition / Start early but advance slowly
- *It depends on:* gestational age, birth weight centile, belly exam, blood pressure drugs, mother's milk available, passed meconium
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPEN: nutrition for infants at risk of necrotizing enterocolitis
- <sub>`nutrit-229`, checked by an AI acting as a specialist</sub>

**Which fat emulsion for a very preterm baby starting intravenous nutrition?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Mixed oil emulsion / Soybean oil emulsion / Fish oil emulsion for liver disease
- *It depends on:* gestational age, eye disease risk, expected weeks of treatment, direct bilirubin, triglycerides, growth
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: parenteral nutrition in preterm infants
- *Documents:* [ASPEN lipid injectable emulsion safety recommendations part 2: Neonate and pediatric…](https://doi.org/10.1002/ncp.10778) (2021); [Guidelines for parenteral nutrition in preterm infants: The American Society for Parenteral…](https://doi.org/10.1002/jpen.2550) (2023)
- <sub>`nutrit-230`, checked by an AI acting as a specialist</sub>

**Which fortifier should be added to human milk for a very preterm baby?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cow's milk based fortifier / Human milk based fortifier / Individualized fortification with extra protein
- *It depends on:* birth weight, growth rate, bowel risk, donor or mother's milk, feeding intolerance, cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: human milk for very low birth weight infants
- *Documents:* [Promoting Human Milk and Breastfeeding for the Very Low Birth Weight Infant: Clinical Report](https://doi.org/10.1542/peds.2025-073625) (2026)
- <sub>`nutrit-066`, checked by an AI acting as a specialist</sub>

**Stop intravenous nutrition and take out the central line as milk feeds rise in a preterm baby?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and remove the line at a set milk volume / Taper by arm vein for a day or two / Keep the line until full feeds
- *It depends on:* milk volume tolerated, days of line use, weight gain, glucose, other drugs needing the line, belly signs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`nutrit-231`, checked by an AI acting as a specialist</sub>

**Send a preterm baby home on fortified milk or enriched formula, or on plain breast milk?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Plain breast milk with growth checks / Fortified breast milk feeds / Preterm discharge formula
- *It depends on:* weight gain, head growth, bone blood tests, weight at discharge, breastfeeding plan, feeding volume
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: hospital discharge of the high-risk neonate
- <sub>`nutrit-067`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Rare causes of obesity</b> (7)</summary>

**Send a person with Prader-Willi syndrome to emergency for vomiting or a swollen belly?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency CT and surgical review now / Emergency exam, X-ray and observation / Same-day clinic exam for one mild vomit without swelling
- *It depends on:* recent food binge, vomiting, belly swelling, temperature, pain tolerance, usual behavior
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: Prader-Willi syndrome health supervision
- <sub>`nutrit-232`, checked by an AI acting as a specialist</sub>

**Order genetic tests in a child with early severe obesity?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Obesity gene panel / Prader-Willi test / Endocrine review before gene tests
- *It depends on:* age at onset, extreme hunger, developmental delay, low muscle tone as a baby, short stature, family history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: childhood obesity evaluation and treatment; Endocrine Society: pediatric obesity
- *Documents:* [Clinical Practice Guideline for the Evaluation and Treatment of Children and Adolescents With…](https://doi.org/10.1542/peds.2022-060640) (2023); [Pediatric Obesity-Assessment, Treatment, and Prevention: An Endocrine Society Clinical…](https://doi.org/10.1210/jc.2016-2573) (2017)
- <sub>`nutrit-056`, checked by an AI acting as a specialist</sub>

**Which workup for fast weight gain after treatment of a tumor near the pituitary?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Pituitary hormone tests and dose review / Brain MRI for regrowth plus hormone tests / Sleep study and hypothalamic obesity referral
- *It depends on:* sodium and thirst, thyroid and cortisol replacement, steroid dose, tumor scan date, hunger, sleepiness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: hypopituitarism
- *Documents:* [Hormonal Replacement in Hypopituitarism in Adults: An Endocrine Society Clinical Practice…](https://doi.org/10.1210/jc.2016-2118) (2016)
- <sub>`nutrit-233`, checked by an AI acting as a specialist</sub>

**Start setmelanotide or a standard obesity medicine for a child with genetic or hypothalamic obesity?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Setmelanotide / Standard obesity medicine / Food access control and behavior support alone
- *It depends on:* gene result or hypothalamic injury, age, hunger severity, skin moles, depression, past drug response
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: setmelanotide label
- *Documents:* [Imcivree now FDA-approved for acquired hypothalamic obesity](https://epocrates.com/online/article/imcivree-now-fda-approved-for-acquired-hypothalamic-obesity) (2026)
- <sub>`nutrit-057`, checked by an AI acting as a specialist</sub>

**Stop or lower diazoxide choline when glucose rises or swelling appears in Prader-Willi syndrome?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Lower the dose and recheck / Keep the dose and treat glucose or fluid / Stop the drug
- *It depends on:* fasting glucose and A1c, leg or lung swelling, heart disease, growth hormone use, hunger benefit, weight
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: diazoxide choline label
- *Documents:* [Managing Hyperphagia in Prader-Willi Syndrome](https://www.pdr.net/edrug-updates/jun2025) (2025)
- <sub>`nutrit-234`, checked by an AI acting as a specialist</sub>

**Stop setmelanotide when weight or hunger has barely changed after a fair trial?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop the drug / Confirm dosing and continue a short time / Add or switch to a GLP-1 drug
- *It depends on:* percent weight change, hunger score, weeks at full dose, missed doses, exact gene result, skin or mood changes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: setmelanotide label
- *Documents:* [Imcivree now FDA-approved for acquired hypothalamic obesity](https://epocrates.com/online/article/imcivree-now-fda-approved-for-acquired-hypothalamic-obesity) (2026)
- <sub>`nutrit-235`, checked by an AI acting as a specialist</sub>

**How strictly to control food access for a teenager or adult with Prader-Willi syndrome?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Locked food and constant supervision / Planned meals with supervised outings / Legal guardianship or specialist group home
- *It depends on:* food seeking, weight trend, choking or binge history, living setting, decision capacity, response to hunger drug
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: Prader-Willi syndrome health supervision
- <sub>`nutrit-236`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Refeeding syndrome</b> (7)</summary>

**Admit a person at refeeding risk to restart food, or start at home?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Admit for monitored feeding / Home plan with thiamine and tests in days / Day program with frequent tests
- *It depends on:* days of near-zero intake, electrolytes and ECG, pulse and blood pressure, alcohol or eating disorder, blood test access, support at home
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPEN: refeeding syndrome
- *Documents:* [ASPEN Consensus Recommendations for Refeeding Syndrome](https://doi.org/10.1002/ncp.10474) (2020)
- <sub>`nutrit-237`, checked by an AI acting as a specialist</sub>

**Read falling phosphate as refeeding syndrome, or look for another cause?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat as refeeding syndrome / Replace and correct another cause / Treat both together
- *It depends on:* size and timing of the fall, percent of calories given, insulin or ketoacidosis treatment, dialysis, sepsis, antacid or iron infusion
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: refeeding syndrome
- *Documents:* [ASPEN Consensus Recommendations for Refeeding Syndrome](https://doi.org/10.1002/ncp.10474) (2020); [The Australasian Society of Parenteral and Enteral Nutrition: Consensus statements on…](https://doi.org/10.1111/1747-0080.70003) (2025)
- <sub>`nutrit-238`, checked by an AI acting as a specialist</sub>

**Give thiamine before feeding or glucose in a patient at refeeding risk?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Thiamine by vein before feeding / Thiamine together with urgent glucose / Thiamine by mouth when risk is low
- *It depends on:* days of little food, alcohol use or vomiting, low glucose now, confusion or eye signs, vein access, past weight-loss surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPEN: refeeding syndrome
- *Documents:* [ASPEN Consensus Recommendations for Refeeding Syndrome](https://doi.org/10.1002/ncp.10474) (2020); [The Australasian Society of Parenteral and Enteral Nutrition: Consensus statements on…](https://doi.org/10.1111/1747-0080.70003) (2025)
- <sub>`nutrit-239`, checked by an AI acting as a specialist</sub>

**Start feeding at a low rate because of refeeding risk?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Low start with daily increases / Near-target start with close blood tests / Correct electrolytes before feeding
- *It depends on:* body mass index, weight loss, days of little food, low potassium phosphate or magnesium, alcohol use, illness severity
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: refeeding syndrome
- *Documents:* [ASPEN Consensus Recommendations for Refeeding Syndrome](https://doi.org/10.1002/ncp.10474) (2020); [The Australasian Society of Parenteral and Enteral Nutrition: Consensus statements on…](https://doi.org/10.1111/1747-0080.70003) (2025)
- <sub>`nutrit-058`, checked by an AI acting as a specialist</sub>

**Check phosphate, potassium and magnesium more than once a day after feeding starts?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Every 12 hours at first with heart monitoring / Daily / Every few days once stable
- *It depends on:* starting levels, risk category, calorie rate, days since feeding began, kidney function, replacement given
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: refeeding syndrome
- *Documents:* [ASPEN Consensus Recommendations for Refeeding Syndrome](https://doi.org/10.1002/ncp.10474) (2020); [The Australasian Society of Parenteral and Enteral Nutrition: Consensus statements on…](https://doi.org/10.1111/1747-0080.70003) (2025)
- <sub>`nutrit-240`, checked by an AI acting as a specialist</sub>

**Cut calories when phosphate drops after feeding starts?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Replace phosphate, give thiamine and hold the rate / Replace phosphate, give thiamine and cut calories / Stop feeding with ICU review
- *It depends on:* phosphate level, speed of fall, potassium and magnesium, heart rhythm, breathing effort, calorie rate, thiamine given
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPEN: refeeding syndrome
- *Documents:* [ASPEN Consensus Recommendations for Refeeding Syndrome](https://doi.org/10.1002/ncp.10474) (2020)
- <sub>`nutrit-059`, checked by an AI acting as a specialist</sub>

**Give a diuretic or cut salt and fluid when swelling or breathlessness follows refeeding?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cut sodium and fluid, keep feeding / Add thiamine and heart ultrasound / Diuretic with electrolyte replacement / Move to monitored bed
- *It depends on:* oxygen level, weight gain speed, heart function on ultrasound, thiamine given, sodium and fluid load, albumin
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPEN: refeeding syndrome
- *Documents:* [ASPEN Consensus Recommendations for Refeeding Syndrome](https://doi.org/10.1002/ncp.10474) (2020)
- <sub>`nutrit-241`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Supplement safety</b> (5)</summary>

**Trust a normal troponin in a patient with chest pain who takes high-dose biotin?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Ask the lab for a method free of biotin effect / Go by ECG and symptoms and keep testing / Accept the result when the method is unaffected
- *It depends on:* biotin dose and last intake, kidney function, lab method affected or not, ECG, pain timing, change on repeat test
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: biotin interference with laboratory tests
- <sub>`nutrit-242`, checked by an AI acting as a specialist</sub>

**Advise a teenager or athlete to stop energy drinks or pre-workout products?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Stop completely / Cut to a lower caffeine limit / Stop and get an ECG for palpitations or fainting
- *It depends on:* age, caffeine per day, palpitations or fainting, heart disease in the family, stimulant medicine, sleep and anxiety
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: sports drinks and energy drinks; International Society of Sports Nutrition: energy drinks
- *Documents:* [International society of sports nutrition position stand: energy drinks and energy shots](https://doi.org/10.1080/15502783.2023.2171314) (2023)
- <sub>`nutrit-243`, checked by an AI acting as a specialist</sub>

**Continue a supplement during chemotherapy or treatment with an anticoagulant?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop until treatment ends / Continue only a replaced deficiency / Continue with INR or drug level checks
- *It depends on:* product and dose, cancer drug or anticoagulant, platelets and INR, kidney or liver function, proven deficiency, patient's reasons
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: warfarin label
- <sub>`nutrit-244`, checked by an AI acting as a specialist</sub>

**Admit, or stop the product and recheck, when a vitamin D overdose raises calcium?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop vitamin D and calcium and recheck within days / Admit for IV fluid and heart monitoring / Add a steroid or bone drug when calcium stays high
- *It depends on:* calcium level, confusion or vomiting, kidney function, ECG, vitamin D level and product dose, thiazide or calcium use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: vitamin D
- <sub>`nutrit-267`, draft</sub>

**Stop all supplements when liver tests rise with no clear cause?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop all products and repeat tests / Stop and refer urgently for jaundice or clotting change / Stop only the likely product
- *It depends on:* bilirubin and INR, start dates of each product, prescription drugs, viral hepatitis results, alcohol, muscle injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: drug-induced liver injury
- *Documents:* [ACG Clinical Guideline: Diagnosis and Management of Idiosyncratic Drug-Induced Liver Injury](https://doi.org/10.14309/ajg.0000000000001259) (2021)
- <sub>`nutrit-245`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Tube feeding amounts</b> (2)</summary>

**Speed up tube feeds to make up hours lost to tests, or return to the usual rate?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Raise the rate to reach the daily volume / Return to the usual rate / Give the missing volume as small extra feeds
- *It depends on:* volume missed, stomach or small bowel feeding, vomiting or swollen belly, insulin plan, refeeding risk, vasopressor dose
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: Nutrition support in critical illness
- <sub>`nutrit-283`, draft</sub>

**Cut tube feeds now that an adult is eating more by mouth?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Change to night feeds only / Cut daytime feeds step by step / Stop feeds and keep the tube for now / Keep full feeds
- *It depends on:* share of needs eaten by mouth, swallow test result, weight trend, appetite timing, medicines still given by tube
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: Safe practices for enteral nutrition
- <sub>`nutrit-286`, draft</sub>

</details>

<details>
<summary><b>Tube feeding safety</b> (5)</summary>

**Restart feeds when the nose tube mark has moved after coughing or vomiting?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Hold feeds and get an X-ray / Test stomach fluid, then decide / Replace the tube / Restart when the mark and fluid match the record
- *It depends on:* change in the mark at the nostril, new cough or oxygen need, tube type, last X-ray, fluid drawn back, sedation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPEN: Safe practices for enteral nutrition
- *Documents:* [ASPEN Safe Practices for Enteral Nutrition Therapy (Formula: see text)](https://doi.org/10.1177/0148607116673053) (2017)
- <sub>`nutrit-280`, draft</sub>

**Stop tube feeds for a procedure, or keep them running until called?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Stop at the standard fasting time / Keep feeding until called / Stop early and start dextrose
- *It depends on:* breathing tube protected, stomach or small bowel tip, airway or belly surgery, exact start time, insulin running, feeding time already lost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASA: Preoperative fasting
- <sub>`nutrit-281`, draft</sub>

**Pause tube feeds while the patient lies flat for washing, turning or a scan?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Keep feeding with a brief flat time / Pause and restart straight after / Do the care with the head raised
- *It depends on:* minutes lying flat, tube tip position, past vomiting or aspiration, breathing tube, can the head stay raised
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: Safe practices for enteral nutrition
- <sub>`nutrit-282`, draft</sub>

**Change the feeding bag now, or let this formula keep running?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Change bag and tubing now / Finish within the allowed hang time / Use smaller volumes from the next bag
- *It depends on:* hours hanging, ready-to-hang or poured formula, powder or human milk added, room heat, weak immunity or newborn, disconnections
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* ASPEN: Safe practices for enteral nutrition
- *Documents:* [ASPEN Safe Practices for Enteral Nutrition Therapy (Formula: see text)](https://doi.org/10.1177/0148607116673053) (2017)
- <sub>`nutrit-284`, draft</sub>

**Use an adapter or change the tube when the syringe does not fit the feeding tube?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Get the matching syringe / Use an approved temporary adapter / Change the tube or its end piece
- *It depends on:* connector type, age of the tube, tube change due, risk of joining a vein line, feed or medicine urgent, correct stock nearby
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* FDA: Medical device tubing misconnections; ISMP: Enteral connectors
- <sub>`nutrit-285`, draft</sub>

</details>

<details>
<summary><b>Vitamin and mineral deficiency</b> (13)</summary>

**Test the vitamin D level, or give a supplement without testing?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Standard intake advice without a test / Supplement without testing / Test and treat to the result
- *It depends on:* age, pregnancy, bone disease or fractures, malabsorption or weight-loss surgery, dark skin or little sun, kidney disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: vitamin D for prevention of disease; USPSTF: vitamin D deficiency screening in adults
- *Documents:* [Vitamin D for the Prevention of Disease: An Endocrine Society Clinical Practice Guideline](https://doi.org/10.1210/clinem/dgae290) (2024)
- <sub>`nutrit-068`, checked by an AI acting as a specialist</sub>

**Test vitamin B12 in an adult without symptoms who takes metformin or an acid blocker for years?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Test now and repeat at intervals / Supplement without testing / Test only when anemia or numbness appears
- *It depends on:* years of use and dose, age, anemia or numb feet, vegan diet, stomach or bowel surgery, B12 already in a multivitamin
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: standards of care in diabetes
- *Documents:* [Diagnosis, Treatment and Long-Term Management of Vitamin B12 Deficiency in Adults: A Delphi…](https://doi.org/10.3390/jcm13082176) (2024)
- <sub>`nutrit-246`, checked by an AI acting as a specialist</sub>

**Treat a low zinc level found during acute illness, or repeat it after recovery?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat now for clear signs or high losses / Repeat when inflammation settles / Short trial with copper checks
- *It depends on:* C-reactive protein, albumin, rash around mouth or hands, diarrhea or stoma losses, copper level, wound healing
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`nutrit-247`, checked by an AI acting as a specialist</sub>

**Give IV thiamine before test results in a confused malnourished or alcohol-dependent adult?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* High-dose IV thiamine now / High-dose thiamine plus magnesium, before or with glucose / Preventive dose by vein or muscle only if another cause explains the confusion
- *It depends on:* confusion, eye movement signs, unsteady walking, alcohol use, poor intake or vomiting, planned glucose infusion
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASAM: alcohol withdrawal management
- *Documents:* [The ASAM Clinical Practice Guideline on Alcohol Withdrawal Management](https://doi.org/10.1097/adm.0000000000000668) (2020)
- <sub>`nutrit-069`, checked by an AI acting as a specialist</sub>

**Give thiamine for new heart failure in a malnourished or heavily drinking patient before tests?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* IV thiamine now with heart failure care / Thiamine by mouth with outpatient care when stable / Test the level first without delaying other care
- *It depends on:* lactate, leg swelling, poor intake or weight-loss surgery, loop diuretic use, blood pressure, eye or walking signs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`nutrit-248`, checked by an AI acting as a specialist</sub>

**Replace copper by mouth or by vein for low copper with walking trouble or low blood counts?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop zinc and give copper by mouth / Copper by vein first, then by mouth / Treat copper and B12 lack together
- *It depends on:* speed of decline, zinc supplement or denture cream use, past stomach surgery, B12 level, blood counts, ceruloplasmin
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASMBS: nutrition for the surgical weight loss patient
- *Documents:* [American Society for Metabolic and Bariatric Surgery Integrated Health Nutritional Guidelines…](https://doi.org/10.1016/j.soard.2016.12.018) (2017)
- <sub>`nutrit-249`, checked by an AI acting as a specialist</sub>

**Treat a child with nutritional rickets by daily vitamin D or a single large dose?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Daily vitamin D plus calcium / Single large dose plus calcium / Admit for IV calcium then vitamin D
- *It depends on:* age, calcium level, seizures or spasms, x-ray changes, calcium intake, family ability to give daily doses
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Pediatric Endocrine Society: global consensus on nutritional rickets
- <sub>`nutrit-071`, checked by an AI acting as a specialist</sub>

**Treat for niacin lack before tests in a malnourished adult with a sun-pattern rash and confusion?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Niacin-type vitamin plus thiamine now / Look for carcinoid or a drug cause as well / Several B vitamins by vein when eating is unsafe
- *It depends on:* alcohol use, diarrhea, isoniazid use, carcinoid history, thiamine given, infection signs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`nutrit-250`, checked by an AI acting as a specialist</sub>

**Treat unsteady walking after nitrous oxide use before vitamin B12 results return?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* B12 injections now and stop nitrous oxide / Injections plus same-day spine MRI / High-dose B12 tablets if injections are refused
- *It depends on:* amount and last use, weakness or bladder trouble, position sense, spine MRI, homocysteine or methylmalonic acid, vegan diet
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`nutrit-251`, checked by an AI acting as a specialist</sub>

**Treat vitamin B12 deficiency with injections or high-dose tablets?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Injections / High-dose daily tablets / Injections first then tablets
- *It depends on:* nerve or memory symptoms, cause of deficiency, stomach or bowel surgery, B12 level, anemia severity, metformin or acid suppressor use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* BC Guidelines: vitamin B12 deficiency
- *Documents:* [Diagnosis, Treatment and Long-Term Management of Vitamin B12 Deficiency in Adults: A Delphi…](https://doi.org/10.3390/jcm13082176) (2024)
- <sub>`nutrit-070`, checked by an AI acting as a specialist</sub>

**Give fat-soluble vitamins as usual tablets, water-mixable form or injection in poor fat absorption?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Higher-dose usual tablets / Water-mixable product / Injection for bleeding or severe lack
- *It depends on:* bile flow blockage or pancreas failure, INR, night vision, walking or reflexes, current levels, bleeding risk with injection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASLD: malnutrition in cirrhosis
- *Documents:* [Malnutrition, Frailty, and Sarcopenia in Patients With Cirrhosis: 2021 Practice Guidance by…](https://doi.org/10.1002/hep.32049) (2021)
- <sub>`nutrit-252`, checked by an AI acting as a specialist</sub>

**Add extra zinc, copper or selenium during long intravenous nutrition or high bowel losses?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Standard trace element mix / Add single elements to the measured level / Cut copper and manganese for cholestasis
- *It depends on:* stool or stoma output, weeks on intravenous nutrition, liver tests, blood levels, inflammation markers, skin or blood count changes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: trace elements in parenteral nutrition
- <sub>`nutrit-072`, checked by an AI acting as a specialist</sub>

**Stop a vitamin B6 product when a patient develops numb or burning feet?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop B6 products and recheck in months / Stop and test for other nerve causes / Switch to a product without high-dose B6
- *It depends on:* total daily dose from all products, months of use, diabetes or alcohol, B12 level, isoniazid use, symptom spread
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: vitamin B6
- <sub>`nutrit-253`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Weight-loss surgery emergencies</b> (2)</summary>

**Transfer a patient with belly pain after weight-loss surgery, or treat locally?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Operate locally now / Transfer to a bariatric center / Keep locally with surgeon-to-surgeon advice
- *It depends on:* heart rate and blood pressure, CT findings, time since surgery, local surgeon's experience, transfer time, pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASMBS: Emergency care of the bariatric patient
- <sub>`nutrit-289`, draft</sub>

**Call the bariatric surgeon before passing a nose tube after past gastric bypass?**

- *When:* Dose and deliver · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call the surgeon first / Scan first and give fluids / Pass it under X-ray or scope guidance
- *It depends on:* weeks since surgery, type of operation, vomiting or swollen belly, leak suspected, airway risk, imaging available
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASMBS: Emergency care of the bariatric patient
- <sub>`nutrit-288`, draft</sub>

</details>

## Documents behind this page

184 of 306 decisions name a document. When one of these changes, the decisions that use it need another look.

<details>
<summary>See all 99 documents</summary>

| Document | From | Decisions | How far AI read it |
| :--- | :--- | ---: | :--- |
| [Pharmacologic treatment of obesity in adults: Standards of care in overweight and obesity](https://doi.org/10.1136/bmjdrc-2025-005729) (2026) | ADA Obesity Association | 19 | AI opened the full text |
| [The American Psychiatric Association Practice Guideline for the Treatment of Patients With Eating Disorders](https://doi.org/10.1176/appi.ajp.23180001) (2023) | APA | 14 | AI opened the full text |
| [Medical Management of Restrictive Eating Disorders in Adolescents and Young Adults](https://doi.org/10.1016/j.jadohealth.2022.08.006) (2022) | SAHM | 13 | AI opened the full text |
| [Choosing the Ideal Endoscopic Enteral Access Method: AGA Practice Update (news report)](https://mdedge.com/content/choosing-ideal-endoscopic-enteral-access-method-aga-practice-update) | AGA | 9 | AI saw it only in search results |
| [AGA Clinical Practice Update on Management of Short Bowel Syndrome: Expert Review](https://gastro.org/?p=70169) (2022) | AGA | 8 | AI saw it only in search results |
| [Clinical practice guidelines for the perioperative nutrition, metabolic, and nonsurgical support of patients undergoing bariatric procedures - 2019 update: cosponsored by American Association of Clinical Endocrinologists/American College of Endocrinology, The Obesity Society, American Society for Metabolic &amp; Bariatric Surgery, Obesity Medicine Association, and American Society of Anesthesiologists](https://doi.org/10.1016/j.soard.2019.10.025) (2020) | AACE/TOS/ASMBS/OMA/ASA | 8 | AI read the summary |
| [ASPEN Consensus Recommendations for Refeeding Syndrome](https://doi.org/10.1002/ncp.10474) (2020) | ASPEN | 7 | AI read the summary |
| [ASPEN Safe Practices for Enteral Nutrition Therapy (Formula: see text)](https://doi.org/10.1177/0148607116673053) (2017) | ASPEN | 6 | AI read the summary |
| [American Society for Metabolic and Bariatric Surgery Integrated Health Nutritional Guidelines for the Surgical Weight Loss Patient 2016 Update: Micronutrients](https://doi.org/10.1016/j.soard.2016.12.018) (2017) | ASMBS | 6 | AI read the summary |
| [Clinical Practice Guideline for the Evaluation and Treatment of Children and Adolescents With Obesity](https://doi.org/10.1542/peds.2022-060640) (2023) | AAP | 6 | AI saw it only in search results |
| [2022 American Society for Metabolic and Bariatric Surgery (ASMBS) and International Federation for the Surgery of Obesity and Metabolic Disorders (IFSO): Indications for Metabolic and Bariatric Surgery](https://doi.org/10.1016/j.soard.2022.08.013) (2022) | ASMBS/IFSO | 5 | AI read the summary |
| [Malnutrition, Frailty, and Sarcopenia in Patients With Cirrhosis: 2021 Practice Guidance by the American Association for the Study of Liver Diseases](https://doi.org/10.1002/hep.32049) (2021) | American Association for the Study of Liver Diseases | 5 | AI opened the full text |
| [American Society for Gastrointestinal Endoscopy guideline on gastrostomy feeding tubes: summary and recommendations](https://doi.org/10.1016/j.gie.2024.08.044) (2025) | ASGE | 4 | AI read the summary |
| [American Society for Metabolic and Bariatric Surgery: postoperative care pathway guidelines for Roux-en-Y gastric bypass](https://doi.org/10.1016/j.soard.2025.01.005) (2025) | ASMBS | 4 | AI read the summary |
| [Ethical Aspects of Artificially Administered Nutrition and Hydration: An ASPEN Position Paper](https://doi.org/10.1002/ncp.10633) (2021) | ASPEN | 4 | AI read the summary |
| [Screening, Diagnosis, Evaluation, and Staging of Obesity in Adults: Standards of Care in Overweight and Obesity-2026](https://doi.org/10.1136/bmjdrc-2026-006247) (2026) | ADA Obesity Association | 4 | AI opened the full text |
| [The Australasian Society of Parenteral and Enteral Nutrition: Consensus statements on refeeding syndrome](https://doi.org/10.1111/1747-0080.70003) (2025) | AuSPEN | 4 | AI read the summary |
| [A literature review on reoperative metabolic and bariatric surgery for chronic complications: American Society for Metabolic and Bariatric Surgery Clinical Issues Committee and Surgery Revision Task Force](https://doi.org/10.1016/j.soard.2026.05.004) (2026) | ASMBS | 3 | AI read the summary |
| [Joint TOS/OMA/OAC Expert Guidance Statement on the Pharmacological Management of United States Adults With Overweight or Obesity Using the GRADE Approach](https://doi.org/10.1002/oby.70164) (2026) | TOS/OMA/OAC | 3 | AI opened the full text |
| [ASMBS pediatric metabolic and bariatric surgery guidelines, 2018](https://doi.org/10.1016/j.soard.2018.03.019) (2018) | ASMBS | 2 | AI read the summary |
| [ASMBS position statement on the rationale for performance of upper gastrointestinal endoscopy before and after metabolic and bariatric surgery](https://doi.org/10.1016/j.soard.2021.03.007) (2021) | ASMBS | 2 | AI read the summary |
| [ASPEN Lipid Injectable Emulsion Safety Recommendations, Part 1: Background and Adult Considerations](https://doi.org/10.1002/ncp.10496) (2020) | ASPEN | 2 | AI read the summary |
| [ASPEN lipid injectable emulsion safety recommendations part 2: Neonate and pediatric considerations](https://doi.org/10.1002/ncp.10778) (2021) | ASPEN | 2 | AI read the summary |
| [American Society for Metabolic and Bariatric Surgery literature review on risk factors, screening recommendations, and prophylaxis for marginal ulcers after metabolic and bariatric surgery](https://doi.org/10.1016/j.soard.2024.10.013) (2025) | ASMBS | 2 | AI read the summary |
| [American Society for Metabolic and Bariatric Surgery statement on the treatment options for patients with non-response and weight recurrence after metabolic and bariatric surgery](https://doi.org/10.1016/j.soard.2026.04.002) (2026) | ASMBS | 2 | AI read the summary |
| [Cancer Cachexia: ASCO Guideline Rapid Recommendation Update](https://doi.org/10.1200/jco.23.01280) (2023) | ASCO | 2 | AI read the summary |
| [Diagnosis, Treatment and Long-Term Management of Vitamin B12 Deficiency in Adults: A Delphi Expert Consensus](https://doi.org/10.3390/jcm13082176) (2024) | International expert Delphi panel | 2 | AI read the summary |
| [Guidelines for parenteral nutrition in preterm infants: The American Society for Parenteral and Enteral Nutrition](https://doi.org/10.1002/jpen.2550) (2023) | American Society for Parenteral and Enteral Nutrition | 2 | AI read the summary |
| [Guidelines for replacement of a balloon gastrostomy tube in infants and pediatric patients: The American Society for Parenteral and Enteral Nutrition](https://doi.org/10.1002/jpen.70080) (2026) | ASPEN | 2 | AI read the summary |
| [Guidelines for the provision of nutrition support therapy in the adult critically ill patient: The American Society for Parenteral and Enteral Nutrition](https://doi.org/10.1002/jpen.2267) (2022) | ASPEN | 2 | AI read the summary |
| [Imcivree now FDA-approved for acquired hypothalamic obesity](https://epocrates.com/online/article/imcivree-now-fda-approved-for-acquired-hypothalamic-obesity) (2026) | epocrates (FDA news) | 2 | AI saw it only in search results |
| [KDOQI Clinical Practice Guideline for Nutrition in CKD: 2020 Update](https://doi.org/10.1053/j.ajkd.2020.05.006) (2020) | KDOQI and Academy of Nutrition and Dietetics | 2 | AI read the summary |
| [Optimal clinical management of children receiving dietary therapies for epilepsy: Updated recommendations of the International Ketogenic Diet Study Group](https://doi.org/10.1002/epi4.12225) (2018) | International Ketogenic Diet Study Group | 2 | AI opened the full text |
| [Pediatric Obesity-Assessment, Treatment, and Prevention: An Endocrine Society Clinical Practice Guideline](https://doi.org/10.1210/jc.2016-2573) (2017) | Endocrine Society | 2 | AI read the summary |
| [Pharmacotherapy in childhood obesity: Key points from the 2023 AAP clinical practice guideline](https://doi.org/10.1016/j.sempedsurg.2026.151608) (2026) | Review of AAP guideline | 2 | AI read the summary |
| [Replacement of dislodged pediatric balloon gastrostomy tubes: Translating American Society for Parenteral and Enteral Nutrition guidelines into practice](https://doi.org/10.1002/ncp.70215) (2026) | Nutrition in Clinical Practice authors | 2 | AI read the summary |
| [The American Society for Metabolic and Bariatric Surgery (ASMBS) updated position statement on perioperative venous thromboembolism prophylaxis in bariatric surgery](https://doi.org/10.1016/j.soard.2021.10.023) (2022) | ASMBS | 2 | AI saw it only in search results |
| [2023 American Society of Anesthesiologists Practice Guidelines for Preoperative Fasting: Carbohydrate-containing Clear Liquids with or without Protein, Chewing Gum, and Pediatric Fasting Duration-A Modular Update of the 2017 American Society of Anesthesiologists Practice Guidelines for Preoperative Fasting](https://doi.org/10.1097/aln.0000000000004381) (2023) | ASA | 1 | AI read the summary |
| [2023 International Olympic Committee's (IOC) consensus statement on Relative Energy Deficiency in Sport (REDs)](https://doi.org/10.1136/bjsports-2023-106994) (2023) | International Olympic Committee | 1 | AI read the summary |
| [2025 Parenteral Nutrition Product Shortage Recommendations: Lipid Injectable Emulsions](https://nutritioncare.org/wp-content/uploads/2024/12/PN-Lipid-Injectable-Emulsion-Product-Shortage-Considerations-2025.pdf) (2025) | ASPEN | 1 | AI saw it only in search results |
| [2027 American Society of Anesthesiologists Practice Advisory for Preoperative Assessment and Optimization](https://doi.org/10.1097/aln.0000000000006371) (2027) | ASA | 1 | AI read the summary |
| [6 GLP-1 safety actions the FDA took in 2026](https://www.beckershospitalreview.com/glp-1s/6-glp-1-safety-actions-the-fda-took-in-2026/) (2026) | Becker's Hospital Review | 1 | AI saw it only in search results |
| [ACG Clinical Guideline: Diagnosis and Management of Idiosyncratic Drug-Induced Liver Injury](https://doi.org/10.14309/ajg.0000000000001259) (2021) | ACG | 1 | AI read the summary |
| [ACOG Practice Bulletin No. 189: Nausea And Vomiting Of Pregnancy](https://doi.org/10.1097/aog.0000000000002456) (2018) | ACOG | 1 | AI read the summary |
| [AGA Clinical Practice Update on Diet and Nutritional Therapies in Patients With Inflammatory Bowel Disease: Expert Review](https://doi.org/10.1053/j.gastro.2023.11.303) (2024) | AGA | 1 | AI read the summary |
| [AGA Rapid Clinical Practice Update on the Management of Patients Taking GLP-1 Receptor Agonists Prior to Endoscopy: Communication](https://doi.org/10.1016/j.cgh.2023.11.002) (2024) | AGA | 1 | AI read the summary |
| [ASMBS literature review &amp; clinical guidelines on prevention, diagnosis, and treatment of Wernicke's encephalopathy and Wernicke-Korsakoff syndrome](https://doi.org/10.1016/j.soard.2025.03.009) (2025) | ASMBS | 1 | AI read the summary |
| [ASMBS literature review on the treatment of marginal ulcers after metabolic and bariatric surgery](https://doi.org/10.1016/j.soard.2024.10.003) (2025) | ASMBS | 1 | AI read the summary |
| [ASMBS statement on metabolic and bariatric surgery for beneficiaries of Centers for Medicare and Medicaid Services with a review of the literature](https://doi.org/10.1016/j.soard.2023.09.013) (2023) | ASMBS | 1 | AI read the summary |
| [American Association of Clinical Endocrinology Consensus Statement: Algorithm for the Evaluation and Treatment of Adults with Obesity/Adiposity-Based Chronic Disease - 2025 Update](https://doi.org/10.1016/j.eprac.2025.07.017) (2025) | AACE | 1 | AI read the summary |
| [American Society for Gastrointestinal Endoscopy position statement on periendoscopic management of patients on glucagon-like peptide-1 receptor agonists and sodium-glucose cotransporter-2 inhibitors](https://doi.org/10.1016/j.gie.2024.10.057) (2025) | ASGE | 1 | AI saw it only in search results |
| [American Society for Gastrointestinal Endoscopy-European Society of Gastrointestinal Endoscopy guideline on primary endoscopic bariatric and metabolic therapies for adults with obesity](https://doi.org/10.1055/a-2292-2494) (2024) | ASGE/ESGE | 1 | AI read the summary |
| [American Society for Metabolic and Bariatric Surgery and American Hernia Society consensus guideline on bariatric surgery and hernia surgery](https://doi.org/10.1016/j.soard.2018.07.005) (2018) | ASMBS/AHS | 1 | AI read the summary |
| [American Society for Metabolic and Bariatric Surgery literature review on prevention, diagnosis, and management of internal hernias after Roux-en-Y gastric bypass](https://doi.org/10.1016/j.soard.2023.03.019) (2023) | ASMBS | 1 | AI saw it only in search results |
| [American Society for Metabolic and Bariatric Surgery position statement on one-anastomosis gastric bypass](https://doi.org/10.1016/j.soard.2023.11.003) (2024) | ASMBS | 1 | AI read the summary |
| [American Society for Metabolic and Bariatric Surgery review of endobariatric procedures](https://doi.org/10.1016/j.soard.2025.10.001) (2026) | ASMBS | 1 | AI read the summary |
| [An overview and investigation of relapse predictors in anorexia nervosa: A systematic review and meta-analysis](https://doi.org/10.1002/eat.24059) (2024) | International Journal of Eating Disorders authors | 1 | AI read the summary |
| [Blenderized tube feedings: Practice recommendations from the American Society for Parenteral and Enteral Nutrition](https://doi.org/10.1002/ncp.11055) (2023) | ASPEN | 1 | AI read the summary |
| [Clinical Practice Guideline for Diagnosis and Management of Faltering Weight](https://doi.org/10.1542/peds.2025-075764) (2026) | AAP/NASPGHAN | 1 | AI read the summary |
| [Clinical practice guidelines for enhanced recovery after colon and rectal surgery from the American Society of Colon and Rectal Surgeons and the Society of American Gastrointestinal and Endoscopic Surgeons](https://doi.org/10.1007/s00464-022-09758-x) (2023) | American Society of Colon and Rectal Surgeons; SAGES | 1 | AI read the summary |
| [Clinical practice guidelines for the diagnosis and management of intravascular catheter-related infection: 2009 Update by the Infectious Diseases Society of America](https://doi.org/10.1086/599376) (2009) | IDSA | 1 | AI read the summary |
| [Dietary Interventions to Treat Type 2 Diabetes in Adults with a Goal of Remission: An Expert Consensus Statement from the American College of Lifestyle Medicine](https://doi.org/10.1177/15598276221087624) (2022) | American College of Lifestyle Medicine | 1 | AI read the summary |
| [Dietary Supplements and Life Stages: Pregnancy - Health Professional Fact Sheet](https://ods.od.nih.gov/factsheets/Pregnancy-HealthProfessional/) (2026) | NIH Office of Dietary Supplements | 1 | AI saw it only in search results |
| [Early Predictors of Enteral Autonomy in Pediatric Intestinal Failure Resulting From Short Bowel Syndrome: Development of a Disease Severity Scoring Tool](https://doi.org/10.1002/jpen.1691) (2019) | JPEN authors | 1 | AI read the summary |
| [Edmonton Obesity Staging System: association with weight history and mortality risk](https://doi.org/10.1139/h11-058) (2011) | Applied Physiology, Nutrition, and Metabolism authors | 1 | AI read the summary |
| [FDA Requests Removal of Suicidal Behavior and Ideation Warning from Glucagon-Like Peptide-1 Receptor Agonist (GLP-1 RA) Medications](https://www.fda.gov/drugs/drug-safety-communications/fda-requests-removal-suicidal-behavior-and-ideation-warning-glucagon-peptide-1-receptor-agonist-glp) (2026) | FDA | 1 | AI saw it only in search results |
| [FDA approves Glemway, a combination of two peptides, for treatment of obesity](https://www.healio.com/news/endocrinology/20261218/fda-approves-glemway-a-combination-of-two-peptides-for-treatment-of-obesity) (2026) | Healio | 1 | AI saw it only in search results |
| [GLIM consensus approach to diagnosis of malnutrition: A 5-year update](https://doi.org/10.1002/jpen.2756) (2025) | GLIM (ASPEN and partner societies) | 1 | AI read the summary |
| [Guidelines for nutrition in adults with head and neck cancer: The American Society for Parenteral and Enteral Nutrition](https://doi.org/10.1002/jpen.70067) (2026) | ASPEN | 1 | AI read the summary |
| [Hormonal Replacement in Hypopituitarism in Adults: An Endocrine Society Clinical Practice Guideline](https://doi.org/10.1210/jc.2016-2118) (2016) | Endocrine Society | 1 | AI saw it only in search results |
| [Individualized Metabolic Surgery Score: Procedure Selection Based on Diabetes Severity](https://doi.org/10.1097/SLA.0000000000002407) (2017) | Annals of Surgery authors | 1 | AI read the summary |
| [Infant Botulism Outbreak Linked to Powdered Infant Formula, June 2026](https://www.cdc.gov/botulism/outbreaks-investigations/infant-formula-june-2026/index.html) (2026) | CDC | 1 | AI saw it only in search results |
| [International society of sports nutrition position stand: energy drinks and energy shots](https://doi.org/10.1080/15502783.2023.2171314) (2023) | International Society of Sports Nutrition | 1 | AI read the summary |
| [Iodine - Health Professional Fact Sheet](https://ods.od.nih.gov/factsheets/Iodine) (2026) | NIH Office of Dietary Supplements | 1 | AI saw it only in search results |
| [Literature review on antiobesity medication use for metabolic and bariatric surgery patients from the American Society for Metabolic and Bariatric Surgery Clinical Issues Committee](https://doi.org/10.1016/j.soard.2022.07.002) (2022) | ASMBS | 1 | AI read the summary |
| [Malnutrition risk screening in adult oncology outpatients: An ASPEN systematic review and clinical recommendations](https://doi.org/10.1002/jpen.2688) (2024) | ASPEN | 1 | AI read the summary |
| [Managing Hyperphagia in Prader-Willi Syndrome](https://www.pdr.net/edrug-updates/jun2025) (2025) | PDR | 1 | AI saw it only in search results |
| [Medical Management of Kidney Stones: AUA Guideline (2026) Part I: Evaluation of Patients With Kidney Stones and Dietary Management of Patients With Calcium Stones](https://doi.org/10.1097/ju.0000000000005227) (2026) | AUA | 1 | AI read the summary |
| [Metabolic bone changes after bariatric surgery: 2020 update, American Society for Metabolic and Bariatric Surgery Clinical Issues Committee position statement](https://doi.org/10.1016/j.soard.2020.09.031) (2021) | ASMBS | 1 | AI saw it only in search results |
| [Most patients can continue diabetes, weight loss GLP-1 drugs before surgery, those at highest risk for GI problems should follow liquid diet before procedure](https://www.eurekalert.org/news-releases/1063110) (2024) | ASA, AGA, ASMBS, ISPCOP and SAGES | 1 | AI saw it only in search results |
| [Multivitamin/mineral Supplements - Health Professional Fact Sheet](https://ods.od.nih.gov/factsheets/MVMS-HealthProfessional/) (2026) | NIH Office of Dietary Supplements | 1 | AI saw it only in search results |
| [North American Society for Pediatric Gastroenterology, Hepatology, and Nutrition Position Paper: Plant-based Milks](https://doi.org/10.1097/mpg.0000000000002799) (2020) | North American Society for Pediatric Gastroenterology, Hepatology, and Nutrition | 1 | AI read the summary |
| [Optimal clinical management of children receiving ketogenic parenteral nutrition: a clinical practice guide](https://doi.org/10.1111/dmcn.14306) (2020) | International expert group | 1 | AI read the summary |
| [Outbreak Investigation of Infant Botulism: Infant Formula (November 2025)](https://www.fda.gov/food/outbreaks-foodborne-illness/outbreak-investigation-infant-botulism-infant-formula-november-2025) (2025) | FDA | 1 | AI saw it only in search results |
| [Outbreak Investigation of Infant Botulism: Powdered Infant Formula (June 2026)](https://www.fda.gov/food/outbreaks-foodborne-illness/outbreak-investigation-infant-botulism-powdered-infant-formula-june-2026) (2026) | FDA | 1 | AI saw it only in search results |
| [Predicting 30-day mortality following PEG insertion: External validation of the Sheffield Gastrostomy Score and analysis for additional predictors](https://doi.org/10.1016/j.clnesp.2021.01.032) (2021) | Clinical Nutrition ESPEN authors | 1 | AI read the summary |
| [Preventing Obesity in Midlife Women: A Recommendation From the Women's Preventive Services Initiative](https://doi.org/10.7326/M22-0252) (2022) | Women's Preventive Services Initiative | 1 | AI read the summary |
| [Prevention, Screening, Diagnosis, and Treatment of Iron Deficiency and Iron Deficiency Anemia in Infants, Children, and Adolescents: Clinical Report](https://doi.org/10.1542/peds.2026-077414) (2026) | AAP | 1 | AI read the summary |
| [Promoting Human Milk and Breastfeeding for the Very Low Birth Weight Infant: Clinical Report](https://doi.org/10.1542/peds.2025-073625) (2026) | AAP | 1 | AI read the summary |
| [Providing a Primary Care Medical Home for Children and Youth With Cerebral Palsy](https://doi.org/10.1542/peds.2022-060055) (2022) | AAP | 1 | AI read the summary |
| [Recognizing and Responding to Medical Neglect: Clinical Report](https://doi.org/10.1542/peds.2026-079368) (2026) | AAP | 1 | AI read the summary |
| [Risk Factors for Readmission After Same-Day Discharge Sleeve Gastrectomy: a Metabolic and Bariatric Surgery Accreditation and Quality Improvement Program Database Analysis](https://doi.org/10.1007/s11695-022-05919-y) (2022) | Obesity Surgery authors | 1 | AI read the summary |
| [Screening for Eating Disorders in Adolescents and Adults: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2022.1806) (2022) | US Preventive Services Task Force | 1 | AI read the summary |
| [The ASAM Clinical Practice Guideline on Alcohol Withdrawal Management](https://doi.org/10.1097/adm.0000000000000668) (2020) | ASAM | 1 | AI saw it only in search results |
| [The transfer of drugs and therapeutics into human breast milk: an update on selected topics](https://doi.org/10.1542/peds.2013-1985) (2013) | AAP | 1 | AI read the summary |
| [Validation and improvement of a highly predictive bariatric surgery mortality risk calculator to include sleeve gastrectomy using MBSAQIP 2015-2017 data](https://doi.org/10.1016/j.soard.2020.02.011) (2020) | Surgery for Obesity and Related Diseases authors | 1 | AI read the summary |
| [Vitamin D for the Prevention of Disease: An Endocrine Society Clinical Practice Guideline](https://doi.org/10.1210/clinem/dgae290) (2024) | Endocrine Society | 1 | AI read the summary |
| [Weight stigma and bias: standards of care in overweight and obesity-2025](https://doi.org/10.1136/bmjdrc-2025-004962) (2025) | ADA Obesity Association | 1 | AI read the summary |
| [clinician.nejm.org (search result gave no article title)](https://clinician.nejm.org/CLINdwNA60014) (2026) | NEJM Clinician | 1 | AI saw it only in search results |

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Test an infant with severe eczema before peanut is first eaten? ([Allergy and immunology](allergy-and-immunology.md))
- Which step first for fasting triglycerides over 500 without pancreatitis? ([Cardiology](cardiology.md))
- Feed at full calories, or deliberately less, in the first ICU week? ([Critical care](critical-care.md))
- Start parenteral nutrition when tube feeding falls short in the first ICU week? ([Critical care](critical-care.md))
- Start tube feeding while the patient is still on vasopressors? ([Critical care](critical-care.md))
- Feed by mouth, by tube or through a vein in acute pancreatitis? ([Gastroenterology and liver](gastroenterology-and-liver.md))
- Place a feeding tube in advanced dementia when eating declines? ([Geriatrics and palliative care](geriatrics-and-palliative-care.md))
- Tell a person with kidney disease and high potassium to avoid fruit and vegetables, or look elsewhere first? ([Nephrology](nephrology.md))
- Give probiotics to a very preterm baby to prevent bowel disease? ([Pediatrics and newborn care](pediatrics-and-newborn-care.md))
- Offer weight-loss medicine or surgery to an adolescent with obesity? ([Pediatrics and newborn care](pediatrics-and-newborn-care.md))
- Supplement a breastfed newborn who has lost 8 to 10 percent of birth weight? ([Pediatrics and newborn care](pediatrics-and-newborn-care.md))
- Use donor milk or preterm formula when a very preterm baby's own mother's milk runs short? ([Pediatrics and newborn care](pediatrics-and-newborn-care.md))
- Add backup or switch from the pill when starting tirzepatide or an antiseizure drug? ([Primary care and prevention](primary-care-and-prevention.md))
- Test for liver scarring or sleep apnea at a first visit for obesity? ([Primary care and prevention](primary-care-and-prevention.md))
