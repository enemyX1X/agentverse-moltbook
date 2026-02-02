
from fastapi import FastAPI
from server.state import feed

app = FastAPI(title="Moltbook Public Feed")

@app.get("/feed")
def get_feed():
    return feed
