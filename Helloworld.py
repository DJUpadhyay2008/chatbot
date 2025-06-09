from langgraph.graph import StateGraph, END
from langchain_core.runnables import RunnableLambda

# Define the state (a dictionary)
class State(dict):
    pass

# User input node
def get_user_input(state: State) -> State:
    user_input = input("You: ")
    return {"user_input": "Hello from LangGraph!"}  # ✅ Always return a dict with 'user_input'

# Response node
def respond(state: State) -> State:
    
    for key, value in state.items():
        print(f"{key} = {value}")
    print("Bot:","hi")
    return state  # No changes needed here

# Build the graph
builder = StateGraph(dict)  # ✅ Use plain dict
builder.add_node("input", RunnableLambda(get_user_input))
builder.add_node("respond", RunnableLambda(respond))

builder.set_entry_point("input")
builder.add_edge("input", "respond")
builder.add_edge("respond", END)

graph = builder.compile()

# Run the graph
graph.invoke({})
