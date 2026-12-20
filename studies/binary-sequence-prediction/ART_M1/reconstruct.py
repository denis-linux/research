#!/usr/bin/env python3
"""ART/M1 — bidirectional binary gap reconstruction; no imputed-bit feedback."""
import argparse, json, random
RULES = [([1,10,46,57],65024),([22,53,88,119],32768),([42,65,96,127],61440),([2,22,88,119],49152),([53,56,84,115],61440),([6,9,10,106],61440),([17,22,114,119],64512),([68,87,92,97],64512),([19,52,85,116],57344),([77,108,117,118],65408),([4,27,52,83],65280),([31,48,79,85],65024),([1,33,52,98],63488),([2,15,46,77],61440),([13,44,76,101],49152)]

def votes(seq, i):
    out = []
    for direction in (-1, 1):
        for lags, table in RULES:
            j = [i + direction*l for l in lags]
            if not all(0 <= k < len(seq) and seq[k] in '01' for k in j):
                continue
            k = 0
            for pos in j:
                k = (k << 1) | int(seq[pos])
            out.append((table >> k) & 1)
    return out

def predict(seq, i):
    v = votes(seq,i)
    if len(v)<10: return '?'
    yes=sum(v)
    if yes*3>=len(v)*2: return '1'
    if (len(v)-yes)*3>=len(v)*2: return '0'
    return '?'

def reconstruct(seq):
    if any(c not in '01?' for c in seq): raise ValueError('Use only 0,1,?')
    return ''.join(predict(seq,i) if c=='?' else c for i,c in enumerate(seq))

def benchmark():
    report={'seed':20261221,'length_per_case':5000,'mask_probability':0.15,'boundary_exclusion':128,'min_votes':10,'threshold':'2/3','cases':{}}
    for j,name in enumerate(['iid_fair','period_001','markov_p_stay_0.9']):
        rng=random.Random(20261221+j)
        if j==0: original=''.join(str(rng.randrange(2)) for _ in range(5000))
        elif j==1: original=('001'*1667)[:5000]
        else:
            bits=[rng.randrange(2)]
            for _ in range(4999): bits.append(bits[-1] if rng.random()<.9 else 1-bits[-1])
            original=''.join(map(str,bits))
        mask=[i for i in range(128,4872) if rng.random()<.15]
        masked=list(original)
        for i in mask: masked[i]='?'
        masked=''.join(masked); pred=reconstruct(masked)
        answered=[i for i in mask if pred[i]!='?']
        def metric(indices, fn):
            n=len(indices); c=sum(fn(i)==original[i] for i in indices)
            return {'correct':c,'answered':n,'accuracy':c/n if n else None,'coverage':n/len(mask)}
        majority=max('01',key=masked.count)
        def nearest(i):
            for delta in range(1,len(masked)):
                for k in (i-delta,i+delta):
                    if 0<=k<len(masked) and masked[k]!='?': return masked[k]
            return '?'
        report['cases'][name]={'hidden':len(mask),'ART_M1':metric(answered,lambda i:pred[i]),'majority_same_mask':metric(answered,lambda i:majority),'nearest_same_mask':metric(answered,nearest),'nearest_all':metric(mask,nearest)}
    return report

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('sequence',nargs='?');p.add_argument('--benchmark',action='store_true');p.add_argument('--self-test',action='store_true');a=p.parse_args()
    if a.self_test:
        assert reconstruct('0?1')=='0?1'
        assert reconstruct('1'*128+'?'+'1'*128)=='1'*257
        assert reconstruct('0'*128+'?'+'0'*128)=='0'*257
        assert reconstruct('?'*300)=='?'*300
        print('self-test OK')
    elif a.benchmark: print(json.dumps(benchmark(),indent=2))
    elif a.sequence is not None: print(reconstruct(''.join(a.sequence.split())))
    else: p.print_help()
