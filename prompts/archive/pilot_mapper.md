# Brief for mapper agents: Clinical Decision Atlas

You list the decisions clinicians make in ONE specialty, as specifically as a senior clinician would. Work from your own medical knowledge. Do not browse the web, start other agents, or touch any file except your own output file.

## What counts
A decision is a point where two or more reasonable actions exist and patient facts change which is right.
- Task, not a decision: "Check blood pressure".
- Too vague: "How should heart failure be treated?"
- Right level: "Add an SGLT2 inhibitor in heart failure with preserved ejection fraction?" / "Hold the ACE inhibitor when creatinine rises after starting it?"

Be specific: name the condition, and where it matters the threshold question, drug class, test or procedure. Do not state the answer or a dose. Cover common problems, dangerous-to-miss problems and routine follow-up decisions. Cover adults, children, pregnancy and older people where the specialty does.

## How to work
1. List the 12 to 20 clinical problems that make up most of the specialty's work, plus the 5 most dangerous to miss.
2. Walk each problem through the nine stages and write the real decisions.
3. Ask what a junior doctor would phone a senior about at 3 a.m. Add those.
4. Write 50 to 60 rows (60 is a hard cap). Pick the most important if you have more. No padding: fewer good rows beat filler.

## Row format
One row per line, 10 fields separated by | (never use | inside a field). No header, no blank lines, no comments.

stage|kind|problem|question|inputs|options|ai_task|maturity|oversight|source

- stage: 1 prevent and screen, 2 triage, 3 choose tests, 4 diagnose, 5 judge risk and stage, 6 choose treatment, 7 dose and deliver, 8 monitor, 9 hand over and follow up
- kind (DICTUM type): info = gather more information, eval = evaluate a test result, prob = define the problem, drug, proc = therapeutic procedure, legal, contact = admit/discharge/refer/follow-up, advice, goal, defer = decide to wait
- problem: the clinical problem, 1 to 5 words, sentence case ("Atrial fibrillation"). Reuse the exact same wording across rows
- question: plain English, ends with ?, under 110 characters, no unexplained abbreviations except very common ones (CT, MRI, ECG, HIV, ICU, INR, A1c, eGFR)
- inputs: 3 to 6 facts that change the answer, separated by commas
- options: 2 to 4 realistic actions, separated by " / "
- ai_task: recommend, predict, classify, detect, segment, optimise, extract, retrieve
- maturity: 0 rests on values, law or conversation; 1 research only; 2 validated scores or models exist; 3 the FDA has authorized an AI product for this kind of task. Use 3 ONLY if you can name such a product, and put its name at the end of the source field as " [FDA: product name]". If unsure use 2 or 1
- oversight: A = AI could act within limits and a clinician audits; B = AI suggests, clinician confirms; C = clinician decides, AI only informs. If a wrong answer nobody noticed could cause serious or irreversible harm, it can't be A. Consent, capacity, end-of-life, safeguarding and major surgery are C
- source: North American body and topic, as "BODY: topic", two at most, separated by "; ". Prefer US government (USPSTF, CDC, VA/DoD, NIH, FDA, CMS), then US societies, then Canadian bodies. Never use NICE. Never invent a document title, year or number. If none fits, write "Local policy"

Never copy guideline text. No patient data.

## Check your file
Run: python3 scripts/check_rows.py <your file>
Fix every error it prints and run it again until it says OK.

## Reply
Reply with at most 60 words: number of rows, problems covered, and the 2 or 3 areas you think are still under-covered. Do not paste rows.
