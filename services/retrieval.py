from pathlib import Path
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from services.llm_service import provider_status

ROOT = Path(__file__).resolve().parent.parent
MIN_SCORE = 0.08


class RetrievalEngine:
    def __init__(self):
        self.documents = self._build_documents()
        texts = [doc["text"] for doc in self.documents]
        self.vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
        self.matrix = self.vectorizer.fit_transform(texts) if texts else None

    def ai_status(self):
        return provider_status()

    def _build_documents(self):
        docs = []
        data_dir = ROOT / "data"
        for csv_name, id_column, source_type in [
            ("service_tickets.csv", "Ticket ID", "ticket"),
            ("customer_escalations.csv", "Escalation ID", "escalation"),
            ("weekly_kpis.csv", "Week", "kpi"),
        ]:
            path = data_dir / csv_name
            if not path.exists():
                continue
            try:
                frame = pd.read_csv(path)
            except (pd.errors.EmptyDataError, pd.errors.ParserError, OSError):
                continue
            required = set(frame.columns)
            id_present = id_column in required
            if not id_present:
                continue
            for _, row in frame.iterrows():
                record_id = str(row[id_column])
                if source_type == "ticket":
                    citation = f"[TICKET-{record_id}]"
                elif source_type == "escalation":
                    record_id = record_id.upper()
                    citation = f"[{record_id}]"
                else:
                    citation = f"[WEEKLY-KPI, {record_id}]"
                text = " | ".join(f"{key}: {value}" for key, value in row.items())
                docs.append({
                    "text": text,
                    "title": f"{source_type.title()} {record_id}",
                    "citation": citation,
                    "source_file": csv_name,
                    "source_type": source_type,
                    "record_id": record_id,
                    "date": str(row.get("Open Date", row.get("Date", row.get("Week", "")))) ,
                    "customer": str(row.get("Customer", "")),
                })

        kb = ROOT / "knowledge_base"
        if kb.exists():
            for path in sorted(kb.glob("*.md")):
                content = path.read_text(encoding="utf-8")
                heading = ""
                for block in content.split("\n## "):
                    if block.startswith("#"):
                        section = block.splitlines()[0].lstrip("# ").strip()
                        body = block
                    else:
                        section = block.splitlines()[0].strip() if block.splitlines() else "General"
                        body = "## " + block
                    heading = section
                    citation_label = path.stem.upper().replace("_", "-")
                    citation = f"[{citation_label}, {heading}]"
                    docs.append({
                        "text": body,
                        "title": f"{path.name}: {heading}",
                        "citation": citation,
                        "source_file": path.name,
                        "source_type": "sop",
                        "record_id": heading,
                        "date": "",
                        "customer": "",
                    })
        return docs

    def retrieve(self, query, max_results=5):
        if self.matrix is None or not query:
            return []
        query_vector = self.vectorizer.transform([query])
        scores = cosine_similarity(query_vector, self.matrix)[0]
        ranked = sorted(
            [(float(scores[i]), doc) for i, doc in enumerate(self.documents)],
            key=lambda pair: pair[0],
            reverse=True,
        )
        results = []
        for score, doc in ranked[:max_results]:
            if score >= MIN_SCORE:
                result = dict(doc)
                result["score"] = score
                results.append(result)
        return results
