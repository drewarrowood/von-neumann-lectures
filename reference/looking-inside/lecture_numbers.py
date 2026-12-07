"""Every computed number in the von Neumann 'looking inside' lectures that is not read directly from a results file.
Inputs read (read-only): Q4 and Q5 results under /workspace/fidelity-experiments/results, independence.json
under /workspace/looking-inside-lectures/analysis, the 100-item benchmark in /workspace/russell-essays/reference/fidelity.
Runs no model and no experiment."""
import json, math, itertools, hashlib, sys
from fractions import Fraction as Fr
from collections import defaultdict
out = {}
# ---- Lecture I: the majority organ, 1956 sec. 8.2 / 8.3.1
def f(e, eta): return e + (1 - 2*e) * (3*eta**2 - 2*eta**3)
def eta0(e): return 0.5 * (1 - math.sqrt((1 - 6*e) / (1 - 2*e)))
seq = [Fr(1, 3)]
for _ in range(5): seq.append(seq[-1]**2 * 3 - 2 * seq[-1]**3)
out["perfect_voter_iterates_from_1_3"] = [str(s) for s in seq[:3]] + [round(float(s), 6) for s in seq]
out["eta0"] = {str(e): round(eta0(e), 5) for e in [0.005, 0.01, 0.05, 0.1, 0.15]}
out["f_e_at_1_3"] = {str(e): round(f(e, 1/3), 4) for e in [0, 0.005, 0.05, 0.1, 1/6, 0.2]}
# at e=1/6 iterate from 1/3
x = 1/3; it = []
for _ in range(6): x = f(1/6, x); it.append(round(x, 4))
out["iterates_e_1_6_from_1_3"] = it
x = 1/3; it = []
for _ in range(6): x = f(0.05, x); it.append(round(x, 4))
out["iterates_e_0.05_from_1_3"] = it
out["general_bound_e0_eta_1_3"] = "3*eta = 1 (vacuous)"
# ---- Lecture II: Q5
rows = [json.loads(l) for l in open("/workspace/fidelity-experiments/results/Q5/q5.jsonl")]
by = defaultdict(dict)
for r in rows: by[(r["kind"], r["v"], r["temp"])][r["id"]] = int(r["verdict"] != r["key"])
ids = sorted(by[("orig", 0, 0.0)])
def theta(a, b, c): return a*b + a*c + b*c - 2*a*b*c
def phi(a, b):
    n = len(a); n11 = sum(x & y for x, y in zip(a, b)); s1, s2 = sum(a), sum(b)
    return (n*n11 - s1*s2) / math.sqrt(s1*(n-s1)*s2*(n-s2))
q5 = {}
for kind in ["lean", "eng"]:
    E = [[by[(kind, v, 0.0)][i] for i in ids] for v in (1, 2, 3)]
    ps = [Fr(sum(e), 24) for e in E]
    maj = [i for j, i in enumerate(ids) if sum(e[j] for e in E) >= 2]
    unan = sum(1 for j in range(24) if len({e[j] for e in E}) == 1)
    q5[kind] = dict(errors=[sum(e) for e in E], phis=[round(phi(a, b), 3) for a, b in itertools.combinations(E, 2)],
                    majority_errors=len(maj), majority_wrong_ids=maj, unanimous=unan,
                    independent_majority_at_own_rates=str(theta(*ps)), independent_majority_float=round(float(theta(*ps)), 4),
                    independent_majority_items=round(24*float(theta(*ps)), 2),
                    k_wrong_histogram=[sum(1 for j in range(24) if sum(e[j] for e in E) == k) for k in range(4)])
orig = [by[("orig", 0, 0.0)][i] for i in ids]
q5["orig_wrong_ids"] = [i for i, w in zip(ids, orig) if w]
q5["seven_27"] = [str(theta(Fr(1,3),Fr(1,3),Fr(1,3))), round(24*7/27, 2)]
# exchangeable (beta-binomial) model: P(>=2 of 3 wrong) given mean p and intraclass rho
def bb_major(p, rho):
    if rho < 1e-12: return 3*p*p*(1-p) + p**3
    s = 1/rho - 1; a, b = p*s, (1-p)*s
    def pk(k):
        num = 1.0
        for i in range(k): num *= a + i
        for j in range(3 - k): num *= b + j
        return math.comb(3, k) * num / (s * (s + 1) * (s + 2))
    return pk(2) + pk(3)
q5["beta_binomial_majority_p1_3"] = {str(r): round(bb_major(1/3, r), 4) for r in [0, 0.2, 0.4, 0.61, 0.86, 0.99]}
# phi needed so that majority error <= 0.30 at p=1/3
q5["rho_for_majority_0.30"] = [r/100 for r in range(0, 100) if bb_major(1/3, max(r/100, 1e-9)) <= 0.30][-1]
out["Q5"] = q5
# Qwen vs Gemma phi, from Russell's independence.json table [[both wrong, Q wrong G right],[Q right G wrong, both right]]
ind = json.load(open("/workspace/looking-inside-lectures/analysis/independence.json"))
def phi_tab(t):
    (a, b), (c, d) = t
    return (a*d - b*c) / math.sqrt((a+b)*(c+d)*(a+c)*(b+d))
