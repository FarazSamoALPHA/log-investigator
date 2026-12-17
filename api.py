from pathlib import Path

import requests
from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.staticfiles import StaticFiles

import ai
import core

app = FastAPI(title="Log Investigator API")


def analyze_text(text):
    errors = core.group_errors(core.parse(text))
    if errors.empty:
        return {"errors": 0, "groups": [], "timeline": []}
    table = core.summary(errors).astype({"first_seen": str})
    hourly = errors.set_index("time").resample("h").size()
    return {"errors": len(errors), "groups": table.to_dict("records"),
            "timeline": [{"time": str(t), "count": int(c)} for t, c in hourly.items()]}


@app.get("/demo")
def demo():
    return analyze_text((Path(__file__).parent / "sample.log").read_text())


@app.post("/analyze")
def analyze(file: UploadFile = File(...)):
    return analyze_text(file.file.read().decode("utf-8", errors="replace"))


@app.post("/explain")
def explain(groups: list[dict]):
    try:
        return {"text": ai.explain("Suggest possible causes and checks. "
                                   f"Say when unsure: {groups[:5]}")}
    except requests.RequestException as error:
        raise HTTPException(503, f"Ollama error: {error}")


app.mount("/", StaticFiles(directory=Path(__file__).parent / "static", html=True))
