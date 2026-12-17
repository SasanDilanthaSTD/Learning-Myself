from typing import TypedDict, List
from langgraph.graph import StateGraph

from pathlib import Path

class AgentState(TypedDict):
    values: List[int]
    name: str
    operation: str
    result: str

class AgentBuilder:
    def __init__(self):
        self.graph = StateGraph(AgentState)

    def __process_node(self, state: AgentState) -> AgentState:
        """
        pass the single lisr of integers with a name and an operarion. if the operation is a "+", add the all eliment in the list had or else operation is a "*", multiply all the eliment in the list and return the result with the name. all these will process in same node

        Args:
            state (AgentState): The input state dictionary containing the values, name, and operation.
        Returns:
            AgentState: A new state dictionary with the result of the operation and the name.
        """
        try:
            if state['operation'] == '+':
                state['result'] = f"Hi {state['name']}, your anwer is: {sum(state['values'])}"
            elif state['operation'] == '*':
                initial_value = 1
                for num in state['values']:
                    if not isinstance(num, int):
                        raise ValueError(f"Invalid value in the list: {num}. All values must be integers.")
                    initial_value *= num
                state['result'] = f"Hi {state['name']}, your anwer is: {initial_value}"
        except Exception as e:
            print(f"An error occurred: {e}")

        return state

    def __graph_draw(self):
        """
        Draws the graph and saves it as a PNG image.

        Args:
            image_path (str): The path where the PNG image will be saved.
        """
        image = self.app.get_graph().draw_mermaid_png()
        Path(__file__).with_name("ex2_graph.png").write_bytes(image)

    def build(self):
        self.graph.add_node("process", self.__process_node)

        self.graph.set_entry_point("process")
        self.graph.set_finish_point("process")

        self.app = self.graph.compile()
        self.__graph_draw()

        return self.app.invoke({"values": [1, 2, 5], "name": "Sarala", "operation": "+"})