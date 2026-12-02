# ServicePulse AI

**Tagline:** From Operational Noise to Executive Action

ServicePulse AI is a pilot-ready, human-in-the-loop Streamlit decision-support application for service-delivery leaders. It combines deterministic operational analytics with local retrieval and optional OpenAI or Azure OpenAI synthesis.

## Business problem

Operational evidence is fragmented across service tickets, escalation records, KPIs, meeting notes, and SOPs. Managers spend substantial time gathering, comparing, and briefing from these sources.

## Why GenAI is appropriate

GenAI is used for grounded synthesis, summarization, explanation, classification, and recommendation drafting. pandas and application code perform counts, percentages, rankings, trends, and comparisons. Conventional dashboards and queries cannot synthesize unstructured records and SOP text in natural language.

## Features

- Executive dashboard with deterministic KPIs and Plotly trends
- Natural-language Ask interface
- Evidence-based Analyze mode
- Markdown executive brief generation and download
- Human-review action plan
- Evidence explorer
- Business Value and Governance pages
- Local pilot feedback and audit logging
- Demo Mode that works without an API key

## Architecture

```text
CSV and Markdown sources
  -> retrieval document/chunk creation
  -> TF-IDF cosine similarity
  -> relevance threshold
  -> deterministic metrics and template synthesis
  -> optional grounded LLM synthesis
  -> citation and confidence presentation
  -> audit log
```

## Installation

### macOS/Linux

```bash
cd servicepulse-ai
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

### Windows

```bat
cd servicepulse-ai
py -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

Open the local URL shown by Streamlit.

## Demo Mode

Demo Mode is enabled by default. It does not require credentials and uses TF-IDF retrieval plus structured, template-based responses.

## AI Mode

1. Copy `.env.example` to `.env`.
2. For OpenAI, set `LLM_PROVIDER=openai`, `OPENAI_API_KEY`, and `OPENAI_MODEL`.
3. For Azure OpenAI, set `LLM_PROVIDER=azure`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_DEPLOYMENT`, and `AZURE_OPENAI_API_VERSION`.
4. Disable the Demo Mode toggle in the sidebar.

Never commit `.env`. The application does not expose credentials.

## Tests

```bash
pip install pytest
pytest -q
```

Additional stakeholder procedures are in `tests/stakeholder_test_scenarios.md`.

## Pilot instructions

1. Demonstrate the synthetic-data banner and dashboard.
2. Run the example Ask questions.
3. Open source citations and Evidence Explorer records.
4. Generate an analysis and executive brief.
5. Create actions and demonstrate approve, reject, and edit.
6. Submit non-sensitive feedback.
7. Review the audit log and Governance page.

## Data and limitations

The application uses clearly labeled synthetic data. It may not establish root cause, financial impact, real owners, or real deadlines. Correlation must not be interpreted as confirmed causation.

## Pre-pilot audit

The project includes syntax compilation, unit tests, stakeholder scenarios, citation checks, guardrail checks, data/column checks, and a running Streamlit smoke check. Run `python -m compileall -q app.py components services tests` and `pytest -q` before each demonstration.

## Known limitations

- TF-IDF is an in-process local fallback, not a semantic vector database.
- AI Mode depends on API availability and valid credentials.
- Feedback and audit writes are local.
- There is no production identity or role-based access control.
- The pilot should not be used for prohibited high-impact decisions.

## Troubleshooting

- **Streamlit cannot start:** Activate the virtual environment and reinstall requirements.
- **No data appears:** Run `python scripts_seed_data.py`.
- **AI Mode is unavailable:** Set valid environment variables or remain in Demo Mode.
- **Retrieval has no sources:** Broaden the question or verify that source files exist.
- **Write errors:** Confirm the local `data` directory is writable.

## Future roadmap

Production authentication, controlled data connectors, semantic indexing, stronger audit controls, human-approval workflows, and measured pilot evaluation.
