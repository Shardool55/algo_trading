from pydantic import BaseModel
from typing import Dict, List

class ExpectedProfile(BaseModel):
    risk: str
    explain: str

class Alt(BaseModel):
    strategy: str
    params: Dict[str, float]

class RecommendationOut(BaseModel):
    recommended_strategy: str
    params: Dict[str, float]
    position_sizing: str
    expected_profile: ExpectedProfile
    alternatives: List[Alt]
