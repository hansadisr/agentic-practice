# main.py
import os
from dotenv import load_dotenv
from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langchain_openai import ChatOpenAI

load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))

llm = ChatOpenAI(model="gpt-4o-mini")

class State(TypedDict):
    messages: Annotated[list, add_messages]
    attempts: int

def draft_email(state: State):
    response = llm.invoke([{"role": "user", "content": "Write a short, polite email asking a colleague for a project update."}])
    print(f"\n--- Draft attempt {state['attempts'] + 1} ---\n{response.content}")
    return {"messages": [response], "attempts": state["attempts"] + 1}

def check_politeness(state: State):
    last_draft = state["messages"][-1].content
    check = llm.invoke([{"role": "user", "content": f"Is this email polite and professional? Reply ONLY 'yes' or 'no'.\n\n{last_draft}"}])
    print(f"Politeness check: {check.content}")
    if "yes" in check.content.lower() or state["attempts"] >= 3:
        return END
    return "draft_email"   # loop back!

graph = StateGraph(State)
graph.add_node("draft_email", draft_email)
graph.add_edge(START, "draft_email")
graph.add_conditional_edges("draft_email", check_politeness)
app = graph.compile()

result = app.invoke({"messages": [], "attempts": 0})
print("\n--- FINAL RESULT ---")
print(result["messages"][-1].content)