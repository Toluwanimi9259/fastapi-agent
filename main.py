from typing import Annotated
from fastapi import FastAPI, Body
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from pydantic_ai import ModelMessage

# Import the shared agent instance
from agent.setup import agent

app = FastAPI(
    title="Pydantic AI Chat API",
    description="A FastAPI wrapper for the Pydantic AI chat agent.",
    version="0.1.0"
)

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Permits all origins - adjust for production!
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str
    history: list[ModelMessage] = []

class ChatResponse(BaseModel):
    response: str
    new_history: list[ModelMessage]

@app.get("/")
def read_root():
    return {"message": "Pydantic AI Chat API is running", "endpoints": ["/chat"]}

@app.post("/chat")
async def chat_endpoint(
    request: Annotated[ChatRequest, Body(description="The user message and conversation history")]
) -> ChatResponse:
    """
    Process a chat message and return the agent's response along with updated history.
    """
    # Run the agent asynchronously
    result = await agent.run(request.message, message_history=request.history)
    
    return ChatResponse(
        response=result.output,
        new_history=result.all_messages()
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
