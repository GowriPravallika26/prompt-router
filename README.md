# prompt-router

This project implements an LLM-powered prompt router that classifies user intent
and routes requests to specialized AI personas.

Supported Intents:
- code
- data
- writing
- career
- unclear

Features:
- Intent classification using an LLM
- Expert persona prompts
- Routing system for responses
- JSON logging of all requests
- Error handling for invalid LLM responses

Run the project:

python main.py