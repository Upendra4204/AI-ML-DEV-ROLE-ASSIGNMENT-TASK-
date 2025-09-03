from fastapi import FastAPI, Request, Query
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from utils import build_index, find_similar_names

# Load dataset
with open("names.txt", "r", encoding="utf-8") as f:
    NAMES = [line.strip() for line in f.readlines()]

# Build FAISS index
INDEX, VECTORS = build_index(NAMES)

app = FastAPI(title="Name Matcher API", version="1.0")
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/suggest", response_class=JSONResponse)
async def suggest(query: str = Query(..., description="Enter partial name")):
    if not query.strip():
        return {"best_match": {}, "other_matches": []}
    best, others = find_similar_names(query, NAMES, INDEX, VECTORS)
    return {"best_match": best, "other_matches": others}
