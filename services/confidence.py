def determine_confidence(retrieved, direct_structured_support=False, conflict=False):
    if not retrieved:
        return "INSUFFICIENT EVIDENCE"
    scores = [item["score"] for item in retrieved]
    strong = sum(score >= 0.18 for score in scores)
    if conflict:
        return "LOW CONFIDENCE"
    if len(retrieved) >= 2 and strong >= 2 and direct_structured_support:
        return "HIGH CONFIDENCE"
    if scores and scores[0] >= 0.18:
        return "MEDIUM CONFIDENCE"
    return "LOW CONFIDENCE"
