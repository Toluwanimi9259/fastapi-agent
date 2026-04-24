from pydantic_ai import Agent, ModelMessage
import os
from dotenv import load_dotenv
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.prompt import Prompt

# Import the shared agent instance
from agent.setup import agent

# Initialize rich console
console = Console()

def chat():
    console.print(Panel("[bold green]Chat Agent Started![/bold green]\nType [bold red]'exit'[/bold red] or [bold red]'quit'[/bold red] to end the session.", title="Pydantic AI Chat", border_style="blue"))
    
    # Store conversation history
    history: list[ModelMessage] = []
    
    while True:
        try:
            # Get user input
            user_input = Prompt.ask("\n[bold cyan]You[/bold cyan]")
            
            if user_input.lower() in ['exit', 'quit', 'bye']:
                console.print("[bold yellow]Goodbye![/bold yellow]")
                break
            
            # Run the agent with history
            with console.status("[bold green]Agent is thinking...[/bold green]"):
                result = agent.run_sync(user_input, message_history=history)
            
            # Update history with last 10 messages (includes user message and agent response)
            history = result.all_messages()[-10:]
            
            # Display response
            console.print("\n[bold blue]Agent:[/bold blue]")
            console.print(Markdown(result.output))
            
        except Exception as e:
            console.print(f"\n[bold red]Error:[/bold red] {e}")
            break

if __name__ == '__main__':
    chat()
