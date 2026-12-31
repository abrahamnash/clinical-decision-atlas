# Brief: find the same decision listed twice

Each line of your file is: number, TAB, decision A, TAB, decision B. Each decision is: specialty | problem | question | options. Give one verdict per line:
- SAME: a clinician would say these are one decision: same patient situation, same choice. Different wording, a slightly different option list or a different specialty doesn't matter.
- LINK: different decisions, but about the same condition, so a reader of one would want to see the other.
- NO: neither.
Different timing (start versus stop), different population (child versus adult, pregnant or not) or different severity that changes the options makes it LINK, not SAME. When unsure between SAME and LINK, choose LINK, because SAME removes a row.

For SAME, choose the owner: A or B, the specialty that usually makes the decision. If both sit in the same specialty, choose the better written one.

Work from your own medical knowledge. No web, no other agents. Judge every line yourself; don't decide by a script or a similarity score. Write only your output file, one line per pair:
number|SAME, LINK or NO|A or B (only for SAME)|for LINK only: why they are linked, at most 5 words, such as "same disease" or "may be the cause"

Check with a short script that every number is there once. Reply in under 60 words with the three counts and any pattern worth knowing.
