# Deskussions

**Better conversations start with better questions.**

Deskussions is a lightweight web app that generates conversation starters for
professional and party/social situations.

## Features

- Choose between professional and party/social prompts.
- Generate a random conversation starter.
- Request another prompt without reloading the page.
- Keep prompt selection logic separate from Flask routes.

## Tech stack

- Python
- Flask
- HTML, CSS, and vanilla JavaScript
- pytest for basic tests

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/deskussions.git
cd deskussions
```

Replace `YOUR-USERNAME` with your GitHub username.

### 2. Create and activate a virtual environment

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows PowerShell:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements-dev.txt
```

### 4. Run the app

```bash
python run.py
```

Open http://127.0.0.1:5000 in your browser. Stop the development server with
`Ctrl+C`.

## Run tests

```bash
pytest
```

## Project structure

```text
deskussions/
├── app/
│   ├── data/
│   ├── services/
│   │   └── topic_generator.py
│   ├── static/
│   │   ├── css/
│   │   └── js/
│   ├── templates/
│   ├── __init__.py
│   ├── routes.py
│   └── routes_api.py
├── tests/
├── .env.example
├── .gitignore
├── requirements.txt
├── requirements-dev.txt
└── run.py
```

## Add or edit prompts

For this minimal starter, edit the `TOPICS` dictionary in
`app/services/topic_generator.py`. Add a category key and a list of prompt
strings. The generator currently falls back to party/social prompts if it
receives an unknown category.

## GitHub template repository

To make this repository reusable:

1. Push it to a public GitHub repository named `deskussions`.
2. Open the repository's **Settings**.
3. Under **General**, find the **Template repository** section.
4. Enable **Template repository**.

Other developers can then select **Use this template** to create their own
repository from the starter.

## Development notes

This is a minimal starter, not a production deployment. Flask's debug mode is
enabled for local development only. Before deploying publicly, turn off debug
mode and configure production hosting and environment-specific settings.

## License

MIT. See [LICENSE](LICENSE).
