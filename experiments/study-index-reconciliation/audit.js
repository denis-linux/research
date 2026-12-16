// Node.js >= 16; deterministic synthetic fixtures, no network or GitHub writes.
const fs = require("node:fs");
const path = require("node:path");
const fixtures = JSON.parse(fs.readFileSync(path.join(__dirname, "fixtures.json"), "utf8"));
function audit(x){
  return {missingIndex:x.actualDirs.filter(id=>!x.indexIds.includes(id)),
    orphanIndex:x.indexIds.filter(id=>!x.actualDirs.includes(id)),
    wrongPayload:Object.keys(x.expectedPayload).filter(k=>!(k in x.readback)||x.readback[k]!==x.expectedPayload[k]),
    staleHead:x.expectedHead!==x.currentHead};
}
const rows=fixtures.map(x=>{
  const o=audit(x); const detected=o.missingIndex.length+o.orphanIndex.length+o.wrongPayload.length+(o.staleHead?1:0)>0;
  const naive=Object.keys(x.expectedPayload).some(k=>!(k in x.readback));
  return {id:x.id,detected,naive_detected:naive,write_needed:detected,pass:detected===x.fault};
});
if(rows.some(x=>!x.pass))process.exitCode=1;
console.log(JSON.stringify(rows,null,2));
