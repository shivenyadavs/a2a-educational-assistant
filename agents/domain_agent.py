from state import AgentState, DomainAnalysis
from llm import call_llm
from utils import extract_json



def domain_reasoning_agent(state: AgentState) -> AgentState:

    prompt = f"""
    A student says: "{state.user_query}"

    Respond strictly in valid JSON format:

    {{
        "interpreted_goal": "...",
        "required_skills": ["skill1", "skill2"],
        "considerations": ["item1", "item2"]
    }}
    """

    try:
        response = call_llm(prompt)

        data = extract_json(response)

        state.domain_analysis = DomainAnalysis(**data)

    except Exception as e:
        print("Error in Domain Agent:", e)
        raise

    return state
