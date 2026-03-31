from fastapi import APIRouter
from fastapi import HTTPException
from app.services.github_service import get_repos, list_issues, create_issue

router = APIRouter()

@router.get("/repos")
def fetch_repositories(username: str):
    if not username:
        raise HTTPException(status_code=400, detail="Username is required")

    return get_repos(username)


@router.get("/issues")
def fetch_issues(owner: str, repo: str):
    return list_issues(owner, repo)


@router.post("/create-issue")
def create_new_issue(owner: str, repo: str, title: str, body: str):
    return create_issue(owner, repo, title, body)