from pydantic_ai import Agent
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

from rich.console import Console
from rich.markdown import Markdown

# Initialize rich console
console = Console()

# Define a basic agent using OpenRouter directly via the model string
# Pydantic AI will look for the OPENROUTER_API_KEY environment variable automatically.
agent = Agent(
    'openrouter:mistralai/mistral-nemo',
    instructions='You are a helpful and concise assistant. Reply in markdown format with bold text or lists where appropriate.',
)

def main():
    # Run the agent synchronously for a quick test
    # Ensure you have 'OPENROUTER_API_KEY' set in your .env file
    try:
        response = agent.run_sync('Hello! Briefly describe what you can do.')
        # Render the output as markdown using rich
        console.print("\n[bold blue]Agent Response:[/bold blue]")
        console.print(Markdown(response.output))
    except Exception as e:
        console.print(f"[bold red]Error running agent:[/bold red] {e}")
        console.print("\nNote: Make sure [yellow]OPENROUTER_API_KEY[/yellow] is set in your .env file.")

if __name__ == '__main__':
    main()
