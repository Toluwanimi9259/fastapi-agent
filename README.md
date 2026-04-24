# FastAPI Pydantic AI Agent

A production-ready template combining **FastAPI** and **Pydantic AI** to build stateful chat agents. This project uses **OpenRouter** for model access and **uv** for high-performance dependency management.

## 🚀 Features

- **Pydantic AI Integration**: Leverages Pydantic AI for structured, type-safe agent interactions.
- **FastAPI Backend**: Modern, high-performance API with automatic OpenAPI documentation.
- **Stateful Chat**: Supports conversation history for contextual AI responses.
- **OpenRouter Support**: Simplified model string access (`openrouter:mistralai/mistral-nemo`).
- **Interactive CLI**: A polished terminal chat client powered by **Rich**.
- **Modern Python**: Built with Python 3.13+ and `uv`.

## 🛠️ Prerequisites

- [uv](https://github.com/astral-sh/uv) installed.
- An [OpenRouter API Key](https://openrouter.ai/).

## ⚙️ Setup

1. **Clone and Install**:
```bash
uv sync
```

2. **Configure Environment**:
Create a `.env` file in the root directory:
```env
OPENROUTER_API_KEY=your_key_here
```

## 🏃 Running the Project

### Interactive CLI Chat
Experience the agent directly in your terminal:
```bash
uv run python agent/chat_agent.py
```

### FastAPI Server
Start the API with live reload:
```bash
uv run fastapi dev
```

The API will be available at:
- **Server**: [http://127.0.0.1:8000](http://127.0.0.1:8000)
- **Documentation**: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## 📡 API Endpoints

### `POST /chat`
Send a message and receive a stateful response.

**Request Body:**
```json
{
  "message": "Hello!",
  "history": []
}
```

**Response:**
```json
{
  "response": "Hi there! How can I help you today?",
  "new_history": [...]
}
```

## 🏗️ Project Structure

- `main.py`: FastAPI application and route definitions.
- `agent/`:
    - `setup.py`: Shared agent configuration.
    - `chat_agent.py`: Interactive CLI chat implementation.
    - `basic_agent.py`: Simple stateless agent example.
- `pyproject.toml`: Project metadata and dependencies.
