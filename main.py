from state import AgentState
from graph import graph


def run_example():
    user_input = "I want to become a Machine Learning Engineer."

    initial_state = AgentState(user_query=user_input)

    result = graph.invoke(initial_state)

    print("\n===== FINAL ASSISTANT RESPONSE =====\n")
    print(result["final_response"])


if __name__ == "__main__":
    run_example()
