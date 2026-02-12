from state import AgentState, RecommendationPlan
from llm import call_llm
from utils import extract_json


def recommendation_agent(state: AgentState) -> AgentState:

    domain_data = state.domain_analysis.model_dump()

    prompt = f"""
    Based on this domain analysis:

    {domain_data}

    Respond strictly in valid JSON:

    {{
        "roadmap_steps": ["step1", "step2"],
        "suggested_projects": ["project1"],
        "additional_advice": "..."
    }}
    """

    try:
        response = call_llm(prompt)

        data = extract_json(response)

        state.recommendations = RecommendationPlan(**data)

    except Exception as e:
        print("Error in Recommendation Agent:", e)
        raise

    return state
