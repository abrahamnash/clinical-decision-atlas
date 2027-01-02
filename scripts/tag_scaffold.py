"""Suggest a scaffold for every decision that has none yet, and add it to data/scaffolds.csv.

The wording rules below agreed with a hand reading of 150 random decisions 85% of the time. Correct a row in
data/scaffolds.csv and set tagged_by to clinician: this script never changes a row that is already there.
"""
import csv, json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
def rule(r):
    """strong wording rules; None when unsure"""
    st,k,q,opt,t=str(r['stage']),r['kind'],r['question'],r['options'].lower(),r['ai_task']; l=q.lower(); w=l.split(); a=w[0]; has=lambda p:re.search(p,l)
    if has(r'^(who (acts|chases|follows|checks|makes sure|calls)|call back)\b|\b(not been followed|still pending|lost to follow-up|never came back)\b'): return 'loop'
    if k=='goal' or has(r'\b(consent|refus|capacity|wishes|goals of care|do not resuscitate|advance (care|directive)|comfort care)\b'): return 'agree'
    if k=='advice' or a in('tell','teach','explain','counsel','discuss','talk','advise'): return 'agree'
    if k=='legal': return 'qualify'
    if t=='optimise' and re.search(r'dose|rate|setting|raise|lower',l): return 'dose'
    if has(r'^(raise|lower|adjust|titrate|increase|how much)\b') or has(r'^(reduce|cut|set) .*\b(dose|rate|drug|insulin|pressure|ventilator|pacemaker|target)') or has(r'^which (starting |next )?(dose|rate|setting|pressure|volume)') or has(r'\b(dose|infusion rate|ventilator setting)s?\b.*\?') and a in('which','change','how'): return 'dose'
    if has(r'\b(risk|chance|likely|likelihood|probability)\b.*\b(high enough|enough|will|within|over the next)\b') or t=='predict' and k=='eval' or has(r'^how likely|^predict'): return 'risk'
    if has(r'^(who|which (patients?|person|referrals?|calls?|messages?|scans?|cases?|requests?|results?))\b'): return 'queue'
    if has(r'^(biopsy|scope|sample|swab|x-ray|image|screen)\b') or has(r'^which .*\b(test|tests|scan|imaging|biopsy|x-ray|ultrasound)s?\b') and k in('info','eval','proc'): return 'test'
    if has(r'\b(rely on|before (treating|deciding|operating))\b') and k in('info','eval'): return 'test'
    if has(r'^(release|clear .* from|try stopping|remove .*restraint|bring back|move to oral|switch .* to oral|step down)\b') or has(r'\bor (keep|leave) (it|them|him|her|going|in|on)\b|same day|weeks apart|\bnow,? or\b|\bor (hold|hold off|delay|keep watching|watch)\b.*\?$') and has(r'\b(now|today|yet|early|already|straight away|tonight|longer)\b'): return 'clock'
    if has(r'\b(risky enough|likely enough|survive)\b'): return 'risk'
    if has(r'\bstress dose|extra steroid|build up|pulse width|how many\b'): return 'dose'
    if has(r'^(diagnose|call (this|a|an)\b(?!.*team)|count this|label|read)\b'): return 'sense'
    if has(r'^(which (planned|booked|tests keep)|share|ration|allocate|cancel)\b'): return 'queue'
    if has(r'^(hold|avoid|skip|withhold|allow|permit|proceed)\b'): return 'gate' if k!='drug' else 'stop'
    if has(r'^(stop|pause|hold|end|withdraw|wean|taper|deprescribe|continue|take out|remove .*(catheter|line|tube|drain))\b'): return 'stop'
    if has(r'^(start|begin|restart|resume)\b'): return 'start'
    if has(r'^(when|how often|how soon|how long|repeat|recheck|retest|rescan)\b') or has(r'\bor wait\b|\bnow or later\b|, or later|\bbefore, during or after\b|\bto the first birthday'): return 'clock'
    if has(r'^(call|escalate|alert|activate|page)\b'): return 'escalate'
    if has(r'\b(first, or|come first|goes first|before or after)\b'): return 'order'
    if k=='defer': return 'start'
    if has(r'^(safe|clear)\b') or has(r'\b(safe to|safely)\b'): return 'gate'
    if has(r'\b(qualif|eligib|meet the (rules|criteria)|candidate for|insurer|report)'): return 'qualify'
    if k=='info': return 'test'
    if k in('eval','prob'): return 'fork' if has(r'^(give|operate|what next|which (treatment|drug|step|plan))') else 'sense'
    if k=='contact': return 'escalate' if has(r'\b(urgent|call|rapid)\b') and has(r'^call') else 'place'
    if has(r'^(screen|test|scan|order|send .*(test|sample|culture))\b'): return 'test'
    if k in('drug','proc'): return 'fork'
    return None
if __name__ == "__main__":
    to = {r["choice"]: r["scaffold"] for r in csv.DictReader(open(ROOT/"data/choices.csv", encoding="utf-8"))}
    path = ROOT/"data/scaffolds.csv"; have = {r["id"]: r for r in csv.DictReader(open(path, encoding="utf-8"))}
    import sys; sys.path.insert(0, str(pathlib.Path(__file__).parent)); from build import load
    rows, _ = load(); n = 0
    for r in rows:
        if r["id"] not in have: n += 1; have[r["id"]] = dict(id=r["id"], scaffold=to.get(rule({**r, "options": " / ".join(r["options"])}), "choose"), choice="", tagged_by="computer")
    live = {r["id"] for r in rows}
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, ["id", "scaffold", "choice", "tagged_by"], lineterminator="\n"); w.writeheader(); w.writerows(have[i] for i in sorted(have) if i in live)
    print(n, "decisions tagged")
