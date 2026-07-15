from typing import TypedDict
from langgraph.graph import StateGraph,START,END

class State(TypedDict):
    message:str

def greeting(state:State):
    print("greeting node executed")
    state["message"] = "hello"
    return state

def weather(state:State):
    print("weather node executed")
    state["message"] += "| weather checked"
    return state

def calculator(state:State):
    print("calculator node executed")
    state["message"] += "| calculation done"
    return state

graph = StateGraph(State)
graph.add_node("greeting", greeting)
graph.add_node("weather", weather)
graph.add_node("calculator", calculator)
graph.add_edge(START, "greeting")
graph.add_edge("greeting", "weather")
graph.add_edge("weather", "calculator")
graph.add_edge("calculator", END)
app = graph.compile()
result=app.invoke({"message": ""})
print("Final State:", result)