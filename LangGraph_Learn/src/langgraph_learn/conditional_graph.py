from typing import TypedDict
from langgraph.graph import StateGraph, START, END

from pathlib import Path

class AgentState(TypedDict):
    number1 : int
    number2 : int
    operation : str
    finalNumber : int
    number3 : int
    number4 : int
    operation2 : str
    finalNumber2: int

class ConditionalGraphAgent:
    def __init__(self):
        self.graph = StateGraph(AgentState)

    def __condition_router_1(self, state: AgentState) -> AgentState:
        """ Define the Operation based route 1 edges """
        if state['operation'] == "+":
            return "addition_operation"
        if state["operation"] == "-":
            return "subtract_operation"

    def __condition_router_2(self, state: AgentState) -> AgentState:
            """ Define the Operation based route 2 edges """
            if state['operation2'] == "+":
                return "addition_operation2"
            if state["operation2"] == "-":
                return "subtract_operation2"

    def __add_node(self, state: AgentState) -> AgentState:
        """ Define the Operation based route 1 Adding Node """
        state["finalNumber"] = state["number1"] + state["number2"]
        return state

    def __subtract_node(self, state: AgentState) -> AgentState:
        """ Define the Operation based route 1 Subtraction """
        state["finalNumber"] = state["number1"] - state["number2"]
        return state

    def __add_node2(self, state: AgentState) -> AgentState:
            """ Define the Operation based route 2 Adding Node """
            state["finalNumber2"] = state["number3"] + state["number4"]
            return state
    
    def __subtract_node2(self, state: AgentState) -> AgentState:
            """ Define the Operation based route 2 Adding Node """
            state["finalNumber2"] = state["number3"] - state["number4"]
            return state

    def __save_grph_png(self):
         """Save the graph PNG preview"""
         imgage = self.app.get_graph().draw_mermaid_png()
         Path(__file__).with_name('conditional_graph.png').write_bytes(imgage)

    def build(self):
         """Set-up, Compile and Invoke the condition graph"""
         self.graph.add_node('router', lambda state:state)
         self.graph.add_node('add_node', self.__add_node)
         self.graph.add_node('subtract_node', self.__subtract_node)

         self.graph.add_node('router2', lambda state:state)
         self.graph.add_node('add_node2', self.__add_node2)
         self.graph.add_node('subtract_node2', self.__subtract_node2)

         self.graph.add_edge(START, 'router')
         self.graph.add_conditional_edges(
              'router',
              self.__condition_router_1,
              {
                   'addition_operation' : 'add_node',
                   'subtract_operation' : 'subtract_node'
              }
         )
         self.graph.add_edge('add_node', 'router2')
         self.graph.add_edge('subtract_node', 'router2')

         self.graph.add_conditional_edges(
              'router2',
              self.__condition_router_2,
              {
                   'addition_operation2' : 'add_node2',
                   'subtract_operation2' : 'subtract_node2'
              }
         )

         self.graph.add_edge('add_node2', END)
         self.graph.add_edge('subtract_node2', END)

         self.app = self.graph.compile()
         self.__save_grph_png()

         initial_state = AgentState(
              number1=10,
              number2=5,
              number3=7,
              number4=2,
              operation="-",
              operation2="+",
              finalNumber=0,
              finalNumber2=0
         )

         return self.app.invoke(initial_state)



        
