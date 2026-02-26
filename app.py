from fastapi import FastAPI
from pydantic import BaseModel

from sheets_service import write_cell, delete_row, read_sheet
from llm_agent import ask_llm

app = FastAPI(title="Google Sheets AI Editor")


# ======================
# Models
# ======================
class ChatRequest(BaseModel):
    message: str
    spreadsheet_id: str


# ======================
# Health
# ======================
@app.get("/")
def home():
    return {"status": "running"}


# =====================================================
# 🟢 MANUAL MODE (FAST — NO LLM)
# =====================================================

@app.post("/manual/write")
def manual_write(data: dict):
    try:
        write_cell(
            data["spreadsheet_id"],
            data["cell"],
            data["value"]
        )
        return {"status": "written"}
    except Exception as e:
        return {"error": str(e)}


@app.post("/manual/delete-row")
def manual_delete_row(data: dict):
    try:
        delete_row(
            data["spreadsheet_id"],
            data["row"]
        )
        return {"status": "row deleted"}
    except Exception as e:
        return {"error": str(e)}


@app.post("/manual/read")
def manual_read(data: dict):
    try:
        values = read_sheet(data["spreadsheet_id"])
        return {"data": values}
    except Exception as e:
        return {"error": str(e)}


# =====================================================
# 🤖 AI MODE (uses LLM)
# =====================================================

@app.post("/chat")
def chat(req: ChatRequest):
    action = ask_llm(req.message)

    if action.get("action") == "write_cell":
        write_cell(
            req.spreadsheet_id,
            action["cell"],
            action["value"],
        )
        return {"status": "written"}

    elif action.get("action") == "summarize_sheet":
        data = read_sheet(req.spreadsheet_id)
        return {"summary": str(data[:10])}

    return {"status": "unknown"}