from services.citation_validator import validate_citations


def test_rejects_unknown_citation():
    retrieved = [{"citation": "[TICKET-1001]", "text": "test"}]
    valid, unsupported = validate_citations("See [TICKET-9999].", retrieved)
    assert not valid
    assert unsupported == ["[TICKET-9999]"]


def test_rejects_answer_without_citation():
    retrieved = [{"citation": "[TICKET-1001]", "text": "test"}]
    valid, unsupported = validate_citations("The SLA declined.", retrieved)
    assert not valid
    assert unsupported == ["No citation label supplied"]
