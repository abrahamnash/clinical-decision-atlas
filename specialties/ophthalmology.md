# Ophthalmology

[← Psychiatry and addiction](psychiatry-and-addiction.md) · [All specialties](README.md) · [Ear, nose and throat →](ear-nose-and-throat.md)

[Studies, code and data for this specialty](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/landscape/specialties/ophthalmology.md)

**320 decisions across 80 clinical problems.** Open a problem to see its decisions, in order of care.

■ AI acts, a clinician checks samples: 0 · ● AI recommends, the clinician decides: 142 · ▲ AI informs, the clinician decides: 178

AI might help with 315 of these. The other 5 rest on human judgment.

> **Research only. No clinician has reviewed it. Never use it for patient care.** AI wrote it. Each decision says how far it has been checked.

<details>
<summary><b>After eye surgery</b> (4)</summary>

**Stop, taper or extend steroid drops weeks after cataract surgery?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop as planned / Taper slowly / Extend and recheck / Change to a non-steroid drop
- *It depends on:* cells on exam, pain or light sensitivity, eye pressure, diabetes or past uveitis, drops really used
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: cataract surgery; ASCRS: postoperative inflammation
- <sub>`ophtha-311`, draft</sub>

**Take out these corneal stitches now, or leave them?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove now / Remove some / Leave and recheck
- *It depends on:* loose or broken stitch, weeks since surgery, age, astigmatism, new vessels or infection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: corneal transplantation and trauma repair
- <sub>`ophtha-312`, draft</sub>

**Prescribe new glasses now after cataract surgery, or wait for the eye to settle?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Prescribe now / Temporary ready-made glasses / Repeat the reading in weeks / Wait for the second eye
- *It depends on:* weeks since surgery, stable readings, corneal swelling, second eye planned, work or driving needs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AOA: care after cataract surgery; AAO: cataract surgery
- <sub>`ophtha-313`, draft</sub>

**Clear this person for work, lifting or swimming after eye surgery now, or later?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Return now / Light duties first / Wait until the next check
- *It depends on:* operation type, days since surgery, gas in the eye, dusty or heavy work, wound seal
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* AAO: recovery after eye surgery
- <sub>`ophtha-314`, draft</sub>

</details>

<details>
<summary><b>Amblyopia</b> (4)</summary>

