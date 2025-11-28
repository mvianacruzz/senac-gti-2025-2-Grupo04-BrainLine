from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

class UserRequest(BaseModel):
    user_id: str
    recent_content_ids: List[str] = []

@app.post('/recommend')
async def recommend(req: UserRequest):
    base = ["c1","c2","c3","c4","c5"]
    recs = [{"content_id": cid, "score": round(1.0 - i*0.15, 3)} for i, cid in enumerate(base)]
    return {"user_id": req.user_id, "recommendations": recs}

@app.get('/health')
async def health():
    return {"status":"ok"}
