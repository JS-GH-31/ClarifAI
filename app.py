from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class TroubleshootInput(BaseModel):
    problem: str  # Required field
    system_info: dict = {}  # Optional dict, defaults to empty

@app.post("/troubleshoot")
async def troubleshoot(input_data: TroubleshootInput):
    problem = input_data.problem
    system_info = input_data.system_info
    
    # Dummy fix: Just echo back a simple PowerShell script example
    fix_script = f"""
# PowerShell script to fix '{problem}'
Write-Output "Fixing {problem}..."
# Add real commands here later, like: Restart-Computer -Force
"""
    return {"fix": fix_script, "format": "ps1"}