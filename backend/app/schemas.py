from pydantic import BaseModel, Field
from typing import List, Optional

class AnalyzeRequest(BaseModel):
    text: str = Field(..., min_length=1)

class EntityOut(BaseModel):
    text: str
    label: str
    start: int
    end: int
    negated: bool = False
    uncertain: bool = False
    historical: bool = False
    experiencer: str = "patient"
    section: Optional[str] = None

class AnalyzeResponse(BaseModel):
    entities: List[EntityOut]
