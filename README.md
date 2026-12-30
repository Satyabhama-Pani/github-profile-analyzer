# GitHub Profile Analyzer API

A small FastAPI project that analyzes any public GitHub profile. Enter a
GitHub username on the web page and get followers, following, public
repositories, total stars, top language and top repositories as a clean
profile card.

Built by [Satyabhama Pani](https://github.com/Satyabhama-Pani) —
Python Backend & Business Automation Developer.

## What it does

- Accepts a GitHub username through a REST API
- Calls GitHub's public API to fetch the user profile and repositories
- Returns a summary: followers, following, public repositories and
  total stars received
- Finds the most-used language and the most popular repository
- Shows the top 5 repositories by stars, with language and links
- Shows the result on a dark tech-style Bootstrap page with the user's
  GitHub avatar, instead of raw JSON
- Gives clear error messages for wrong usernames and GitHub rate limits

## Tech used

- Python and FastAPI for the backend API
- Requests library to call GitHub's public API
- HTML, CSS and JavaScript (fetch) for the page
- Basic Bootstrap for layout, with a separate `style.css` file for the
  dark tech-style design
- CORS middleware so the page can call the API

## API endpoints

- `GET /health` — checks that the API is running
- `GET /users/{username}` — returns the GitHub profile summary

## How it works

1. The user enters a GitHub username on the page.
2. The page sends the username to the FastAPI backend using fetch.
3. The backend calls GitHub's public API for the user and their
   repositories.
4. The backend calculates total stars, top language, most popular
   repository and top 5 repositories.
5. The page shows the summary as a profile card.

## How to run

1. Install the packages:

   ```powershell
   python -m pip install -r requirements.txt
   ```

2. Start the API:

   ```powershell
   python -m uvicorn main:app --reload
   ```

3. Open `index.html` in the browser, enter a GitHub username
   and click Analyze.

   API docs are available at http://127.0.0.1:8000/docs

## Example result

For the username `Satyabhama-Pani`, the API returns:

- Followers: 1
- Following: 1
- Public repositories: 11
- Total stars: 8
- Top language: Python
- Most popular repository: Python_Projects

## Error handling

- Wrong username → `GitHub user not found`
- GitHub rate limit reached →
  `GitHub rate limit reached. Please try again later.`

## Notes

- No GitHub API key is needed for public data.
- GitHub allows 60 unauthenticated API calls per hour.
- The repository summary uses the first 100 public repositories.

## Note

This is a learning project built step by step to understand how one API
calls another API. AI tools were used for guidance and code patterns;
the code was typed, tested and debugged by me, GitHub's actual JSON
response was checked to understand field names like
`stargazers_count`, and I can explain how each part works.