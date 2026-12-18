"""One table per run: stage outcomes, per-community coverage/rules, held-out scores.
usage: python scale_report.py <out_dir>   (writes <out_dir>/SCALE_REPORT.md and prints it)"""
import json, os, sys


def j(out, n):
    p = os.path.join(out, n)
    return json.load(open(p)) if os.path.exists(p) else None


def main(out):
    L = []
    s1 = j(out, "summary.json") or {}
    L += [f"# Boolean-pattern Datalog run: {os.path.basename(os.path.abspath(out))}", "",
          f"model {s1.get('model')}; communities {s1.get('communities')}; records {s1.get('records')}; "
          f"P1 families {s1.get('p1_families')} (recurring+verified {s1.get('recurring_ready')}); "
          f"compiled patterns {s1.get('compiled_patterns')}; registry {s1.get('registry_predicates')} predicates; "
          f"Prolog vs checker agreement {s1.get('prolog_vs_checker_agreement')}", ""]
    fx = j(out, "fix_summary.json")
    if fx:
        L += [f"iteration 2 patterns {fx['patterns']}; repaired specs {len(fx['repaired_patterns'])}", ""]
    rows = {}
    ind = j(out, "induce_summary_neg.json") or j(out, "induce_summary.json")
    if ind:
        L += ["| library | view | coverage | member recall | precision vs members | rules / clauses / literals |", "|---|---|---|---|---|---|"]
        for lib in ("SYNONYMS_ONLY", "INDUCED"):
            for v, x in ind[lib].items():
                m = x["minimal_library"]
                L.append(f"| {'certified' if lib == 'SYNONYMS_ONLY' else 'induced'} | {v} | {x['record_coverage']:.1%} | "
                         f"{x['member_pair_recall']:.1%} | {x['precision_vs_members']:.1%} | {m['rules']} / {m['clauses']} / {m['literals']} |")
                for r in x["per_community"]:
                    rows.setdefault(r["community"], {"records": r["records"]})[f"{lib[:3]}_{v[:4]}"] = (r["coverage"], r["minimal_rules"])
        L += ["", f"leave-one-case-out (induced): {ind['leave_one_case_out']}", ""]
        L += ["| community | records | certified cov (rules) | induced realistic cov (rules) | induced full cov (rules) |", "|---|---|---|---|---|"]
        for c in sorted(rows, key=int):
            r = rows[c]; f = lambda k: f"{r[k][0]:.0%} ({r[k][1]})" if k in r else "-"
            L.append(f"| {c} | {r['records']} | {f('SYN_REAL')} | {f('IND_REAL')} | {f('IND_FULL')} |")
        L.append("")
    ho = j(out, "heldout/heldout_summary_neg.json") or j(out, "heldout/heldout_summary.json")
    vt = j(out, "heldout/val_targeted_summary_strict.json")
    if ho:
        L += [f"held-out: {ho['routed_val_issues']} val issues ({ho['val_cases']} cases), judge {ho['judge_model']}, "
              f"judge vs Prompt-1 membership {ho['judge_calibration_on_train']}", "",
              "| library | val view | precision | recall | F1 |", "|---|---|---|---|---|"]
        for lib in ("certified", "induced"):
            x = ho["VAL"][lib]; L.append(f"| {lib} | realistic | {x['precision']:.1%} | {x['recall']:.1%} | {x['f1']:.2f} |")
        if vt:
            for k, x in vt.items():
                if isinstance(x, dict) and "FULL_RECORD" in k:
                    L.append(f"| {k.split('/')[0]} | targeted + guard | {x['precision']:.1%} | {x['recall']:.1%} | {x['f1']:.2f} |")
    txt = "\n".join(L) + "\n"
    open(os.path.join(out, "SCALE_REPORT.md"), "w").write(txt)
    print(txt)


if __name__ == "__main__":
    main(sys.argv[1])
