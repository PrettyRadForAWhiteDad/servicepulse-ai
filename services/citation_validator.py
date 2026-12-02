import re


def labels_for(retrieved):
    return [item["citation"] for item in retrieved]


def validate_citations(text, retrieved):
    allowed = set(labels_for(retrieved))
    cited = set(re.findall(r"\[[^\]]+\]", text))
    if not cited:
        return False, ["No citation label supplied"]
    unsupported = sorted(cited - allowed)
    return not unsupported, unsupported
