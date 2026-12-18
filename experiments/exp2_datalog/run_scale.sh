#!/bin/bash
# Full Boolean-pattern Datalog pipeline on a set of communities (resumable: every stage caches its LLM calls).
# usage: bash run_scale.sh <out_dir> <comma-separated communities> [model]
set -e
OUT=$1; COMMS=$2; M=${3:-aws/claude5_5_sonnet}
PY=${PY:-/home/user/venv/bin/python}
cd "$(dirname "$0")"
s() { echo "== $(date +%H:%M) $*"; }
s "1 Prompts 1-3 (P1, P2, Pass A/B, Prolog, MILP)";  $PY pipeline.py --out $OUT --comms $COMMS
$PY -c "import json;r=json.load(open('$OUT/records.json'));open('$OUT/docs.txt','w').write('\n'.join(sorted({v['doc'] for v in r.values()}))+'\n')"
s "  fetch judgments";                    $PY ../exp3_contrast/fetch_judgments.py --docs $OUT/docs.txt | tail -1
s "2 certify minimal rules";            $PY addons.py $OUT minimize | tail -3
s "3 ground facts on judgments";        $PY addons.py $OUT judgment $M | tail -3
s "4 targeted fact pass";               $PY addons.py $OUT targeted $M | tail -3
s "5 residual mining iteration 2";      $PY residual.py $OUT $M | tail -3
s "6 repair failed specs + match views"; $PY fix_failures.py $OUT $M | tail -3
s "7 synonym merge + rule induction";   $PY induce.py $OUT $M | grep -E "synonyms_merged|literals|leave" || true
s "8 near-domain negatives";            $PY negatives.py $OUT $M | tail -2
s "9 induction with negatives";         NEG_SUFFIX=_neg $PY induce.py $OUT $M | grep -E "negatives|literals|leave" || true
s "10 held-out validation (route 0.90)"; NEG_SUFFIX=_neg $PY heldout.py $OUT $M ${JUDGE:-gcp-deepmind/geminipro3_1} | grep -E "routed|^VAL|calibration" -A0 || true
s "11 guarded targeted pass on val";    STRICT=1 $PY val_targeted.py $OUT $OUT/heldout $M | grep -E "added|FULL_RECORD|REALISTIC" || true
s "12 report";                         $PY scale_report.py $OUT || true
s DONE
