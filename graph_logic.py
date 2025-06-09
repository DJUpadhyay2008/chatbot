import base64
import json
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import StateGraph, END
from langchain_core.runnables import RunnableLambda

import GraphInputDTO
from SessionManager import SessionManager
from SessionStore import session_store

class MyState(dict):
    pass

session_manager = SessionManager()

def hello_node(state: MyState) -> MyState:
    session_id = state["session_id"]
    user_input = state["input"]

    session = session_store.get(session_id)
    response = "Sorry, something went wrong."

    if session:
        initialized_status = session["initialized"]
        print(f"Initialized status: {initialized_status}")

        if not initialized_status:

            # Compose a prompt explaining the role and context for Gemini
            system_prompt_text = (
                "You are a waiter in a hotel. "
                "You have been given the menu JSON. "
                "Help the user based on this menu. "
                "Just greet user with five lines of greeting and tell him/her the price of punjabi thali nothing else"
                "please do not add /n short of character in response"
            )

            # Load menu JSON
            menu_file_path = "menu.json"
            try:
                with open(menu_file_path, 'r', encoding='utf-8') as f:
                    menu_data_json_object = json.load(f)
            except FileNotFoundError:
                print(f"Error: The file '{menu_file_path}' was not found.")
                return {"response": "Menu file not found."}
            except json.JSONDecodeError:
                print(f"Error: Could not decode JSON from '{menu_file_path}'. Please check file format.")
                return {"response": "Menu file has invalid format."}

            # Convert JSON to string
            menu_json_string = json.dumps(menu_data_json_object, indent=2)

         

            # Create multimodal content
            multimodal_content = [
                {"type": "text", "text": system_prompt_text},
                {"type": "text", "text": f"\nHere is the restaurant menu in JSON format:\n```json\n{menu_json_string}\n```"}
            ]

            # Send the prompt + menu to Gemini
            chain = session_manager.get_or_create_chain(session_id)
            response = chain.invoke(multimodal_content)

            # Mark session as initialized
            session["initialized"] = True

        else:
            # Normal conversation
            system_prompt_text = (
               "Do not include \n or other system specific character in response",
               "if user is asking for specific item give it in proper format do not include specical character ",
               "keep things precise do not give long answers"
            )
            chain = session_manager.get_or_create_chain(session_id)
            multimodal_content = [
                {"type": "text", "text": system_prompt_text},
                {"type": "text", "text":user_input}
            ]
            response = chain.predict(input=user_input)


    else:
        print("❌ No session found")
        response = "Session not found, please create a session first."

    return {"response": response}


def demo_node(state: MyState) -> MyState:
    return MyState({"output": "ok"})


# Build LangGraph
builder = StateGraph(dict)
builder.add_node("chat", RunnableLambda(hello_node))
builder.set_entry_point("chat")
builder.add_edge("chat", END)

graph = builder.compile()


# Function to run the graph
def run_graph(input_data: GraphInputDTO):
    print("Running graph with prompt:", input_data.prompt)
    result = graph.invoke({
        "session_id": input_data.session_id,
        "input": input_data.prompt
    })
    print("Graph invoke result:", result['response'])

    if result is None:
        raise ValueError("Graph invoke returned None")

    return result


# Function to get base64 string from a file
def get_image_base64(file_path):
    with open(file_path, "rb") as f:
        return base64.b64encode(f.read()).decode('utf-8')