out["phi_qwen_gemma"] = round(phi_tab(ind["qwen_vs_gemma"]["table"]), 3)
out["phi_qwen_keyprobe"] = round(phi_tab(ind["qwen_vs_keyprobe"]["table"]), 3)
out["phi_gemma_keyprobe"] = round(phi_tab(ind["gemma_vs_keyprobe"]["table"]), 3)
# ---- Lecture III: Q4
q4 = json.load(open("/workspace/fidelity-experiments/results/Q4/q4_results.json"))
b = q4["h0_L19"]
tab = b["independence"]["table_rows_judge_wrong_right__cols_probe_right_wrong"]
out["Q4"] = dict(table=tab, judge_acc_when_probe_says_right=f"{tab[1][0]}/{tab[0][0]+tab[1][0]}",
                 judge_acc_when_probe_doubts=f"{tab[1][1]}/{tab[0][1]+tab[1][1]}",
                 auroc=b["auroc"], margin_raw=q4["margin_baseline"]["auroc_raw_abs_margin"], margin_logo=q4["margin_baseline"]["auroc_lopo_logistic"],
                 edge_vs_logo=b["auroc_minus_margin"], edge_vs_raw=round(b["auroc"] - q4["margin_baseline"]["auroc_raw_abs_margin"], 4),
                 bonferroni6_perm=round(min(1, 6*b["p_perm_auroc"]), 3), bonferroni6_fisher=round(min(1, 6*b["independence"]["fisher_p_two_sided"]), 3),
                 sidak6_perm=round(1 - (1 - b["p_perm_auroc"])**6, 3),
                 routing50=b["routing"]["0.5"], margin_routing50=q4["margin_baseline"]["routing"]["0.5"])
# null SD of AUROC (Hanley-McNeil under H0) for the 24-item and a 76-item held-out set
def sd0(n1, n0): return math.sqrt((n1 + n0 + 1) / (12 * n1 * n0))
out["auroc_null_sd"] = {"24 (8 wrong)": round(sd0(8, 16), 4), "76 (25 wrong, assumed)": round(sd0(25, 51), 4)}
out["auroc_one_sided_5pct_threshold"] = {"24": round(0.5 + 1.645*sd0(8, 16), 3), "76": round(0.5 + 1.645*sd0(25, 51), 3)}
# ---- Lecture V: inclusion-exclusion for two probe events on the 24 cached states (Boolean: holds identically)
it = [json.loads(l) for l in open("/workspace/fidelity-experiments/results/Q4/q4_items.jsonl")]
A = [r["p_h0_L19"] > .5 for r in it]; B = [r["p_h0_L27"] > .5 for r in it]
pa, pb = sum(A), sum(B); pab = sum(a and b_ for a, b_ in zip(A, B)); paob = sum(a or b_ for a, b_ in zip(A, B))
out["incl_excl_probes_counts"] = dict(A=pa, B=pb, AandB=pab, AorB=paob, holds=(pa + pb == pab + paob))
# spin-1/2: a = x+, b = z+, state z+
out["spin_example_state_z+"] = dict(p_a=0.5, p_b=1.0, p_a_and_b=0.0, p_a_or_b=1.0, lhs=1.5, rhs=1.0)
# ---- Lecture VI: the audit game, judge accuracy conditional on probe verdict, from the Q4 table
jC = Fr(tab[1][0], tab[0][0] + tab[1][0]); jD = Fr(tab[1][1], tab[0][1] + tab[1][1])
x = (1 - jC) / (2 - jC - jD); y = (1 - jD) / (2 - jC - jD); v = x + (1 - x) * jC
out["audit_game"] = dict(jC=str(jC), jD=str(jD), auditor_P_audit_confident=str(x), forger_P_flaw_in_confident=str(y), value=str(v), value_float=round(float(v), 4),
                         pure_maxmin=str(max(min(1, jD), min(jC, 1))), pure_minmax=str(min(max(1, jC), max(jD, 1))),
                         check=str(x*jD + (1 - x)))
# ---- held-out set: the 76 benchmark items not in the original 24
sys.path.insert(0, "/workspace/russell-essays/reference/fidelity")
import items as I
ids24 = [json.loads(l)["id"] for l in open("/workspace/russell-essays/reference/fidelity/runs-24/qwen3-4b__plain.jsonl")]
new = [i for i in I.ITEMS if i["id"] not in ids24]
blob = json.dumps([{k: i[k] for k in ("id", "key", "informal", "lean")} for i in sorted(new, key=lambda z: z["id"])], ensure_ascii=False, sort_keys=True)
out["heldout"] = dict(n=len(new), unfaithful=sum(i["key"] == "UNFAITHFUL" for i in new), sha256=hashlib.sha256(blob.encode()).hexdigest())
with open("heldout-76-ids.txt", "w") as fh:
    fh.write("# 76 held-out items (benchmark items not among the original 24), sorted by id; sha256 of id/key/informal/lean JSON = " + out["heldout"]["sha256"] + "\n")
    for i in sorted(new, key=lambda z: z["id"]): fh.write(f"{i['id']}\t{i['key']}\t{i['category']}\n")
json.dump(out, open("lecture_numbers.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(out, indent=1, ensure_ascii=False))
