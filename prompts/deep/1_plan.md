# Brief: plan the deep pass of the Clinical Decision Atlas

The Atlas lists the decisions clinicians make, to plan AI tools. It has 2,758 decisions, but over half of its clinical problems hold only ONE decision. Your job: plan how to go much deeper in the specialties named in your task. You write plans, not decisions. Don't start other agents. Work from your own expertise as a senior North American physician; no web needed.

Folder: work/
- in/<file>.txt: the rows a specialty has now (id, TAB, stage|kind|problem|question|inputs|options|ai_task|maturity|oversight|source)
- problems.txt: every specialty's current problem names. all.txt: every question, for grep.

For each specialty write plan/<file>.txt with the number of clusters given in your task (A, B, C, and D if asked). A later agent takes one cluster and writes 45 to 60 NEW decisions for it, so clusters must be equal in work, not overlap, and follow the way the specialty divides itself (for example by organ, subspecialty or setting).

Format of each plan file:
## A: <short name of the cluster>
NEW <condition in 1 to 5 plain words> | <what to unpack: the forks from first contact to relapse or end of life; which subtypes, lines of treatment, complications and special patients matter> | <about how many decisions, 3 to 14>
DEEPEN <existing problem name exactly as spelled> | <what is missing> | <about how many>
RECHECK <existing problem names exactly as spelled, separated by "; ">
(then ## B, ## C ...)

Rules:
1. Every existing problem of the specialty appears in exactly one RECHECK line, so its old rows get checked.
2. Go through the board exam's full content outline and the subspecialty boards. Name what a specialist would be embarrassed to see missing. Include rare but dangerous conditions, common but dull ones, procedures and their complications, treatment failure (second and third line), stopping treatment, follow-up, children, pregnancy, older frail people, and kidney or liver disease where they change choices.
3. Prefer depth: a condition with real forks deserves 6 to 14 decisions along its whole pathway. Don't pad a simple one.
4. One owner per decision. Where two specialties meet, give it to the one that usually decides, and say so in the plan ("owned by cardiology: don't write"). Check problems.txt first.
5. Never NICE. United States first, then Canada.

Reply in at most 60 words: specialties planned, total decisions planned, and the biggest hole you found. Don't paste plans.
