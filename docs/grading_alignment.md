# Grading Alignment

## 1. Strategic Value and Business Logic

### Business problem
Service information is fragmented across structured and unstructured sources.

### Current-state inefficiency
Managers search systems and documents manually, reconcile counts, synthesize notes, and prepare briefs.

### Strategic value
ServicePulse AI changes the workflow from searching for information to validating and acting on grounded intelligence.

### Why GenAI is appropriate
The model supports natural-language retrieval, synthesis, summarization, and recommendation prose across heterogeneous records. It is not used to calculate metrics.

### Deterministic versus generative functions
pandas performs metrics and comparisons. Retrieval selects evidence. Template or optional LLM synthesis produces explanations and recommendations.

### Human-in-the-loop boundary
Managers validate evidence and explicitly approve or reject proposed actions.

### Market viability
The pilot could reduce executive preparation effort and improve consistent source-based review. Market success requires security, integration, adoption, and measured outcomes.

### Expected productivity value
The hypothetical annual capacity is $195,000, explicitly presented as potential capacity rather than guaranteed savings.

## 2. Data Integration

### Sources
The project includes service tickets, customer escalations, weekly KPIs, and six Markdown SOP/meeting/data-governance sources.

### Data model
CSV fields preserve records and identifiers. Markdown sections preserve headings and source metadata.

### Retrieval
CSV rows and Markdown sections become documents with source file, source type, record ID, date, customer, and heading metadata.

### Chunking and grounding
Short CSV rows remain individual records. Markdown is split by heading; TF-IDF retrieval returns the most relevant chunks. The LLM receives retrieved context only.

### Citations and confidence
Citations correspond to source labels and retrieved source IDs. Confidence uses retrieval strength, source count, structured support, and conflict.

### Hallucination controls
Minimum relevance, maximum retrieval count, guardrails, false-premise and financial-data checks, prompt-injection refusal, citation validation, and refusal for missing evidence.

### Limitations
The data is synthetic and may be incomplete. TF-IDF may miss semantically similar text. AI output remains probabilistic.

## 3. Stakeholder Readiness

### Intended stakeholders
Operations managers, service delivery leads, customer success, executives, and analytics staff.

### Pilot workflow
Stakeholders use dashboard, Ask, Analyze, Brief, Act, Evidence, Governance, and feedback areas.

### Stability
Demo Mode is fully local, loading and empty states are visible, and source filtering remains available if some data is absent.

### Tests
The project includes unit tests and 12 stakeholder test scenarios.

### Feedback
The Pilot Feedback page writes non-sensitive observations to local CSV data.

### Success targets
Targets include 50% brief-time reduction, 95% grounding and citation accuracy, 90% known-risk detection, under 5% unsupported claims, 4.0/5 usefulness, and 70% positive recommendation disposition. These are targets, not achieved results.

### Iteration plan
Measure pilot results, review false positives and unsupported claims, improve retrieval and source coverage, then add controlled production integrations.
