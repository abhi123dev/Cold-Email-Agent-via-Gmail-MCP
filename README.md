# AI Cold Email Agent using LangGraph + Gmail MCP

## Project Overview

This project implements an AI-powered cold email agent using **LangGraph**, **Groq LLM**, and **Gmail MCP (Model Context Protocol)**.

The agent accepts recipient details and context, generates a professional cold email, reviews the email quality, and sends the email via Gmail automatically.

This project demonstrates:
- LLM-based content generation
- Agentic workflow using LangGraph
- Conditional looping and decision making
- Real-world tool usage through Gmail MCP

---

## Workflow

The agent follows a graph-based workflow:

```text
Draft Email → Review Email → Send Email
                 ↑
                 |
          Regenerate if poor
```

### Nodes

### 1. Draft Node
Generates a professional cold email using Groq LLM.

Input:
- Sender name
- Recipient name
- Context

Output:
- Email draft

---

### 2. Review Node
Evaluates generated email using simple validation rules.

Checks:
- Email length > 80 words
- Recipient name included
- No placeholder text

If validation fails, the graph loops back to Draft Node.

---

### 3. Send Node
Uses Gmail MCP server to send the approved email via Gmail API.

---

## Tech Stack

- Python 3.10+
- LangGraph
- LangChain
- Groq API
- Gmail MCP Server
- Node.js
- Gmail API (OAuth)

---

## Project Structure

```text
q3_gmail_mcp/
│
├── venv/
├── .env
├── q3.py
├── README.md
```

---

## Installation

### Clone / Create Project

```bash
mkdir q3_gmail_mcp
cd q3_gmail_mcp
```

---

### Create Virtual Environment

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

Linux/Mac:

```bash
python3 -m venv venv
source venv/bin/activate
```

---

### Install Dependencies

```bash
pip install langgraph langchain langchain-groq langchain-mcp-adapters python-dotenv
```

---

## Environment Variables

Create `.env`

```env
GROQ_API_KEY=your_groq_api_key
```

---

## Gmail MCP Setup

Install Gmail MCP server:

```bash
npm install -g @gongrzhe/server-gmail-autoauth-mcp
```

Authenticate Gmail:

```bash
npx @gongrzhe/server-gmail-autoauth-mcp auth
```

Complete Google OAuth in browser.

---

## How It Works

### Initial State Example

```python
initial_state = {
    "sender_name": "Abhijeet Dewanda",
    "recipient_email": "d7913550@gmail.com",
    "recipient_name": "Darsh",
    "context": "Interested in AI Engineer opportunities",
    "email_draft": "",
    "approved": False,
    "iterations": 0
}
```

---

### Run Agent

```bash
python q3.py
```

---

## Sample Output

```text
---- REVIEW ----
Words: 210
Approved: True

Available tools:
send_email
draft_email
read_email
...

Email sent successfully!
```

---

## Features

- AI-generated personalized cold emails
- Automatic email quality review
- Conditional regeneration loop
- Gmail integration using MCP
- Real email sending

---

## Use Cases

This system can be used for:
- Research outreach emails
- Internship applications
- AI Engineer job applications
- Professional networking
- Cold outreach campaigns

---

## Challenges Faced

During implementation, several technical issues were resolved:

- Async LangGraph execution (`invoke` vs `ainvoke`)
- Gmail OAuth configuration
- MCP tool compatibility issues
- Payload format debugging
- Email tool schema validation
- @gptscript-ai/gmail-mcp-server was no longer available on npm, which caused installation failure.

These challenges helped in understanding real-world agent deployment.

---

## Gmail OAuth Authentication

Successfully authenticated Gmail using Google OAuth credentials and granted Gmail API access for email automation through Gmail MCP.

Verification was confirmed by successful Gmail account access after OAuth authentication.

![OAuth Setup](output_gmail.png)

## Conclusion

This project successfully demonstrates an end-to-end AI agent capable of:

1. Reasoning  
2. Iterative refinement  
3. Decision making  
4. Real-world action execution  

By combining LangGraph and Gmail MCP, the system moves beyond simple text generation and performs useful real-world automation.

---

## Author

**Abhijeet Dewanda**  
IIT Bombay  
