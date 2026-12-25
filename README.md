# Retro → Actions

Turn messy sprint retrospective notes into a prioritised list of action items: action, owner role, priority and a suggested due date.

![Retro to Actions screenshot](assets/screenshot.png)

## Why I built this

Retros often end with good discussion and vague follow-up: "someone should look at this". This app takes the raw notes and turns them into clear next steps with owners and dates, so the team leaves with a plan instead of a wall of sticky notes.

I'm an IT project manager and agile coach learning to build small apps with AI. This is project 1 of my portfolio.

## What it does

- Paste retro notes (or load the included sample)
- An LLM extracts action items and:
  - skips things that simply went well and items the team parked
  - merges duplicates
  - writes each action as a concrete next step
  - suggests an owner **role** (never a person's name)
  - sets priority (high / med / low) and a due date
- Results appear as cards with a priority chart, plus a table you can download as CSV

## How it works

1. **Prompt as spec.** The system prompt defines the rules (what to skip, priority definitions, due-date ranges) like acceptance criteria.
2. **Structured output.** The model returns JSON, not free text.
3. **Validation in code.** Python checks every field before showing it: unknown priorities fall back to "med", and due dates are kept within a fixed range per priority (high 2–5 days, med 7–14, low 14–30) even if the model ignores the prompt.
4. **Friendly errors.** Empty input, too-long input, missing or rejected API key, rate limits and network problems each show a clear message instead of a crash.

## Tech stack

- Python + [Streamlit](https://streamlit.io) (single file `app.py`)
- [Groq](https://groq.com) API, model `openai/gpt-oss-20b` (free tier)
- pandas for the table and CSV export

## Security and privacy

- **API key** is loaded from a `.env` file (locally) or Streamlit secrets (when deployed). It is never in the code, and `.env` is in `.gitignore`.
- **Pre-commit checks** run before every commit: `detect-secrets`, `bandit` (Python security scan), and a custom rule that blocks anything shaped like a Groq key. The key-blocking rule was tested with a fake key before the first commit.
- **Dependencies** are checked with `pip-audit`.
- **AI output is escaped** before it is displayed, so text in the notes can't inject HTML or scripts into the page.
- **Input is capped** at 8,000 characters to protect the free-tier quota.
- **No external fonts or tracking.** The app uses Streamlit's built-in font and has usage statistics turned off. The background illustration is an original SVG served by the app itself.
- **Your notes** are sent to Groq to generate the action items. This app doesn't store them, and Zero Data Retention is enabled on the Groq account. Still, leave out names and confidential details.

## Known limitations

- **Results vary between runs.** The same notes can produce slightly different priorities or wording. That's normal for LLMs; the code keeps dates and priorities within sensible bounds.
- **Prompt injection can't be fully prevented** in any app that sends user text to an LLM. Here the impact is limited: the app has no tools, database or other users' data, so the worst case is an odd-looking table.
- **Free-tier rate limits** apply. If many people use it at once, you may see "limit reached, try again in a minute".
- Owner roles are suggestions. The team still decides who does what.

## Run it locally

You need Python 3.10+ and a free Groq API key from [console.groq.com](https://console.groq.com).

```bash
git clone <this-repo-url>
cd retro-to-actions
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt  # or: uv pip install -r requirements.txt
```

Create a file called `.env` in the project folder:

```
GROQ_API_KEY=your-key-here
```

Then run:

```bash
streamlit run app.py
```

Optional, for contributors (security checks before each commit):

```bash
pip install -r requirements-dev.txt
pre-commit install
```

## Roadmap

- v2: tighter wording for already-agreed decisions, wider table layout
- Next projects: dependency mapper from CSV, STAR interview coach, user story checker

---

Built by Priyanka Mane, IT project manager and agile coach.

## License

Copyright 2026 Priyanka Mane. Free for noncommercial use under the [PolyForm Noncommercial License 1.0.0](LICENSE). Selling it or using it commercially needs my written permission.

Third-party material, such as fonts, libraries and photos, keeps its own licence.
