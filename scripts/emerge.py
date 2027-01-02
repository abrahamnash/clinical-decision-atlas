"""Do the ten scaffolds emerge by themselves? Needs numpy, scipy and scikit-learn. Prints only, changes nothing.

1. Groups the 17 kinds of choice by how they behave: type of decision, AI task, stage of care and oversight.
2. Groups every decision by wording alone. Words tied to a few specialties are removed first, so that groups
   form on the shape of the choice and not on the disease. Steadiness is the agreement between groupings made
   from different random halves (1 is perfect, 0 is chance).
"""
import collections, csv, json, pathlib, re
import numpy as np
from scipy.cluster.hierarchy import fcluster, linkage
from sklearn.cluster import KMeans
from sklearn.decomposition import TruncatedSVD
from sklearn.feature_extraction.text import CountVectorizer, TfidfTransformer
from sklearn.metrics import adjusted_rand_score
from sklearn.preprocessing import normalize
ROOT = pathlib.Path(__file__).resolve().parent.parent
D = json.load(open(ROOT/"data/decision_points.json", encoding="utf-8")); T = {r["id"]: r for r in csv.DictReader(open(ROOT/"data/scaffolds.csv", encoding="utf-8"))}

kinds = collections.defaultdict(list)
for d in D:
    if T[d["id"]]["choice"]: kinds[T[d["id"]]["choice"]].append(d)
K = sorted(kinds); levels = {f: sorted({str(d[f]) for d in D}) for f in ("kind", "ai_task", "stage", "oversight")}
def profile(rows):
    out = []
    for f, v in levels.items():
        c = collections.Counter(str(r[f]) for r in rows); out += [np.sqrt(c[x]/len(rows)) for x in v]
    return out
tree = linkage(np.array([profile(kinds[k]) for k in K]), "average", metric="cosine")
g = fcluster(tree, 10, "maxclust"); print("1. Ten groups of the 17 kinds:")
for c in sorted(set(g)): print("   ", ", ".join(K[i] for i in np.where(g == c)[0]))

tok = lambda t: re.findall(r"[a-z]+", t.lower()); spread = collections.defaultdict(collections.Counter); ns = len({d["specialty"] for d in D})
for d in D:
    for w in set(tok(d["question"]+" "+" / ".join(d["options"]))): spread[w][d["specialty"]] += 1
keep = set()
for w, c in spread.items():
    n = sum(c.values()); p = np.array(list(c.values()))/n
    if n >= 40 and len(c) >= 25 and -(p*np.log(p)).sum()/np.log(ns) > .8: keep.add(w)
def words(d):
    a = [w if w in keep else "X" for w in tok(d["question"])]
    return " ".join(["q_"+w for w in a if w != "X"]+["first_"+a[0], "first_"+"_".join(a[:2])]+[f"two_{x}_{y}" for x, y in zip(a, a[1:]) if "X" not in (x, y)]+["o_"+w for w in tok(" / ".join(d["options"])) if w in keep])
Z = TfidfTransformer(sublinear_tf=True).fit_transform(CountVectorizer(token_pattern=r"\S+", min_df=25, binary=True).fit_transform(words(d) for d in D))
Z = normalize(TruncatedSVD(60, random_state=0).fit_transform(Z)); rng = np.random.default_rng(0); print("2. Groups by wording alone, steadiness:")
for k in range(5, 17):
    L = [KMeans(k, n_init=4, random_state=s).fit(Z[rng.choice(len(Z), len(Z)//2, replace=False)]).predict(Z) for s in range(5)]
    print(f"    {k:2d}  {np.mean([adjusted_rand_score(L[i], L[j]) for i in range(5) for j in range(i)]):.2f}")
