from pathlib import Path

from fastapi import FastAPI, Query
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from Main.hybrid_model import recommend_movies
from Main.content_based import movies

app = FastAPI(title="Movie Recommendation System")

frontend = Path(__file__).resolve().parent / "frontend"
app.mount("/static", StaticFiles(directory=frontend), name="static")

@app.get("/")
def home():
    return FileResponse(frontend / "index.html")

@app.get("/recommend")
def recommend(title: str, top_n: int = Query(10, ge=1, le=50)):
    result = recommend_movies(title, top_n=top_n)
    return result if isinstance(result, str) else result.to_dict(orient="records")

@app.get("/movies")
def movie_titles():
    return sorted(movies["title_name"].dropna().unique().tolist(), key=str.casefold)
