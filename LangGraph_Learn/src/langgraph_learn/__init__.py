from langgraph_learn.hello_grap import main
from langgraph_learn.ex_task import AgentBuilder

if __name__ == "__main__":
    # print(main())
    lang_graph_app = AgentBuilder()
    result = lang_graph_app.build()

    print(result['name'])


