# Architecture

The app is organized into Streamlit components and services. CSV and Markdown sources are loaded into in-process pandas structures and retrievable documents. TF-IDF cosine similarity creates a deterministic fallback retrieval index. Dashboards and metrics use direct pandas calculations. OpenAI or Azure OpenAI receives only retrieved context and a grounded system prompt when enabled. Citation labels, confidence rules, guardrails, and audit logging wrap the generation process.
