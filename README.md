# FastAPI Pydantic AI Agent

A production-ready template combining **FastAPI** and **Pydantic AI** to build stateful chat agents. This project uses **OpenRouter** for model access and **uv** for high-performance dependency management.

## 🚀 Features

- **Pydantic AI Integration**: Leverages Pydantic AI for structured, type-safe agent interactions.
- **FastAPI Backend**: Modern, high-performance API with automatic OpenAPI documentation and CORS enabled.
- **Stateful Chat**: Supports conversation history for contextual AI responses.
- **Frontend Dashboard**: Includes a sleek, responsive HTML/JS frontend to interact with the agent.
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
Copy the example environment file and add your OpenRouter key:
```bash
cp .env.example .env
```
Update `.env` with your `OPENROUTER_API_KEY`.

## 🏃 Running the Project

### FastAPI Server (Production/API)
Start the API with live reload:
```bash
uv run fastapi dev --port 1289
```

The API will be available at:
- **Server**: [http://127.0.0.1:1289](http://127.0.0.1:1289)
- **Documentation**: [http://127.0.0.1:1289/docs](http://127.0.0.1:1289/docs)

### Frontend Chat Dashboard
Simply open **`index.html`** in your browser. (Note: The backend must be running on port `1289` for the frontend to connect).

### Interactive CLI Chat
Experience the agent directly in your terminal:
```bash
uv run python agent/chat_agent.py
```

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

## 🏗️ Project Structure

- `main.py`: FastAPI application and route definitions.
- `index.html`: Responsive frontend dashboard.
- `agent/`:
    - `setup.py`: Shared agent configuration.
    - `chat_agent.py`: Interactive CLI chat implementation.
    - `basic_agent.py`: Simple stateless agent example.
- `pyproject.toml`: Project metadata and dependencies.
- `.env.example`: Template for environment variables.
