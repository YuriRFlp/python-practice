import json
from pathlib import Path
from typing import Any

import requests

USER_NAME = "YuriRFlp"
GITHUB_URL = f"https://api.github.com/users/{USER_NAME}/repos"
REPORTS_DIR = Path(__file__).parent / "reports"
REPO_DEFAULTS: dict[str, Any] = {
    "id": None,
    "name": "",
    "private": False,
    "url": "",
    "owner": {"login": USER_NAME, "avatar_url": "", "url": "", "type": ""},
    "fork": False,
    "forks_count": 0,
    "branches_url": "",
    "commits_url": "",
    "comments_url": "",
    "merges_url": "",
    "pulls_url": "",
    "deployments_url": "",
    "created_at": "",
    "updated_at": "",
    "pushed_at": "",
    "git_url": "",
    "ssh_url": "",
    "size": 0,
    "language": "",
    "has_downloads": False,
    "archived": False,
    "open_issues_count": 0,
    "license": None,
    "allow_forking": False,
    "has_pull_requests": False,
    "visibility": "",
    "default_branch": "",
}


def get_repositories() -> list[dict]:
    params: dict[str, str | int] = {"per_page": 100, "sort": "updated"}

    try:
        response = requests.get(GITHUB_URL, params, timeout=10)
        response.raise_for_status()
        repos: list[dict] = filter_fields(response.json())
    except requests.RequestException as error:
        raise SystemExit(f"Erro ao consultar o GitHub: {error}") from error

    return repos


def filter_fields(repos: list[dict]) -> list[dict]:
    if len(repos) == 0:
        return []

    repos_validated = []

    for repo in repos:
        repo_filtered = {
            key: repo.get(key, default) for key, default in REPO_DEFAULTS.items()
        }
        owner = repo.get("owner") or {}
        repo_filtered["owner"] = {
            key: owner.get(key, default)
            for key, default in REPO_DEFAULTS["owner"].items()
        }
        repos_validated.append(repo_filtered)

    return repos_validated


def save(data: list[dict]) -> None:
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    file_path = REPORTS_DIR / "repos.json"

    with file_path.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    repos = get_repositories()
    save(repos)
