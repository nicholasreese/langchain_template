# LangChain OpenAI-Compatible Client

This project demonstrates how to use LangChain with an OpenAI-compatible API endpoint.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set environment variables (optional):
```bash
export OPENAI_BASE_URL="https://your-endpoint.com/v1"
export OPENAI_MODEL="your-model-name"
export OPENAI_API_KEY="your-api-key"
```

## Usage

Run the main script:
```bash
python3 main.py
```

## What This Code Does

The script creates a simple LangChain chain that:
1. Takes a question as input
2. Sends it to an OpenAI-compatible API endpoint
3. Returns the response

## Recent Corrections Made

The original code had several issues that have been fixed:

1. **Missing Dependencies**: Added proper error handling for missing packages
2. **Connection Issues**: Added connection testing before attempting to use the LLM service
3. **Hardcoded Values**: Made the base URL and model configurable via environment variables
4. **Error Handling**: Added comprehensive error handling with helpful error messages
5. **Graceful Degradation**: The script now exits gracefully when the external service is unavailable

## Troubleshooting

If you get connection errors:

1. **Check your local LLM service**: Make sure it's running on localhost:1234
2. **Verify ngrok tunnel**: Ensure your ngrok tunnel is active and accessible
3. **Check BASE_URL**: Verify the endpoint URL is correct
4. **Use environment variables**: Set OPENAI_BASE_URL to point to a working endpoint

## Example Output

When working correctly:
```
Attempting to connect to: https://your-endpoint.com/v1
Using model: your-model-name

--- Answer ---
[LLM response here]
```

When there are connection issues:
```
Warning: Cannot reach https://your-endpoint.com/v1
The ngrok tunnel may be down or the local service may not be running.
Please check if your local LLM service is running on localhost:1234

--- Error ---
Failed to create LLM client. Please check:
1. Your local LLM service is running on localhost:1234
2. Your ngrok tunnel is active and accessible
3. The BASE_URL is correct
```

