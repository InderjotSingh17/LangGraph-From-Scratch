from typing import TypedDict
from langgraph.graph import StateGraph
from langgraph.graph import START,END

class State(TypedDict):
    name:str
def greet(state:State):
    print(f"Hello {state['name']}!")
    return state
graph = StateGraph(State)
graph.add_node("greet",greet)
graph.add_edge(START,"greet")
graph.add_edge("greet",END)
app=graph.compile()
app.invoke(
    {
        "name":"Inderjot"
    }
)
