# Pickles

A study project for [Boot.dev](https://www.boot.de)

The task was to build an AI agent using the Google Gemini API in python.

From the course description:

"Build an LLM-powered command-line program capable of reading, updating, and running Python code using the Gemini API. Learn how LLM's and agentic coding tools work."

[Link to course](https://www.boot.dev/courses/build-ai-agent-python)

## Getting Started

Clone this repo then from the project directory:

```bash
uv venv && uv sync --locked
```

### Running the agent against the sample "calculator" app

```bash
uv run main.py "Run all test cases and tell me the result" --verbose
```

