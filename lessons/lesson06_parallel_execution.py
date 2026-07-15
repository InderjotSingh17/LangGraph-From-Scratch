from typing import TypedDict
from langgraph.graph import StateGraph,START,END

class State(TypedDict):
    weather:str
    time:str

def weather_node(state:State):
    print("weather node executed")
    state["weather"] = "38 degrees"
    return state

def time_node(state:State):
    print("time node executed")
    state["time"] = "12:00 PM"
    return state

def summary_node(state:State):
    print("summary node executed")
    print(f"Weather: {state['weather']}, Time: {state['time']}")
    return state

graph = StateGraph(State)
graph.add_node("weather", weather_node)
graph.add_node("time", time_node)
graph.add_node("summary", summary_node)
graph.add_edge(START, "weather")
graph.add_edge(START, "time")
graph.add_edge("weather", "summary")
graph.add_edge("time", "summary")
graph.add_edge("summary", END)
app = graph.compile()
result=app.invoke({})
