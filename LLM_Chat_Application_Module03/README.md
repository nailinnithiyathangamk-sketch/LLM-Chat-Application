# Nova AI Chat — Module 03

A beginner-friendly LLM chat application built with Python, Flask, HTML, CSS and JavaScript.

## Features
- Connects to an LLM through the OpenAI API.
- Accepts user input and displays AI responses.
- Keeps conversation history during the current browser session.
- Supports custom system instructions.
- Optional JSON response mode.
- Displays prompt, completion and total token usage.
- Handles missing keys, authentication errors, rate limits and API errors.
- Limits history and output length to help manage token usage and API cost.

## Run locally
1. Install Python 3.10 or newer.
2. Open a terminal in this project folder.
3. Install dependencies:
   `pip install -r requirements.txt`
4. Set environment variables (never paste your key into source code):
   - Windows PowerShell:
     `$env:OPENAI_API_KEY="your_secret_key"`
     `$env:OPENAI_MODEL="gpt-4o-mini"`
   - macOS/Linux:
     `export OPENAI_API_KEY="your_secret_key"`
     `export OPENAI_MODEL="gpt-4o-mini"`
5. Start:
   `python app.py`
6. Open `http://127.0.0.1:5000`.

## Deploy on Render
1. Push this folder to a GitHub repository.
2. Sign in to Render and choose **New + → Web Service**.
3. Connect the GitHub repository.
4. Use build command: `pip install -r requirements.txt`
5. Use start command: `gunicorn app:app`
6. In Render → Environment, add `OPENAI_API_KEY` with your own API key. Keep it secret.
7. Add `OPENAI_MODEL` with value `gpt-4o-mini`.
8. Deploy and open the generated `onrender.com` URL.

## Security and cost notes
- The API key is read only by the Python server from an environment variable. Do not commit `.env` files or keys to GitHub.
- API usage may incur charges. The app caps each answer at 500 output tokens and sends at most the latest 12 chat messages.
- Token counts are shown after successful API calls. Actual pricing depends on the selected model and current provider rates.
- AI output can be incorrect; verify important information.

## Module 03 coverage
1. LLM API connection and authentication through environment variables.
2. Conversation history and system/user/assistant message roles.
3. Model parameters, structured JSON response mode and token usage.
4. Error handling and basic cost controls.
5. A simple chat application UI.
