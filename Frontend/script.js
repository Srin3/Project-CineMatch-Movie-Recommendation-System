const form = document.getElementById("search-form");
const titleInput = document.getElementById("title");
const countInput = document.getElementById("top-n");
const button = document.getElementById("search-button");
const results = document.getElementById("movie-results");
const status = document.getElementById("status");
const resultCount = document.getElementById("result-count");

async function loadMovieTitles() {
    try {
        const response = await fetch("/movies");
        if (!response.ok) throw new Error("Could not load movie titles");
        const titles = await response.json();
        const options = document.createDocumentFragment();
        for (const title of titles) {
            const option = document.createElement("option");
            option.value = title;
            options.appendChild(option);
        }
        document.getElementById("movie-titles").appendChild(options);
        document.getElementById("catalog-status").textContent =
            titles.length.toLocaleString() + " searchable titles. Start typing to see suggestions.";
    } catch (error) {
        document.getElementById("catalog-status").textContent =
            "Title suggestions unavailable. Enter an exact movie title.";
    }
}

function showStatus(message, isError = false) {
    status.hidden = false;
    status.textContent = message;
    status.classList.toggle("error", isError);
}

function renderMovies(movies) {
    results.replaceChildren();
    movies.forEach((movie, index) => {
        const card = document.createElement("article");
        card.className = "movie-card";
        const rank = document.createElement("span");
        rank.className = "rank";
        rank.textContent = "#" + (index + 1);
        const heading = document.createElement("h3");
        heading.textContent = movie.title_name;
        const year = document.createElement("p");
        year.className = "year";
        year.textContent = movie.Release_Year ?? "Year unknown";

        const scoreRow = document.createElement("div");
        scoreRow.className = "score";
        const label = document.createElement("span");
        label.textContent = "Similarity";
        const score = document.createElement("strong");
        const value = Number(movie.similarity_score);
        score.textContent = Number.isFinite(value) ? value.toFixed(3) : "N/A";
        scoreRow.append(label, score);

        const track = document.createElement("div");
        track.className = "track";
        track.setAttribute("aria-hidden", "true");
        const fill = document.createElement("div");
        fill.className = "fill";
        fill.style.width = (Number.isFinite(value) ? Math.max(0, Math.min(1, value)) * 100 : 0) + "%";
        track.appendChild(fill);
        card.append(rank, heading, year, scoreRow, track);
        results.appendChild(card);
    });
}

form.addEventListener("submit", async (event) => {
    event.preventDefault();
    const title = titleInput.value.trim();
    if (!title) {
        showStatus("Please enter a movie title.", true);
        return;
    }
    button.disabled = true;
    button.textContent = "Searching...";
    results.replaceChildren();
    resultCount.textContent = "";
    showStatus("Finding similar movies...");
    try {
        const parameters = new URLSearchParams({ title, top_n: countInput.value });
        const response = await fetch("/recommend?" + parameters.toString());
        if (!response.ok) throw new Error("Request failed");
        const data = await response.json();
        if (typeof data === "string") {
            showStatus(data + ". Try selecting a title from the suggestions.", true);
        } else if (Array.isArray(data) && data.length) {
            status.hidden = true;
            renderMovies(data);
            resultCount.textContent = data.length + " results";
        } else {
            showStatus("No recommendations found.");
        }
    } catch (error) {
        showStatus("Unable to get recommendations. Make sure the FastAPI server is running.", true);
    } finally {
        button.disabled = false;
        button.textContent = "Find movies →";
    }
});

loadMovieTitles();
