# main.py
import asyncio
from agents import Agent, Runner, function_tool
from dotenv import load_dotenv
import os

load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))

@function_tool
def check_invoice(invoice_id: str) -> str:
    """Look up an invoice by ID."""
    return f"Invoice {invoice_id}: $49.99, paid on 2026-06-01"

@function_tool
def restart_service(service_name: str) -> str:
    """Restart a named service."""
    return f"{service_name} has been restarted successfully."

billing_agent = Agent(
    name="Billing Agent",
    instructions="You handle billing and invoice questions. Use check_invoice when needed.",
    tools=[check_invoice],
)

tech_agent = Agent(
    name="Technical Agent",
    instructions="You handle technical issues. Use restart_service when needed.",
    tools=[restart_service],
)

triage_agent = Agent(
    name="Triage Agent",
    instructions="Decide if the user's question is about billing or a technical issue, then hand off.",
    handoffs=[billing_agent, tech_agent],
)

async def main():
    result = await Runner.run(triage_agent, "Check invoice INV-1023")
    print(result.final_output)

asyncio.run(main()) 