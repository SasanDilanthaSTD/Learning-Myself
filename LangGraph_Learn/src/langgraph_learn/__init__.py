from langgraph_learn.hello_grap import main
from langgraph_learn.ex_task import AgentBuilder
from langgraph_learn.ex_task2_multiple_stateparam import AgentBuilder as AgentBuilder2
from langgraph_learn.sequential_graph import SequentialGraphBuilder
from langgraph_learn.conditional_graph import ConditionalGraphAgent

if __name__ == "__main__":
    # print(main())
    # lang_graph_app = AgentBuilder()
    # lang_graph_app = AgentBuilder2()
    # lang_graph_app = SequentialGraphBuilder()
    lang_graph_app = ConditionalGraphAgent()
    result = lang_graph_app.build()

    # print(result['result'])
    print(result)
    


