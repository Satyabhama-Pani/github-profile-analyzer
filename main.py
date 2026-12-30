import requests
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="GitHub Profile Analyzer API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "GitHub Profile Analyzer API is running"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/users/{username}")
def get_user(username: str):
    response = requests.get(
        f"https://api.github.com/users/{username}",
        timeout=10,
    )

    if response.status_code == 404:
        raise HTTPException(status_code=404, detail="GitHub user not found")
    if response.status_code == 403:
        raise HTTPException(status_code=429, detail="GitHub rate limit reached. Please try again later.")
    data = response.json()
    repos_response = requests.get(
    f"https://api.github.com/users/{username}/repos",
    params={"per_page": 100},
    timeout=10,
    )
    repos = repos_response.json()
    total_stars = 0
    language_counts = {}
    for repo in repos:
        total_stars += repo["stargazers_count"]
        language = repo["language"]
        if language:
            language_counts[language] = language_counts.get(language, 0) + 1

    top_language = max(language_counts, key=language_counts.get) if language_counts else None
    popular_repo = max(repos, key=lambda repo: repo["stargazers_count"]) if repos else None
    sorted_repos = sorted(repos, key=lambda repo: repo["stargazers_count"], reverse=True)
    top_repos = [
        {
            "name": repo["name"],
            "url": repo["html_url"],
            "language": repo["language"],
            "stars": repo["stargazers_count"],
    }
    for repo in sorted_repos[:5]
    ]
    return {
        "username": data["login"],
        "name": data["name"],
        "followers": data["followers"],
        "following": data["following"],
        "public_repos": data["public_repos"],
        "avatar_url": data["avatar_url"],
        "profile_url": data["html_url"],"total_stars": total_stars,
        "top_language": top_language,
        "most_popular_repo": popular_repo["name"] if popular_repo else None,
        "most_popular_repo_url": popular_repo["html_url"] if popular_repo else None,
        "most_popular_repo_stars": popular_repo["stargazers_count"] if popular_repo else 0,
        "top_repos": top_repos,
    }