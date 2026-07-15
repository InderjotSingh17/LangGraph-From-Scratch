from typing import TypedDict,Literal
from langgraph.graph import StateGraph,START,END

class State(TypedDict):
    action:str

def router(state:State)->Literal["greeting","goodbye"]:
    if state["action"]=="hello":
        return "greeting"
    else:
        return "goodbye"

def greeting(state:State):
    print("Hello! welcome to langgraph")
    return state

def goodbye(state:State):
    print("Goodbye! see you next time")
    return state

graph=StateGraph(State)
graph.add_node("greeting", greeting)
graph.add_node("goodbye", goodbye)
graph.add_conditional_edges(START,router)
graph.add_edge("greeting",END)
graph.add_edge("goodbye",END)
app=graph.compile()
print("\nCase 1\n")
app.invoke({"action":"hello"})
print("\nCase 2\n")
app.invoke({"action":"bye"})