from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# One shared list that all endpoints use
issues = [
    {"id": 1, "title": "Login page not loading", "status": "open"},
    {"id": 2, "title": "Add comments to issues", "status": "in progress"},
]


@app.get("/")
def home():
    return {"message": "IssueTrack is running"}


@app.get("/issues")
def list_issues():
    return issues


@app.get("/issues/{issue_id}")
def get_issue(issue_id: int):
    for issue in issues:
        if issue["id"] == issue_id:
            return issue
    raise HTTPException(status_code=404, detail="Issue not found")
class IssueCreate(BaseModel):
    title: str
    status: str = "open"


@app.post("/issues", status_code=201)
def create_issue(new_issue: IssueCreate):
    next_id = max(issue["id"] for issue in issues) + 1
    issue = {"id": next_id, "title": new_issue.title, "status": new_issue.status}
    issues.append(issue)
    return issue
@app.put("/issues/{issue_id}")
def update_issue(issue_id: int, updated: IssueCreate):
    for issue in issues:
        if issue["id"] == issue_id:
            issue["title"] = updated.title
            issue["status"] = updated.status
            return issue
    raise HTTPException(status_code=404, detail="Issue not found")
@app.delete("/issues/{issue_id}", status_code=204)
def delete_issue(issue_id: int):
    for issue in issues:
        if issue["id"] == issue_id:
            issues.remove(issue)
            return
    raise HTTPException(status_code=404, detail="Issue not found")