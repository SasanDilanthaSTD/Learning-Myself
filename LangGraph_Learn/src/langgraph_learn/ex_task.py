from typing import TypedDict
from langgraph.graph import StateGraph

from pathlib import Path

class AgentState(TypedDict):
    name: str

class AgentBuilder:
    def __init__(self):
        self.graph = StateGraph(AgentState)

    def __msg_node(self, state: AgentState) -> AgentState:
        """
        A simple greeting node that takes a state dictionary and returns a new state with a greeting name.

        Args:
            state (AgentState): The input state dictionary containing the name.

        Returns:
            AgentState: A new state dictionary with the greeting name.
        """
        state['name'] = f"{state['name']}, you're doing an amazing job learning LangGraph!"
        return state

    def __graph_drow(self):
        """
        Draws the graph and saves it as a PNG image.

        Args:
            image_path (str): The path where the PNG image will be saved.
        """
        image = self.app.get_graph().draw_mermaid_png()
        Path(__file__).with_name("ex_graph.png").write_bytes(image)


    def build(self):
        self.graph.add_node("name", self.__msg_node)

        self.graph.set_entry_point("name")
        self.graph.set_finish_point("name")

        self.app = self.graph.compile()
        self.__graph_drow()

        return self.app.invoke({"name": "Sarala"})