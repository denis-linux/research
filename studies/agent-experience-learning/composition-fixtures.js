function runFixtures(){
  const states=[[0,0],[0,1],[1,0],[1,1]];
  function risk(features){
    const groups={};
    for(const s of states){
      const k=features.map(i=>s[i]).join(",");
      const y=s[0]^s[1];
      (groups[k]??=[0,0])[y]++;
    }
    return Object.values(groups).reduce((a,c)=>a+Math.min(...c),0)/states.length;
  }
  const queryCost=.1;
  const query=[[],[0],[1],[0,1]].map(f=>({features:f,error:risk(f),cost:queryCost*f.length,netValue:Number((risk([])-risk(f)-queryCost*f.length).toFixed(3))}));
  // Artificial cohort. A and B alone each partition into groups of 2; join uniquely identifies a row.
  const cohort=states.map((s,i)=>({syntheticId:i,A:s[0],B:s[1]}));
  function minGroup(fields){const g={};for(const r of cohort){const k=fields.map(f=>r[f]).join(",");g[k]=(g[k]||0)+1}return Math.min(...Object.values(g))}
  const privacy={releaseA:minGroup(["A"]),releaseB:minGroup(["B"]),jointRelease:minGroup(["A","B"]),assumedLinkage:"same synthetic subjects with a usable join; not a claim about a real dataset"};
  // Two revisions, each invalid jointly; mixed reads can falsely report success.
  const revisions=[{revision:"r0",payloadOK:true,indexOK:false},{revision:"r1",payloadOK:false,indexOK:true}];
  const snapshot={mixedReadPass:revisions[0].payloadOK&&revisions[1].indexOK,validRevisions:revisions.filter(r=>r.payloadOK&&r.indexOK).length,pinnedReadPass:revisions.some(r=>r.payloadOK&&r.indexOK)};
  // Necessary privacy control vs change of observation: new constraint does not create independent evidence.
  const auditCases=[{newEvidence:false,newRequirement:false,expected:"no-change"},{newEvidence:false,newRequirement:true,expected:"recheck-contract"},{newEvidence:true,newRequirement:false,expected:"reextract-delta"},{newEvidence:true,newRequirement:true,expected:"reextract-and-recheck"}];
  const classify=(e,r)=>e?(r?"reextract-and-recheck":"reextract-delta"):(r?"recheck-contract":"no-change");
  const audit=auditCases.map(x=>({...x,actual:classify(x.newEvidence,x.newRequirement)}));
  const checks={complementarity:query[1].netValue<0&&query[2].netValue<0&&query[3].netValue>0,privacyComposition:privacy.releaseA===2&&privacy.releaseB===2&&privacy.jointRelease===1,snapshot: snapshot.mixedReadPass&&snapshot.validRevisions===0&&!snapshot.pinnedReadPass,auditClassification:audit.every(r=>r.expected===r.actual)};
  return {scope:"Synthetic exact enumeration and logic fixtures; no model, human, real privacy or production benchmark.",query,privacy,snapshot,audit,checks};
}

const result = runFixtures();
console.log(JSON.stringify(result, null, 2));
if (!Object.values(result.checks).every(Boolean)) throw new Error('fixture assertion failed');
