# Codex Evidence Pack — DavaCheck

## Project

**DavaCheck - Save Money on Medicines**

## Codex Contribution Statement

This project was created and iteratively improved with assistance from OpenAI Codex in the Codex workspace.

## Repository Evidence

The following files document the project and its development:

- [`app.py`](app.py) — Streamlit application source code.
- [`medicines.csv`](medicines.csv) — Medicine data used by the application.
- [`AGENTS.md`](AGENTS.md) — DavaCheck-specific instructions used to guide future Codex work.
- [`README.md`](README.md) — Project overview, features, disclaimer, and setup instructions.
- [`requirements.txt`](requirements.txt) — Python dependencies for running the app.

## Features Implemented

- Medicine search using data from `medicines.csv`.
- Brand price vs Generic price comparison.
- Top 5 money-saving medicines.
- Category filtering.
- Brand vs Generic price chart with a fallback when Plotly is unavailable.
- Expiry Checker with Safe, Expiring Soon, and Expired statuses.
- Fake Medicine Report form saving submissions to `reports.csv`.
- Simple Hindi-English user interface for Indian users.
- Medical disclaimer shown in the project documentation.

## Development Notes

- The app was adapted to avoid a Pandas/NumPy CPU compatibility error.
- CSV reading and report writing use Python's built-in `csv` module.
- Plotly is optional at runtime; the app falls back to Streamlit's chart if Plotly is unavailable.

## Verification

To reproduce the project locally:

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Important Limitation

These repository files are supporting evidence of Codex-assisted development. They are not a cryptographic proof of authorship. For stronger verification, preserve the Codex conversation/export, repository commit history, or a screen recording showing the Codex development workflow.
