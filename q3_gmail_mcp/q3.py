import os
from dotenv import load_dotenv
from typing import TypedDict

from langgraph.graph import StateGraph, END
from langchain_groq import ChatGroq
from langchain_mcp_adapters.client import MultiServerMCPClient

load_dotenv()


llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0
)

class EmailState(TypedDict):
    sender_name: str
    recipient_email: str
    recipient_name: str
    context: str
    email_draft: str
    approved: bool
    iterations: int


def draft_node(state):
    prompt = f"""
Write a professional cold email.

Sender Name:
{state["sender_name"]}

Recipient Name:
{state["recipient_name"]}

Context:
{state["context"]}

Requirements:
1. Include subject line
2. Professional greeting
3. Main body
4. Closing
5. Use sender name "{state["sender_name"]}" in signature
6. DO NOT use placeholders like [Your Name]
7. DO NOT leave bracketed text

Keep it concise and professional.
"""

    response = llm.invoke(prompt)

    return {
        "email_draft": response.content
    }

def review_node(state):
    draft = state["email_draft"]
    iterations = state["iterations"] + 1

    word_count = len(draft.split())

    approved = (
    word_count > 80 and
    state["recipient_name"] in draft and
    "[Your Name]" not in draft and
    "[" not in draft
    )

    print("\n---- REVIEW ----")
    print("Words:", word_count)
    print("Approved:", approved)

    return {
        "approved": approved,
        "iterations": iterations
    }

def route(state):
    if state["approved"]:
        return "send"
    return "draft"


async def send_node(state):
    client = MultiServerMCPClient(
        {
            "gmail": {
                "command": "npx",
                "args": ["@gongrzhe/server-gmail-autoauth-mcp"],
                "transport": "stdio",
            }
        }
    )

    tools = await client.get_tools()

    print("Available tools:")
    for tool in tools:
        print(tool.name)

    gmail_tool = next(tool for tool in tools if tool.name == "send_email")

    body = state["email_draft"]
    body = body.replace("[Your Name]", state["sender_name"])

    result = await gmail_tool.ainvoke({
    "to": [state["recipient_email"]],
    "subject": "AI Intern Opportunity Inquiry",
    "body": body
    })

    print("Tool response:", result)


builder = StateGraph(EmailState)

builder.add_node("draft", draft_node)
builder.add_node("review", review_node)
builder.add_node("send", send_node)

builder.set_entry_point("draft")

builder.add_edge("draft", "review")

builder.add_conditional_edges(
    "review",
    route,
    {
        "draft": "draft",
        "send": "send"
    }
)

builder.add_edge("send", END)

graph = builder.compile()

initial_state = {
    "sender_name": "Abhijeet Dewanda",
    "recipient_email": "soumyasaha720@gmail.com",
    "recipient_name": "Soumya Saha",
    "context": """
I am a 3rd year student at IIT Bombay with strong interest in AI engineering.

I have experience in Python, machine learning, deep learning,
LangGraph, LLM applications and agentic AI systems.

I am looking for AI Engineer or AI Intern opportunities.
""",
    "email_draft": "",
    "approved": False,
    "iterations": 0
}

import asyncio

final_state = asyncio.run(graph.ainvoke(initial_state))

print(final_state)