# LangGraph Chatbot Prototype

A small Python prototype exploring stateful conversation flows with LangGraph. The repository includes graph input/session data structures and an initial graph that accepts a prompt, processes a state dictionary, and returns a response.

## Current contents

- `GraphInputDTO.py` — dataclass carrying a prompt and session identifier.
- `Helloworld.py` — minimal LangGraph state graph with input and response nodes.
- `SessionManager.py` and `SessionStore.py` — session-related utilities.
- Additional Python modules and local experiment artifacts.

## Requirements

- Python 3.10+
- LangGraph
- LangChain Core

Install the graph dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
pip install langgraph langchain-core
```

Run the minimal graph example:

```bash
python Helloworld.py
```

## Development notes

This repository is an exploratory prototype rather than a complete production chatbot. Review the individual modules and install any additional dependencies required by the specific experiment you want to run. Do not commit virtual environments, Python bytecode, API keys, or local credentials.
