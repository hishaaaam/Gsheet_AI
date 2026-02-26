import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"

SYSTEM = """
You convert user commands into JSON.

Actions:
- write_cell
- summarize_sheet

Examples:
User: write John in A2
Output:
{"action":"write_cell","cell":"A2","value":"John"}
"""


def ask_llm(prompt):
    try:
        r = requests.post(
            OLLAMA_URL,
            json={
                "model": "phi3:mini",
                "prompt": SYSTEM + "\nUser: " + prompt,
                "stream": False,
            },
            timeout=60,
        )

        data = r.json()
        text = data.get("response")

        if not text:
            return {"action": "unknown"}

        start = text.find("{")
        end = text.rfind("}") + 1

        if start == -1 or end == 0:
            return {"action": "unknown"}

        return json.loads(text[start:end])

    except Exception as e:
        print("LLM ERROR:", e)
        return {"action": "error"}