# StudyMate AI

A small, open-source study assistant that turns a topic or set of notes into a clear explanation, revision summary, and practice questions using an OpenRouter-compatible chat model.

## Why this project exists

Students often have notes but need help turning them into understandable explanations and quick revision material. StudyMate AI provides a simple command-line workflow for that task.

## Features

- Explain a topic in simple language
- Summarize pasted notes
- Generate practice questions
- Works with OpenRouter-compatible chat APIs
- Keeps API keys in a local `.env` file (never commit secrets)

## Requirements

- Python 3.10+
- An API key from your chosen compatible provider

## Setup

```bash
git clone https://github.com/YOUR-USERNAME/studymate-ai.git
cd studymate-ai
python -m venv .venv
```

Activate the environment:

**Windows PowerShell**
```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies and configure your key:

```bash
pip install -r requirements.txt
copy .env.example .env
```

Open `.env` and add your API key and model name.

## Run

```bash
python app.py
```

Choose an option from the menu and enter a topic or paste your notes.

## Configuration

- `OPENROUTER_API_KEY`: your API key
- `OPENROUTER_MODEL`: model identifier supported by your provider

The default model value is only an example; replace it with a model currently available in your account.

## Privacy and safety

Your prompt is sent to the configured AI provider. Do not paste passwords, private personal information, or confidential material. This project does not store conversation history.

## Current project status

This is an initial prototype. It has no claimed public user count, downloads, or adoption metrics yet. Contributions and feedback are welcome.

## Roadmap

- Add a simple web interface
- Add export to Markdown
- Add language selection
- Add tests and support for more providers

## License

MIT. See [LICENSE](LICENSE).
