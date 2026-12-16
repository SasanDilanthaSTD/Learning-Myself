from typing import Dict, TypedDict
from langgraph.graph import StateGraph

from pathlib import Path

class AgentState(TypedDict):
    message: str

def greeting_node(state: AgentState) -> AgentState:
    """
    A simple greeting node that takes a state dictionary and returns a new state with a greeting message.

    Args:
        state (AgentState): The input state dictionary containing the message.

    Returns:
        AgentState: A new state dictionary with the greeting message.
    """
    state['message'] = f"hello {state['message']}, this is first learning graph"

    return state

def main():
    graph = StateGraph(AgentState)

    graph.add_node("greeting", greeting_node)

    graph.set_entry_point("greeting")
    graph.set_finish_point("greeting")

    app = graph.compile()

    # drow the graph
    image = app.get_graph().draw_mermaid_png()
    Path(__file__).with_name("graph.png").write_bytes(image)

    return app.invoke({"message": "Sarala"})

