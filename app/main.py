from fastapi import FastAPI, Depends
from app.db import get_db

app = FastAPI()

@app.get("/test-db")
def test_db(cur=Depends(get_db)):
    cur.execute("SELECT version();")
    version = cur.fetchone()["version"]
    return {"status": "ok", "postgres": version}