from langgraph.graph import StateGraph, END

# Step 1: Define the state type
class MyState(dict):
    pass

# Step 2: Create a simple node function
def demo_node(state: MyState) -> MyState:
    print("demo_node received:", state)
    return MyState({"output": "Hello from LangGraph!"})

# Step 3: Build and compile the graph
graph_builder = StateGraph(MyState)
graph_builder.add_node("demo_node", demo_node)
graph_builder.set_entry_point("demo_node")
graph_builder.add_edge("demo_node", END)

graph = graph_builder.compile()

# Step 4: Function to run the graph
def run_graph(prompt: str):
    result = graph.invoke({"input": prompt})
    print("Graph invoke result:", result)

    if result is None:
        raise ValueError("Graph invoke returned None")

    return result["output"]

# Step 5: Run it!
if __name__ == "__main__":
    output = run_graph("Any prompt here")
    print("Final output:", output)
