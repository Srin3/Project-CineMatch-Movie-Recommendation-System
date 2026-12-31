# CineMatch — Hybrid Movie Recommendation System

## Run locally

1. Extract the ZIP.
2. Put your preprocessed dataset in `Data/recommends_movies.csv`. The dataset is not included. It must contain the columns expected by your existing Python files (`user_id`, `movie_id`, `rating`, `title_name`, `Release_Year` and 18 encoded genre columns).
3. Open Anaconda Prompt in the extracted project folder.
4. Run:

   ```bash
   pip install -r requirements.txt
   uvicorn app:app --reload
   ```

5. Open http://127.0.0.1:8000/ in your browser. Allow time for SVD and KNN setup when the server starts. Do not open the HTML directly from your file explorer.

## API

- `GET /` — frontend
- `GET /recommend?title=Toy%20Story&top_n=5` — recommendations
- `GET /movies` — available movie titles for suggestions
- `GET /docs` — Swagger UI

The four existing ML files are unchanged. The backend still fits SVD and KNN on startup and uses the original 40:60 weighting. Similarity is a model score, not a probability. If the catalog has multiple movies with an identical title, the original model selects the first match.

No additional frontend libraries or external services are required.
