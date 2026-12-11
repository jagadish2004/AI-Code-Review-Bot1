# AI Code Review Bot

A beginner-friendly web application built with **Python, Flask, HTML, CSS, and JavaScript**. It accepts pasted code or source files, checks for common security patterns, and produces a code review.

## Features

- Paste code or upload a source file.
- AI-powered review using the OpenAI API when an API key is configured.
- Offline fallback review when no API key is configured.
- Basic security-pattern scan.
- Review score, issue list, suggestions, and improvement notes.
- SQLite review history.
- Responsive browser interface.

## Project structure

```text
AI-Code-Review-Bot/
├── analyzer/
│   ├── __init__.py
│   ├── db.py
│   ├── reviewer.py
│   └── security_checker.py
├── static/
│   ├── css/style.css
│   └── js/app.js
├── templates/index.html
├── tests/test_security_checker.py
├── uploads/.gitkeep
├── .env.example
├── .gitignore
├── app.py
└── requirements.txt
```

## Requirements

- Python 3.10 or newer
- pip
- Optional: an OpenAI API key for AI-powered reviews

## Run on Windows (PowerShell)

1. Extract the ZIP file.
2. Open the extracted `AI-Code-Review-Bot` folder in VS Code.
3. Open Terminal in VS Code and run:

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

If PowerShell blocks activation, run this for the current terminal only:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

4. Optional AI setup:

```powershell
Copy-Item .env.example .env
```

Open `.env` and add your own API key after `OPENAI_API_KEY=`. Keep `.env` private and never upload it to GitHub. Without a key, the app uses its basic offline review.

5. Start the app:

```powershell
python app.py
```

6. Open this address in your browser:

`http://127.0.0.1:5000`

## Run tests

```powershell
pytest
```

## Important notes

- The offline reviewer is a simple demonstration, not a complete static-analysis engine.
- The security checker uses pattern matching and can produce false positives or miss vulnerabilities. It is not a substitute for professional security testing.
- The AI response is advisory. Review suggestions and test code before using it.
- Uploaded code is processed for the review request; this starter project does not save uploaded source files.
- Do not expose the Flask development server publicly. For deployment, use a production WSGI server, set a strong secret key, add authentication, and configure upload and request limits.
