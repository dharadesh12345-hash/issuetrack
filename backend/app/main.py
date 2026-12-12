from fastapi import FastAPI
# Creates your server and names it app.
app = FastAPI() 

@app.get("/")
def home():
    return {"message": "IssueTrack is running"}