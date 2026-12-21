import argparse, json, math, random, sqlite3
MODELS = {
    "physics": lambda x,u: x+u,
    "algorithm": lambda x,u: x/(1+u),
    "ecology_toy": lambda x,u: x+u*x*(1-x),
    "learning_toy": lambda x,u: x+u*(1-x),
    "social_toy": lambda x,u: x+u*(0.5-x),
    "biology_toy": lambda x,u: x*math.exp(-u),
}
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--steps",type=int,default=1000)
    p.add_argument("--db",default="experience.sqlite")
    a=p.parse_args()
    if not 1<=a.steps<=1000000: p.error("steps must be 1..1000000")
    db=sqlite3.connect(a.db)
    db.execute("CREATE TABLE IF NOT EXISTS experience (id INTEGER PRIMARY KEY, record TEXT NOT NULL)")
    for _ in range(a.steps):
        with db:
            db.execute("BEGIN IMMEDIATE")
            i=db.execute("SELECT COALESCE(MAX(id),0)+1 FROM experience").fetchone()[0]
            r=random.Random(i)
            name=list(MODELS)[(i-1)%len(MODELS)]
            f=MODELS[name]
            parent=db.execute("SELECT id,record FROM experience WHERE id=?",(i-len(MODELS),)).fetchone()
            x=json.loads(parent[1])["effect"] if parent else r.random()
            u=r.uniform(0,0.2)
            control=f(x,0)
            effect=f(x,u)
            delta=effect-control
            # Exact model-level hypothesis: intervention increases output.
            verdict=1 if delta>1e-12 else -1 if delta< -1e-12 else 0
            rec=dict(id=i,parent=parent[0] if parent else None,model=name,seed=i,
                level="E2",source="handwritten illustrative model v1",
                state=x,intervention=u,control=control,effect=effect,
                hypothesis="positive effect",delta=delta,verdict=verdict,
                backward_candidate={"state":x,"intervention":u},
                limitation="known simulated mechanism; no real-world inference")
            db.execute("INSERT INTO experience VALUES (?,?)",(i,json.dumps(rec)))
        if i%100==0: print(i,name,round(delta,6),flush=True)
    print("Total records:",db.execute("SELECT COUNT(*) FROM experience").fetchone()[0])
if __name__=="__main__": main()
