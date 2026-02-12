from langgraph.graph import StateGraph
from state import AgentState
from agents.domain_agent import domain_reasoning_agent
from agents.recommendation_agent import recommendation_agent
from agents.coordinator import coordinator_agent


def build_graph():
    workflow = StateGraph(AgentState)

    # Add nodes (agents)
    workflow.add_node("domain_agent", domain_reasoning_agent)
    workflow.add_node("recommendation_agent", recommendation_agent)
    workflow.add_node("coordinator_agent", coordinator_agent)

    # Define entry point
    workflow.set_entry_point("domain_agent")

    # Define A2A transitions
    workflow.add_edge("domain_agent", "recommendation_agent")
    workflow.add_edge("recommendation_agent", "coordinator_agent")

    return workflow.compile()


graph = build_graph()
