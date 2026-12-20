#!/usr/bin/env python3
import csv,json,sys
RULES = [[[1, 10, 46, 57], 65024], [[22, 53, 88, 119], 32768], [[42, 65, 96, 127], 61440], [[2, 22, 88, 119], 49152], [[53, 56, 84, 115], 61440], [[6, 9, 10, 106], 61440], [[17, 22, 114, 119], 64512], [[68, 87, 92, 97], 64512], [[19, 52, 85, 116], 57344], [[77, 108, 117, 118], 65408], [[4, 27, 52, 83], 65280], [[31, 48, 79, 85], 65024], [[1, 33, 52, 98], 63488], [[2, 15, 46, 77], 61440], [[13, 44, 76, 101], 49152]]
def rule(r,h):
    ls,t=r
    k=0
    for l in ls:k=(k<<1)|h[-l]
    return (t>>k)&1
def predict(h):
    if len(h)<128:return None
    v=sum(rule(r,h) for r in RULES)
    return 1 if v>=10 else 0 if v<=5 else None
def inverse(p):return None if p is None else 1-p
def replay(path):
    with open(path,encoding='utf-8-sig',newline='') as f:g=sorted(csv.DictReader(f),key=lambda r:(r['date'],r['team1'],r['team2']))
    x=[int(r['team1_won']) for r in g]
    if any(v not in (0,1) for v in x):raise ValueError('Nonbinary data')
    def boundary(f):
        k=int(len(g)*f)
        while k<len(g) and k>0 and g[k]['date']==g[k-1]['date']:k+=1
        return k
    a,b=boundary(.5),boundary(.75)
    out={};start=0
    for i,y in enumerate(x):
        if i==0 or g[i]['date']!=g[i-1]['date']:start=i
        if i<a or start<128:continue
        h=x[start-128:start];p=rule(RULES[0],h);z=predict(h);q=int(sum(rule(r,h) for r in RULES)>=8)
        phase='validation' if i<b else 'test'
        preds={'single':p,'single_inverse':inverse(p),'ensemble':z,'ensemble_inverse':inverse(z),'binary_ensemble':q,'binary_inverse':inverse(q),'always_yes':1}
        for name,v in preds.items():
            s=out.setdefault(phase,{}).setdefault(name,{'correct':0,'n':0,'ones':0,'total':0});s['total']+=1
            if v is not None:s['n']+=1;s['correct']+=int(v==y);s['ones']+=y
    for phase in out.values():
        for s in phase.values():
            s['accuracy']=s['correct']/s['n'] if s['n'] else None;s['coverage']=s['n']/s['total'];s['always_yes_same_mask']=s['ones']/s['n'] if s['n'] else None
    return out
if __name__=='__main__':
    if len(sys.argv)==2 and sys.argv[1]=='--self-test':
        assert predict([0]*128)==0 and predict([1]*128)==1
        assert inverse(None) is None and inverse(0)==1 and inverse(1)==0
        assert predict([]) is None
        print('self-test OK')
    elif len(sys.argv)==2:print(json.dumps(replay(sys.argv[1]),indent=2))
    else:raise SystemExit('Usage: python3 replay.py games.csv or --self-test')