**Refer a preschool child after a failed vision or photo screen, or screen again?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer for a full eye exam with drops / Repeat the screen within months / Refer at once for an eye turn or abnormal red reflex
- *It depends on:* age, screen type and result, difference between the eyes, eye turn or droopy lid seen, family history of lazy eye, how well the child cooperated
- *AI:* ● recommends. Today: early research
- *Guidance to check:* USPSTF: vision screening in children; AAO: pediatric eye evaluations
- *Documents:* [Pediatric Eye Evaluations Preferred Practice Pattern](https://doi.org/10.1016/j.ophtha.2022.10.030) (2023); [Instrument-Based Screening for the Detection of Amblyopia and Amblyopia Risk Factors: A Report…](https://doi.org/10.1016/j.ophtha.2025.07.007) (2025)
- <sub>`ophtha-075`, checked by an AI acting as a specialist</sub>

**Start patching or atropine drops now, or try glasses alone first in a child with a weak eye?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Glasses alone then recheck / Add patching / Add atropine drops / Digital treatment with glasses
- *It depends on:* age, acuity in each eye, glasses need, eye turn, weeks already in glasses, likely cooperation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: amblyopia
- *Documents:* [Amblyopia Preferred Practice Pattern](https://doi.org/10.1016/j.ophtha.2022.11.003) (2023)
- <sub>`ophtha-001`, checked by an AI acting as a specialist</sub>

**Which treatment for a weak eye first found after age seven?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Glasses alone then recheck / Add patching or atropine drops / Digital headset or tablet treatment with glasses / Accept and protect the good eye
- *It depends on:* age, acuity in each eye, any past treatment, glasses need and wear, eye turn, school and family willingness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: amblyopia
- *Documents:* [Amblyopia Preferred Practice Pattern](https://doi.org/10.1016/j.ophtha.2022.11.003) (2023)
- <sub>`ophtha-076`, checked by an AI acting as a specialist</sub>

**Step up, switch or taper when a child's weak eye stops improving?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Check wear, glasses and diagnosis / Increase patching or atropine / Switch to filter or digital treatment / Taper with recurrence checks
- *It depends on:* months of treatment, true hours worn, change in glasses strength, acuity in both eyes, skin or drop side effects, missed nerve or retinal disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: amblyopia
- *Documents:* [Amblyopia Preferred Practice Pattern](https://doi.org/10.1016/j.ophtha.2022.11.003) (2023)
- <sub>`ophtha-077`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Angle closure</b> (7)</summary>

**Treat a painful red eye with haloes and vomiting as acute angle closure before the eye specialist arrives?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Start pressure-lowering drugs and call the eye specialist now / Transfer at once if pressure cannot be measured
- *It depends on:* eye pressure, fixed mid-size pupil, cloudy cornea, vision, new drugs that widen the pupil or topiramate, kidney disease or asthma
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: primary angle-closure disease
- *Documents:* [Primary Angle-Closure Disease Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2025.12.030) (2026)
- <sub>`ophtha-002`, checked by an AI acting as a specialist</sub>

**Is sudden angle closure in both eyes a drug reaction that needs the drug stopped, not iris laser?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Stop the drug and give pupil-widening and pressure drops / Ultrasound the ciliary body first / Treat as pupil block with laser
- *It depends on:* topiramate or sulfa-type drug in past weeks, both eyes affected, new nearsightedness, fluid around the ciliary body on ultrasound, headache or migraine treatment
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: topiramate label
- <sub>`ophtha-078`, checked by an AI acting as a specialist</sub>

**Give an anticholinergic, decongestant or eye-dilating drug to someone told they have narrow angles?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give it with warning signs explained / Choose a different drug / Ask eye care to check the angle first
- *It depends on:* iris opening or lens surgery already done, type of glaucoma, how badly the drug is needed, last angle exam, past attack, access to eye care
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: primary angle-closure disease
- *Documents:* [Primary Angle-Closure Disease Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2025.12.030) (2026)
- <sub>`ophtha-079`, checked by an AI acting as a specialist</sub>

**Remove the clear lens or make a laser iris opening for established angle closure?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Laser iris opening / Early lens removal / Lens removal plus angle or filtering surgery
- *It depends on:* eye pressure, nerve damage, age, cataract, iris adhesions, corneal cell health
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: primary angle-closure disease
- *Documents:* [Primary Angle-Closure Disease Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2025.12.030) (2026)
- <sub>`ophtha-003`, checked by an AI acting as a specialist</sub>

**Treat narrow angles without raised pressure or damage, or watch?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Observe with repeat angle exams / Laser iris opening / Lens removal if cataract is present
- *It depends on:* extent of iris contact, acute attack in the other eye, family history, access to urgent care, need for repeat dilation, angle scan
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: primary angle-closure disease
- *Documents:* [Primary Angle-Closure Disease Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2025.12.030) (2026)
- <sub>`ophtha-004`, checked by an AI acting as a specialist</sub>

**Which step for a flat front chamber with high pressure soon after eye surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pupil-widening and fluid-lowering drugs / Laser through the lens capsule and vitreous face / Vitrectomy with a passage to the front chamber / Drain blood under the choroid
- *It depends on:* open iris hole seen, blood or fluid under the choroid on ultrasound, lens status, response to pupil-widening drops, corneal contact, small eye
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-080`, checked by an AI acting as a specialist</sub>

**Which step when drugs don't break an acute angle closure attack?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Laser iris opening once the cornea clears / Laser to shrink the outer iris / Drain fluid from the front chamber / Early lens removal
- *It depends on:* hours since onset, corneal clarity, pressure after drugs, dense cataract, drug-related cause, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: primary angle-closure disease
- *Documents:* [Primary Angle-Closure Disease Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2025.12.030) (2026)
- <sub>`ophtha-081`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Blocked tear duct</b> (3)</summary>

**Admit a newborn with a blue lump beside the nose and noisy breathing?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Admit for airway watch, scope and urgent probing / Admit for IV antibiotics then probing when infected / Same-week probing when breathing is easy / Massage with next-day review
- *It depends on:* breathing or feeding trouble, both sides, skin redness or fever, lump inside the nose, age in days, oxygen level
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-082`, checked by an AI acting as a specialist</sub>

**Operate, stent or live with it when an adult's tear duct is blocked?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch and wipe / Tear duct bypass through skin or nose / Balloon or stent / Scan and biopsy when a tumor is possible
- *It depends on:* past tear sac infection, blood in tears or firm lump, partial or full block on washing, bother from watering, blood thinners, planned eye surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-083`, checked by an AI acting as a specialist</sub>

**Probe a baby's blocked tear duct now, or keep massaging and wait?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Massage and wait through infancy / Office probing without anesthesia / Probing under anesthesia / Urgent treatment of a swollen tear sac
- *It depends on:* age in months, discharge and sore skin, past tear sac infection, swelling beside the nose at birth, large or cloudy cornea, family preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: probing for blocked tear ducts in infants
- *Documents:* [Office- or Facility-Based Probing for Congenital Nasolacrimal Duct Obstruction: A Report by…](https://doi.org/10.1016/j.ophtha.2020.10.028) (2021)
- <sub>`ophtha-061`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Brief vision loss</b> (1)</summary>

**Send a person whose sight went dark for minutes and then returned to a stroke center today?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stroke center today / Same-day tests and steroids for giant cell arteritis / Same-day eye exam for swollen nerves or high pressure / Routine visit for typical repeated migraine aura
- *It depends on:* one eye or both, jaw pain or scalp tenderness, age, minutes or seconds and link to posture, zigzag lights or headache, atrial fibrillation or carotid disease, weakness or speech trouble
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: retinal and ophthalmic artery occlusions
- <sub>`ophtha-273`, draft</sub>

</details>

<details>
<summary><b>Cataract</b> (21)</summary>

**Who should move up the cataract surgery waiting list?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Move up / Keep place / Recheck vision and daily function first
- *It depends on:* vision in both eyes, glare, falls, work or caring duties, other eye disease, months waited
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Canadian Ophthalmological Society: cataract surgery access
- *Documents:* [The prioritization of patients on waiting lists for cataract surgery: validation of the…](https://doi.org/10.1080/09286580590932770) (2005)
- <sub>`ophtha-287`, draft</sub>

**Order routine blood tests and an ECG before cataract surgery under local anesthetic?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No routine tests / Tests only for new or unstable problems / Medical review first for unstable disease
- *It depends on:* new or unstable heart or lung symptoms, anesthetic type planned, diabetes control, blood thinner use, last medical review, facility rules
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: cataract in the adult eye
- *Documents:* [Cataract in the Adult Eye Preferred Practice Pattern](https://doi.org/10.1016/j.ophtha.2021.10.006) (2022); [Preoperative Care for Cataract Surgery: The Society for Ambulatory Anesthesia Position…](https://doi.org/10.1213/ane.0000000000005652) (2021); [Preoperative Evaluation of Patients Undergoing Cataract Surgery: Recommendations, Challenges,…](https://doi.org/10.1097/aln.0000000000005883) (2026)
- *Also faced in:* [Anesthesia and pain](anesthesia-and-pain.md)
- <sub>`ophtha-084`, checked by an AI acting as a specialist</sub>

**Repeat eye measurements after treating dry eye, before choosing the lens implant power?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Accept the current measurements / Treat the eye surface, then measure again / Stop contact lenses, then measure again
- *It depends on:* variation between readings, corneal staining, contact lens wear and time without it, distorted corneal map, wish for an astigmatism or multifocal lens, urgency of surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: cataract in the adult eye; AAO: dry eye syndrome
- *Documents:* [Cataract in the Adult Eye Preferred Practice Pattern](https://doi.org/10.1016/j.ophtha.2021.10.006) (2022); [Dry Eye Syndrome Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2023.12.041) (2024)
- <sub>`ophtha-085`, checked by an AI acting as a specialist</sub>

**Is the risk of a torn capsule high enough to change who does this cataract surgery, or where?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Usual list and surgeon / Senior surgeon at the usual site / Hospital operating room with retina backup
- *It depends on:* very dense lens or poor view, flaky material on the lens edge, small pupil or alpha-blocker use, past eye injections, ability to lie still, only seeing eye, surgeon experience
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AAO: cataract in the adult eye
- *Documents:* [Risk model for intraoperative complication during cataract surgery based on data from 900 000…](https://doi.org/10.1136/bjophthalmol-2020-318645) (2022); [Cataract surgery risk stratification models: a systematic review](https://doi.org/10.1007/s00417-025-06761-5) (2025)
- <sub>`ophtha-262`, draft</sub>

**Exchange the implant, add laser or use glasses when vision is off target after cataract surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Glasses or contact lens / Rotate or exchange the implant / Add a second implant / Laser the cornea
- *It depends on:* size and stability of the error, weeks since surgery, capsule already opened by laser, rotated astigmatism lens, corneal health, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: cataract in the adult eye
- *Documents:* [Cataract in the Adult Eye Preferred Practice Pattern](https://doi.org/10.1016/j.ophtha.2021.10.006) (2022)
- <sub>`ophtha-092`, checked by an AI acting as a specialist</sub>

**How soon should a baby with a dense cataract have surgery?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Surgery within the early visual window / Dilate and patch with close review / Delay for medical stability
- *It depends on:* age in weeks, one or both eyes, density and size, steady eye movements, other illness, family ability to patch
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: pediatric eye evaluations; AAO: amblyopia
- *Documents:* [Pediatric Eye Evaluations Preferred Practice Pattern](https://doi.org/10.1016/j.ophtha.2022.10.030) (2023); [Amblyopia Preferred Practice Pattern](https://doi.org/10.1016/j.ophtha.2022.11.003) (2023)
- <sub>`ophtha-007`, checked by an AI acting as a specialist</sub>

**Operate on the second eye within weeks, later or not at all after the first cataract surgery?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Second eye within weeks / Wait until the first eye settles, then adjust the lens plan / Contact lens or glasses only
- *It depends on:* cataract effect in the second eye, imbalance between the eyes, first eye result and lens power error, complication in the first eye, falls or driving, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: cataract in the adult eye
- *Documents:* [Cataract in the Adult Eye Preferred Practice Pattern](https://doi.org/10.1016/j.ophtha.2021.10.006) (2022)
- <sub>`ophtha-086`, checked by an AI acting as a specialist</sub>

**Operate on this cataract now, or change glasses and wait?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Update glasses and review / Surgery on one eye / Treat other eye disease first
- *It depends on:* effect on daily tasks and driving, acuity and glare, other eye disease, falls, ability to lie still, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: cataract in the adult eye
- *Documents:* [Cataract in the Adult Eye Preferred Practice Pattern](https://doi.org/10.1016/j.ophtha.2021.10.006) (2022)
- <sub>`ophtha-005`, checked by an AI acting as a specialist</sub>

**Put in a lens implant or fit a contact lens after cataract removal in a baby?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Contact lens now, implant when older / Implant now / Glasses when both eyes are affected
- *It depends on:* age in months, one or both eyes, eye size, family ability to handle a contact lens, access to repeat anesthetics, glaucoma risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: lens implantation in early childhood; NIH: Infant Aphakia Treatment Study
- <sub>`ophtha-087`, checked by an AI acting as a specialist</sub>

**Remove both cataracts on the same day, or weeks apart?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Weeks apart / Same day as two separate operations / A few days apart
- *It depends on:* infection or inflammation risk, uncertain lens power from past laser surgery or eye length, corneal cell disease, need for general anesthetic, travel and help at home, separate instruments for each eye
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: cataract in the adult eye
- *Documents:* [Updated cataract PPP raises questions (news release)](https://aao.org/newsroom/news-releases/detail/updated-cataract-ppp-raises-questions); [Cataract in the Adult Eye Preferred Practice Pattern](https://doi.org/10.1016/j.ophtha.2021.10.006) (2022)
- <sub>`ophtha-088`, checked by an AI acting as a specialist</sub>

**Use a general anesthetic for cataract surgery in a person with dementia, or avoid surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Numbing drops with a familiar companion / Light sedation / General anesthetic / No surgery and better lighting and glasses
- *It depends on:* ability to lie still and follow requests, likely gain in daily life, delirium and heart risk, both eyes needing surgery, prior wishes and legal decision maker, support for eye drops
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: cataract in the adult eye
- *Documents:* [Cataract in the Adult Eye Preferred Practice Pattern](https://doi.org/10.1016/j.ophtha.2021.10.006) (2022)
- <sub>`ophtha-089`, checked by an AI acting as a specialist</sub>

**Which lens implant suits this patient when macular or corneal disease is present?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Single-focus lens / Astigmatism-correcting lens / Extended-focus lens / Multifocal lens
- *It depends on:* macular scan, corneal shape and astigmatism, dry eye, glaucoma, night driving, wish to avoid glasses
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: cataract in the adult eye
- *Documents:* [Cataract in the Adult Eye Preferred Practice Pattern](https://doi.org/10.1016/j.ophtha.2021.10.006) (2022); [Multifocal and Accommodating Intraocular Lenses for the Treatment of Presbyopia: A Report by…](https://doi.org/10.1016/j.ophtha.2021.03.013) (2021)
- <sub>`ophtha-006`, checked by an AI acting as a specialist</sub>

**Aim for distance, near or one eye for each when choosing the lens focus?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Both eyes for distance / Both eyes for near / One eye each
- *It depends on:* reading and driving habits, past one-eye contact lens use, other eye's focus, glasses tolerance, eye disease
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAO: cataract surgery; ASCRS: refractive cataract surgery
- <sub>`ophtha-323`, draft</sub>

**How to set lens implant power in an eye that had laser vision correction years ago?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Formula made for past laser eyes / Average of several such formulas / Add a measurement during surgery / Light-adjustable implant tuned afterward
- *It depends on:* nearsighted or farsighted laser type, old records, corneal map, spread between formulas, distance or near aim, acceptance of glasses
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAO: lens power after laser vision correction
- *Documents:* [Intraoperative Aberrometry versus Preoperative Biometry for Intraocular Lens Power…](https://doi.org/10.1016/j.ophtha.2024.08.007) (2025); [Intraocular Lens Power Calculation in Eyes with Previous Excimer Laser Surgery for Myopia: A…](https://doi.org/10.1016/j.ophtha.2020.10.031) (2021)
- <sub>`ophtha-090`, checked by an AI acting as a specialist</sub>

**Keep blood thinners going for cataract surgery, or pause them?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue, with numbing drops instead of a needle / Continue, with a blunt-tip block / Pause only after the prescriber agrees
- *It depends on:* drug and reason for it, recent stent or clot, latest INR if on warfarin, needle block or drops only, added glaucoma or eyelid surgery, only seeing eye
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: cataract in the adult eye
- *Documents:* [Cataract in the Adult Eye Preferred Practice Pattern](https://doi.org/10.1016/j.ophtha.2021.10.006) (2022)
- <sub>`ophtha-091`, checked by an AI acting as a specialist</sub>

**Which small-pupil plan for cataract surgery in someone who takes tamsulosin?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Extra dilating drug in the eye / Pupil ring or hooks / Hand over to a more experienced surgeon
- *It depends on:* pupil size after drops, past or current use, lens hardness, loose lens fibers, surgeon experience
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: floppy iris syndrome
- <sub>`ophtha-294`, draft</sub>

**How soon to refer when a piece of lens drops into the back of the eye during surgery?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Retina surgeon today for high pressure, infection or detachment / Retina surgeon within days, with drops / Watch a small soft fragment on drops
- *It depends on:* size and hardness of the piece, eye pressure, inflammation, corneal clarity, retinal tear or detachment on ultrasound, access to a retina surgeon
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: cataract in the adult eye
- *Documents:* [Cataract in the Adult Eye Preferred Practice Pattern](https://doi.org/10.1016/j.ophtha.2021.10.006) (2022)
- <sub>`ophtha-093`, checked by an AI acting as a specialist</sub>

**Laser the cloudy capsule behind a lens implant now, or wait?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Laser now / Watch while vision is good / Scan the macula first / Delay while lens exchange is still possible
- *It depends on:* glare and vision loss, months since surgery, macular swelling, retinal tear risk, possible need to exchange the implant, active inflammation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: cataract in the adult eye
- *Documents:* [Cataract in the Adult Eye Preferred Practice Pattern](https://doi.org/10.1016/j.ophtha.2021.10.006) (2022)
- <sub>`ophtha-094`, checked by an AI acting as a specialist</sub>

**Release fluid or rely on drugs for very high eye pressure hours after cataract surgery?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Pressure drops and recheck / Add pressure-lowering pills or infusion / Release fluid through the wound under clean conditions
- *It depends on:* pressure level, pain and vomiting, corneal swelling, existing glaucoma damage, infection signs, kidney disease or sulfa allergy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: cataract in the adult eye
- *Documents:* [Cataract in the Adult Eye Preferred Practice Pattern](https://doi.org/10.1016/j.ophtha.2021.10.006) (2022)
- <sub>`ophtha-095`, checked by an AI acting as a specialist</sub>

**Which treatment when the macula swells weeks after cataract surgery?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Anti-inflammatory plus steroid drops / Steroid injection / Injection against new vessels when diabetes is the driver / Free trapped gel surgically
- *It depends on:* vision, diabetes or vein occlusion, uveitis, past steroid pressure rise, gel caught in the wound, weeks on drops
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: cataract in the adult eye
- *Documents:* [Cataract in the Adult Eye Preferred Practice Pattern](https://doi.org/10.1016/j.ophtha.2021.10.006) (2022)
- <sub>`ophtha-096`, checked by an AI acting as a specialist</sub>

**Bring a patient in the day after routine cataract surgery, or phone instead?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Phone call with warning signs / Clinic visit next day / Pressure check hours after surgery, then a later visit
- *It depends on:* problem during surgery, glaucoma or past pressure rise, only seeing eye, pain or falling vision, able to use a phone and travel back, uveitis or diabetes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: cataract in the adult eye
- *Documents:* [Telephone follow-up one day post-cataract surgery](https://doi.org/10.1080/08164622.2022.2146482) (2023)
- <sub>`ophtha-283`, draft</sub>

</details>

<details>
<summary><b>Central serous fluid</b> (3)</summary>

**Treat a first episode of central serous fluid, or wait a few months?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Wait and stop avoidable steroids / Low-dose light-activated laser early / Injections if new vessels are present
- *It depends on:* weeks of symptoms, steroid use by any route, vision needs at work, past episodes, new vessels on scan, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Central serous chorioretinopathy: An evidence-based treatment guideline](https://doi.org/10.1016/j.preteyeres.2024.101236) (2024)
- <sub>`ophtha-097`, checked by an AI acting as a specialist</sub>

**Which treatment for central serous fluid that has lasted for months?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Low-dose light-activated laser / Heat laser to a leak away from the center / Injections for new vessels / Watch when vision loss is fixed
- *It depends on:* leak site, distance from the center, new vessels, atrophy, verteporfin supply, other eye
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Central serous chorioretinopathy: An evidence-based treatment guideline](https://doi.org/10.1016/j.preteyeres.2024.101236) (2024)
- <sub>`ophtha-098`, checked by an AI acting as a specialist</sub>

**Stop the steroid another doctor prescribed when fluid collects under the macula?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Keep the steroid and watch / Taper with the prescriber and change to another drug / Change route or drop needless inhaled, nasal or joint doses
- *It depends on:* disease the steroid controls, route and dose, months of use, adrenal suppression risk, substitute available, vision in both eyes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-099`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Childhood eye turn</b> (4)</summary>

**Operate early on a baby whose eyes turn inward, or treat with glasses first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Full glasses then recheck / Eye muscle surgery / Botulinum toxin injection / Brain imaging first
- *It depends on:* age at onset, size and constancy of the turn, farsightedness, weak eye, nerve palsy signs, neurologic disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: esotropia and exotropia
- *Documents:* [Esotropia and Exotropia Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2022.11.002) (2023)
- <sub>`ophtha-008`, checked by an AI acting as a specialist</sub>

**Watch, patch, give stronger minus glasses or operate for an eye that drifts outward now and then?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch with regular checks / Part-time patching / Stronger minus glasses / Eye muscle surgery
- *It depends on:* time spent drifting, control on exam, depth perception, age, nearsightedness, social distress
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: esotropia and exotropia
- *Documents:* [Esotropia and Exotropia Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2022.11.002) (2023)
- <sub>`ophtha-100`, checked by an AI acting as a specialist</sub>

**Operate, add bifocals or recheck glasses when an inward turn persists in full glasses?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat the refraction and update glasses / Bifocal glasses / Eye muscle surgery / Treat the weak eye first
- *It depends on:* hours of glasses wear, repeat refraction with drops, turn at distance and near, weak eye, age, months since onset
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: esotropia and exotropia
- *Documents:* [Esotropia and Exotropia Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2022.11.002) (2023)
- <sub>`ophtha-101`, checked by an AI acting as a specialist</sub>

**Wait or act when the eyes cross inward soon after surgery for an outward turn?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Wait with patch or prism / Glasses for farsightedness / Botulinum toxin / Early return to surgery
- *It depends on:* days since surgery, size of the turn, limited eye movement suggesting a slipped muscle, double vision, age and lazy eye risk, farsightedness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: esotropia and exotropia
- *Documents:* [Esotropia and Exotropia Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2022.11.002) (2023)
- <sub>`ophtha-102`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Childhood glasses</b> (1)</summary>

**Prescribe glasses for a young child's farsightedness, or watch?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No glasses, recheck in months / Partial-strength glasses / Full-strength glasses
- *It depends on:* age, strength after drops, difference between the eyes, inward eye turn, acuity in each eye, developmental delay or trouble with close work
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: pediatric eye evaluations
- *Documents:* [Pediatric Eye Evaluations Preferred Practice Pattern](https://doi.org/10.1016/j.ophtha.2022.10.030) (2023)
- <sub>`ophtha-277`, draft</sub>

</details>

<details>
<summary><b>Childhood glaucoma</b> (5)</summary>

**Refer a baby with watering, light avoidance or a large cloudy cornea for urgent pressure checks?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat as a blocked tear duct and review / Pediatric glaucoma exam within days / Same-day exam for a hazy cornea
- *It depends on:* corneal diameter and clouding, tearing without discharge, light avoidance, one eye larger, family history, port-wine stain on the face
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: pediatric eye evaluations
- *Documents:* [Pediatric Eye Evaluations Preferred Practice Pattern](https://doi.org/10.1016/j.ophtha.2022.10.030) (2023)
- <sub>`ophtha-062`, checked by an AI acting as a specialist</sub>

**Order gene testing in a child or young adult with open-angle glaucoma?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Gene panel with counseling and testing of relatives / Eye exams of relatives without a gene test / Treat first and revisit testing later
- *It depends on:* age at onset, relatives with early glaucoma, iris or corneal changes, pressure height, steroid use, family wish to know
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: genetic testing for inherited eye disease
- <sub>`ophtha-103`, checked by an AI acting as a specialist</sub>

**Operate on the drainage angle first or start drops in an infant with congenital glaucoma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Angle surgery through the cornea / Angle surgery from outside the eye / Drops as a bridge to surgery, avoiding brimonidine
- *It depends on:* age, corneal clarity for a view of the angle, corneal diameter, pressure under anesthesia, apnea risk with brimonidine, other eye or body anomalies
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: brimonidine ophthalmic label
- <sub>`ophtha-009`, checked by an AI acting as a specialist</sub>

**Which operation when a baby's first glaucoma angle surgery fails?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat angle surgery on the untreated part / Drainage tube / Filtering surgery with scar-blocking drug / Laser to the ciliary body
- *It depends on:* age, how much of the angle was treated, corneal clarity, eye length and pressure under anesthesia, past cataract surgery, other body problems
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-104`, checked by an AI acting as a specialist</sub>

**How often to check eye pressure for life after cataract surgery in infancy?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Exams every few months in the early years / Yearly exams for life / Exam under anesthesia when clinic readings are unreliable
- *It depends on:* age at surgery, small eye or cornea, lens implant or none, years since surgery, pressure and corneal thickness, optic nerve change
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-063`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Childhood myopia</b> (3)</summary>

**Is a child who isn't nearsighted yet at high enough risk to start prevention?**

- *When:* Risk and prognosis · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* More outdoor time and yearly check / Outdoor time and recheck within months / Low-dose atropine off label after discussion / Enter a prevention trial
- *It depends on:* age, refraction after drops for age, parents with myopia, eye length growth, outdoor time and close work, family view of off-label drops
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Atropine, red-light therapy, and lenslet spectacles for premyopia: a systematic review and…](https://doi.org/10.1007/s00417-026-07575-9) (2026)
- <sub>`ophtha-267`, draft</sub>

**Which treatment to slow myopia should this child start?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Single-focus glasses and outdoor time / Myopia-control glasses / Dual-focus soft or overnight reshaping contact lenses / Compounded low-dose atropine, alone or with a control lens
- *It depends on:* age, yearly change in refraction or eye length, parents with myopia, lens hygiene, pupil side effects, cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: Essilor Stellest marketing authorization; AAO: multifocal contact lenses for childhood myopia
- *Documents:* [Multifocal Soft Contact Lenses for the Treatment of Myopia Progression in Children: A Report…](https://doi.org/10.1016/j.ophtha.2024.09.031) (2025); [The year in optometry: 10 stories that defined eye care in 2025](https://www.ophthalmologytimes.com/view/the-year-in-optometry-10-stories-that-defined-eye-care-in-2025) (2025)
- <sub>`ophtha-010`, checked by an AI acting as a specialist</sub>

**Change, combine or stay when a child's myopia keeps worsening on control treatment?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fix wear and outdoor time first / Raise compounded atropine strength / Combine a control lens with atropine / Switch to another control lens
- *It depends on:* true hours of lens or drop use, yearly change in refraction and eye length, age, outdoor time, side effects, lens hygiene
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: multifocal contact lenses for childhood myopia; FDA: Essilor Stellest marketing authorization
- <sub>`ophtha-105`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Children's eye exam</b> (1)</summary>

**Examine this child's eyes under anesthesia, or try again in clinic?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Try again with drops and distraction / Brief awake hold with a parent / Exam under anesthesia
- *It depends on:* age and cooperation, what was seen, urgency, pressure or retinal view needed, anesthetic risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAPOS: examination under anesthesia
- <sub>`ophtha-317`, draft</sub>

</details>

<details>
<summary><b>Choroidal melanoma</b> (6)</summary>

**Is this pigmented spot under the retina a harmless mole or an early melanoma?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Photo and rescan yearly / Rescan in a few months / Refer to an eye cancer center
- *It depends on:* thickness, fluid under the retina, orange pigment, distance to the optic nerve, symptoms, documented growth
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* NCCN: uveal melanoma
- <sub>`ophtha-011`, checked by an AI acting as a specialist</sub>

**Sample an eye melanoma for its gene risk class when it is treated?**

- *When:* Risk and prognosis · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Sample during treatment / Plan follow-up from size and stage without a sample / Talk with an eye cancer center first
- *It depends on:* tumor thickness and width, tumor position and bleeding risk, plaque or eye removal planned, open trial for high-risk disease, effect on scan schedule, wish to know
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: uveal melanoma
- <sub>`ophtha-271`, draft</sub>

**Start injections before radiation damage to the retina appears?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch and inject when swelling appears / Preventive injections on a schedule / Steroid implant in the eye
- *It depends on:* radiation dose to macula and nerve, months since plaque, swelling on scan, vision, diabetes, visit burden
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-106`, checked by an AI acting as a specialist</sub>

**Treat a small suspicious choroidal tumor now, or wait for growth?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Rescan in months / Radiation plaque now / Needle sample to guide the choice / Enter a drug trial
- *It depends on:* thickness and width, fluid, orange pigment, distance to optic nerve, vision at risk from radiation, only seeing eye
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ABS: brachytherapy of uveal melanoma; NCCN: uveal melanoma
- *Documents:* [The American Brachytherapy Society recommendations for brachytherapy of uveal melanomas](https://www.redjournal.org/article/S0360-3016%2803%2900006-3/abstract) (2003)
- <sub>`ophtha-107`, checked by an AI acting as a specialist</sub>

**Which treatment for a proven melanoma inside the eye?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Radiation plaque / Proton beam / Removal of the eye / Focused radiosurgery
- *It depends on:* thickness and base width, distance to optic nerve, spread outside the eye, vision left, other eye, scans for distant spread
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ABS: plaque brachytherapy for eye melanoma; NCCN: uveal melanoma
- *Documents:* [The American Brachytherapy Society consensus guidelines for plaque brachytherapy of uveal…](https://www.americanbrachytherapy.org/ABS/document-server/?cfp=ABS/assets/File/public/consensus-statements/plaque_brachytherapy.pdf)
- <sub>`ophtha-108`, checked by an AI acting as a specialist</sub>

**How often to scan the liver after treatment of a melanoma in the eye?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Contrast MRI or CT every few months / Longer gaps after years without spread / Liver ultrasound at long gaps for low risk / No routine scans by choice
- *It depends on:* gene class or chromosome 3 result, PRAME status, tumor size and stage, years since treatment, eGFR or contrast allergy, wish to know
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* NCCN: uveal melanoma
- *Documents:* [Metastatic Uveal Melanoma Surveillance: A Delphi Panel Consensus](https://doi.org/10.3390/cancers18010121) (2025)
- <sub>`ophtha-109`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Choroidal metastasis</b> (1)</summary>

**Radiate a cancer that has spread to the eye, or rely on the drugs for the body?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Whole-body treatment with close eye scans / External radiation / Plaque or light-activated laser to one spot / Comfort care only
- *It depends on:* main cancer and drug targets, untreated or on treatment, fluid at the macula, one or both eyes, brain scan, life expectancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-110`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cluster of inflamed eyes</b> (1)</summary>

**Stop today's eye surgery list after two patients have unexpected inflammation?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop the list and investigate / Pause, swap suspect supplies and restart only after review / Move cases to another site
- *It depends on:* time since surgery, infection or toxic pattern, shared fluids or lot numbers, sterilizer records, cases still waiting
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: toxic anterior segment syndrome; CDC: outbreak investigation
- <sub>`ophtha-295`, draft</sub>

</details>

<details>
<summary><b>Conjunctivitis</b> (7)</summary>

**Admit an adult with heavy pus and a swollen eye that may be gonorrhea?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Inject, rinse the eye and review next day / Admit for repeat rinsing and treatment by vein / Eye specialist before leaving if the cornea is unclear or hazy
- *It depends on:* corneal ulcer or clouding, speed of onset, amount of pus, genital symptoms or exposure, cephalosporin allergy, next-day eye review available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: sexually transmitted infections treatment
- *Documents:* [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021)
- <sub>`ophtha-111`, checked by an AI acting as a specialist</sub>

**Biopsy for cancer when one eye stays red for months despite drops?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Biopsy lid and conjunctiva / Stop all drops and recheck in weeks / Refer to an eye tumor clinic
- *It depends on:* one eye only, lash loss or thickened lid, raised or frond-like patch, age, immune suppression, drops used and response
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: conjunctivitis; AAO: blepharitis
- *Documents:* [Conjunctivitis Preferred Practice Pattern](https://doi.org/10.1016/j.ophtha.2023.12.037) (2024); [Blepharitis Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2023.12.036) (2024)
- <sub>`ophtha-113`, checked by an AI acting as a specialist</sub>

**Biopsy the conjunctiva when it scars without a clear cause?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Biopsy eye and mouth lining for immune staining / Stop suspect drops and photograph / Start immune treatment before results if scarring is fast
- *It depends on:* shrinking lower lid pocket, mouth or skin or throat sores, long-term glaucoma drops, past chemical burn or drug reaction, speed of scarring, blood thinners
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-112`, checked by an AI acting as a specialist</sub>

**Give antibiotic drops for a red, sticky eye, or advise comfort care only?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Comfort care and hygiene / Antibiotic drops / Delayed prescription / Same-day eye exam
- *It depends on:* pain or light sensitivity, vision change, contact lens wear, amount of discharge, duration, immune suppression
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: conjunctivitis
- *Documents:* [Conjunctivitis Preferred Practice Pattern](https://doi.org/10.1016/j.ophtha.2023.12.037) (2024)
- <sub>`ophtha-064`, checked by an AI acting as a specialist</sub>

**Move a child with severe spring eye allergy from steroid bursts to cyclosporine drops?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antihistamine drops and cold compresses / Short steroid burst with pressure checks / Regular cyclosporine drops / Skin or allergy drug that treats the whole body
- *It depends on:* shield-shaped corneal ulcer, steroid courses this year, eye pressure, age, season length, eczema or asthma
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: cyclosporine ophthalmic emulsion label; AAO: conjunctivitis
- *Documents:* [Conjunctivitis Preferred Practice Pattern](https://doi.org/10.1016/j.ophtha.2023.12.037) (2024)
- <sub>`ophtha-114`, checked by an AI acting as a specialist</sub>

**Use steroid drops for viral conjunctivitis that leaves membranes or cloudy corneal spots?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cold compresses and tears only / Peel membranes and give a short steroid course / Steroid-free immune drops / Refer before any steroid
- *It depends on:* vision effect, membranes under the lids, herpes excluded, weeks since onset, past steroid pressure rise, ability to attend checks
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: conjunctivitis
- *Documents:* [Conjunctivitis Preferred Practice Pattern](https://doi.org/10.1016/j.ophtha.2023.12.037) (2024)
- <sub>`ophtha-115`, checked by an AI acting as a specialist</sub>

**How long to keep a health worker with viral conjunctivitis away from patients?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Off work until symptoms and discharge end / Off work for a fixed period / Non-patient duties until clear
- *It depends on:* epidemic adenovirus confirmed or suspected, discharge still present, days since onset, second eye involved, work with newborns or eye patients, current outbreak
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: infection control in health care personnel
- *Documents:* [Infection control in health care personnel: conjunctivitis update supplement](https://portugues.cdc.gov/infection-control/media/pdfs/IC-in-HCP-Update-Conjunctivitis-Supplement-508.pdf)
- <sub>`ophtha-116`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Contact lenses</b> (1)</summary>

**Let a lens wearer go back to contact lenses after an eye infection or ulcer?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Restart with a new pair / Change to daily lenses / Wait longer / Change to glasses
- *It depends on:* healed surface, days off drops, scar or vision change, overnight wear, lens and case hygiene
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: healthy contact lens wear; AOA: contact lens care
- <sub>`ophtha-316`, draft</sub>

</details>

<details>
<summary><b>Contagious pink eye in clinic</b> (1)</summary>

**Which rooms, tools and staff to hold back after a contagious pink eye visit?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Clean the room and reopen / Hold reusable tools for reprocessing / Separate red-eye area / Send exposed staff for review
- *It depends on:* areas and devices touched, minutes in the waiting room, staff symptoms, number of linked cases, disinfectant used
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: epidemic keratoconjunctivitis infection control; AAO: infection prevention in eye clinics
- <sub>`ophtha-320`, draft</sub>

</details>

<details>
<summary><b>Corneal infection</b> (12)</summary>

**Send a contact lens wearer with a painful red eye to an eye specialist the same day?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Same-day eye specialist / Stop lenses, start antibiotic drops that cover Pseudomonas and recheck next day / Stop lenses and recheck next day when staining and vision are normal
- *It depends on:* white spot on the cornea, dye staining, vision, pus level in the eye, sleeping or swimming in lenses, soil or plant injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: bacterial keratitis; CDC: contact lens health
- *Documents:* [Bacterial Keratitis Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2023.12.035) (2024)
- <sub>`ophtha-012`, checked by an AI acting as a specialist</sub>

**Scrape and culture this corneal ulcer, or start antibiotic drops without a sample?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Start drops without a culture / Scrape for smear and culture, then start drops at once / Add scan or DNA test for amoeba, fungus or herpes
- *It depends on:* size and distance from the center, depth or melting, drops already tried, contact lens wear, plant or water exposure, branching or satellite edges
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: bacterial keratitis
- *Documents:* [Bacterial Keratitis Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2023.12.035) (2024)
- <sub>`ophtha-117`, checked by an AI acting as a specialist</sub>

**Test for an amoeba when a contact lens wearer has pain out of proportion to the eye findings?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Corneal scan or scraping within a day / Start anti-amoeba drops while tests run / Refer today to a cornea center and stop steroid
- *It depends on:* water or shower exposure, weeks of symptoms, ring-shaped or nerve-line changes, failed antiviral treatment, recent steroid drops, access to corneal scanning
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: Acanthamoeba keratitis
- <sub>`ophtha-118`, checked by an AI acting as a specialist</sub>

**Is this white spot at the edge of the cornea an infection or a lid-related immune reaction?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat as infection and recheck next day / Scrape before treatment / Steroid-antibiotic drops with lid care and early recheck
- *It depends on:* break in the surface over the spot, pain and discharge, contact lens wear, lid margin disease, clear zone to the limbus, number of spots
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: bacterial keratitis; AAO: blepharitis
- *Documents:* [Bacterial Keratitis Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2023.12.035) (2024); [Blepharitis Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2023.12.036) (2024)
- <sub>`ophtha-119`, checked by an AI acting as a specialist</sub>

**Is this corneal ulcer likely enough to perforate to admit the patient tonight?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Home with hourly drops and next-day exam / Admit for round-the-clock drops and daily exams / Transfer to a cornea surgeon tonight
- *It depends on:* depth and thinning, size and central position, organism or contact lens wear, ability to give hourly drops at home, only seeing eye, dry eye or autoimmune disease, distance from care
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: bacterial keratitis
- *Documents:* [Bacterial Keratitis Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2023.12.035) (2024)
- <sub>`ophtha-265`, draft</sub>

**Add steroid drops to antivirals for herpes simplex disease of the cornea?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antiviral alone / Antiviral plus steroid drops / Antiviral now, cornea review before any steroid
- *It depends on:* surface ulcer present, stromal haze or swelling, past recurrences, corneal sensation, eye pressure, corneal graft
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: herpes simplex virus keratitis
- <sub>`ophtha-065`, checked by an AI acting as a specialist</sub>

**Glue, patch or graft a cornea that has perforated or is about to?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Tissue glue with a bandage contact lens / Amniotic membrane patch / Patch or full-thickness graft / Shield and transfer to a cornea surgeon tonight
- *It depends on:* size and position of the hole, active infection, iris plugging the hole, autoimmune disease, useful vision left, graft tissue available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: bacterial keratitis
- *Documents:* [Bacterial Keratitis Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2023.12.035) (2024)
- <sub>`ophtha-120`, checked by an AI acting as a specialist</sub>

**Start one ready-made antibiotic drop, or two strong compounded drops, for a bacterial corneal ulcer?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* One fluoroquinolone drop / Two fortified antibiotic drops / Add cover for resistant staph / Admit for round-the-clock drops
- *It depends on:* size, depth and position, resistant staph risk, contact lens wear, one-eyed patient, pharmacy that can compound tonight, ability to give hourly drops
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: bacterial keratitis
- *Documents:* [Bacterial Keratitis Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2023.12.035) (2024)
- <sub>`ophtha-121`, checked by an AI acting as a specialist</sub>

**Which antifungal plan for a corneal ulcer proven or strongly suspected to be fungal?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Natamycin drops / Voriconazole or amphotericin drops / Add antifungal pills for deep disease / Early corneal graft
- *It depends on:* thread-like fungus or yeast on smear, depth, size, recent steroid drops, days without response, thinning of the cornea
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: natamycin ophthalmic label
- <sub>`ophtha-122`, checked by an AI acting as a specialist</sub>

**Add steroid drops to antibiotics for a bacterial corneal ulcer?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotic alone / Add steroid once the organism is known and healing has begun / Wait for repeat cultures or scan
- *It depends on:* organism identified, response after two days of antibiotics, fungus or amoeba or Nocardia excluded, central position, thinning, past herpes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: bacterial keratitis
- *Documents:* [Bacterial Keratitis Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2023.12.035) (2024)
- <sub>`ophtha-123`, checked by an AI acting as a specialist</sub>

**Change treatment when a corneal ulcer is no better after two days of antibiotic drops?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue and recheck tomorrow / Repeat scraping then change drugs / Add fungal or amoeba treatment / Refer for corneal surgery
- *It depends on:* culture result, ulcer size and depth, pain out of proportion, water or plant exposure, drop adherence, steroid use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: bacterial keratitis
- *Documents:* [Bacterial Keratitis Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2023.12.035) (2024)
- <sub>`ophtha-013`, checked by an AI acting as a specialist</sub>

**How long to keep daily antiviral pills after herpes simplex infection of the cornea?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* No long-term pills / Daily pills for about a year, then review / Daily pills while steroid drops or graft risk continue / Pills only around eye surgery
- *It depends on:* number of recurrences, deep corneal disease, corneal graft or planned eye surgery, long-term steroid drops, eGFR, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: herpes simplex virus keratitis
- <sub>`ophtha-124`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Corneal scratch</b> (1)</summary>

**See a corneal scratch again tomorrow, or only if it gets worse?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Recheck tomorrow / Recheck in days / Return only if worse / Eye specialist today
- *It depends on:* size and position, contact lens wear, plant or nail injury, vision, ability to return
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: corneal abrasion; ACEP: eye emergencies
- <sub>`ophtha-315`, draft</sub>

</details>

<details>
<summary><b>Corneal transplant</b> (11)</summary>

**See a corneal graft patient with a newly red, sore or blurry eye the same day?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Same-day cornea exam / Next-day visit / Emergency department when the cornea service cannot be reached
- *It depends on:* days of symptoms, vision drop, light sensitivity, steroid drops missed or stopped, graft type and age, loose or broken stitch
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: corneal edema and opacification
- *Documents:* [Corneal Edema and Opacification Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2023.12.039) (2024)
- <sub>`ophtha-066`, checked by an AI acting as a specialist</sub>

**Is Fuchs dystrophy likely enough to worsen after cataract surgery to add a graft now?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Cataract surgery alone, graft later if needed / Cataract surgery plus inner-layer graft / Delay surgery and repeat the corneal scan
- *It depends on:* warning patterns on corneal scan, morning blur, visible swelling, lens density, front chamber depth, ability to lie flat afterward, patient goals
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AAO: corneal edema and opacification
- *Documents:* [Predicting the Prognosis of Fuchs Endothelial Corneal Dystrophy by Using Scheimpflug Tomography](https://doi.org/10.1016/j.ophtha.2019.09.033) (2020)
- <sub>`ophtha-263`, draft</sub>

**Is graft rejection likely enough to add immune-suppressing pills after a corneal graft?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Steroid drops alone / Add cyclosporine or tacrolimus drops / Add pills shared with a transplant or rheumatology team / Choose an artificial cornea or no graft
- *It depends on:* vessels growing into the cornea, past rejected grafts, graft type, only seeing eye, kidney function, past cancer or infection, pregnancy plans
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: corneal edema and opacification
- <sub>`ophtha-264`, draft</sub>

**Add steroid by vein or mouth to hourly drops for corneal graft rejection?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Frequent strong steroid drops / Add injection beside the eye / Add pills or infusion / Culture and delay steroid if infection is possible
- *It depends on:* full-thickness or inner-layer graft, days since onset, swelling and new vessels, past rejection, infection or herpes excluded, diabetes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: corneal edema and opacification
- *Documents:* [Corneal Edema and Opacification Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2023.12.039) (2024)
- <sub>`ophtha-125`, checked by an AI acting as a specialist</sub>

**Operate now for Fuchs corneal dystrophy, or manage with drops and wait?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Salt drops and review / Cataract surgery alone / Membrane stripping without a graft / Inner-layer graft with or without cataract surgery / Cell injection only within a trial
- *It depends on:* morning blur, corneal thickness and swelling on scan, cataract present, cell count, work needs, other eye result
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: corneal edema and opacification
- *Documents:* [EyeWorld Weekly, October 24, 2025](https://www.eyeworld.org/?p=46371) (2025); [Corneal Edema and Opacification Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2023.12.039) (2024)
- <sub>`ophtha-127`, checked by an AI acting as a specialist</sub>

**Repeat the graft or implant an artificial cornea after graft failure?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Inner-layer graft under the old graft / New full-thickness graft / Artificial cornea / No more surgery and vision support
- *It depends on:* number of failures, cause such as rejection or burn, tear film and lid health, glaucoma, other eye vision, lifelong drops and visits possible
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: corneal edema and opacification
- *Documents:* [Corneal Edema and Opacification Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2023.12.039) (2024)
- <sub>`ophtha-128`, checked by an AI acting as a specialist</sub>

**Which corneal graft fits an eye with a failing inner cell layer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Membrane-only inner graft / Inner graft with thin stroma / Full-thickness graft / Membrane stripping without a graft
- *It depends on:* stromal scarring, front chamber depth, glaucoma tube or past surgery, lens status, ability to lie flat afterward, prior failed graft
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: corneal edema and opacification
- *Documents:* [Corneal Edema and Opacification Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2023.12.039) (2024)
- <sub>`ophtha-067`, checked by an AI acting as a specialist</sub>

**Which operation, if any, for a child's cloudy cornea that blocks vision?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Inner-layer graft / Full-thickness graft / Widen the pupil or treat glaucoma first / No graft, with lazy eye treatment
- *It depends on:* age and lazy eye risk, one or both eyes, glaucoma, cause and iris adhesions, family ability for drops and visits, anesthetic risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: corneal edema and opacification
- *Documents:* [Pediatric Endothelial Keratoplasty: A Modified Delphi Consensus by the Endothelial…](https://doi.org/10.1016/j.ajo.2026.10.013) (2026); [Corneal Edema and Opacification Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2023.12.039) (2024)
- <sub>`ophtha-126`, checked by an AI acting as a specialist</sub>

**Who gets the next suitable donor cornea?**

- *When:* Choose treatment · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Emergency patient first / Longest wait first / Best tissue match / Release to another center
- *It depends on:* perforation or infection, vision in the other eye, tissue age and cell count, graft type needed, time waiting
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EBAA: donor tissue distribution
- <sub>`ophtha-290`, draft</sub>

**Put a new air bubble under an inner corneal graft that is partly detached?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch a small edge detachment / New bubble in the clinic or operating room / Replace the graft
- *It depends on:* area detached and central or edge, days since surgery, corneal swelling, upside-down graft, eye pressure and pupil block, ability to lie flat
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: corneal edema and opacification
- *Documents:* [Corneal Edema and Opacification Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2023.12.039) (2024)
- <sub>`ophtha-129`, checked by an AI acting as a specialist</sub>

**Stop steroid drops a year after a corneal graft, or keep a low dose for life?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue low-strength steroid long term / Taper off with close review / Switch to a non-steroid immune drop
- *It depends on:* graft type, past rejection, steroid pressure rise, glaucoma, lens status, herpes history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: corneal edema and opacification
- *Documents:* [Corneal Edema and Opacification Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2023.12.039) (2024)
- <sub>`ophtha-068`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Day of eye surgery</b> (3)</summary>

**Go ahead with cataract surgery when blood pressure or glucose is high on arrival?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Go ahead / Rest and recheck / Treat and go later today / Postpone and call the family doctor
- *It depends on:* how high, symptoms, usual readings, anxiety, missed tablets, infection signs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SAMBA: preoperative care for cataract surgery; AAO: cataract surgery
- <sub>`ophtha-291`, draft</sub>

**Operate today when lens implant details conflict between chart, scan and box?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Recheck against the source and go / Repeat the measurement now / Postpone
- *It depends on:* which item conflicts, which eye, original printout available, past laser surgery, repeat scan possible now
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: wrong-site and wrong-implant surgery; Joint Commission: Universal Protocol
- <sub>`ophtha-292`, draft</sub>

**Which anesthesia for cataract surgery: drops, an injected block or added sedation?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drops alone / Drops with light sedation / Block around the eye
- *It depends on:* anxiety, hearing and language, cough or tremor, blood thinner, long or hard surgery expected
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: cataract surgery; ASA: monitored anesthesia care
- <sub>`ophtha-293`, draft</sub>

</details>

<details>
<summary><b>Diabetic retinopathy</b> (16)</summary>

**Lengthen the gap to the next retinal screen after a normal exam in an adult with diabetes?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Rescreen in a year / Rescreen in two years after repeated normal exams / Rescreen sooner for pregnancy or rapid glucose lowering
- *It depends on:* type and duration of diabetes, A1c, past exam results, blood pressure, kidney disease, pregnancy plans
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ADA: Standards of Care, retinopathy; AAO: diabetic retinopathy
- *Documents:* [Diabetic Retinopathy Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.020) (2025)
- <sub>`ophtha-069`, checked by an AI acting as a specialist</sub>

**Check the retina before a GLP-1 drug, pump or surgery drops glucose fast?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Exam first, then start / Start now and examine within weeks / Start now with the usual yearly exam
- *It depends on:* last retinal exam and grade, A1c and expected fall, insulin use, type of drug or operation, kidney disease, new visual symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care, retinopathy; FDA: semaglutide injection label
- *Documents:* [12. Retinopathy, Neuropathy, and Foot Care: Standards of Care in Diabetes-2027](https://doi.org/10.2337/dc27-s012) (2027)
- <sub>`ophtha-130`, checked by an AI acting as a specialist</sub>

**Repeat the retinal exam during pregnancy in a patient with diabetes already known before conception?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Exam in early pregnancy then by severity / Exam every trimester / Same-week retina visit for new symptoms
- *It depends on:* retinopathy grade before pregnancy, A1c and speed of its fall, blood pressure, kidney disease, trimester, visual symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: diabetic retinopathy; ADA: Standards of Care, retinopathy
- *Documents:* [Diabetic Retinopathy Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.020) (2025)
- <sub>`ophtha-014`, checked by an AI acting as a specialist</sub>

**Refer or repeat when a diabetic eye photo is too poor to grade?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat now / Repeat with dilating drops / Refer for a full eye exam
- *It depends on:* cataract or small pupil, which eye, last graded result, vision, diabetes control
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: retinal screening; AAO: diabetic retinopathy
- <sub>`ophtha-301`, draft</sub>

**Do these photos show more than mild retinopathy in an adult with diabetes never told of eye disease?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Rescreen at the usual interval / Refer to an eye specialist / Refer urgently / Dilate and re-image
- *It depends on:* image quality in both eyes, hemorrhages and new vessels, signs of macular swelling, visual symptoms, pregnancy, camera model
- *AI:* ● recommends. Today: authorized product, such as LumineticsCore
- *Guidance to check:* AAO: diabetic retinopathy; ADA: Standards of Care, retinopathy
- *Documents:* [Diabetic Retinopathy Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.020) (2025)
- *Also faced in:* [Endocrinology and diabetes](endocrinology-and-diabetes.md)
- <sub>`ophtha-015`, checked by an AI acting as a specialist</sub>

**Add fenofibrate to slow early diabetic retinopathy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Improve glucose and blood pressure only / Add fenofibrate with kidney checks / Refer for eye review first
- *It depends on:* retinopathy grade, eGFR, statin use, gallstone or pancreatitis history, A1c and blood pressure, triglycerides
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care, retinopathy
- *Documents:* [12. Retinopathy, Neuropathy, and Foot Care: Standards of Care in Diabetes-2027](https://doi.org/10.2337/dc27-s012) (2027)
- <sub>`ophtha-131`, checked by an AI acting as a specialist</sub>

**Inject, laser or watch severe nonproliferative retinopathy without macular swelling?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch every few months / Start injections / Early laser to the outer retina
- *It depends on:* reliability of follow-up, state of the other eye, blood flow gaps on wide images, A1c trend, pregnancy, planned cataract surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: diabetic retinopathy; AOA: eye care in diabetes
- *Documents:* [Eye Care of the Patient with Diabetes Mellitus, evidence-based guideline, second edition](https://www.aoa.org/assets/documents/ebo/ebo-cpg-diabetes-mellitus-second-edition.pdf); [Diabetic Retinopathy Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.020) (2025)
- <sub>`ophtha-132`, checked by an AI acting as a specialist</sub>

**Operate now or wait when vitreous hemorrhage blocks the view in proliferative disease?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Injections and watch for clearing / Early vitrectomy with laser / Urgent vitrectomy for detachment
- *It depends on:* ultrasound for detachment, duration, vision in the other eye, past laser, traction near the macula, fitness for surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: diabetic retinopathy
- *Documents:* [Diabetic Retinopathy Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.020) (2025)
- <sub>`ophtha-018`, checked by an AI acting as a specialist</sub>

**Operate on a diabetic traction detachment before it reaches the macula?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch with repeat scans / Complete outer laser and watch / Vitrectomy now
- *It depends on:* distance from the macula, change over weeks, added tear, past laser, vision in the other eye, fitness for surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: diabetic retinopathy
- *Documents:* [Diabetic Retinopathy Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.020) (2025)
- <sub>`ophtha-133`, checked by an AI acting as a specialist</sub>

**Start eye injections for central macular swelling when vision is still good?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Observe closely and treat if vision falls / Start injections now / Focal laser
- *It depends on:* visual acuity, central retinal thickness, change since last visit, ability to attend visits, retinopathy severity, fellow eye
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: diabetic retinopathy; ADA: Standards of Care, retinopathy
- *Documents:* [Diabetic Retinopathy Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.020) (2025)
- <sub>`ophtha-016`, checked by an AI acting as a specialist</sub>

**Treat macular swelling first, or operate on the cataract at the same time?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Injections until dry, then surgery / Surgery with an injection or steroid implant the same day / Surgery first when the retina can't be seen
- *It depends on:* central swelling and vision, how much the cataract hides the retina, retinopathy grade, recent injections, steroid pressure rise, need for laser
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: cataract in the adult eye; AAO: diabetic retinopathy
- *Documents:* [Cataract in the Adult Eye Preferred Practice Pattern](https://doi.org/10.1016/j.ophtha.2021.10.006) (2022); [Diabetic Retinopathy Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.020) (2025)
- <sub>`ophtha-134`, checked by an AI acting as a specialist</sub>

**Use laser or eye injections for new abnormal vessels in proliferative disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Laser to the outer retina / Injections with strict follow-up / Laser plus injections
- *It depends on:* likelihood of missed visits, macular swelling, vitreous hemorrhage, traction on the retina, recent stroke, fellow eye vision
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: diabetic retinopathy; ADA: Standards of Care, retinopathy
- *Documents:* [Diabetic Retinopathy Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.020) (2025)
- <sub>`ophtha-017`, checked by an AI acting as a specialist</sub>

**Which treatment first when central macular swelling has already cut vision?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Aflibercept or faricimab / Bevacizumab first with a planned switch / Steroid implant in the eye / Ranibizumab
- *It depends on:* how far vision has fallen, central retinal thickness, recent stroke, steroid pressure rise, lens status, ability to attend visits
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: diabetic retinopathy; ADA: Standards of Care, retinopathy
- *Documents:* [Diabetic Retinopathy Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.020) (2025)
- <sub>`ophtha-135`, checked by an AI acting as a specialist</sub>

**What next when macular swelling persists after six months of injections?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep injecting while vision holds / Change to a longer-acting drug / Steroid implant, alone or added / Laser or surgery for a treatable cause
- *It depends on:* injections actually given, vision, scar membrane pulling on the macula, lens status, glaucoma or steroid response, blood pressure and kidney disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: diabetic retinopathy
- *Documents:* [Diabetic Retinopathy Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.020) (2025)
- <sub>`ophtha-136`, checked by an AI acting as a specialist</sub>

**Recall urgently a patient with proliferative retinopathy who missed injections or visits?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Outreach and visit within days / Routine rebooking / Plan laser at the return visit
- *It depends on:* weeks overdue, treated by injection alone, past laser, only seeing eye, reason for missed visits, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: diabetic retinopathy
- *Documents:* [Diabetic Retinopathy Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.020) (2025)
- <sub>`ophtha-070`, checked by an AI acting as a specialist</sub>

**Who follows up when a screening photo shows eye disease but no eye visit happened?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Screening program calls / Primary care nurse calls / Eye clinic books directly / Community health worker visit
- *It depends on:* severity grade, weeks since result, phone and language, insurance and travel, clinic that took the photo
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: retinal screening follow-up; AAO: telemedicine screening
- <sub>`ophtha-302`, draft</sub>

</details>

<details>
<summary><b>Dilating the pupils</b> (1)</summary>

**Dilate the pupils today, or wait because this person must drive home?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Dilate today and arrange a ride / Undilated photo today / Dilate at a booked visit
- *It depends on:* new flashes or vision loss, escort, narrow angles, time since last dilated exam, wide-field photo on site
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: comprehensive adult eye evaluation
- <sub>`ophtha-300`, draft</sub>

</details>

<details>
<summary><b>Double vision</b> (5)</summary>

**Get an MRI now or watch a new sixth nerve palsy in an older adult with diabetes or hypertension?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* MRI with contrast now / Watch and image if not better in weeks / Test for giant cell arteritis today
- *It depends on:* headache or jaw pain, other nerve signs, both sides affected, cancer history, swollen optic nerves, weeks without recovery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: cranial neuropathy
- *Documents:* [ACR Appropriateness Criteria® Cranial Neuropathy: 2022 Update](https://doi.org/10.1016/j.jacr.2022.09.021) (2022)
- <sub>`ophtha-137`, checked by an AI acting as a specialist</sub>

**Get urgent artery imaging for a new third nerve palsy, even if the pupil is normal?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT angiography now / MRI with artery imaging today / Observe closely after normal imaging
- *It depends on:* pupil size and reaction, complete or partial palsy, headache, age, diabetes, giant cell arteritis signs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: cranial neuropathy
- *Documents:* [ACR Appropriateness Criteria® Cranial Neuropathy: 2022 Update](https://doi.org/10.1016/j.jacr.2022.09.021) (2022)
- <sub>`ophtha-019`, checked by an AI acting as a specialist</sub>

**Image the brain now for a child with new double vision or a sudden inward eye turn?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI today / Emergency CT for drowsiness or vomiting / Check for glasses need and recheck within days
- *It depends on:* headache or vomiting, unsteadiness, eye that can't turn outward, swollen optic nerves, farsightedness, recent virus or head injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: esotropia and exotropia; ACR: cranial neuropathy
- *Documents:* [Esotropia and Exotropia Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2022.11.002) (2023)
- <sub>`ophtha-138`, checked by an AI acting as a specialist</sub>

**Which first test when double vision varies through the day and the pupils are normal?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Ice pack test plus antibody blood test / Single-fiber nerve test / MRI first when signs don't fit / Same-day hospital care for swallowing or breathing trouble
- *It depends on:* droopy lid that tires, trouble swallowing or breathing, thyroid disease, pattern of eye movement loss, checkpoint inhibitor use, pain
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AANEM: myasthenia gravis testing
- <sub>`ophtha-139`, checked by an AI acting as a specialist</sub>

**Use prisms, botulinum toxin or surgery when double vision lasts for months?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Prism or patch / Botulinum toxin injection / Eye muscle surgery / Keep watching for recovery
- *It depends on:* cause found and stable, size of the turn, same in all gazes or not, months since onset, thyroid eye disease activity, work and driving needs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: adult strabismus
- *Documents:* [Adult Strabismus Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2023.12.040) (2024); [Botulinum Toxin Injection for the Treatment of Strabismus: A Report by the American Academy of…](https://doi.org/10.1016/j.ophtha.2021.05.009) (2021)
- <sub>`ophtha-140`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Drooping eyelid</b> (3)</summary>

**Investigate a new drooping eyelid for nerve or muscle disease before planning surgery?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Artery imaging of head and neck today / Ice pack test plus myasthenia antibody test / Trial of lid-lifting drops / Eyelid surgery referral when no warning signs
- *It depends on:* unequal pupils, double vision, worse with fatigue, neck or face pain, speed of onset, contact lens wear or past eye surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: cranial neuropathy; AAO: drugs for drooping eyelid
- *Documents:* [Pharmacologic Agents Used in the Assessment or Correction of Blepharoptosis: A Report by the…](https://doi.org/10.1016/j.ophtha.2025.01.018) (2025)
- <sub>`ophtha-071`, checked by an AI acting as a specialist</sub>

**Operate early for a child's droopy lid from birth, or watch and treat the lazy eye?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch with regular vision checks / Glasses and patching / Sling or flap surgery soon / Tighten the lid muscle
- *It depends on:* lid covering the pupil, head tilted back, astigmatism and acuity in each eye, lid muscle strength, jaw winking or weak eye movement, anesthesia risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: amblyopia; AAO: severe congenital ptosis repair
- *Documents:* [Amblyopia Preferred Practice Pattern](https://doi.org/10.1016/j.ophtha.2022.11.003) (2023); [Severe Congenital Ptosis Repair: A Report by the American Academy of Ophthalmology](https://doi.org/10.1016/j.ophtha.2026.03.014) (2026)
- <sub>`ophtha-142`, checked by an AI acting as a specialist</sub>

**Try lid-lifting drops or operate for an adult's stretched droopy lid?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Oxymetazoline drops / Lid muscle surgery, skin removal or both / Leave it alone / Investigate for nerve or muscle disease first
- *It depends on:* sudden droop or one that tires, upper field blocked, lid muscle strength, response to a test drop, dry eye, blood pressure and heart disease, extra skin
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: drugs for drooping eyelid; FDA: oxymetazoline ophthalmic label
- *Documents:* [Pharmacologic Agents Used in the Assessment or Correction of Blepharoptosis: A Report by the…](https://doi.org/10.1016/j.ophtha.2025.01.018) (2025); [Health-Related Quality-of-Life Outcomes for Upper Blepharoplasty and Blepharoptosis Surgery: A…](https://doi.org/10.1016/j.ophtha.2025.07.014) (2025)
- <sub>`ophtha-144`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Dry eye</b> (8)</summary>

**Tape, seal or sew the eyelids when a sedated or paralyzed ICU patient's eyes stay open?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lubricant ointment on schedule / Moisture cover or tape after ointment / Temporary lid suture / Same-day eye exam for a white or hazy cornea
- *It depends on:* amount of eye left uncovered, corneal staining or white spot, expected days of sedation, prone position, facial palsy, need for pupil checks
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: sustained neuromuscular blockade
- <sub>`ophtha-145`, checked by an AI acting as a specialist</sub>

**Treat constant eye pain as nerve pain when the eye surface looks healthy?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Keep treating the eye surface / Nerve pain drug with pain clinic input / Look again for hidden infection, inflammation or lid disease
- *It depends on:* pain change after a numbing drop, past laser or cataract surgery, migraine or fibromyalgia, contact lens or amoeba risk, eye pressure and inflammation, mood and sleep
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: dry eye syndrome
- *Documents:* [TFOS DEWS III: Diagnostic Methodology](https://doi.org/10.1016/j.ajo.2025.05.033) (2025); [Dry Eye Syndrome Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2023.12.041) (2024)
- <sub>`ophtha-146`, checked by an AI acting as a specialist</sub>

**Move to blood serum drops or a scleral lens for severe dry eye?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drops made from the patient's own serum / Scleral contact lens / Amniotic membrane lens / Saliva and tear-stimulating pills
- *It depends on:* corneal staining or open sore, Sjogren or graft-versus-host disease, anemia or infection for blood draw, hand skills, cost, treatments failed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: serum-based eye drops; AAO: dry eye syndrome
- *Documents:* [TFOS DEWS III: Management and Therapy](https://doi.org/10.1016/j.ajo.2025.05.039) (2025); [Autologous Serum-Based Eye Drops for Treatment of Ocular Surface Disease: A Report by the…](https://doi.org/10.1016/j.ophtha.2019.08.018) (2020); [Dry Eye Syndrome Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2023.12.041) (2024)
- <sub>`ophtha-147`, checked by an AI acting as a specialist</sub>

**Place tear duct plugs now, or calm the eye surface first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Calm inflammation and lids first / Dissolving plug as a trial / Longer-lasting plug / Seal the duct permanently
- *It depends on:* tear volume, inflammation or lid disease, allergy, treatments already tried, watery eye, past plug infection or loss
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: dry eye syndrome
- *Documents:* [Dry Eye Syndrome Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2023.12.041) (2024)
- <sub>`ophtha-148`, checked by an AI acting as a specialist</sub>

**Start nerve growth factor drops for a corneal sore that will not heal and has no feeling?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop toxic drops and lubricate / Cenegermin drops / Amniotic membrane or bandage lens / Partly sew the lids
- *It depends on:* depth of the sore, corneal feeling, past herpes or nerve surgery, toxic drops, infection excluded, cancer in or near the eye
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: cenegermin label
- <sub>`ophtha-149`, checked by an AI acting as a specialist</sub>

**Which next step when artificial tears no longer control dry eye?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Prescription anti-inflammatory drops / Lid heat treatment / Tear duct plugs / Nerve-stimulating or evaporation-blocking drops
- *It depends on:* oil gland blockage, tear film break-up time, tear volume, corneal staining, joint or mouth dryness, drying drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: dry eye syndrome; AAO: blepharitis
- *Documents:* [TFOS DEWS III: Management and Therapy](https://doi.org/10.1016/j.ajo.2025.05.039) (2025); [Dry Eye Syndrome Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2023.12.041) (2024); [Blepharitis Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2023.12.036) (2024)
- <sub>`ophtha-020`, checked by an AI acting as a specialist</sub>

**Which prescription next when cyclosporine or lifitegrast drops fail or sting too much?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Tear-stimulating acoltremon drops / Evaporation-blocking drops / Tear-stimulating nasal spray / Short steroid course then retry
- *It depends on:* months of regular use, low tear volume or fast evaporation, oil gland disease, corneal staining, contact lens wear, cost and coverage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: acoltremon ophthalmic label; AAO: dry eye syndrome
- *Documents:* [TFOS DEWS III: Management and Therapy](https://doi.org/10.1016/j.ajo.2025.05.039) (2025); [FDA approves first-in-class DED drop](https://www.eyeworld.org/?p=43740) (2025); [Dry Eye Syndrome Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2023.12.041) (2024)
- <sub>`ophtha-150`, checked by an AI acting as a specialist</sub>

**Ask the transplant team to step up whole-body treatment for eye graft-versus-host disease?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Local eye treatment only / Local treatment plus same-week transplant review / Same-day joint review for a melting cornea
- *It depends on:* corneal ulcer or thinning, conjunctival scarring, other organs involved, current immune drugs, infection risk, response to local treatment
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: chronic graft-versus-host disease
- <sub>`ophtha-151`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Dry macular degeneration</b> (6)</summary>

**Inject or watch when a scan shows new fluid but no leaking vessels?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Repeat the scan in weeks / Order dye images or a vessel flow scan now / Start a trial of injections
- *It depends on:* fluid site, change since last scan, blood on exam, vessel flow scan and dye images, vision change, wet disease in the other eye
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: age-related macular degeneration
- *Documents:* [Age-Related Macular Degeneration Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.018) (2025)
- <sub>`ophtha-152`, checked by an AI acting as a specialist</sub>

**Is the risk of advanced disease high enough for supplements, home monitoring or light therapy?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Lifestyle advice and routine exams / Supplements plus home monitoring / Add light therapy after discussing uncertain benefit
- *It depends on:* drusen size, pigment change, advanced disease in the other eye, smoking, acuity, current vitamins
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAO: age-related macular degeneration
- *Documents:* [Age-Related Macular Degeneration Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.018) (2025)
- <sub>`ophtha-021`, checked by an AI acting as a specialist</sub>

**Start complement inhibitor injections for geographic atrophy?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Observe with vision support / Start injections on a set schedule / Refer for a clinical trial
- *It depends on:* distance of atrophy from the center, growth rate, acuity, wet disease in either eye, past eye inflammation, visit burden
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: age-related macular degeneration; FDA: pegcetacoplan intravitreal label
- *Documents:* [Age-Related Macular Degeneration Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.018) (2025)
- <sub>`ophtha-022`, checked by an AI acting as a specialist</sub>

**Continue, space out or stop geographic atrophy injections after the first year?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue monthly / Every other month with a drug labeled for it / Stop and support vision
- *It depends on:* growth of atrophy on images, distance from the center, vision, eye inflammation so far, new wet disease, visit burden
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: avacincaptad pegol label; FDA: pegcetacoplan intravitreal label
- *Documents:* [Q1 2025 Recap: Ophthalmology News and Updates](https://www.hcplive.com/view/q1-2025-recap-ophthalmology-news-and-updates) (2025)
- <sub>`ophtha-153`, checked by an AI acting as a specialist</sub>

**Give more geographic atrophy injections after the drug has inflamed the eye?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop this drug for good / Resume after a mild reaction clears / Change to the other drug after full recovery
- *It depends on:* inflammation mild or with blocked retinal vessels, which drug, number of doses, infection excluded, vision lost, other eye treated
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASRS: retinal vasculitis after pegcetacoplan; FDA: pegcetacoplan intravitreal label
- *Documents:* [Retinal Vasculitis After Intravitreal Pegcetacoplan: Report From the ASRS Research and Safety…](https://doi.org/10.1177/24741264231220224) (2024)
- <sub>`ophtha-154`, checked by an AI acting as a specialist</sub>

**Refer for vision rehabilitation now, or after eye treatment has finished?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Refer now alongside treatment / Magnifier and lighting advice in clinic, review soon / Refer when treatment ends
- *It depends on:* reading and glare trouble, vision in both eyes, low mood or visual hallucinations, falls, driving, living alone
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: vision rehabilitation
- <sub>`ophtha-155`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Endophthalmitis</b> (5)</summary>

**Bring in tonight a patient with pain or falling vision days after eye surgery or an injection?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* See in the eye clinic tonight / Direct to an emergency department with eye cover / Send straight to a retina surgeon tonight
- *It depends on:* days since procedure, vision change, pain, redness and discharge, pus level in the eye, operating surgeon contact
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: cataract in the adult eye
- *Documents:* [Cataract in the Adult Eye Preferred Practice Pattern](https://doi.org/10.1016/j.ophtha.2021.10.006) (2022)
- <sub>`ophtha-023`, checked by an AI acting as a specialist</sub>

**Is severe inflammation the day after cataract surgery a toxic reaction or infection?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat as infection, sample and inject today / Hourly steroid drops and recheck within hours / Ultrasound and second opinion within the hour
- *It depends on:* hours since surgery, pain, gel haze on ultrasound, corneal swelling edge to edge, other cases on the same list, eye pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: cataract in the adult eye
- *Documents:* [Cataract in the Adult Eye Preferred Practice Pattern](https://doi.org/10.1016/j.ophtha.2021.10.006) (2022)
- <sub>`ophtha-156`, checked by an AI acting as a specialist</sub>

**Add eye injections to vein treatment when infection reaches the eye from the blood?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Whole-body treatment with repeat eye exams / Add injection into the eye / Vitrectomy with sample and injection
- *It depends on:* yeast, mold or bacteria, gel involved or retina only, distance from the macula, drug entry into the eye, liver abscess or injected drug use, fitness for surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: candidiasis
- *Documents:* [Clinical Practice Guideline for the Management of Candidiasis: 2016 Update by the Infectious…](https://doi.org/10.1093/cid/civ933) (2016)
- <sub>`ophtha-157`, checked by an AI acting as a specialist</sub>

**Inject antibiotics into the eye or go straight to vitrectomy for suspected infection inside the eye?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Sample and inject antibiotics now / Vitrectomy with antibiotics / Transfer urgently after contacting a retina surgeon
- *It depends on:* vision level, days since procedure, view of the retina, bleb or trauma cause, bloodstream infection, operating room access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: cataract in the adult eye
- *Documents:* [Cataract in the Adult Eye Preferred Practice Pattern](https://doi.org/10.1016/j.ophtha.2021.10.006) (2022)
- <sub>`ophtha-024`, checked by an AI acting as a specialist</sub>

**Inject an antibiotic into the eye at the end of cataract surgery to prevent infection?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Moxifloxacin or cefuroxime in the front chamber / Antiseptic wash and antibiotic drops only / Both injection and drops
- *It depends on:* drug allergy, past retinal vessel reaction to vancomycin, approved or compounded product, capsule torn, corneal cell health, both eyes the same day
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: cataract in the adult eye; FDA: vancomycin intraocular warning
- *Documents:* [Cataract in the Adult Eye Preferred Practice Pattern](https://doi.org/10.1016/j.ophtha.2021.10.006) (2022)
- <sub>`ophtha-158`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Eye clinic access</b> (2)</summary>

**Which caller gets the last urgent eye slot today?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Today's slot / Rinse now and go to the emergency department for a splash or injury / Emergency department with eye cover now / Tomorrow or routine visit
- *It depends on:* sudden or slow change, pain, light sensitivity or haloes, recent eye surgery or injection, contact lens use, only seeing eye, flashes floaters or a curtain, chemical splash or injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: telephone triage of eye complaints
- <sub>`ophtha-285`, draft</sub>

**Which overdue injection patient should be seen first when the clinic is full?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Overbook this week / Add a weekend session / Next routine slot / Scan first, then decide
- *It depends on:* disease being treated, days overdue, fluid at last visit, only seeing eye, new symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASRS: access to retinal injections; AAO: macular degeneration care
- <sub>`ophtha-286`, draft</sub>

</details>

<details>
<summary><b>Eye drug coverage</b> (1)</summary>

**Ask the insurer to skip the required first drug for macular disease in this patient?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Use the required drug first / Request an exception / Use samples or support while waiting
- *It depends on:* vision at start, past response, drug side effects, plan rules, harm from waiting
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASRS: step therapy; CMS: Medicare Advantage step therapy
- <sub>`ophtha-321`, draft</sub>

</details>

<details>
<summary><b>Eye injection visit</b> (4)</summary>

**Is this patient likely enough to miss injections to pick a longer-lasting plan?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Keep the usual plan / Longer-acting drug or implant / Add laser / Arrange transport
- *It depends on:* past missed visits, travel and escort, other illness, one or both eyes, disease type
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASRS: loss to follow-up; AAO: diabetic retinopathy
- <sub>`ophtha-299`, draft</sub>

**Inject the eye today when the lids or surface look inflamed or infected?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Inject today after cleaning / Treat the lids and return soon / Inject the other eye only
- *It depends on:* discharge, lid crusting, only seeing eye, harm from delay, past infection inside the eye
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASRS: intravitreal injection; AAO: macular degeneration care
- <sub>`ophtha-296`, draft</sub>

**Recheck eye pressure right after an eye injection, or let the patient leave?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Vision check only / Measure and recheck soon / Send home with warning signs
- *It depends on:* glaucoma, volume injected, can see fingers, pain, past pressure spikes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASRS: intravitreal injection
- <sub>`ophtha-297`, draft</sub>

**Release fluid from the eye when sight goes black just after an injection?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Watch and recheck in minutes / Massage or lower pressure with drops / Release fluid now
- *It depends on:* light perception, minutes since injection, eye pressure, blood flow at the optic nerve, glaucoma
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASRS: intravitreal injection
- <sub>`ophtha-298`, draft</sub>

</details>

<details>
<summary><b>Eye injury</b> (11)</summary>

**Shield the eye and call surgery for a possible ruptured globe, or keep examining?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Shield, stop the exam and call surgery / Shield, then CT / Finish a gentle exam if rupture is unlikely
- *It depends on:* mechanism, pupil shape, vision, flat front chamber, dark tissue visible, metal striking metal
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* DoD Joint Trauma System: eye trauma
- <sub>`ophtha-025`, checked by an AI acting as a specialist</sub>

**Transfer or keep irrigating after a chemical splash to the eye?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep irrigating and recheck pH / Urgent eye specialist transfer once pH is normal / Irrigate during transfer
- *It depends on:* surface pH, alkali or acid, trapped particles, white limbus, corneal clouding, vision
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* DoD Joint Trauma System: eye trauma
- <sub>`ophtha-028`, checked by an AI acting as a specialist</sub>

**Admit a child or adult with blood in the front of the eye after injury?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with shield and next-day visit / Admit for rest and pressure checks / Surgical washout
- *It depends on:* height of blood, eye pressure, sickle cell disease or trait, blood thinners, ruptured globe signs, reliable follow-up
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-027`, checked by an AI acting as a specialist</sub>

**Is useful sight likely enough after a ruptured eye is closed to offer retinal surgery?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Early retinal surgery / Repeat ultrasound and review within days / No more surgery, protect the other eye and support vision / Discuss removing an eye with no light perception and no realistic chance of sight
- *It depends on:* first vision after injury, light perception and pain on repeat testing after closure, pupil response compared with the other eye, retinal detachment or wound at the back of the eye, infection, state of the other eye, patient goals
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* DoD Joint Trauma System: eye trauma
- *Documents:* [Validation of ocular trauma score (OTS) in open- and closed-globe injuries in Indian patients](https://doi.org/10.4103/IJO.IJO_2737_24) (2025)
- <sub>`ophtha-266`, draft</sub>

**Add amniotic membrane to drug treatment in the first week after a chemical eye burn?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid, antibiotic and lubricant drops alone / Add amniotic membrane / Urgent surgery for a dying eye wall / Refer to a stem cell center
- *It depends on:* white limbus extent, size of the surface defect, alkali or acid, eye pressure, lid damage, both eyes injured
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: amniotic membrane for ocular burns
- *Documents:* [Efficacy of Amniotic Membrane Grafting for the Treatment of Chemical and Thermal Ocular…](https://doi.org/10.1016/j.ophtha.2024.08.021) (2025)
- <sub>`ophtha-159`, checked by an AI acting as a specialist</sub>

**Operate within a day for an orbital floor fracture that traps an eye muscle?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Urgent release within a day / Repair within two weeks if double vision or a sunken eye persists / Observe without surgery
- *It depends on:* pain and limited upward gaze, vomiting or slow pulse on looking up, age, muscle caught on CT, little bruising despite the fracture, double vision looking straight ahead
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-160`, checked by an AI acting as a specialist</sub>

**Remove a foreign body inside the eye tonight, or close the wound and remove it later?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Close and remove in one operation today / Close now with antibiotics, remove within days / Leave a small inert piece and watch
- *It depends on:* metal, copper, glass or plant, infection signs, retinal detachment, view into the eye, hours since injury, retina surgeon available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* DoD Joint Trauma System: eye trauma
- <sub>`ophtha-161`, checked by an AI acting as a specialist</sub>

**Remove or repair an injured eye that sees no light?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repair first and decide later / Remove the eye after discussion / Refer to a trauma center for a second opinion
- *It depends on:* repair technically possible, light perception rechecked by a specialist, state of the other eye, pain, awake consent, risk of immune attack on the other eye
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* DoD Joint Trauma System: eye trauma
- <sub>`ophtha-162`, checked by an AI acting as a specialist</sub>

**Repair an eyelid cut near the inner corner tonight, or within days by a specialist?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Clean, cover and refer for repair within a few days / Repair with a tear duct stent now / Repair the globe first
- *It depends on:* tear duct involved on probing, open globe excluded, bite wound, fat visible in the wound, child needing anesthetic, days since injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-163`, checked by an AI acting as a specialist</sub>

**Wash out blood in the front of the eye earlier in a patient with sickle cell disease or trait?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drops with pressure checks through the day / Early surgical washout / Same-day joint plan with hematology
- *It depends on:* sickle test result, eye pressure and hours raised, optic nerve health, size of the clot, corneal staining, kidney disease and acetazolamide risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-164`, checked by an AI acting as a specialist</sub>

**Which antibiotic plan, by vein or into the eye, around open globe repair?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotics by vein now, then review / Add injection into the eye at repair / Oral antibiotic if vein access is delayed
- *It depends on:* metal or soil or plant injury, foreign body inside the eye, hours since injury, lens broken, allergy, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* DoD Joint Trauma System: eye trauma
- <sub>`ophtha-165`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Eye pressure reading</b> (1)</summary>

**Is this raised eye pressure real, or an error from a thick cornea, squeezing or technique?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Accept the reading / Repeat with another device / Repeat on another day
- *It depends on:* corneal thickness, device used, squeezing or tight collar, past readings, corneal scar or surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: primary open-angle glaucoma
- <sub>`ophtha-306`, draft</sub>

</details>

<details>
<summary><b>Eye surface stem cell failure</b> (1)</summary>

**Rebuild the eye surface with stem cells, or protect it, after a burn or disease destroys them?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Scleral lens and lubricant protection / Graft from the person's other eye / Donor tissue graft with immune drugs / Artificial cornea
- *It depends on:* one or both eyes, healthy donor eye, months without inflammation, lid position and tear supply, glaucoma, fitness for immune drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-281`, draft</sub>

</details>

<details>
<summary><b>Eyelid lump</b> (3)</summary>

**Biopsy an eyelid lump that keeps returning, or treat it as a stye again?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Warm compresses and review / Drain and send tissue / Full-thickness biopsy / Refer to an eyelid surgeon
- *It depends on:* lash loss, return at the same site, ulcer or bleeding, age, long one-sided lid inflammation, immune suppression
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: blepharitis
- *Documents:* [Blepharitis Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2023.12.036) (2024)
- <sub>`ophtha-072`, checked by an AI acting as a specialist</sub>

**Keep using heat, inject steroid or cut open an eyelid lump that won't settle?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Heat and lid cleaning longer / Steroid injection / Cut and drain with tissue sent if unusual
- *It depends on:* weeks present, lash loss or repeat at one spot, vision blurred by pressure, skin tone, near the tear duct, child needing anesthesia
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-166`, checked by an AI acting as a specialist</sub>

**Which treatment for a basal cell cancer at the inner eyelid or growing into the orbit?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Margin-checked surgery with repair / Hedgehog inhibitor before surgery / Radiation / Removal of the orbit contents
- *It depends on:* depth on scan, eye movement limited, past radiation or gene syndrome, only seeing eye, fitness for surgery, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: vismodegib for basal cell cancer around the eye; NCCN: basal cell skin cancer
- *Documents:* [Oral Hedgehog Inhibitor, Vismodegib, for Locally Advanced Periorbital and Orbital Basal Cell…](https://doi.org/10.1016/j.ophtha.2024.06.007) (2024)
- <sub>`ophtha-167`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Eyelid margin disease</b> (3)</summary>

**Add an oral antibiotic for lid margin disease that keeps inflaming the cornea?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Heat and lid care only / Doxycycline course / Azithromycin course / Short steroid-antibiotic ointment
- *It depends on:* rosacea, corneal vessels or ulcers, child under eight, pregnancy or breastfeeding, heart rhythm risk, response to heat and lid care
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: blepharitis
- *Documents:* [Blepharitis Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2023.12.036) (2024)
- <sub>`ophtha-168`, checked by an AI acting as a specialist</sub>

**Pay for office heat or light treatment for blocked lid glands, or continue home care?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Warm compresses and lid care / Office heat and expression / Intense pulsed light / Treat mites or inflammation first
- *It depends on:* gland loss on imaging, thick or absent oil, rosacea, skin tone for light treatment, implanted metal or recent lid surgery, cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: blepharitis
- *Documents:* [TFOS DEWS III: Management and Therapy](https://doi.org/10.1016/j.ajo.2025.05.039) (2025); [Blepharitis Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2023.12.036) (2024)
- <sub>`ophtha-169`, checked by an AI acting as a specialist</sub>

**Treat lash mites with lotilaner drops, or keep to lid cleaning?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lid cleaning alone / Lotilaner drops / Tea tree-based lid care / Ivermectin as an off-label choice
- *It depends on:* waxy collars on lashes, itch and redness, months of lid cleaning, contact lens wear, pregnancy, coverage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: lotilaner ophthalmic label; AAO: blepharitis
- *Documents:* [Blepharitis Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2023.12.036) (2024)
- <sub>`ophtha-170`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Facial palsy and the eye</b> (1)</summary>

**Add a lid weight or sew the lids partly shut when facial palsy leaves the eye exposed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drops, ointment and night taping / Moisture chamber or scleral lens / Lid weight / Partial lid closure stitch
- *It depends on:* corneal feeling, dye staining or ulcer, lid gap on closing, expected nerve recovery, only seeing eye, ability to use ointment
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO-HNS: Bell's palsy
- *Documents:* [Clinical practice guideline: Bell's palsy](https://doi.org/10.1177/0194599813505967) (2013)
- <sub>`ophtha-141`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Glaucoma drop use</b> (4)</summary>

**Which daily schedule fits this person taking several eye drops?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Combine drops in one bottle / Spread over set times / Written chart and alarms / Ask for fewer drugs
- *It depends on:* number of bottles, waking hours, helper times, memory, combination product available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: primary open-angle glaucoma; ISMP: ophthalmic medicines
- <sub>`ophtha-308`, draft</sub>

**Which help for a person who cannot get drops into the eye?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Teach again with a dropper aid / Family or home nurse gives drops / Change to laser or a slow-release implant
- *It depends on:* hand strength, tremor, vision, helper at home, number of drops a day, memory
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Glaucoma Society: adherence; AAO: eye drop administration
- <sub>`ophtha-309`, draft</sub>

**Call, bring in or simplify when records show glaucoma drops were not collected?**

- *When:* Monitor · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Pharmacist or nurse call / Earlier visit / Simpler or cheaper drops / Discuss laser
- *It depends on:* months without a refill, disease stage, cost, side effects, samples or another pharmacy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: primary open-angle glaucoma; American Glaucoma Society: adherence
- <sub>`ophtha-307`, draft</sub>

**Switch to preservative-free drops, or change plan, when glaucoma drops make the eyes red and sore?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Preservative-free version / Different drug class / Laser / Treat the surface and recheck
- *It depends on:* which drug started before the redness, dry eye, lid rash, pressure control, cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: primary open-angle glaucoma
- <sub>`ophtha-310`, draft</sub>

</details>

<details>
<summary><b>Growths on the eye surface</b> (3)</summary>

**Biopsy or photograph a brown patch on the white of the eye?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Photograph and recheck / Map biopsies of flat spread / Remove whole nodule at an eye cancer center
- *It depends on:* new or changing in an adult, size and thickness, feeder vessels, patch under the lids, skin tone and both eyes affected, past melanoma
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-171`, checked by an AI acting as a specialist</sub>

**Remove this pterygium now, or watch it?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Lubricant and sun protection / Remove with the patient's own conjunctiva as graft / Add a drug that limits regrowth / Biopsy if unusual
- *It depends on:* growth toward the pupil, astigmatism, blocked eye movement, unusual look or fast growth, age and past recurrence, planned cataract surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: pterygium surgery
- <sub>`ophtha-172`, checked by an AI acting as a specialist</sub>

**Use chemotherapy drops or surgery for a suspected surface cancer of the eye?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Biopsy first / Wide removal with freezing / Fluorouracil or mitomycin drops / Surgery then drops
- *It depends on:* size and clock hours involved, growth into the eye or orbit, certainty of diagnosis on scan, HIV or immune suppression, access to compounded drops, past recurrence
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-173`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hospital eye consult</b> (2)</summary>

**See a ward patient with new blurred vision at the bedside, or bring them to the eye clinic?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bedside visit today / Eye clinic today / Outpatient visit after discharge
- *It depends on:* speed of vision loss, fit to travel, isolation, equipment needed, pain or double vision
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: inpatient consultation; Local policy
- <sub>`ophtha-318`, draft</sub>

**Call the eye doctor tonight for a ventilated patient with a new red, sticky eye?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call tonight / Swab, lubricate and review in the morning / Photo to the eye team now
- *It depends on:* cloudy or white spot on the cornea, lids not closing, discharge, face-down care, lung infection germs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: eye care in critical illness; AAO: exposure keratopathy
- <sub>`ophtha-319`, draft</sub>

</details>

<details>
<summary><b>Hydroxychloroquine eye toxicity</b> (2)</summary>

**Start yearly retinal tests now, or after five years of hydroxychloroquine?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Yearly tests from now / First exam now, then yearly after five years / More frequent tests for very high risk
- *It depends on:* dose per kilogram, eGFR, tamoxifen use, age at start, macular disease on the first exam, years already taken
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: hydroxychloroquine retinopathy screening
- *Documents:* [Special AAO Report: Recommendations on Screening for Hydroxychloroquine Retinopathy (2025…](https://doi.org/10.1016/j.ophtha.2025.11.001) (2026); [2025 American College of Rheumatology (ACR) Guideline for the Treatment of Systemic Lupus…](https://doi.org/10.1002/art.43452) (2026)
- *Also faced in:* [Rheumatology](rheumatology.md)
- <sub>`ophtha-174`, checked by an AI acting as a specialist</sub>

**Do this retinal scan and autofluorescence image show early hydroxychloroquine damage?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Continue yearly screening / Confirm with a central visual field or electrical retinal test / Advise the prescriber to stop or reduce
- *It depends on:* years of use and age at start, dose per kilogram, eGFR, tamoxifen use, repeatable change on scan and autofluorescence, damage pattern outside the center
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: hydroxychloroquine retinopathy screening; ACR: hydroxychloroquine retinal toxicity
- *Documents:* [Special AAO Report: Recommendations on Screening for Hydroxychloroquine Retinopathy (2025…](https://doi.org/10.1016/j.ophtha.2025.11.001) (2026)
- <sub>`ophtha-029`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>In-turned eyelid</b> (1)</summary>

**Operate or protect the eye first when an eyelid turns in and lashes rub the cornea?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lubricant and taping / Botulinum toxin injection / Quick everting stitches in clinic / Full lid tightening surgery
- *It depends on:* corneal ulcer, scarred inner lid, spasm or loose lid, blood thinners, frailty, ability to attend surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-143`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Infant eye wobble</b> (1)</summary>

**Which first test for a baby whose eyes wobble?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Full eye exam with retinal scan and electrical test / MRI of brain and orbits now / Gene panel after the eye exam
- *It depends on:* age at onset, light avoidance or poor tracking, pale iris, head nodding or one-sided wobble, swollen or pale optic nerves, vomiting or growth trouble, family history
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-274`, draft</sub>

</details>

<details>
<summary><b>Inherited retinal disease</b> (2)</summary>

**Which gene test for suspected inherited retinal disease?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Retinal gene panel with counseling / Exome or genome test / Repeat analysis of an old result / No test after counseling
- *It depends on:* age at onset, family pattern, hearing, kidney or weight problems, scan and electrical test pattern, past panel date, trial or drug interest
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: inherited retinal degenerations
- <sub>`ophtha-175`, checked by an AI acting as a specialist</sub>

**Refer for RPE65 gene therapy when vision is already poor?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer to a treatment center now / Repeat tests to prove enough living retina / Low vision care without gene therapy
- *It depends on:* two confirmed disease-causing changes, living retinal cells on scan, age, light sensitivity test, active eye infection or inflammation, pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: voretigene neparvovec label
- <sub>`ophtha-176`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Ischemic optic neuropathy</b> (3)</summary>

**Correct blood pressure and anemia at once when sight is lost after long surgery or dialysis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Correct both now with an urgent eye exam and MRI / Eye exam and MRI first, then correct if the nerve is starved / Change dialysis fluid removal and blood pressure pills
- *It depends on:* minutes to days since the event, low blood pressure, blood loss and hemoglobin, prone surgery, giant cell arteritis signs, pupil response
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: visual loss after spine surgery
- *Documents:* [Practice Advisory for Perioperative Visual Loss Associated with Spine Surgery 2019: An Updated…](https://doi.org/10.1097/aln.0000000000002503) (2019)
- <sub>`ophtha-177`, checked by an AI acting as a specialist</sub>

**Stop a GLP-1 drug after sudden vision loss from ischemic optic neuropathy?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and change diabetes drug / Hold until neuro-ophthalmology review / Continue after documented discussion
- *It depends on:* confirmed diagnosis, giant cell arteritis excluded, drug and time since start, A1c, heart and kidney benefit, vision in the other eye
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: GLP-1 receptor agonist label
- *Documents:* [Fourth-quarter 2026 FDA actions in eye care: a recap](https://www.ophthalmologytimes.com/view/fourth-quarter-2026-fda-actions-in-eye-care-a-recap) (2026)
- <sub>`ophtha-030`, checked by an AI acting as a specialist</sub>

**Restart an erection pill after ischemic optic neuropathy in one eye?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Avoid the pills for good / Use a different erection treatment / Restart after a documented talk about risk
- *It depends on:* which eye still sees well, crowded nerve in the other eye, timing of last pill, sleep apnea and blood pressure treatment, other erection options, patient priorities
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: sildenafil label
- <sub>`ophtha-178`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Keratoconus</b> (4)</summary>

**Leave contact lenses behind for a corneal graft in advanced keratoconus?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refit with a scleral lens / Ring segments in the cornea / Partial graft keeping the inner layer / Full-thickness graft
- *It depends on:* vision with a scleral lens, lens tolerance, central scar, thickness, past inner-layer tear, job and lifestyle risk of eye injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: corneal ectasia; AAO: corneal edema and opacification
- *Documents:* [Corneal Ectasia Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2023.12.038) (2024); [Corneal Edema and Opacification Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2023.12.039) (2024)
- <sub>`ophtha-179`, checked by an AI acting as a specialist</sub>

**Offer corneal cross-linking now, or wait for proof of progression?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Cross-link now, with the surface layer removed or left on / Repeat maps in months / Fit contact lenses only / Refer for corneal transplant
- *It depends on:* age, change on corneal maps, corneal thickness, eye rubbing, allergy, acuity with lenses
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: corneal ectasia; FDA: riboflavin cross-linking label
- *Documents:* [Corneal Ectasia Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2023.12.038) (2024)
- <sub>`ophtha-031`, checked by an AI acting as a specialist</sub>

**Remove the corneal surface layer for cross-linking, or leave it on?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surface layer removed / Surface layer left on with the approved oxygen method / Refer to a trial or center
- *It depends on:* corneal thickness, speed of worsening, age, slow healing or infection risk, need to return to work or school, access and coverage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: riboflavin cross-linking labels; AAO: corneal ectasia
- *Documents:* [Novel corneal cross-linking therapy OK'd for keratoconus (epocrates report of the Epioxa…](https://epocrates.com/online/article/novel-corneal-cross-linking-therapy-okd-for-keratoconus) (2025); [EyeWorld Weekly, October 24, 2025](https://www.eyeworld.org/?p=46371) (2025); [Corneal Ectasia Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2023.12.038) (2024)
- <sub>`ophtha-180`, checked by an AI acting as a specialist</sub>

**Treat sudden corneal swelling in keratoconus with a gas bubble, or let it settle?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Salt drops and close review / Gas bubble with or without stitches / Urgent repair if leaking
- *It depends on:* size of the inner tear, pain and vision, leak on dye test, days since onset, contact lens dependence, ability to attend checks
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: corneal ectasia
- *Documents:* [Corneal Ectasia Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2023.12.038) (2024)
- <sub>`ophtha-181`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Low vision support</b> (1)</summary>

**Does this person meet the rules for legal blindness benefits and services?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Certify now / Order the missing field test / Refer for low vision help without the certificate
- *It depends on:* best corrected vision, visual field width, both eyes tested, date of exam, chance of recovery, state rules
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Social Security Administration: statutory blindness; AAO: vision rehabilitation
- <sub>`ophtha-322`, draft</sub>

</details>

<details>
<summary><b>Macular hole and membrane</b> (4)</summary>

**Operate on a macular hole, or give it time to close?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch with a scan in weeks / Trial of drops for a small hole / Vitrectomy with gas
- *It depends on:* full or partial thickness, hole size, traction on scan, weeks of symptoms, vision, other eye
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: idiopathic macular hole
- *Documents:* [Idiopathic Macular Hole Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.021) (2025)
- <sub>`ophtha-182`, checked by an AI acting as a specialist</sub>

**Release or watch vitreous traction on the macula when no hole has formed?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch with repeat scans / Gas bubble injection after warning of tears / Vitrectomy
- *It depends on:* vision and distortion, width of the attachment, months of symptoms, hole in the other eye, scar membrane, severe myopia
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: idiopathic epiretinal membrane and vitreomacular traction; AAO: idiopathic macular hole
- *Documents:* [Idiopathic Macular Hole Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.021) (2025); [Idiopathic Epiretinal Membrane and Vitreomacular Traction Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.019) (2025)
- <sub>`ophtha-183`, checked by an AI acting as a specialist</sub>

**Remove a membrane on the macula while vision is still fairly good?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch with repeat scans / Vitrectomy and membrane peel / Treat the cataract first / Combined cataract and membrane surgery
- *It depends on:* distortion in daily tasks, vision, change on scan, cataract, photoreceptor damage, job needs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: idiopathic epiretinal membrane and vitreomacular traction
- *Documents:* [Idiopathic Epiretinal Membrane and Vitreomacular Traction Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.019) (2025)
- <sub>`ophtha-184`, checked by an AI acting as a specialist</sub>

**Require strict face-down positioning after macular hole surgery?**

- *When:* Dose and deliver · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* No face-down positioning / Face down for a few days / Longer face-down positioning for a large hole
- *It depends on:* hole size and duration, neck or back disease, risk of falls or pressure sores, help at home, early scan through the gas, lens status
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: idiopathic macular hole
- *Documents:* [Idiopathic Macular Hole Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.021) (2025)
- <sub>`ophtha-185`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Macular telangiectasia</b> (1)</summary>

**Implant the cell device for macular telangiectasia type 2, or keep watching?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with yearly scans / Implant in one eye / Treat new vessels first
- *It depends on:* photoreceptor loss on scan, vision and reading speed, new vessels, night vision needs, blood thinner use, eye infection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: revakinagene taroretcel label
- *Documents:* [Q1 2025 Recap: Ophthalmology News and Updates](https://www.hcplive.com/view/q1-2025-recap-ophthalmology-news-and-updates) (2025)
- <sub>`ophtha-186`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>New vessels without macular degeneration</b> (1)</summary>

**Inject or watch new vessels under the macula in severe myopia, old scars or inflammation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Inject now, then only if active / Treat inflammation or infection as well as injecting / Repeat scans in weeks when activity is unclear
- *It depends on:* fluid or blood on scan, leak on dye images, distance from the center, active inflammation or infection, vision, pregnancy, recent stroke
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: ranibizumab intravitreal label
- <sub>`ophtha-279`, draft</sub>

</details>

<details>
<summary><b>Newborn conjunctivitis</b> (2)</summary>

**Give antibiotic eye ointment at birth, or rely on the mother's infection tests?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Eye ointment for the baby / No ointment after negative maternal tests where law allows / Test the baby and treat by injection when the mother has untreated gonorrhea
- *It depends on:* state or provincial law, mother's gonorrhea and chlamydia tests, prenatal care, untreated infection at delivery, parent refusal
- *AI:* ● recommends. Today: early research
- *Guidance to check:* USPSTF: newborn gonococcal eye infection prevention; CPS: preventing ophthalmia neonatorum
- <sub>`ophtha-187`, checked by an AI acting as a specialist</sub>

**Admit a newborn with pus from the eyes for treatment by vein or injection?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Admit for cultures and systemic treatment / Test, treat by mouth and recheck next day / Same-day pediatric eye exam
- *It depends on:* age in days, amount of pus, mother's infection tests, corneal clouding, fever or poor feeding, gram stain
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: sexually transmitted infections treatment; AAP: neonatal conjunctivitis
- *Documents:* [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021)
- <sub>`ophtha-032`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Open-angle glaucoma</b> (20)</summary>

**Offer a full glaucoma exam to an adult with no eye symptoms?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Dilated exam with pressure and nerve check now / Exam at the usual age-based interval / No glaucoma testing
- *It depends on:* age, African or Hispanic ancestry, family history, severe myopia, diabetes, long-term steroid use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* USPSTF: primary open-angle glaucoma screening; AAO: comprehensive adult medical eye evaluation
- <sub>`ophtha-033`, checked by an AI acting as a specialist</sub>

**Which hidden cause to look for when glaucoma worsens at normal eye pressure?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat pressures at different hours only / Overnight blood pressure monitoring with a pill review / Sleep study / MRI of brain and orbits
- *It depends on:* bedtime blood pressure pills, fainting or low blood pressure, snoring and daytime sleepiness, migraine or cold fingers, thin cornea, pale rim or unusual field
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: primary open-angle glaucoma
- *Documents:* [Primary Open-Angle Glaucoma Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2025.12.029) (2026)
- <sub>`ophtha-188`, checked by an AI acting as a specialist</sub>

**Is this cupped optic nerve glaucoma, a normal variant or a sign of brain or nerve disease?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Monitor as a suspect / Treat as glaucoma / MRI of brain and orbits
- *It depends on:* nerve rim color and shape, eye pressure, nerve fiber and macular scan, visual field pattern, acuity and color vision, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: primary open-angle glaucoma; AAO: primary open-angle glaucoma suspect
- *Documents:* [Primary Open-Angle Glaucoma Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2025.12.029) (2026); [Primary Open-Angle Glaucoma Suspect Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2025.12.028) (2026)
- <sub>`ophtha-034`, checked by an AI acting as a specialist</sub>

**Is the risk of glaucoma high enough to treat raised pressure when the nerve is still healthy?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Observe with repeat testing / Laser to the drainage angle / Start a pressure-lowering drop
- *It depends on:* eye pressure, corneal thickness, age, cup-to-disc ratio, visual field variation, family history
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAO: primary open-angle glaucoma suspect
- *Documents:* [Primary Open-Angle Glaucoma Suspect Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2025.12.028) (2026)
- <sub>`ophtha-035`, checked by an AI acting as a specialist</sub>

**Is blindness from glaucoma likely enough in this person's lifetime to justify filtering surgery?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Keep current treatment and repeat fields / Add laser or more drops / Filtering or tube surgery now / Ease treatment when sight will outlast life
- *It depends on:* speed of field loss, field loss near the center, age and life expectancy, sight in the other eye, pressure on treatment, drop tolerance, surgical risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: primary open-angle glaucoma
- *Documents:* [Primary Open-Angle Glaucoma Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2025.12.029) (2026); [Evaluating Primary Treatment for People with Advanced Glaucoma: Five-Year Results of the…](https://doi.org/10.1016/j.ophtha.2024.01.007) (2024)
- <sub>`ophtha-270`, draft</sub>

**Add a pressure-lowering procedure to cataract surgery in mild or moderate glaucoma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cataract surgery alone / Add a drainage-canal stent or cutting procedure / Combine with a filter or tube / Laser to the angle first
- *It depends on:* number of drops, pressure and target, open angle on exam, field stage, blood thinners, past uveitis
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: trabecular procedures with cataract surgery
- *Documents:* [Trabecular Procedures Combined with Cataract Surgery for Open-Angle Glaucoma: A Report by the…](https://doi.org/10.1016/j.ophtha.2023.10.009) (2024)
- <sub>`ophtha-189`, checked by an AI acting as a specialist</sub>

**Offer laser to the drainage angle or drops as first treatment for new glaucoma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Laser first / Drops first / Early surgery for advanced loss
- *It depends on:* disease stage, open angle on exam, eye pressure, ability to use drops, eye surface disease, asthma or slow pulse
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: primary open-angle glaucoma
- *Documents:* [Selective Laser Trabeculoplasty for the Treatment of Glaucoma: A Report by the American…](https://doi.org/10.1016/j.ophtha.2023.07.029) (2024); [Primary Open-Angle Glaucoma Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2025.12.029) (2026)
- <sub>`ophtha-036`, checked by an AI acting as a specialist</sub>

**Which glaucoma eye drop first when asthma, slow pulse or past eye inflammation limits the choice?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Prostaglandin-type drop / Beta blocker drop / Carbonic anhydrase inhibitor or alpha agonist drop / Rho kinase inhibitor drop
- *It depends on:* asthma or lung disease, slow pulse or heart block, past uveitis or macular swelling, sulfa allergy and kidney function, eye surface disease, cost and dosing ability
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: primary open-angle glaucoma; FDA: timolol ophthalmic label
- *Documents:* [Primary Open-Angle Glaucoma Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2025.12.029) (2026)
- <sub>`ophtha-190`, checked by an AI acting as a specialist</sub>

**Which glaucoma plan for a woman who is pregnant, breastfeeding or trying to conceive?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pause drops and check pressure often / Keep the fewest drops with tear duct pressing / Laser to the drainage angle / Surgery when sight is at risk
- *It depends on:* trimester or breastfeeding, nerve damage and pressure, current drops, sight in the other eye, asthma, chance of laser before conception
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: brimonidine ophthalmic label; FDA: latanoprost label
- <sub>`ophtha-191`, checked by an AI acting as a specialist</sub>

**Which operation fits when glaucoma worsens despite drops and laser?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Angle-based minimally invasive surgery / Trabeculectomy / Drainage tube / Laser to the ciliary body
- *It depends on:* disease severity, target pressure, past eye surgery, cataract, conjunctival scarring, blood thinners
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: primary open-angle glaucoma
- *Documents:* [Aqueous Shunts with Extraocular Reservoir for Open-Angle Adult Glaucoma: A Report by the…](https://doi.org/10.1016/j.ophtha.2023.10.007) (2024); [Primary Open-Angle Glaucoma Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2025.12.029) (2026)
- <sub>`ophtha-037`, checked by an AI acting as a specialist</sub>

**Which target pressure to agree for a patient starting glaucoma treatment?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Aim for a moderate fall and recheck / Aim for a low pressure from the start / Accept a relaxed target and watch fields
- *It depends on:* extent of nerve and field damage, untreated eye pressure, age and life expectancy, speed of field loss, disc hemorrhage, sight in the other eye
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: primary open-angle glaucoma
- *Documents:* [Primary Open-Angle Glaucoma Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2025.12.029) (2026)
- <sub>`ophtha-192`, checked by an AI acting as a specialist</sub>

**Which treatment tonight for a red, sore eye with a past glaucoma filtering bleb?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Culture and intensive antibiotic drops with daily review / Vitreous sample and antibiotic injection / Vitrectomy with antibiotic injection
- *It depends on:* pus in the bleb, cells or pus in the front chamber, hazy vitreous, vision drop, bleb leak, view of the retina
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-193`, checked by an AI acting as a specialist</sub>

**Add, switch or check drop use when pressure stays above target on one glaucoma drop?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fix drop use and recheck / Switch to another drop or a preservative-free one / Add a second drug or combined bottle / Laser or a drug-releasing implant
- *It depends on:* missed doses and refill record, drop technique, fall from starting pressure, red or sore eyes from preservative, corneal cell health, cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: primary open-angle glaucoma
- *Documents:* [Selective Laser Trabeculoplasty for the Treatment of Glaucoma: A Report by the American…](https://doi.org/10.1016/j.ophtha.2023.07.029) (2024); [Primary Open-Angle Glaucoma Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2025.12.029) (2026)
- <sub>`ophtha-194`, checked by an AI acting as a specialist</sub>

**Is this visual field truly worse, or is it test variation?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Repeat the field soon / Keep treatment and interval / Lower the target pressure and step up treatment
- *It depends on:* field reliability, number of past fields, matching nerve scan change, eye pressure, disc hemorrhage, cataract
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAO: primary open-angle glaucoma
- *Documents:* [Primary Open-Angle Glaucoma Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2025.12.029) (2026)
- <sub>`ophtha-038`, checked by an AI acting as a specialist</sub>

**Stop, weaken or keep the steroid when a drop, inhaler, cream or tablet raises eye pressure?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Switch to a weaker or steroid-free drug with the prescriber / Keep the steroid and add pressure drops / Laser or surgery when the steroid must continue
- *It depends on:* reason for the steroid and flare risk, route and strength, pressure level, nerve damage, weeks of use, past glaucoma or family history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: difluprednate ophthalmic label
- <sub>`ophtha-195`, checked by an AI acting as a specialist</sub>

**Watch, patch or reoperate for very low eye pressure after glaucoma surgery?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch with steroid and pupil-widening drops / Bandage lens or gel injection / Return to surgery to close a leak or tighten the flap
- *It depends on:* flat front chamber, leak on dye test, blurred vision or macular folds, fluid or blood under the choroid, weeks since surgery, scar-blocking drug used
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-196`, checked by an AI acting as a specialist</sub>

**Which test to follow glaucoma when visual field results can't be trusted?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat the field with coaching or a shorter test / Rely on nerve and macular scans / Test the central field only / Electrical test of the retina
- *It depends on:* reason for unreliable fields, disease stage, defect near the center, nerve scan at its floor, memory or hand problems, macular disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: central visual field testing; AAO: visual electrophysiology for glaucoma
- *Documents:* [Visual Electrophysiology for the Diagnosis of Glaucoma: A Report by the American Academy of…](https://doi.org/10.1016/j.ophtha.2026.04.014) (2026); [Central Visual Field Testing in Early Glaucoma: A Report by the American Academy of…](https://doi.org/10.1016/j.ophtha.2023.10.008) (2024)
- <sub>`ophtha-197`, checked by an AI acting as a specialist</sub>

**Bring a patient with treated glaucoma back in weeks, in months or in a year?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Visit in months with field and nerve scan / Visit in weeks after a treatment change / Yearly visit after long stability
- *It depends on:* target pressure reached, rate of field loss, disease stage, time stable, adherence to drops, only seeing eye
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: primary open-angle glaucoma
- *Documents:* [Primary Open-Angle Glaucoma Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2025.12.029) (2026)
- <sub>`ophtha-073`, checked by an AI acting as a specialist</sub>

**Stop glaucoma drops in a person near the end of life or with advanced dementia?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Keep all drops / Cut to one easy drop / Stop drops and treat pain if it comes / Laser once instead of drops
- *It depends on:* life expectancy, pressure without drops, risk of a painful eye, sight that still matters to the person, distress from drops, carer burden
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`ophtha-198`, checked by an AI acting as a specialist</sub>

**Hand stable glaucoma care to an optometrist, or keep it in the specialist clinic?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep in the specialist clinic / Alternate visits between the two / Hand over with written return triggers
- *It depends on:* years stable, disease stage, sight in the other eye, past glaucoma surgery, field and nerve scan equipment locally, clear return triggers, travel burden
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-284`, draft</sub>

</details>

<details>
<summary><b>Operating list</b> (2)</summary>

**Which of two eye emergencies goes to the operating room first tonight?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Open globe first / Infection first / Retinal detachment first / Transfer one to another center
- *It depends on:* open wound or infection, macula still attached, hours since onset, fasting, surgeon skills on call
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAO: ocular trauma and retinal detachment; Local policy
- <sub>`ophtha-288`, draft</sub>

**Which order for tomorrow's eye surgery list?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Children and diabetes first / Hard case first / Infected eye last / Split across two rooms
- *It depends on:* children and general anesthesia, diabetes and fasting, infected eye, latex allergy, hard cases, lens and kit on hand
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCRS: ambulatory surgery scheduling; Local policy
- <sub>`ophtha-289`, draft</sub>

</details>

<details>
<summary><b>Optic neuritis</b> (3)</summary>

**Which added tests when optic neuritis is painless, both-sided or keeps getting worse?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI of brain and orbits plus antibody tests / Add spinal tap, syphilis test and chest imaging / Leber gene test when loss is painless in both eyes / Brain MRI only when the attack proves typical
- *It depends on:* pain with eye movement, one or both eyes, severe nerve swelling or bleeding, days of worsening, age, cancer, infection or sarcoid clues
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: orbits, vision and visual loss
- *Documents:* [Consensus statement for the diagnosis and management of optic neuritis](https://doi.org/10.4103/ijo.ijo_1634_26) (2026); [ACR Appropriateness Criteria® Vision Loss](https://doi.org/10.1016/j.jacr.2025.08.030) (2025)
- <sub>`ophtha-199`, checked by an AI acting as a specialist</sub>

**Watch, give high-dose steroids or add early plasma exchange for a new attack of optic neuritis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch a mild typical attack / High-dose steroid now / Steroid plus early plasma exchange
- *It depends on:* acuity, days since onset, pain, antibody status or suspicion, both eyes affected, response to steroid, infection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* National Eye Institute: Optic Neuritis Treatment Trial
- *Documents:* [Consensus statement for the diagnosis and management of optic neuritis](https://doi.org/10.4103/ijo.ijo_1634_26) (2026)
- <sub>`ophtha-039`, checked by an AI acting as a specialist</sub>

**Stop steroids after the first days for optic neuritis, or taper them over weeks?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop after the short high-dose course / Short taper / Slow taper until antibody results return / Hand over for long-term immune treatment
- *It depends on:* antibody results or results still pending, sight recovery so far, both eyes affected, diabetes or mood problems, past attacks
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* National Eye Institute: Optic Neuritis Treatment Trial
- *Documents:* [Consensus statement for the diagnosis and management of optic neuritis](https://doi.org/10.4103/ijo.ijo_1634_26) (2026)
- <sub>`ophtha-200`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Optic pathway tumor</b> (1)</summary>

**Treat an optic pathway tumor in a child, or watch?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch with regular eye exams and MRI / Chemotherapy / Targeted drug or trial / Surgery for a blind bulging eye or blocked brain fluid
- *It depends on:* vision change on repeat exams, neurofibromatosis type 1, age, growth on MRI, hormone problems or early puberty, bulging or blind eye
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: childhood astrocytoma treatment
- *Also faced in:* [Genetics and rare disease](genetics-and-rare-disease.md)
- <sub>`ophtha-276`, draft</sub>

</details>

<details>
<summary><b>Orbital mass and infection</b> (6)</summary>

**Order artery imaging for a red, bulging eye with a whooshing sound?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT or MRI with artery views today / Catheter angiography with treatment ready / Pressure drops and watch for a slow leak
- *It depends on:* recent head injury, corkscrew eye surface vessels, eye pressure, double vision, sight loss, pregnancy or vessel wall disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: orbits, vision and visual loss
- <sub>`ophtha-201`, checked by an AI acting as a specialist</sub>

**Add steroids to antibiotics for a bacterial infection of the orbit?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotics alone / Add steroid once infection is responding / Drain first / No steroid and urgent biopsy when fungus is possible
- *It depends on:* vision and pupil response, abscess on scan, fever trend on antibiotics, diabetes or weak immunity, black tissue or numb cheek, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: steroids for orbital cellulitis
- *Documents:* [The Role of Corticosteroids in the Management of Orbital Cellulitis: A Report by the American…](https://doi.org/10.1016/j.ophtha.2026.03.015) (2026)
- <sub>`ophtha-202`, checked by an AI acting as a specialist</sub>

**Biopsy first or try steroids for painful orbital swelling with no infection found?**

- *When:* Choose treatment · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Biopsy before steroids / Steroid trial with early review / Blood tests and chest imaging, then biopsy if no answer
- *It depends on:* site on scan such as tear gland or eye muscle, one or both sides, past cancer, vasculitis or IgG4 clues, vision loss, safe access to tissue
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-203`, checked by an AI acting as a specialist</sub>

**Biopsy tonight, within a day or two, or treat as infection when a child's eye bulges fast?**

- *When:* Choose treatment · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI and biopsy within a day or two / Relieve pressure on the nerve now / Short antibiotic trial with next-day review
- *It depends on:* days of growth, fever and sinus disease, vision and pupil response, solid mass on scan, bruising or belly mass, low blood counts
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: childhood rhabdomyosarcoma treatment
- <sub>`ophtha-204`, checked by an AI acting as a specialist</sub>

**Drain an abscess beside the orbit from sinus infection now, or give antibiotics by vein and watch?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Antibiotics by vein with eye checks every few hours / Drain the abscess and sinuses now / Drain if no better in two days
- *It depends on:* age under nine, abscess size and position on CT, vision and pupil response, frontal sinus or brain involvement, gas in the abscess, change after two days of antibiotics
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-205`, checked by an AI acting as a specialist</sub>

**Remove or watch a smooth, round mass found behind the eye?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat MRI and fields / Remove it / Focused radiation when deep / Biopsy when the scan is not typical
- *It depends on:* optic nerve squeezed, growth between scans, bulging or double vision, typical scan pattern, depth near the nerve, age and fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-206`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Painful blind or new-vessel glaucoma</b> (3)</summary>

**Give an eye injection, retinal laser or both when new vessels grow on the iris?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Injection now then full retinal laser / Full retinal laser alone / Injection alone with close visits / Injection with vitrectomy and laser when blood blocks the view
- *It depends on:* angle open or closed, eye pressure, clear view for laser, cause such as vein blockage or diabetes, recent stroke, likelihood of return visits
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: retinal vein occlusions; AAO: diabetic retinopathy
- *Documents:* [Retinal Vein Occlusions Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.025) (2025); [Diabetic Retinopathy Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.020) (2025)
- <sub>`ophtha-207`, checked by an AI acting as a specialist</sub>

**Which operation when new-vessel glaucoma stays high on full drug treatment?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drainage tube / Filtering surgery with scar-blocking drug / Laser to the ciliary body / Comfort care only
- *It depends on:* useful sight left, new vessels still active, angle closed, past retinal laser, sight in the other eye, fitness for surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: aqueous shunts; AAO: diabetic retinopathy
- *Documents:* [Aqueous Shunts with Extraocular Reservoir for Open-Angle Adult Glaucoma: A Report by the…](https://doi.org/10.1016/j.ophtha.2023.10.007) (2024); [Diabetic Retinopathy Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.020) (2025)
- <sub>`ophtha-208`, checked by an AI acting as a specialist</sub>

**Which relief for a painful eye that can no longer see?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid and pupil-relaxing drops / Laser to the ciliary body / Nerve-numbing injection behind the eye / Remove the eye or its contents
- *It depends on:* cause of pain, tumor excluded by ultrasound, corneal breakdown, eye pressure, wish to keep the eye, fitness for anesthesia
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-209`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Papilledema</b> (4)</summary>

**Send a patient with swollen optic nerves for same-day brain imaging?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Same-day MRI or CT with vein imaging / Emergency blood pressure care / Repeat nerve scan soon if swelling is doubtful
- *It depends on:* true swelling versus crowded nerve, blood pressure, headache and vomiting, vision loss, double vision, cancer or clot risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: orbits, vision and visual loss
- <sub>`ophtha-040`, checked by an AI acting as a specialist</sub>

**Which test shows whether raised optic nerves are truly swollen or only crowded or holding drusen?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Eye ultrasound / Nerve scan with autofluorescence photos / Repeat photos within weeks / Go straight to brain imaging and spinal tap
- *It depends on:* headache, whooshing or double vision, blood vessels hidden at the nerve edge, farsighted small eyes, weight and drugs, age, past photos
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-210`, checked by an AI acting as a specialist</sub>

**Which operation when swollen optic nerves threaten sight despite medicine?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Optic nerve sheath opening / Spinal fluid shunt / Brain vein stent / Short-term spinal drain while surgery is arranged
- *It depends on:* speed of field and acuity loss, headache severity, opening pressure, narrowed brain veins, pregnancy, local surgical skill
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-211`, checked by an AI acting as a specialist</sub>

**Recheck fields and nerves today, within days, weeks or months while raised brain pressure is treated?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Same day with a surgical team when sight is falling / Within days / Every few weeks / Every few months once stable
- *It depends on:* grade of swelling, field loss, sight worsening, days on treatment, weight change, pregnancy, ability to report changes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-212`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Recurrent corneal erosion</b> (1)</summary>

**Which next step when the corneal surface keeps tearing open on waking?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Night ointment and lid care / Bandage contact lens with antibiotic drops / Remove loose surface with polishing or laser / Tiny needle punctures away from the center
- *It depends on:* past scratch or inherited corneal dystrophy, attacks per month, site central or edge, lid margin disease, infection excluded, past treatments
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-280`, draft</sub>

</details>

<details>
<summary><b>Refractive surgery</b> (4)</summary>

**Is this cornea safe for laser vision correction?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Flap-based laser surgery / Surface laser surgery / Implantable lens / Advise against surgery
- *It depends on:* corneal map pattern, corneal thickness, planned tissue removal, age, refraction stability, family history of keratoconus
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAO: refractive surgery; AAO: corneal ectasia
- *Documents:* [Refractive Surgery Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2022.10.032) (2023); [Corneal Ectasia Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2023.12.038) (2024)
- <sub>`ophtha-041`, checked by an AI acting as a specialist</sub>

**Prescribe near-vision drops at age 45 to 60, or choose glasses or surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reading glasses or contact lenses / Aceclidine, pilocarpine, carbachol-brimonidine or phentolamine drops after a retinal exam / One eye set for near / Lens replacement
- *It depends on:* severe nearsightedness, past retinal tear or detachment, dilated exam done, night driving, iris inflammation, past eye surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: aceclidine ophthalmic label; FDA: carbachol and brimonidine ophthalmic label
- *Documents:* [What's new in 2025-26: ophthalmic drugs and drug delivery systems](https://www.optometrytimes.com/view/what-s-new-in-2025-26-ophthalmic-drugs-and-drug-delivery-systems) (2025)
- <sub>`ophtha-213`, checked by an AI acting as a specialist</sub>

**Which operation for severe nearsightedness in an adult who wants to stop wearing glasses?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Laser on the cornea / Implantable lens with the natural lens kept / Natural lens replaced / Stay with glasses or contact lenses
- *It depends on:* stable refraction, corneal thickness and map, front chamber depth and cell count, age, retinal tears or thinning, pilot or military rules
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: refractive surgery
- *Documents:* [Refractive Surgery Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2022.10.032) (2023)
- <sub>`ophtha-214`, checked by an AI acting as a specialist</sub>

**Return to the operating room tonight for a laser flap that has moved or wrinkled?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lift, smooth and replace the flap today / Bandage lens and next-day review / Shield and transfer to a cornea surgeon
- *It depends on:* hours since injury, vision, folds or gap at the edge, cells growing under the flap, infection signs, open globe excluded
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: refractive surgery
- *Documents:* [Refractive Surgery Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2022.10.032) (2023)
- <sub>`ophtha-215`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Retinal artery occlusion</b> (3)</summary>

**Send a patient whose artery occlusion happened days ago to a stroke center today?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stroke center today / Rapid stroke clinic with artery and heart tests within a day or two / Usual outpatient tests
- *It depends on:* days since onset, central or branch, weakness or speech trouble, atrial fibrillation, carotid narrowing, access to rapid clinic
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: retinal and ophthalmic artery occlusions; AHA: central retinal artery occlusion
- *Documents:* [Retinal and Ophthalmic Artery Occlusions Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.024) (2025)
- <sub>`ophtha-216`, checked by an AI acting as a specialist</sub>

**Start steroids for giant cell arteritis tonight in an older adult with an artery occlusion?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Steroids now plus blood tests / Urgent blood tests, then decide within hours / No steroids when a plaque is seen and symptoms are absent
- *It depends on:* age, plaque seen in the artery, jaw pain or scalp tenderness, recent weight loss or fever, brief vision loss before, ESR, CRP and platelet results
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: retinal and ophthalmic artery occlusions; ACR: giant cell arteritis
- *Documents:* [Retinal and Ophthalmic Artery Occlusions Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.024) (2025)
- <sub>`ophtha-217`, checked by an AI acting as a specialist</sub>

**Give a clot-dissolving drug within hours of a central retinal artery occlusion?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No clot-dissolving drug: aspirin and stroke work-up / Give it by vein after frank consent / Hyperbaric oxygen where available / Enter a trial
- *It depends on:* exact time last seeing well, how much vision is left, giant cell arteritis signs, bleeding risk and head scan, blood thinner use, trial open nearby
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: acute ischemic stroke; AAO: retinal and ophthalmic artery occlusions
- *Documents:* [Gaps in system of care in acute central retinal artery occlusion](https://www.thelancet.com/journals/laneur/article/PIIS1474-4422%2826%2900131-6/fulltext) (2026); [Central retinal artery occlusion (CRAO)](https://www.stroke-manual.com/central-retinal-artery-occlusion-crao/) (2026); [Retinal and Ophthalmic Artery Occlusions Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.024) (2025)
- <sub>`ophtha-218`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Retinal detachment</b> (10)</summary>

**Laser a symptom-free retinal tear or lattice, or leave it alone?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Leave alone and teach warning signs / Laser or freezing around it / Repeat dilated exam in months
- *It depends on:* tear shape and size, flashes or floaters, detachment in the other eye or family, severe myopia, planned lens surgery, ability to return fast
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: posterior vitreous detachment and retinal breaks
- *Documents:* [Posterior Vitreous Detachment, Retinal Breaks, and Lattice Degeneration Preferred Practice…](https://doi.org/10.1016/j.ophtha.2024.12.023) (2025)
- <sub>`ophtha-219`, checked by an AI acting as a specialist</sub>

**See a patient with new flashes and floaters today, or within days?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Dilated exam today / Dilated exam within days / Straight to a retina surgeon
- *It depends on:* curtain over vision, acuity loss, shower of dark spots, severe myopia, past eye surgery, detachment in the other eye
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: posterior vitreous detachment and retinal breaks
- *Documents:* [Posterior Vitreous Detachment, Retinal Breaks, and Lattice Degeneration Preferred Practice…](https://doi.org/10.1016/j.ophtha.2024.12.023) (2025)
- <sub>`ophtha-042`, checked by an AI acting as a specialist</sub>

**Look for a medical cause first when a detachment has no tear?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Medical and scan work-up today / Repeat careful search for a small tear / Treat as inflammatory disease with steroids
- *It depends on:* both eyes, fluid that shifts with posture, headache or hearing change, very high blood pressure or late pregnancy, mass on ultrasound, cancer or drug history
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-220`, checked by an AI acting as a specialist</sub>

**Is detachment risk high enough for preventive laser all round the retina in Stickler syndrome?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Preventive laser or freezing / Regular dilated exams and warning signs / Gene test first, then decide
- *It depends on:* gene type and vitreous pattern, age, detachment in the other eye or family, tears or lattice seen, ability to report symptoms, anesthetic risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Laser Prophylaxis in Patients with Stickler Syndrome](https://doi.org/10.1016/j.oret.2021.11.001) (2022); [LASER PROPHYLAXIS IN STICKLER SYNDROME: The Manchester Protocol](https://doi.org/10.1097/IAE.0000000000003634) (2023)
- <sub>`ophtha-268`, draft</sub>

**Is scarring risk high enough to add methotrexate injections at a first detachment repair?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Repair with usual follow-up / Repair with a series of off-label injections / Enter a trial
- *It depends on:* scar tissue already seen, open globe injury, blood in the vitreous, past eye inflammation, size and number of tears, weeks detached, ability to attend repeat injections
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Intravitreal methotrexate infusion for proliferative vitreoretinopathy](https://doi.org/10.2147/OPTH.S111893) (2016)
- <sub>`ophtha-269`, draft</sub>

**Operate again when scar tissue has pulled the retina off once more?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Repeat vitrectomy with oil or gas / Repeat surgery plus methotrexate injections / No more surgery, support vision
- *It depends on:* vision left, scar extent, number of past operations, vision in the other eye, eye pressure, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-221`, checked by an AI acting as a specialist</sub>

**Repair this detachment tonight, or on the next available list?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Operate today / Operate within days / Position the head and operate next morning
- *It depends on:* macula attached or not, days since central vision fell, tear position, distance to macula, last meal, surgical team skill
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: posterior vitreous detachment and retinal breaks
- *Documents:* [Posterior Vitreous Detachment, Retinal Breaks, and Lattice Degeneration Preferred Practice…](https://doi.org/10.1016/j.ophtha.2024.12.023) (2025)
- <sub>`ophtha-043`, checked by an AI acting as a specialist</sub>

**Which repair suits this retinal detachment?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vitrectomy, with or without a buckle / Scleral buckle / Gas bubble in clinic / Laser to wall off a small outer detachment
- *It depends on:* number and position of tears, age, lens status, scarring on the retina, ability to hold head position, macula status
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-044`, checked by an AI acting as a specialist</sub>

**Remove the silicone oil now, later or never?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove now / Leave and review in months / Leave for good / Exchange for fresh oil
- *It depends on:* months since surgery, retina flat under oil, eye pressure and cornea, oil breaking into droplets, vision potential, only seeing eye
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-222`, checked by an AI acting as a specialist</sub>

**Clear a patient with gas in the eye to fly or have a general anesthetic?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* No flight or nitrous oxide until an exam shows the gas gone / Urgent surgery with a nitrous-free anesthetic / Ground travel at low altitude
- *It depends on:* gas type and date placed, bubble still visible, altitude of travel, urgency of the operation, nitrous oxide planned, eye pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-223`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Retinal dye test</b> (2)</summary>

**Order a retinal dye angiogram, or rely on a dye-free scan?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Dye-free scan only / Dye angiogram / Both / Retina specialist decides
- *It depends on:* disease suspected, clear view to the retina, past dye reaction, kidney disease, pregnancy, whether leakage would change care
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: retinal imaging; ASRS: retinal angiography
- <sub>`ophtha-304`, draft</sub>

**Give fluorescein dye again to someone who reacted to it before?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Use a dye-free scan / Give with precautions and monitoring / Use a different dye / Refer to allergy first
- *It depends on:* type and severity of reaction, need for the test, asthma or heart disease, emergency support on site, dye-free scan quality
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: fluorescein angiography safety
- <sub>`ophtha-305`, draft</sub>

</details>

<details>
<summary><b>Retinal vein occlusion</b> (4)</summary>

**Test for clotting or inflammatory disease after a vein occlusion in a younger adult?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Blood pressure, glucose, lipids and blood count only / Add antiphospholipid and clotting tests / Add syphilis and inflammation tests
- *It depends on:* age, blood pressure and lipids, past clots or pregnancy loss, estrogen use, both eyes affected, inflammation in the eye
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: retinal vein occlusions
- *Documents:* [Retinal Vein Occlusions Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.025) (2025)
- <sub>`ophtha-224`, checked by an AI acting as a specialist</sub>

**Laser a poorly perfused central vein occlusion before new vessels appear?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch monthly with iris and angle checks / Outer retinal laser now / Laser as soon as new vessels appear, plus injections
- *It depends on:* vision and pupil response, extent of lost blood flow, reliability of monthly visits, vessels on the iris or drainage angle, injections being given, time since onset
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: retinal vein occlusions
- *Documents:* [Retinal Vein Occlusions Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.025) (2025)
- <sub>`ophtha-225`, checked by an AI acting as a specialist</sub>

**Use eye injections against new vessels or a steroid implant for macular swelling?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Injections against new vessels / Steroid implant / Observe when vision is good
- *It depends on:* glaucoma or steroid pressure rise, lens status, recent stroke, visit burden, acuity, retinal blood supply
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: retinal vein occlusions
- *Documents:* [Retinal Vein Occlusions Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.025) (2025)
- <sub>`ophtha-045`, checked by an AI acting as a specialist</sub>

**Stop injections once swelling after a vein occlusion has cleared?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and scan monthly / Lengthen the interval step by step / Keep the present interval
- *It depends on:* months dry at the current interval, past recurrence, blood flow loss, vision, only seeing eye, burden of visits
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: retinal vein occlusions
- *Documents:* [Retinal Vein Occlusions Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.025) (2025)
- <sub>`ophtha-226`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Retinoblastoma</b> (3)</summary>

**How urgently should a child with a white pupil or absent red reflex be seen?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Eye cancer center within days / Dilated exam by a pediatric eye specialist this week / Same-day visit if painful
- *It depends on:* age, family history, one or both eyes, eye turn, photo showing white reflex, pain or cloudy cornea
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: red reflex examination; NIH: retinoblastoma treatment
- <sub>`ophtha-046`, checked by an AI acting as a specialist</sub>

**Examine a newborn sibling under anesthesia, or wait for the gene result?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Test the known change and examine awake from birth / Exams under anesthesia on a schedule until the result / Stop exams after a true negative test
- *It depends on:* gene change known in the family, one or both eyes affected in the relative, age in weeks, days to the result, quality of an awake exam, anesthetic risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOOP: screening children at risk for retinoblastoma
- <sub>`ophtha-227`, checked by an AI acting as a specialist</sub>

**Remove the eye or try to save it in a child with retinoblastoma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove the eye / Drug into the eye artery with local laser or freezing / Drug by vein with local treatment / Radiation plaque
- *It depends on:* tumor group, chance of useful vision, other eye, optic nerve or outside spread, high pressure or bleeding, inherited gene change
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: retinoblastoma treatment
- <sub>`ophtha-228`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Retinopathy of prematurity</b> (7)</summary>

**Which preterm babies outside the standard birth weight and age limits still need eye exams?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Start scheduled exams / Remote photo screening / No exam
- *It depends on:* gestational age, birth weight, early weight gain, oxygen need, unstable course, transfusion
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAP: retinopathy of prematurity screening; CPS: retinopathy of prematurity
- *Documents:* [Screening Examination of Premature Infants for Retinopathy of Prematurity](https://doi.org/10.1542/peds.2018-3061) (2018)
- <sub>`ophtha-047`, checked by an AI acting as a specialist</sub>

**Is plus disease present on this preterm baby's retinal exam?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Repeat exam within days / Second expert reading today / Arrange treatment within 48 to 72 hours
- *It depends on:* vessel width and twisting, zone, stage, change since last exam, image quality, age since conception
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AAP: retinopathy of prematurity screening
- *Documents:* [Screening Examination of Premature Infants for Retinopathy of Prematurity](https://doi.org/10.1542/peds.2018-3061) (2018)
- *Also faced in:* [Pediatrics and newborn care](pediatrics-and-newborn-care.md)
- <sub>`ophtha-048`, checked by an AI acting as a specialist</sub>

**Transfer a preterm baby for retinal surgery when the retina starts to detach?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transfer for vitrectomy within days / Buckle surgery or laser first / Watch a stable small detachment closely / Comfort and vision support when beyond repair
- *It depends on:* macula on or off, speed of change, active vessels, age and lung stability, travel risk, treating surgeon available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-229`, checked by an AI acting as a specialist</sub>

**Use laser or an eye injection for a preterm baby with severe retinopathy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Laser / Injection with prolonged follow-up / Transfer to a treating center / Laser after injection
- *It depends on:* zone, aggressive pattern, fitness for anesthesia, reliable long follow-up, lung disease, family preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: retinopathy of prematurity screening; CPS: retinopathy of prematurity
- *Documents:* [Anti-VEGF versus Laser Photocoagulation Surgery for Primary Treatment of Retinopathy of…](https://doi.org/10.1016/j.ophtha.2026.05.007) (2026); [Screening Examination of Premature Infants for Retinopathy of Prematurity](https://doi.org/10.1542/peds.2018-3061) (2018)
- <sub>`ophtha-049`, checked by an AI acting as a specialist</sub>

**Repeat the injection, laser or watch when retinopathy returns after an eye injection?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Laser to the bare retina / Second injection / Exam within days without treatment / Surgical review for pulling
- *It depends on:* weeks since injection, plus disease or new ridge, zone and bare retina left, scar tissue pulling, fitness for anesthesia, travel and follow-up
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: retinopathy of prematurity screening
- *Documents:* [Screening Examination of Premature Infants for Retinopathy of Prematurity](https://doi.org/10.1542/peds.2018-3061) (2018)
- <sub>`ophtha-230`, checked by an AI acting as a specialist</sub>

**Stop retinal exams before a preterm baby goes home, or book more?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and book a later eye check / Fixed appointment before discharge / Prolonged exams after injection
- *It depends on:* vessels reaching the retinal edge, age since conception, past eye injection, residual disease, travel distance, named eye specialist
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: retinopathy of prematurity screening; CPS: retinopathy of prematurity
- *Documents:* [Screening Examination of Premature Infants for Retinopathy of Prematurity](https://doi.org/10.1542/peds.2018-3061) (2018)
- <sub>`ophtha-050`, checked by an AI acting as a specialist</sub>

**Who tracks eye exams when a preterm baby changes hospital or goes home?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Sending unit keeps tracking / Receiving unit accepts in writing / Named coordinator books and confirms
- *It depends on:* date next exam is due, last findings, injection given, receiving unit has an eye doctor, family transport
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: retinopathy of prematurity screening; AAO: retinopathy of prematurity
- *Documents:* [Screening Examination of Premature Infants for Retinopathy of Prematurity](https://doi.org/10.1542/peds.2018-3061) (2018)
- <sub>`ophtha-303`, draft</sub>

</details>

<details>
<summary><b>Scleritis</b> (3)</summary>

**Cut out and culture an inflamed white of the eye after past pterygium surgery?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Take tissue and start strong antibiotic drops / Cut away dead tissue with antibiotics by mouth or vein / Treat as immune scleritis with steroids once cultures are negative
- *It depends on:* years since surgery, use of mitomycin or radiation, calcium plaque, pus or abscess, soil or water injury, worse on steroids
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-231`, checked by an AI acting as a specialist</sub>

**Start rituximab or cyclophosphamide at once for scleritis with tissue loss?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* High-dose steroids plus rituximab / High-dose steroids plus cyclophosphamide / Tissue sample first when infection is possible / Patch graft with drug treatment
- *It depends on:* depth of thinning, both eyes, ANCA and urine results, rheumatoid arthritis, infection excluded, hepatitis B test
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: ANCA vasculitis
- <sub>`ophtha-232`, checked by an AI acting as a specialist</sub>

**Which first treatment for painful scleritis without tissue loss?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Anti-inflammatory tablets / Steroid tablets / Steroid injection under the conjunctiva / Culture before any steroid
- *It depends on:* pain level, diffuse, lumpy or back-of-eye type, corneal ulcer, eGFR and stomach ulcer risk, blood thinners, infection or recent eye surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-233`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Shingles of the eye</b> (1)</summary>

**Keep a patient on long-term antiviral pills after shingles of the eye?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop after the acute course / Continue low-dose suppression for a year, then review / Restart only on recurrence
- *It depends on:* corneal or iris inflammation, time since the attack, immune status, eGFR, age at onset, past recurrences
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: Zoster Eye Disease Study
- *Documents:* [Low-Dose Valacyclovir in Herpes Zoster Ophthalmicus: The Zoster Eye Disease Randomized…](https://doi.org/10.1001/jamaophthalmol.2024.6114) (2025); [Time-Varying Effects of Valacyclovir Prophylaxis in the Zoster Eye Disease Study: A Post Hoc…](https://doi.org/10.1001/jamaophthalmol.2026.3202) (2026)
- <sub>`ophtha-051`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Sickle cell retinopathy</b> (1)</summary>

**Laser, inject or watch new retinal vessels found in sickle cell disease?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch with repeat exams / Scatter laser to the starved retina / Injection for bleeding, then laser / Surgery for detachment or blood that won't clear
- *It depends on:* hemoglobin type, extent of new vessels, vitreous bleeding, traction or detachment, vision in the other eye, reliability of follow-up
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: sickle cell disease, eye complications
- *Documents:* [Evidence-Based Management of Sickle Cell Disease: Expert Panel Report, 2014](https://www.nhlbi.nih.gov/health-topics/evidence-based-management-sickle-cell-disease) (2014)
- <sub>`ophtha-234`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Slow optic nerve loss</b> (3)</summary>

**Order MRI, blood tests or gene tests first for unexplained slow optic nerve loss?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI of brain and orbits plus vitamin and syphilis tests / Blood tests first when diet or drugs explain it / Gene panel after a normal MRI
- *It depends on:* one or both eyes, color loss and pupil sign, field pattern crossing the midline, diet, alcohol, tobacco or stomach surgery, drugs, family history
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: orbits, vision and visual loss
- *Documents:* [ACR Appropriateness Criteria® Vision Loss](https://doi.org/10.1016/j.jacr.2025.08.030) (2025)
- <sub>`ophtha-235`, checked by an AI acting as a specialist</sub>

**Seek idebenone or a trial for recent vision loss from Leber hereditary optic neuropathy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Apply for idebenone access / Refer to a gene therapy trial / Low vision help and stop smoking and alcohol without a drug
- *It depends on:* gene variant, months since each eye lost sight, age, nerve scan thickness, smoking and alcohol, access outside standard approval
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-236`, checked by an AI acting as a specialist</sub>

**Which eye test schedule for a person starting ethambutol?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Baseline test then act on symptoms / Baseline and monthly acuity and color tests / Add fields and nerve scans for high risk / Ask for an ethambutol-free plan
- *It depends on:* dose for weight, kidney function, planned months of treatment, age, existing eye disease, ability to report color or vision change
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: tuberculosis treatment; FDA: ethambutol label
- <sub>`ophtha-237`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Stevens-Johnson syndrome</b> (1)</summary>

**Cover the eyes with amniotic membrane in the first days of Stevens-Johnson syndrome?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lubricant, steroid and antibiotic drops with daily eye exams / Add amniotic membrane now / Transfer to a center with eye and burn teams
- *It depends on:* days since onset, staining of cornea and lid edges, membranes under the lids, lash line involved, ventilated or fit to move, eye surgeon available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Society of Dermatology Hospitalists: Stevens-Johnson syndrome
- *Documents:* [Society of Dermatology Hospitalists supportive care guidelines for the management of…](https://doi.org/10.1016/j.jaad.2020.02.066) (2020)
- <sub>`ophtha-238`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Thyroid eye disease</b> (5)</summary>

**Decompress the orbit when thyroid disease is squeezing the optic nerve?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* High-dose intravenous steroid first / Urgent surgical decompression / Orbital radiation after steroid
- *It depends on:* acuity and color vision, pupil response, visual field, crowding on CT, response to steroid, corneal exposure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATA: thyroid eye disease
- *Documents:* [Management of thyroid eye disease: a Consensus Statement by the American Thyroid Association…](https://doi.org/10.1530/etj-22-0189) (2022)
- <sub>`ophtha-053`, checked by an AI acting as a specialist</sub>

**Watch, give selenium or treat more strongly when thyroid eye disease is mild?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lubricants, stop smoking and watch / Add a selenium course / Treat as moderate disease when daily life suffers
- *It depends on:* months since onset, activity signs, selenium intake in the region, smoking, thyroid level control, effect on daily life
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATA: thyroid eye disease
- *Documents:* [Management of thyroid eye disease: a Consensus Statement by the American Thyroid Association…](https://doi.org/10.1530/etj-22-0189) (2022); [WSOPRAS and ITEDS Consensus Statement on the Assessment and Management of Thyroid Eye Disease](https://doi.org/10.1097/iop.0000000000003277) (2026)
- <sub>`ophtha-239`, checked by an AI acting as a specialist</sub>

**Which drug first for moderate to severe thyroid eye disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid by vein, with or without orbital radiation / Teprotumumab or veligrotug infusions / Satralizumab injections at home, or rituximab when steroids fail / Watch closely, then surgery once settled
- *It depends on:* active or settled disease, bulging and double vision, hearing loss, diabetes or bowel disease, pregnancy plans, sight threat
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATA: thyroid eye disease; FDA: satralizumab label
- *Documents:* [Orbital Radiation for Thyroid Eye Disease: A Report by the American Academy of Ophthalmology](https://doi.org/10.1016/j.ophtha.2021.10.025) (2022); [Management of thyroid eye disease: a Consensus Statement by the American Thyroid Association…](https://doi.org/10.1530/etj-22-0189) (2022); [THRIVE: A Phase 3, Randomized, Double-Masked, Placebo-Controlled Study of Veligrotug for…](https://doi.org/10.1016/j.ophtha.2026.04.022) (2026); [FDA approves veligrotug-vvze (Lumvoa) for thyroid eye disease across active and ch...](https://www.ophthalmologytimes.com/view/fda-approves-veligrotug-vvze-lumvoa-for-thyroid-eye-disease-across-active-and-ch) (2026); [Efficacy and Safety of Satralizumab for Thyroid Eye Disease: Week 24 Results from the Phase…](https://doi.org/10.1016/j.ophtha.2026.08.039) (2027)
- <sub>`ophtha-052`, checked by an AI acting as a specialist</sub>

**Continue the antibody infusion when hearing or blood sugar worsens during thyroid eye disease treatment?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue with repeat hearing and sugar checks / Pause for a hearing specialist or diabetes treatment / Stop and change treatment
- *It depends on:* baseline hearing test, size of hearing change, ringing, diabetes and A1c, infusions left, eye response so far
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: teprotumumab label; FDA: veligrotug label
- *Documents:* [FDA approves veligrotug-vvze (Lumvoa) for thyroid eye disease across active and ch...](https://www.ophthalmologytimes.com/view/fda-approves-veligrotug-vvze-lumvoa-for-thyroid-eye-disease-across-active-and-ch) (2026)
- <sub>`ophtha-240`, checked by an AI acting as a specialist</sub>

**Repeat the antibody, change treatment or operate when thyroid eye disease returns?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Second antibody course / Steroid by vein, with or without radiation / Satralizumab injections or rituximab / Watch, then surgery once stable
- *It depends on:* months since the last infusion, inflamed or settled, sight or color loss, hearing after the first course, bulging versus double vision, smoking and thyroid level
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATA: thyroid eye disease
- *Documents:* [Management of thyroid eye disease: a Consensus Statement by the American Thyroid Association…](https://doi.org/10.1530/etj-22-0189) (2022); [Efficacy and Safety of Satralizumab for Thyroid Eye Disease: Week 24 Results from the Phase…](https://doi.org/10.1016/j.ophtha.2026.08.039) (2027); [FDA approves veligrotug-vvze (Lumvoa) for thyroid eye disease across active and ch...](https://www.ophthalmologytimes.com/view/fda-approves-veligrotug-vvze-lumvoa-for-thyroid-eye-disease-across-active-and-ch) (2026)
- <sub>`ophtha-241`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Unequal pupils</b> (1)</summary>

**Scan the neck arteries tonight for a new small pupil with a slightly droopy lid?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Artery imaging of head and neck now / Confirm with eye drops first / MRI of brain, neck and upper chest / Neck and belly imaging with urine test in a young child
- *It depends on:* neck, face or head pain, hours or days since onset, neck injury or manipulation, arm pain or lung cancer risk, old photos, reaction to dilating drops
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Horner syndrome
- *Documents:* [ACR Appropriateness Criteria® Horner Syndrome](https://doi.org/10.1016/j.jacr.2025.08.041) (2025)
- *Also faced in:* [Radiology](radiology.md)
- <sub>`ophtha-242`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Unexplained vision loss</b> (1)</summary>

**Diagnose functional vision loss from positive signs, or keep testing?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Explain the diagnosis and recheck vision / Electrical retinal tests first / MRI of brain and orbits first
- *It depends on:* better vision shown on trick tests, pupil response, retinal and nerve scan, field pattern, recent stress or head injury, headache or other nerve signs, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: orbits, vision and visual loss
- <sub>`ophtha-275`, draft</sub>

</details>

<details>
<summary><b>Uveitis</b> (13)</summary>

**Sample the vitreous for lymphoma when an older adult's uveitis keeps returning?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Vitreous sample off steroids with cell and gene tests / Brain MRI and spinal fluid first / Another immune drug trial with early review
- *It depends on:* age, clumps under the retina, poor or brief response to steroids, new memory or balance trouble, past lymphoma, days off steroids
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-243`, checked by an AI acting as a specialist</sub>

**Scan the brain before a TNF blocker for intermediate uveitis?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI of the brain first / Neurology review of symptoms, then decide / Choose a drug that isn't a TNF blocker / Start without a scan
- *It depends on:* numbness, weakness or past optic neuritis, age and sex, family history of multiple sclerosis, vein inflammation, sarcoidosis signs, other drugs suitable
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: adalimumab label
- <sub>`ophtha-244`, checked by an AI acting as a specialist</sub>

**Which tests does a first attack of inflammation inside the eye need?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No tests for a mild first front-of-eye attack / Syphilis test plus tests guided by the history / Syphilis and tuberculosis tests, chest imaging and HLA-B27 / Sample eye fluid
- *It depends on:* site of inflammation, one or both eyes, back pain, cough or skin signs, sexual history, travel and tuberculosis exposure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: sexually transmitted infections treatment
- *Documents:* [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021)
- <sub>`ophtha-054`, checked by an AI acting as a specialist</sub>

**Add adalimumab or methotrexate when uveitis returns as steroids are lowered?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Methotrexate or mycophenolate / Adalimumab, alone or with methotrexate / Steroid implant in the eye / Raise the steroid and taper more slowly
- *It depends on:* steroid dose at relapse, tuberculosis and hepatitis tests, multiple sclerosis, pregnancy plans, liver disease, macular swelling
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: adalimumab label
- <sub>`ophtha-055`, checked by an AI acting as a specialist</sub>

**Start an immune drug with the first steroids for birdshot or Vogt-Koyanagi-Harada disease?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* High-dose steroids with an immune drug from the start / Steroids alone, add a drug on relapse / Steroid implant in the eye
- *It depends on:* firm diagnosis on scans, days since onset, hearing or skin signs, visual field and electrical test change, infection tests, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-245`, checked by an AI acting as a specialist</sub>

**Start antivirals for suspected acute retinal necrosis before the eye fluid result?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start systemic antiviral and sample the eye now / Add antiviral injection into the eye / Admit for intravenous treatment
- *It depends on:* white patches at the retinal edge, speed of spread, immune status, past herpes, eGFR, fellow eye
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: acute retinal necrosis
- <sub>`ophtha-056`, checked by an AI acting as a specialist</sub>

**Start steroids by mouth for sight-threatening uveitis before infection tests return?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Wait for syphilis and tuberculosis results / Start infection treatment first, add steroid later / Start infection cover and steroid together / Start steroids now with daily review
- *It depends on:* speed of vision loss, white retinal patches, herpes virus or toxoplasma risk, eye fluid PCR, sexual and tuberculosis exposure, HIV or immune drugs, both eyes, hours until results
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: uveitis; CDC: sexually transmitted infections treatment
- *Documents:* [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021)
- <sub>`ophtha-246`, checked by an AI acting as a specialist</sub>

**Treat an active toxoplasma patch in the retina, or let it settle?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch a small outer patch / Trimethoprim-sulfamethoxazole, with steroid once covered / Pyrimethamine combination / Antibiotic injection into the eye
- *It depends on:* distance from macula and optic nerve, inflammation in the vitreous, immune status, pregnancy, sulfa allergy or G6PD deficiency, past recurrences
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: toxoplasma retinochoroiditis
- <sub>`ophtha-247`, checked by an AI acting as a specialist</sub>

**Treat one-sided uveitis with high eye pressure as a viral infection?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antiviral pills with steroid drops / Sample front eye fluid first / Steroid and pressure drops only
- *It depends on:* patchy iris loss, past cold sores or shingles, corneal feeling, pressure during attacks, immune status, eGFR
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-248`, checked by an AI acting as a specialist</sub>

**Treat the eye alone or the whole body for uveitis at the back of the eye?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid injection or implant in the eye / Steroid pills with an immune drug / Adalimumab / Watch when mild and vision is safe
- *It depends on:* one or both eyes, disease elsewhere in the body, glaucoma or steroid pressure rise, lens status, pregnancy plans, infection excluded
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: fluocinolone intravitreal implant label; FDA: adalimumab label
- <sub>`ophtha-250`, checked by an AI acting as a specialist</sub>

**Wait for months without inflammation before cataract surgery in an eye with uveitis?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Wait for a longer quiet period / Operate now with extra steroid cover / Operate early when the lens is causing the inflammation
- *It depends on:* months quiet, view of the retina needed, macular swelling, child with joint disease, steroid cover plan, eye pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: cataract in the adult eye
- *Documents:* [Cataract in the Adult Eye Preferred Practice Pattern](https://doi.org/10.1016/j.ophtha.2021.10.006) (2022)
- <sub>`ophtha-251`, checked by an AI acting as a specialist</sub>

**Stop adalimumab in a child whose joint-related uveitis has been quiet for two years?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue adalimumab / Lengthen the dose gap / Stop with monthly eye checks
- *It depends on:* years without eye activity on treatment, joints quiet, eye damage already present, methotrexate still taken, access to frequent eye checks, family wishes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: juvenile arthritis uveitis
- *Documents:* [2026 American College of Rheumatology (ACR) Juvenile Idiopathic Arthritis (JIA) Guidelines:…](https://assets.contentstack.io/v3/assets/bltee37abb6b278ab2c/blt4e307b8933591fa5/jia-guidelines-summary-2026.pdf) (2026); [2019 American College of Rheumatology/Arthritis Foundation Guideline for the Screening,…](https://doi.org/10.1002/art.40885) (2019)
- <sub>`ophtha-252`, checked by an AI acting as a specialist</sub>

**Which treatment for macular swelling that remains after uveitis has gone quiet?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid injection or implant in the eye / Acetazolamide tablets / Injections that block vessel leakage / Step up whole-body treatment
- *It depends on:* infection excluded, glaucoma or steroid pressure rise, lens status, scar membrane, vision, one or both eyes, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: dexamethasone intravitreal implant label
- <sub>`ophtha-253`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Vigabatrin eye toxicity</b> (1)</summary>

**Keep giving vigabatrin when eye tests are worse or can't be done?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue with scheduled eye tests / Repeat with a scan, electrical test or exam under anesthesia / Taper with the neurologist and change drug
- *It depends on:* seizure control gained, age and ability to do fields, retinal nerve layer scan, electrical retinal test, months and total dose, other seizure drugs possible
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: vigabatrin label
- <sub>`ophtha-282`, draft</sub>

</details>

<details>
<summary><b>Vision loss and driving</b> (1)</summary>

**Advise against driving, or report to the licensing body, when vision falls below the legal standard?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Advise and document, then retest after treatment / Report to the licensing authority / Refer for a formal driving and field assessment
- *It depends on:* acuity in the better eye, visual field width, double vision, state or provincial reporting law, job dependence on driving, fixable cause such as cataract
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`ophtha-254`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Vitreous floaters</b> (1)</summary>

**Operate, laser or live with floaters that keep bothering someone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Explain and wait / Vitrectomy / Laser to a single large floater
- *It depends on:* months present, effect on reading and driving, retinal tear excluded, lens still natural, severe myopia, patient view of cataract and detachment risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-278`, draft</sub>

</details>

<details>
<summary><b>Wet macular degeneration</b> (12)</summary>

**See a person with new distorted central vision within days, or at a routine visit?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Retina clinic within days / Local retinal scan within days, then decide / Same-day exam for sudden loss or a curtain / Routine visit for slow unchanged blur
- *It depends on:* sudden or gradual onset, known dry macular degeneration, wet disease in the other eye, severe myopia, age, curtain or flashes, only seeing eye
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: age-related macular degeneration
- *Documents:* [Age-Related Macular Degeneration Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.018) (2025)
- <sub>`ophtha-272`, draft</sub>

**Add low-dose light-activated laser to injections for polyp-type wet disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Injections alone / Injections plus light-activated laser / Heat laser to a polyp away from the center
- *It depends on:* polyps on green dye images, number of injections already given, remaining fluid, bleeding, vision, verteporfin supply
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: age-related macular degeneration
- *Documents:* [Age-Related Macular Degeneration Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.018) (2025)
- <sub>`ophtha-255`, checked by an AI acting as a specialist</sub>

**Implant a refillable drug port instead of repeating injections?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep injections / Change to a longer-acting injection / Implant the port with scheduled refills
- *It depends on:* good response to at least two injections, thin or scarred conjunctiva, active eye infection or inflammation, ability to attend refills and report pain, vision in the other eye, blood thinners
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: ranibizumab ocular implant label
- *Documents:* [SUSVIMO (ranibizumab injection) for intravitreal use via ocular implant, prescribing…](https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/761197s008lbl.pdf) (2025)
- <sub>`ophtha-256`, checked by an AI acting as a specialist</sub>

**Which injection should come first for new wet macular degeneration?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Bevacizumab, repackaged or the approved eye product / Standard aflibercept or ranibizumab, including biosimilars / Longer-acting aflibercept or faricimab
- *It depends on:* visual acuity, fluid and hemorrhage on retinal scan, recent stroke or heart attack, past eye inflammation, visit burden, coverage rules
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: age-related macular degeneration; FDA: faricimab intravitreal label
- *Documents:* [Age-Related Macular Degeneration Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.018) (2025)
- <sub>`ophtha-057`, checked by an AI acting as a specialist</sub>

**Which treatment for a large fresh bleed under the macula?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Injections alone / Gas bubble with a clot-dissolving drug, plus injections / Vitrectomy with a clot-dissolving drug under the retina / Low vision support only
- *It depends on:* days since the bleed, size and thickness, vision before it, blood thinner use, ability to hold head position, vision in the other eye
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: age-related macular degeneration
- *Documents:* [Age-Related Macular Degeneration Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.018) (2025)
- <sub>`ophtha-257`, checked by an AI acting as a specialist</sub>

**Inject both eyes on the same day?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Both eyes in one visit with separate preparation / Eyes on different days / One eye today, extend the interval in the other
- *It depends on:* active disease in both eyes, past infection or inflammation after injection, first dose of a new drug, travel burden, separate drug lots available, vision in each eye
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`ophtha-258`, checked by an AI acting as a specialist</sub>

**Lengthen, hold or shorten the time between injections at this visit?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Extend the interval / Keep the interval / Shorten the interval / Switch to another drug
- *It depends on:* fluid type and site on retinal scan, new hemorrhage, acuity change, current interval, past recurrence interval, only seeing eye
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: age-related macular degeneration
- *Documents:* [Age-Related Macular Degeneration Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.018) (2025)
- <sub>`ophtha-058`, checked by an AI acting as a specialist</sub>

**Change the drug when fluid stays despite monthly injections?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep the same drug and interval / Change to a different or higher-dose drug / Repeat dye images to recheck the diagnosis / Accept stable fluid and keep vision goals
- *It depends on:* number and spacing of injections so far, fluid site and amount, vision trend, polyps or central serous disease on dye images, past eye inflammation, current drug
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: age-related macular degeneration
- *Documents:* [Age-Related Macular Degeneration Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.018) (2025)
- <sub>`ophtha-259`, checked by an AI acting as a specialist</sub>

**Give the next macular injection on time after a recent stroke or heart attack?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Inject on schedule / Delay for some weeks with close scans / Change to a drug with lower blood levels
- *It depends on:* days since the event, disease activity on scan, only seeing eye, current drug, other disease control, patient's view of the risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: age-related macular degeneration; FDA: ranibizumab intravitreal label
- *Documents:* [Age-Related Macular Degeneration Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.018) (2025)
- <sub>`ophtha-260`, checked by an AI acting as a specialist</sub>

**Is there fluid on home retinal scans taken between clinic visits for treated wet disease?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Keep the planned visit / Specialist reviews the raw scans / Call in sooner for clinic imaging
- *It depends on:* fluid volume trend over several days, scan quality, vision change, days since injection, acuity, clinic scan baseline
- *AI:* ● recommends. Today: authorized product, such as Notal Vision Home OCT System (SCANLY)
- *Guidance to check:* AAO: age-related macular degeneration
- *Documents:* [Age-Related Macular Degeneration Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.018) (2025)
- <sub>`ophtha-059`, checked by an AI acting as a specialist</sub>

**Stop injections when the macula is scarred and vision no longer improves?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Continue at the longest safe interval / Stop and monitor / Stop and start vision rehabilitation
- *It depends on:* acuity trend, scar and atrophy on scan, active bleeding, fellow eye vision, burden of visits, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: age-related macular degeneration; AAO: vision rehabilitation
- *Documents:* [Age-Related Macular Degeneration Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.018) (2025)
- <sub>`ophtha-060`, checked by an AI acting as a specialist</sub>

**Treat eye inflammation days after a macular injection as infection or as a drug reaction?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Sample and inject antibiotics now / Steroid drops with next-day review / Urgent dye images and steroids for vessel inflammation, and stop that drug
- *It depends on:* days since injection, pain, vision drop, pus level in the eye, view of the retina and blocked vessels, drug given
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: aflibercept 8 mg label
- *Documents:* [EYLEA HD (aflibercept) injection prescribing information](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/761355s005lbl.pdf) (2026)
- <sub>`ophtha-261`, checked by an AI acting as a specialist</sub>

</details>

## Documents behind this page

188 of 320 decisions name a document. When one of these changes, the decisions that use it need another look.

<details>
<summary>See all 101 documents</summary>

| Document | From | Decisions | How far AI read it |
| :--- | :--- | ---: | :--- |
| [Cataract in the Adult Eye Preferred Practice Pattern](https://doi.org/10.1016/j.ophtha.2021.10.006) (2022) | AAO | 19 | AI saw it only in search results |
| [Diabetic Retinopathy Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.020) (2025) | AAO | 14 | AI saw it only in search results |
| [Age-Related Macular Degeneration Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.018) (2025) | AAO | 12 | AI saw it only in search results |
| [Primary Open-Angle Glaucoma Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2025.12.029) (2026) | AAO | 10 | AI saw it only in search results |
| [Corneal Edema and Opacification Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2023.12.039) (2024) | AAO | 9 | AI saw it only in search results |
| [Bacterial Keratitis Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2023.12.035) (2024) | AAO | 8 | AI saw it only in search results |
| [Blepharitis Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2023.12.036) (2024) | AAO | 7 | AI saw it only in search results |
| [Dry Eye Syndrome Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2023.12.041) (2024) | AAO | 6 | AI saw it only in search results |
| [Screening Examination of Premature Infants for Retinopathy of Prematurity](https://doi.org/10.1542/peds.2018-3061) (2018) | AAP | 6 | AI read the summary |
| [Amblyopia Preferred Practice Pattern](https://doi.org/10.1016/j.ophtha.2022.11.003) (2023) | AAO | 5 | AI opened the full text |
| [Corneal Ectasia Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2023.12.038) (2024) | AAO | 5 | AI saw it only in search results |
| [Esotropia and Exotropia Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2022.11.002) (2023) | AAO | 5 | AI opened the full text |
| [Primary Angle-Closure Disease Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2025.12.030) (2026) | AAO | 5 | AI saw it only in search results |
| [Retinal Vein Occlusions Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.025) (2025) | AAO | 5 | AI saw it only in search results |
| [Conjunctivitis Preferred Practice Pattern](https://doi.org/10.1016/j.ophtha.2023.12.037) (2024) | AAO | 4 | AI saw it only in search results |
| [Management of thyroid eye disease: a Consensus Statement by the American Thyroid Association and the European Thyroid Association](https://doi.org/10.1530/etj-22-0189) (2022) | ATA and ETA | 4 | AI opened the full text |
| [Pediatric Eye Evaluations Preferred Practice Pattern](https://doi.org/10.1016/j.ophtha.2022.10.030) (2023) | AAO | 4 | AI opened the full text |
| [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021) | CDC | 4 | AI opened the full text |
| [TFOS DEWS III: Management and Therapy](https://doi.org/10.1016/j.ajo.2025.05.039) (2025) | TFOS | 4 | AI read the summary |
| [Consensus statement for the diagnosis and management of optic neuritis](https://doi.org/10.4103/ijo.ijo_1634_26) (2026) | Indian expert panel | 3 | AI read the summary |
| [FDA approves veligrotug-vvze (Lumvoa) for thyroid eye disease across active and ch...](https://www.ophthalmologytimes.com/view/fda-approves-veligrotug-vvze-lumvoa-for-thyroid-eye-disease-across-active-and-ch) (2026) | Ophthalmology Times | 3 | AI saw it only in search results |
| [Idiopathic Macular Hole Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.021) (2025) | AAO | 3 | AI saw it only in search results |
| [Posterior Vitreous Detachment, Retinal Breaks, and Lattice Degeneration Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.023) (2025) | AAO | 3 | AI saw it only in search results |
| [Refractive Surgery Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2022.10.032) (2023) | AAO | 3 | AI saw it only in search results |
| [Retinal and Ophthalmic Artery Occlusions Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.024) (2025) | AAO | 3 | AI saw it only in search results |
| [12. Retinopathy, Neuropathy, and Foot Care: Standards of Care in Diabetes-2027](https://doi.org/10.2337/dc27-s012) (2027) | ADA | 2 | AI read the summary |
| [ACR Appropriateness Criteria® Cranial Neuropathy: 2022 Update](https://doi.org/10.1016/j.jacr.2022.09.021) (2022) | ACR | 2 | AI read the summary |
| [ACR Appropriateness Criteria® Vision Loss](https://doi.org/10.1016/j.jacr.2025.08.030) (2025) | ACR | 2 | AI read the summary |
| [Aqueous Shunts with Extraocular Reservoir for Open-Angle Adult Glaucoma: A Report by the American Academy of Ophthalmology](https://doi.org/10.1016/j.ophtha.2023.10.007) (2024) | AAO | 2 | AI read the summary |
| [Central serous chorioretinopathy: An evidence-based treatment guideline](https://doi.org/10.1016/j.preteyeres.2024.101236) (2024) | Expert group (Prog Retin Eye Res) | 2 | AI read the summary |
| [Efficacy and Safety of Satralizumab for Thyroid Eye Disease: Week 24 Results from the Phase III SatraGO-1 and SatraGO-2 Randomized Trials](https://doi.org/10.1016/j.ophtha.2026.08.039) (2027) | Ophthalmology (trial) | 2 | AI read the summary |
| [EyeWorld Weekly, October 24, 2025](https://www.eyeworld.org/?p=46371) (2025) | EyeWorld (ASCRS) | 2 | AI saw it only in search results |
| [Idiopathic Epiretinal Membrane and Vitreomacular Traction Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.019) (2025) | AAO | 2 | AI saw it only in search results |
| [Pharmacologic Agents Used in the Assessment or Correction of Blepharoptosis: A Report by the American Academy of Ophthalmology](https://doi.org/10.1016/j.ophtha.2025.01.018) (2025) | AAO | 2 | AI read the summary |
| [Primary Open-Angle Glaucoma Suspect Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2025.12.028) (2026) | AAO | 2 | AI saw it only in search results |
| [Q1 2025 Recap: Ophthalmology News and Updates](https://www.hcplive.com/view/q1-2025-recap-ophthalmology-news-and-updates) (2025) | HCPLive (news on FDA actions) | 2 | AI saw it only in search results |
| [Selective Laser Trabeculoplasty for the Treatment of Glaucoma: A Report by the American Academy of Ophthalmology](https://doi.org/10.1016/j.ophtha.2023.07.029) (2024) | AAO | 2 | AI read the summary |
| [Special AAO Report: Recommendations on Screening for Hydroxychloroquine Retinopathy (2025 Revision)](https://doi.org/10.1016/j.ophtha.2025.11.001) (2026) | AAO | 2 | AI saw it only in search results |
| [2019 American College of Rheumatology/Arthritis Foundation Guideline for the Screening, Monitoring, and Treatment of Juvenile Idiopathic Arthritis-Associated Uveitis](https://doi.org/10.1002/art.40885) (2019) | ACR-Rheum/Arthritis Foundation | 1 | AI read the summary |
| [2025 American College of Rheumatology (ACR) Guideline for the Treatment of Systemic Lupus Erythematosus](https://doi.org/10.1002/art.43452) (2026) | ACR (rheumatology) | 1 | AI opened the full text |
| [2026 American College of Rheumatology (ACR) Juvenile Idiopathic Arthritis (JIA) Guidelines: Summary](https://assets.contentstack.io/v3/assets/bltee37abb6b278ab2c/blt4e307b8933591fa5/jia-guidelines-summary-2026.pdf) (2026) | ACR-Rheum | 1 | AI opened the full text |
| [ACR Appropriateness Criteria® Horner Syndrome](https://doi.org/10.1016/j.jacr.2025.08.041) (2025) | ACR | 1 | AI read the summary |
| [Adult Strabismus Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2023.12.040) (2024) | AAO | 1 | AI saw it only in search results |
| [Anti-VEGF versus Laser Photocoagulation Surgery for Primary Treatment of Retinopathy of Prematurity: Neurodevelopmental Outcomes: A Report by the American Academy of Ophthalmology](https://doi.org/10.1016/j.ophtha.2026.05.007) (2026) | AAO | 1 | AI read the summary |
| [Atropine, red-light therapy, and lenslet spectacles for premyopia: a systematic review and meta-analysis](https://doi.org/10.1007/s00417-026-07575-9) (2026) | Graefes Arch Clin Exp Ophthalmol | 1 | AI read the summary |
| [Autologous Serum-Based Eye Drops for Treatment of Ocular Surface Disease: A Report by the American Academy of Ophthalmology](https://doi.org/10.1016/j.ophtha.2019.08.018) (2020) | AAO | 1 | AI read the summary |
| [Botulinum Toxin Injection for the Treatment of Strabismus: A Report by the American Academy of Ophthalmology](https://doi.org/10.1016/j.ophtha.2021.05.009) (2021) | AAO | 1 | AI read the summary |
| [Cataract surgery risk stratification models: a systematic review](https://doi.org/10.1007/s00417-025-06761-5) (2025) | Graefes Arch Clin Exp Ophthalmol | 1 | AI read the summary |
| [Central Visual Field Testing in Early Glaucoma: A Report by the American Academy of Ophthalmology](https://doi.org/10.1016/j.ophtha.2023.10.008) (2024) | AAO | 1 | AI read the summary |
| [Central retinal artery occlusion (CRAO)](https://www.stroke-manual.com/central-retinal-artery-occlusion-crao/) (2026) | stroke-manual.com, citing AHA/ASA 2026 | 1 | AI saw it only in search results |
| [Clinical Practice Guideline for the Management of Candidiasis: 2016 Update by the Infectious Diseases Society of America](https://doi.org/10.1093/cid/civ933) (2016) | IDSA | 1 | AI read the summary |
| [Clinical practice guideline: Bell's palsy](https://doi.org/10.1177/0194599813505967) (2013) | AAO-HNS | 1 | AI read the summary |
| [EYLEA HD (aflibercept) injection prescribing information](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/761355s005lbl.pdf) (2026) | FDA | 1 | AI saw it only in search results |
| [Efficacy of Amniotic Membrane Grafting for the Treatment of Chemical and Thermal Ocular Surface Injuries: A Report by the American Academy of Ophthalmology](https://doi.org/10.1016/j.ophtha.2024.08.021) (2025) | AAO | 1 | AI read the summary |
| [Evaluating Primary Treatment for People with Advanced Glaucoma: Five-Year Results of the Treatment of Advanced Glaucoma Study](https://doi.org/10.1016/j.ophtha.2024.01.007) (2024) | Ophthalmology | 1 | AI read the summary |
| [Evidence-Based Management of Sickle Cell Disease: Expert Panel Report, 2014](https://www.nhlbi.nih.gov/health-topics/evidence-based-management-sickle-cell-disease) (2014) | NIH (NHLBI) | 1 | AI saw it only in search results |
| [Eye Care of the Patient with Diabetes Mellitus, evidence-based guideline, second edition](https://www.aoa.org/assets/documents/ebo/ebo-cpg-diabetes-mellitus-second-edition.pdf) | AOA | 1 | AI saw it only in search results |
| [FDA approves first-in-class DED drop](https://www.eyeworld.org/?p=43740) (2025) | EyeWorld (ASCRS) | 1 | AI saw it only in search results |
| [Fourth-quarter 2026 FDA actions in eye care: a recap](https://www.ophthalmologytimes.com/view/fourth-quarter-2026-fda-actions-in-eye-care-a-recap) (2026) | Ophthalmology Times | 1 | AI saw it only in search results |
| [Gaps in system of care in acute central retinal artery occlusion](https://www.thelancet.com/journals/laneur/article/PIIS1474-4422%2826%2900131-6/fulltext) (2026) | Lancet Neurology authors' reply | 1 | AI saw it only in search results |
| [Health-Related Quality-of-Life Outcomes for Upper Blepharoplasty and Blepharoptosis Surgery: A Report by the American Academy of Ophthalmology](https://doi.org/10.1016/j.ophtha.2025.07.014) (2025) | AAO | 1 | AI read the summary |
| [Infection control in health care personnel: conjunctivitis update supplement](https://portugues.cdc.gov/infection-control/media/pdfs/IC-in-HCP-Update-Conjunctivitis-Supplement-508.pdf) | CDC | 1 | AI saw it only in search results |
| [Instrument-Based Screening for the Detection of Amblyopia and Amblyopia Risk Factors: A Report by the American Academy of Ophthalmology](https://doi.org/10.1016/j.ophtha.2025.07.007) (2025) | AAO | 1 | AI read the summary |
| [Intraocular Lens Power Calculation in Eyes with Previous Excimer Laser Surgery for Myopia: A Report by the American Academy of Ophthalmology](https://doi.org/10.1016/j.ophtha.2020.10.031) (2021) | AAO | 1 | AI read the summary |
| [Intraoperative Aberrometry versus Preoperative Biometry for Intraocular Lens Power Calculations: A Report by the American Academy of Ophthalmology](https://doi.org/10.1016/j.ophtha.2024.08.007) (2025) | AAO | 1 | AI read the summary |
| [Intravitreal methotrexate infusion for proliferative vitreoretinopathy](https://doi.org/10.2147/OPTH.S111893) (2016) | Clin Ophthalmol | 1 | AI read the summary |
| [LASER PROPHYLAXIS IN STICKLER SYNDROME: The Manchester Protocol](https://doi.org/10.1097/IAE.0000000000003634) (2023) | Retina | 1 | AI read the summary |
| [Laser Prophylaxis in Patients with Stickler Syndrome](https://doi.org/10.1016/j.oret.2021.11.001) (2022) | Ophthalmol Retina | 1 | AI read the summary |
| [Low-Dose Valacyclovir in Herpes Zoster Ophthalmicus: The Zoster Eye Disease Randomized Clinical Trial](https://doi.org/10.1001/jamaophthalmol.2024.6114) (2025) | ZEDS trial | 1 | AI read the summary |
| [Metastatic Uveal Melanoma Surveillance: A Delphi Panel Consensus](https://doi.org/10.3390/cancers18010121) (2025) | North American Delphi panel | 1 | AI read the summary |
| [Multifocal Soft Contact Lenses for the Treatment of Myopia Progression in Children: A Report by the American Academy of Ophthalmology](https://doi.org/10.1016/j.ophtha.2024.09.031) (2025) | AAO | 1 | AI read the summary |
| [Multifocal and Accommodating Intraocular Lenses for the Treatment of Presbyopia: A Report by the American Academy of Ophthalmology](https://doi.org/10.1016/j.ophtha.2021.03.013) (2021) | AAO | 1 | AI read the summary |
| [Novel corneal cross-linking therapy OK'd for keratoconus (epocrates report of the Epioxa approval)](https://epocrates.com/online/article/novel-corneal-cross-linking-therapy-okd-for-keratoconus) (2025) | FDA | 1 | AI saw it only in search results |
| [Office- or Facility-Based Probing for Congenital Nasolacrimal Duct Obstruction: A Report by the American Academy of Ophthalmology](https://doi.org/10.1016/j.ophtha.2020.10.028) (2021) | AAO | 1 | AI read the summary |
| [Oral Hedgehog Inhibitor, Vismodegib, for Locally Advanced Periorbital and Orbital Basal Cell Carcinoma: A Report by the American Academy of Ophthalmology](https://doi.org/10.1016/j.ophtha.2024.06.007) (2024) | AAO | 1 | AI read the summary |
| [Orbital Radiation for Thyroid Eye Disease: A Report by the American Academy of Ophthalmology](https://doi.org/10.1016/j.ophtha.2021.10.025) (2022) | AAO | 1 | AI read the summary |
| [Pediatric Endothelial Keratoplasty: A Modified Delphi Consensus by the Endothelial Keratoplasty Learners Group Study Group on Indications, Surgical Techniques, and Postoperative Care](https://doi.org/10.1016/j.ajo.2026.10.013) (2026) | EK Learners Group | 1 | AI read the summary |
| [Practice Advisory for Perioperative Visual Loss Associated with Spine Surgery 2019: An Updated Report by the American Society of Anesthesiologists Task Force on Perioperative Visual Loss, the North American Neuro-Ophthalmology Society, and the Society for Neuroscience in Anesthesiology and Critical Care](https://doi.org/10.1097/aln.0000000000002503) (2019) | ASA/NANOS/SNACC | 1 | AI saw it only in search results |
| [Predicting the Prognosis of Fuchs Endothelial Corneal Dystrophy by Using Scheimpflug Tomography](https://doi.org/10.1016/j.ophtha.2019.09.033) (2020) | Ophthalmology | 1 | AI read the summary |
| [Preoperative Care for Cataract Surgery: The Society for Ambulatory Anesthesia Position Statement](https://doi.org/10.1213/ane.0000000000005652) (2021) | SAMBA | 1 | AI read the summary |
| [Preoperative Evaluation of Patients Undergoing Cataract Surgery: Recommendations, Challenges, and Ethical Considerations](https://doi.org/10.1097/aln.0000000000005883) (2026) | Review in Anesthesiology | 1 | AI read the summary |
| [Retinal Vasculitis After Intravitreal Pegcetacoplan: Report From the ASRS Research and Safety in Therapeutics (ReST) Committee](https://doi.org/10.1177/24741264231220224) (2024) | ASRS | 1 | AI read the summary |
| [Risk model for intraoperative complication during cataract surgery based on data from 900 000 eyes: previous intravitreal injection is a risk factor](https://doi.org/10.1136/bjophthalmol-2020-318645) (2022) | Br J Ophthalmol | 1 | AI read the summary |
| [SUSVIMO (ranibizumab injection) for intravitreal use via ocular implant, prescribing information](https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/761197s008lbl.pdf) (2025) | FDA | 1 | AI saw it only in search results |
| [Severe Congenital Ptosis Repair: A Report by the American Academy of Ophthalmology](https://doi.org/10.1016/j.ophtha.2026.03.014) (2026) | AAO | 1 | AI read the summary |
| [Society of Dermatology Hospitalists supportive care guidelines for the management of Stevens-Johnson syndrome/toxic epidermal necrolysis in adults](https://doi.org/10.1016/j.jaad.2020.02.066) (2020) | Society of Dermatology Hospitalists | 1 | AI read the summary |
| [TFOS DEWS III: Diagnostic Methodology](https://doi.org/10.1016/j.ajo.2025.05.033) (2025) | TFOS | 1 | AI read the summary |
| [THRIVE: A Phase 3, Randomized, Double-Masked, Placebo-Controlled Study of Veligrotug for Active Thyroid Eye Disease](https://doi.org/10.1016/j.ophtha.2026.04.022) (2026) | Ophthalmology (trial) | 1 | AI read the summary |
| [Telephone follow-up one day post-cataract surgery](https://doi.org/10.1080/08164622.2022.2146482) (2023) | Clin Exp Optom | 1 | AI read the summary |
| [The American Brachytherapy Society consensus guidelines for plaque brachytherapy of uveal melanoma and retinoblastoma](https://www.americanbrachytherapy.org/ABS/document-server/?cfp=ABS/assets/File/public/consensus-statements/plaque_brachytherapy.pdf) | ABS | 1 | AI saw it only in search results |
| [The American Brachytherapy Society recommendations for brachytherapy of uveal melanomas](https://www.redjournal.org/article/S0360-3016%2803%2900006-3/abstract) (2003) | ABS | 1 | AI read the summary |
| [The Role of Corticosteroids in the Management of Orbital Cellulitis: A Report by the American Academy of Ophthalmology](https://doi.org/10.1016/j.ophtha.2026.03.015) (2026) | AAO | 1 | AI read the summary |
| [The prioritization of patients on waiting lists for cataract surgery: validation of the Western Canada waiting list project cataract priority criteria tool](https://doi.org/10.1080/09286580590932770) (2005) | Ophthalmic Epidemiol | 1 | AI read the summary |
| [The year in optometry: 10 stories that defined eye care in 2025](https://www.ophthalmologytimes.com/view/the-year-in-optometry-10-stories-that-defined-eye-care-in-2025) (2025) | Ophthalmology Times | 1 | AI saw it only in search results |
| [Time-Varying Effects of Valacyclovir Prophylaxis in the Zoster Eye Disease Study: A Post Hoc Exploratory Analysis of a Randomized Clinical Trial](https://doi.org/10.1001/jamaophthalmol.2026.3202) (2026) | ZEDS trial | 1 | AI read the summary |
| [Trabecular Procedures Combined with Cataract Surgery for Open-Angle Glaucoma: A Report by the American Academy of Ophthalmology](https://doi.org/10.1016/j.ophtha.2023.10.009) (2024) | AAO | 1 | AI read the summary |
| [Updated cataract PPP raises questions (news release)](https://aao.org/newsroom/news-releases/detail/updated-cataract-ppp-raises-questions) | AAO | 1 | AI saw it only in search results |
| [Validation of ocular trauma score (OTS) in open- and closed-globe injuries in Indian patients](https://doi.org/10.4103/IJO.IJO_2737_24) (2025) | Indian J Ophthalmol | 1 | AI read the summary |
| [Visual Electrophysiology for the Diagnosis of Glaucoma: A Report by the American Academy of Ophthalmology](https://doi.org/10.1016/j.ophtha.2026.04.014) (2026) | AAO | 1 | AI read the summary |
| [WSOPRAS and ITEDS Consensus Statement on the Assessment and Management of Thyroid Eye Disease](https://doi.org/10.1097/iop.0000000000003277) (2026) | WSOPRAS and ITEDS | 1 | AI opened the full text |
| [What's new in 2025-26: ophthalmic drugs and drug delivery systems](https://www.optometrytimes.com/view/what-s-new-in-2025-26-ophthalmic-drugs-and-drug-delivery-systems) (2025) | Optometry Times | 1 | AI saw it only in search results |

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Activate a stroke pathway for sudden painless loss of vision in one eye? ([Emergency medicine](emergency-medicine.md))
- Cut the outer eyelid tendon at the bedside for a tense, bulging eye after injury? ([Emergency medicine](emergency-medicine.md))
- Order orbital CT for a child with a red, swollen eyelid and fever? ([Emergency medicine](emergency-medicine.md))
- Do a lumbar puncture in syphilis with eye, ear or neurologic symptoms? ([Infectious disease](infectious-disease.md))
- Start acetazolamide or rely on weight loss in idiopathic intracranial hypertension with safe vision? ([Neurology and stroke](neurology-and-stroke.md))
- Call an eye doctor for a dilated exam in an infant with injuries that suggest abuse? ([Pediatrics and newborn care](pediatrics-and-newborn-care.md))
- Order artery ultrasound or temporal artery biopsy first for suspected giant cell arteritis? ([Rheumatology](rheumatology.md))
- Which eye exam schedule suits a child with juvenile arthritis and no eye symptoms? ([Rheumatology](rheumatology.md))
