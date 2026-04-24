from pydantic_ai import Agent
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Define the agent instance for reuse across CLI and API
agent = Agent(
    'openrouter:mistralai/mistral-nemo',
    instructions='You are a friendly and helpful chat assistant. Keep your responses engaging and use markdown formatting.',
)
