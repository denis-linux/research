// Synthetic pure-JavaScript audit; intended for fixture reproduction, not GitHub API calls.
function audit(x) {
  return {
    missingIndex: x.actualDirs.filter(id => !x.indexIds.includes(id)),
    orphanIndex: x.indexIds.filter(id => !x.actualDirs.includes(id)),
    wrongPayload: Object.keys(x.expectedPayload).filter(k => !(k in x.readback) || x.readback[k] !== x.expectedPayload[k]),
    staleHead: x.expectedHead !== x.currentHead
  };
}
// Freeze inputs in fixture-results.json; compare to recorded results.
