from pathlib import Path
import csv
from datetime import datetime

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "data" / "audit_log.csv"


def log_event(question, mode, retrieved_ids, confidence, refused, feedback=""):
    AUDIT.parent.mkdir(parents=True, exist_ok=True)
    exists = AUDIT.exists() and AUDIT.stat().st_size > 0
    row = {
        "Timestamp": datetime.now().isoformat(timespec="seconds"),
        "User Question": question[:1500],
        "Operating Mode": mode,
        "Retrieved Source IDs": "|".join(retrieved_ids),
        "Confidence Label": confidence,
        "Refused": str(refused),
        "Feedback": feedback[:500],
    }
    try:
        with AUDIT.open("a", newline="", encoding="utf-8") as handle:
            try:
                import fcntl
                fcntl.flock(handle.fileno(), fcntl.LOCK_EX)
                locked = True
            except (ImportError, AttributeError):
                locked = False
            writer = csv.DictWriter(handle, fieldnames=row.keys())
            if not exists:
                writer.writeheader()
            writer.writerow(row)
            handle.flush()
            if locked:
                fcntl.flock(handle.fileno(), fcntl.LOCK_UN)
    except OSError:
        return
