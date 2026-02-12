from pydantic import BaseModel, Field
from typing import Optional, List


class DomainAnalysis(BaseModel):
    interpreted_goal: str
    required_skills: List[str]
    considerations: List[str]


class RecommendationPlan(BaseModel):
    roadmap_steps: List[str]
    suggested_projects: List[str]
    additional_advice: Optional[str] = None


class AgentState(BaseModel):
    user_query: str

    domain_analysis: Optional[DomainAnalysis] = None
    recommendations: Optional[RecommendationPlan] = None

    final_response: Optional[str] = None
