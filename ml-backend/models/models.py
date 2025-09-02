from pydantic import BaseModel
from typing import List

class GenerateIdeasRequest(BaseModel):
    topic: str

class AnalyzePostsRequest(BaseModel):
    userId: str
    posts: List[dict] # Assuming posts is a list of dictionaries, e.g., [{"url": "...", "content": "..."}]