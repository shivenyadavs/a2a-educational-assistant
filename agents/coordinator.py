from state import AgentState


def coordinator_agent(state: AgentState) -> AgentState:

    domain = state.domain_analysis
    rec = state.recommendations

    state.final_response = f"""
🎯 Career Goal:
{domain.interpreted_goal}

📚 Required Skills:
{', '.join(domain.required_skills)}

⚠ Considerations:
{', '.join(domain.considerations)}

🚀 Roadmap:
{chr(10).join(f"- {step}" for step in rec.roadmap_steps)}

🛠 Suggested Projects:
{chr(10).join(f"- {proj}" for proj in rec.suggested_projects)}

💡 Additional Advice:
{rec.additional_advice}
"""

    return state
