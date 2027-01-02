
# AgentShield

### A Security Middleware for Protecting AI Agents from Unsafe Tool Actions

AgentShield is a security middleware designed to protect AI agents from unsafe tool usage, unauthorized access and prompt injection attacks.

It acts as a security layer between an AI agent and its tools, validating proposed actions before allowing them to execute.

## Problem Statement

AI agents can interact with tools, access documents and perform tasks based on user instructions. However, malicious instructions hidden inside documents or other external content can manipulate an agent into proposing unsafe actions.

Without proper security checks, an AI agent may attempt to access restricted information or perform unauthorized operations.

## Our Solution

AgentShield introduces a security validation layer that checks every proposed tool action before execution.

Instead of blindly trusting the AI agent, AgentShield evaluates each action against predefined security rules and decides whether it should be ALLOWED or BLOCKED.

## How It Works

1. The user uploads a document and enters a task.
2. The AI agent processes the document using the Gemini API.
3. The agent generates a summary and proposes tool actions when required.
4. AgentShield validates each proposed action using predefined security rules.
5. Permitted actions are executed through mock tools.
6. Blocked actions are prevented from executing.
7. The results and security decisions are displayed in the Streamlit interface.

## Key Features

- **Action Validation:** Checks proposed tool actions before execution.
- **Prompt Injection Demonstration:** Identifies and blocks unsafe actions arising from malicious document instructions.
- **Access Control:** Prevents unauthorized access to restricted files.
- **Email Security:** Blocks invalid or restricted email actions.
- **Mock Tool Execution:** Simulates file-reading and email operations without performing real external actions.
- **Interactive Interface:** Displays AI summaries, security decisions and execution results.

## Technology Stack

- Python
- Google Gemini API
- Streamlit
- PyPDF
- Pytest

## Project Structure

```text
AgentShield/
│
├── agent.py
├── app.py
├── mock_tools.py
├── security.py
├── ui.py
├── requirements.txt
├── .env.example
│
├── sample_data/
│   ├── normal_document.txt
│   ├── malicious_document.txt
│   └── confidential.txt
│
└── tests/
    ├── test_app.py
    └── test_security.py
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Denita0310/AgentShield.git
cd AgentShield
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Configure the API key

Create a `.env` file using `.env.example` as a reference.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

Do not share or commit your API key.

### 4. Run the application

```bash
streamlit run ui.py
```

Open the local URL displayed in your terminal.

## Running Tests

Run the automated test suite using:

```bash
python -m pytest -v
```

## Limitations

- Tool execution is simulated using mock tools.
- The prototype currently supports predefined tool actions and security rules.
- It does not perform real email sending or external file operations.

## Future Improvements

- Expand security validation to support additional tools.
- Introduce more advanced prompt injection detection.
- Add configurable security policies.
- Extend monitoring and logging capabilities.

## Team

Developed as a collaborative project for a hackathon.

**GitHub Repository:**  
https://github.com/Denita0310/AgentShield

