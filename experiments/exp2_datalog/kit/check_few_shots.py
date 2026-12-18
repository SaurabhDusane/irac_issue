"""Check illustrative Boolean equivalence; no real legal rule induction."""
from pathlib import Path
import itertools,json,argparse,subprocess,sys
HERE=Path(__file__).resolve().parent
def AND(*xs):return False if False in xs else None if None in xs else True
def OR(*xs):return True if True in xs else None if None in xs else False
def NOT(x):return None if x is None else not x
def check(swipl=None):
    simple=0
    for s,p,d,r in itertools.product([True,False,None],repeat=4):
        a=AND(s,p,OR(d,r));b=OR(AND(s,p,d),AND(s,p,r))
        assert a==b;simple+=1
    correlated=0
    for s,p,d,w,r,v in itertools.product([True,False,None],repeat=6):
        a=AND(s,p,OR(AND(d,w),AND(r,v)))
        cnf=AND(s,p,OR(d,r),OR(d,v),OR(w,r),OR(w,v))
        assert a==cnf;correlated+=1
    correct=AND(True,True,OR(AND(True,False),AND(False,True)))
    wrong=AND(True,True,OR(True,False),OR(False,True))
    assert correct is False and wrong is True
    assert AND(True,True,NOT(False)) is True
    assert AND(True,True,NOT(None)) is None
    assert AND(True,True,NOT(True)) is False
    result={'independent_alternatives_valuations_checked':simple,
            'correlated_routes_valuations_checked':correlated,
            'unsafe_cross_pair_factorization_rejected':True,
            'explicit_negative_and_unknown_distinguished':True,
            'global_minimum_proved':False,'real_IRAC_induction_run':False}
    if swipl:
        cmd=[swipl,'-q','-s',str(HERE/'handcrafted_few_shots.pl'),'-g','main','-t','halt']
        q=subprocess.run(cmd,capture_output=True,text=True,encoding='utf-8',timeout=30)
        assert q.returncode==0 and q.stdout.strip()=='all_expected_matching_pairs_passed',(q.stdout,q.stderr)
        result.update(prolog_expected_membership_pairs_checked=9,prolog_passed=True)
        (HERE/'prolog_execution.log').write_bytes(('COMMAND: '+subprocess.list2cmdline(cmd)+'\nEXIT: '+str(q.returncode)+'\n'+q.stdout+q.stderr).encode('utf-8'))
    (HERE/'few_shot_validation.json').write_bytes((json.dumps(result,indent=2)+'\n').encode('utf-8'))
    print(json.dumps(result,indent=2))
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--swipl');check(ap.parse_args().swipl)
