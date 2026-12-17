from typing import TypedDict, List
from langgraph.graph import StateGraph

from pathlib import Path

class AgentState(TypedDict):
    name: str
    age: int
    skills: List[str]
    result: str

class SequentialGraphBuilder:
    def __init__(self):
        self.graph = StateGraph(AgentState)

    def __first_node(self, state: AgentState) -> AgentState:
        """Personalizes the `name` field with a greeting"""
        state['result'] = f"{state['name']}, welcome to the system!"

        return state

    def __second_node(self, state: AgentState) -> AgentState:
        """Describe the user's age"""
        state['result'] = state['result'] + f" You are {state['age']} years old!"

        return state

    def __third_node(self, state: AgentState) -> AgentState:
        """List the user's skills in a formatted string"""
        skills = state["skills"]
        if len(skills) > 1:
            formatted_skills = f"{', '.join(skills[:-1])}, and {skills[-1]}"
        else:
            formatted_skills = "".join(skills)
        state["result"] += f" You have skills in: {formatted_skills}"

        return state

    def __drow_graph(self):
        """this is save the compiled graph structure as PNG"""
        image = self.app.get_graph().draw_mermaid_png()
        Path(__file__).with_name("sequential_graph.png").write_bytes(image)

    def build(self):
        # define the nodes
        self.graph.add_node("firsr_node", self.__first_node)
        self.graph.add_node("second_node", self.__second_node)
        self.graph.add_node("third_node", self.__third_node)

        # create sequential graph
        self.graph.set_entry_point("firsr_node")
        self.graph.add_edge("firsr_node", "second_node")
        self.graph.add_edge("second_node", "third_node")
        self.graph.set_finish_point("third_node")

        #compile the graph
        self.app = self.graph.compile()
        self.__drow_graph()

        return self.app.invoke({"name":"Linda", "age":31, "skills":["Python", "ML", "LangGraph"]})
