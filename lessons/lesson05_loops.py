from typing import TypedDict,Literal
from langgraph.graph import StateGraph,START,END

class State(TypedDict):
    count:int

def counter(state:State):
    state["count"]+=1
    print(f"Current count: {state['count']}")
    return state

def should_continue(state:State)->Literal["counter",END]:
    if state["count"]<3:
        return "counter"
    else:
        return END

graph=StateGraph(State)
graph.add_node("counter", counter)
graph.add_edge(START, "counter")
graph.add_conditional_edges("counter", should_continue)
app=graph.compile()
result=app.invoke({"count":0})
print("Final result:", result)