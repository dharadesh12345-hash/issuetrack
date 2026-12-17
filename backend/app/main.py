from fastapi import FastAPI, HTTPException
# Creates your server and names it app.
app = FastAPI() 

@app.get("/")
def home():
    return {"message": "IssueTrack is running"}
@app.get("/issues")
def list_issues():
    return [
        {"id": 1, "title": "Login page not loading", "status": "open"},
        {"id": 2, "title": "Add comments to issues", "status": "in progress"},
    ]
@app.get("/issues/{issue_id}")
def get_issue(issue_id: int):
    issues = [
        {"id": 1, "title": "Login page not loading", "status": "open"},
        {"id": 2, "title": "Add comments to issues", "status": "in progress"},
    ]
    for issue in issues:
        if issue["id"] == issue_id:
            return issue
        raise HTTPException(status_code=404, detail="Issue not found")