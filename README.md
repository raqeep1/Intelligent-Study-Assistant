# Intelligent Study Assistant

A Flask-based student assistant web app that uses the OpenRouter chat API to answer student questions in Arabic.

## Project Overview

The app provides a simple website with:
- a home page
- a chat assistant page
- subject, about, contact, login, and register pages
- a session-based chat history stored in the browser session
- interaction with OpenRouter via `/ask` and `/clear-chat` endpoints

## Files and folders

- `app.py` - main Flask application
- `app1.py` - alternate app version with the same functionality
- `requirements.txt` - Python dependencies
- `.env` - environment variables (API key and optional model override)
- `templates/` - HTML templates for pages
- `static/` - CSS and JavaScript files

## Prerequisites

- Python 3.10 or newer
- An OpenRouter API key

## Setup

1. Open a terminal in the project folder.
2. Create a virtual environment:
   ```powershell
   python -m venv venv
   ```
3. Activate the virtual environment:
   ```powershell
   .\venv\Scripts\Activate.ps1
   ```
4. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
5. Create or edit the `.env` file and add your OpenRouter key:
   ```text
   OPENROUTER_API_KEY=sk-or-...your key...
   OPENROUTER_MODEL=openai/gpt-4o-mini
   ```
   - `OPENROUTER_MODEL` is optional. If not set, the app uses `openai/gpt-4o-mini` by default.

## Running the app

Start the server with:
```powershell
python app.py
```

Then open your browser at:
```
http://127.0.0.1:5000
```

## Using the app

- Visit the chat page.
- Enter a question in Arabic.
- Click `إرسال` to send it to the assistant.
- Click `مسح المحادثة` to clear the chat history.

## Notes

- `app1.py` is an alternate version of the same app.
- The application is intended for local development and testing.
- Do not expose the `.env` file or your OpenRouter API key publicly.
