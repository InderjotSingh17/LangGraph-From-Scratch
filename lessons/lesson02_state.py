from typing import TypedDict
from langgraph.graph import StateGraph,START,END

class State(TypedDict):
    name:str
    age:int
    city:str
    intro:str

def add_age(state:State):
    state['age']=20
    print("Node 1 executed")
    return state

def add_city(state:State):
    state['city']="Delhi"
    print("Node 2 executed")
    return state

def add_intro(state:State):
    state["intro"] = (
        f"My name is {state['name']}. "
        f"I am {state['age']} years old and I live in {state['city']}."
    )    
    print("Node 3 executed")
    return state

graph = StateGraph(State)
graph.add_node("add_age", add_age)
graph.add_node("add_city", add_city)
graph.add_node("add_intro", add_intro)
graph.add_edge(START, "add_age")
graph.add_edge("add_age", "add_city")
graph.add_edge("add_city", "add_intro")
graph.add_edge("add_intro", END)
app = graph.compile()
result = app.invoke({"name": "Inderjot"})

print("Final State:", result)