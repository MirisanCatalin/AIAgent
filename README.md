# AIAgent 🤖

A modular, Python-based framework for creating intelligent AI agents capable of **Tool Use** (Function Calling). This project demonstrates how to connect a Large Language Model (LLM) to external tools—like a calculator—allowing the agent to perform complex, multi-step tasks by generating code (function calls) instead of relying solely on its internal knowledge.

[![Python](https://img.shields.io/badge/Language-Python-blue.svg)](https://www.python.org/)
[![Status](https://img.shields.io/badge/Status-Complete-brightgreen.svg)]()
[![License](https://img.shields.io/badge/License-Unspecified-lightgrey.svg)](#license)

***

## ✨ Features

The agent is designed around a core reasoning loop to provide accurate and reliable answers for questions requiring computation or external knowledge.

* **Function Calling / Tool Use:** The agent is given a set of available functions (tools) and uses an LLM to determine the appropriate tool and arguments needed to solve a user's query.
* **Modular Tool Integration:** Tools are kept separate (`/calculator`, `/functions`) allowing for easy expansion with new capabilities (e.g., search, data retrieval, API access).
* **Prompt Engineering:** Utilizes dedicated system prompts (`prompts.py`) to guide the LLM's behavior, ensuring it follows the Tool Use protocol and formats its output correctly.
* **Dynamic Function Execution:** The `call_function.py` script safely parses the LLM's output and executes the requested Python functions, feeding the result back to the LLM for a final response.
* **Configuration Management:** Uses `config.py` to manage settings like API keys and model names.

***

## 🚀 Getting Started

### Prerequisites

* **Python 3.x**
* **LLM API Key:** You must have an API key for a model that supports function calling (e.g., OpenAI, Gemini, or Claude).
* **Required Python Libraries:**
    ```bash
    pip install <list your required libraries here, e.g., requests, pydantic>
    ```

### Installation and Setup

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/MirisanCatalin/AIAgent.git](https://github.com/MirisanCatalin/AIAgent.git)
    cd AIAgent
    ```

2.  **Configure API Key:**
    Edit the `config.py` file to include your API key and preferred model name.

3.  **Run the Agent:**
    ```bash
    python main.py
    ```

#### Example Usage

The agent can correctly answer questions that require mathematical calculation, even though the LLM itself might struggle with complex arithmetic:

| User Query | Agent Process | Final Answer |
| :--- | :--- | :--- |
| "What is the result of 987 times 42?" | 1. LLM detects the math query. 2. LLM calls the `calculator.add()` tool with arguments (987, 42). 3. The script executes the tool. 4. LLM receives the tool output (41,454) and generates the final answer. | The result of 987 times 42 is 41,454. |

***

## 🎓 What I Learned

This project was a deep dive into the architecture of modern LLM-powered applications and agent design, teaching several critical concepts:

### 1. Function Calling and Tool Use
I gained mastery over the core principle of **Tool Use**, which is essential for building practical, reliable AI applications. I learned how to:
* Define Python functions with **Pydantic schemas** to accurately describe their purpose and arguments to the LLM.
* Pass these schemas to the LLM so it can decide which function to call.
* Implement a reliable loop to parse the LLM's response, execute the function, and feed the result back into the next turn of the conversation.

### 2. Prompt Engineering for Agents
I learned how to write effective **system prompts** (`prompts.py`) that serve as the agent's "operating manual." This involves:
* Defining the agent's **role** and constraints.
* Explicitly instructing the agent on *when* and *how* to use the provided tools, optimizing for correctness over creativity.

### 3. Modular Architecture and Scalability
The agent is designed with scalability in mind, a crucial skill for complex projects:
* **Separation of Concerns:** Logic is cleanly separated into different files (e.g., `main.py` for control, `config.py` for environment variables, `functions/` for tools).
* **Tool Abstraction:** The `calculator` module is completely separate from the core `main.py` script, proving that any external utility (API, database, etc.) can be seamlessly integrated as a new tool.

### 4. Handling LLM Output and Reliability
I developed techniques to deal with the non-deterministic nature of LLM outputs:
* Implementing **error handling** and robust parsing (`call_function.py`) to deal with malformed function calls or non-existent tools requested by the LLM.
* Using **system context** (the result of the executed function) to steer the LLM toward a final, factual conclusion.

***

## 🛠️ Built With

* **Python** – Core language
* **LLM Provider** – (Specify the provider you used, e.g., OpenAI API, Google Gemini API)
* **Pydantic** – Used for defining function schemas (if applicable to your chosen LLM)

***

## 🤝 Acknowledgements

This project represents a crucial step in understanding the architectural shift toward AI-native applications. It provided essential experience in bridging the gap between a powerful language model and the deterministic reliability of programmatic tools.

***

## 📄 License

This project is currently unlicensed. Please refer to the GitHub repository's settings for any future licensing information.
