from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class ContentIn(BaseModel):
    id: str
    text: str

class AnalysisOut(BaseModel):
    id: str
    quality_score: float
    toxicity: float
    topics: list[str]

@app.post('/analyze', response_model=AnalysisOut)
async def analyze(content: ContentIn):
    quality = min(1.0, 0.1 + len(content.text) / 500)
    toxicity = 0.0 if 'hate' not in content.text.lower() else 0.9
    return AnalysisOut(id=content.id, quality_score=quality, toxicity=toxicity, topics=["general"])

@app.get('/health')
async def health():
    return {"status":"ok"}
