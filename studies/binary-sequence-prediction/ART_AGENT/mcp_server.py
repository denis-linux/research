"""Optional FastMCP local stdio adapter. Requires fastmcp, not needed by agent.py."""
import os
from fastmcp import FastMCP
from agent import connect, catalog, check, audit
mcp=FastMCP('ART/AGENT')
DB=os.getenv('ART_MEMORY_DB','art_memory.sqlite')
@mcp.tool
def list_series() -> list:
    """List registered binary series and their definitions."""
    with connect(DB) as db:return catalog(db)
@mcp.tool
def art_time(series: str, mode: str, target: int | None=None) -> dict:
    """Lookup registered fact or experimental ART/TIME estimate. Target is 1-based; future uses null."""
    with connect(DB) as db:return check(db,series,mode,target)
@mcp.tool
def audit_series(series: str) -> dict:
    """Retrospective comparison of fixed ART/2 with rolling majority."""
    with connect(DB) as db:return audit(db,series)
if __name__=='__main__':mcp.run()
