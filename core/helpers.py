def format_bp(sbp: int, dbp: int) -> str:
    return f"{sbp}/{dbp} mmHg"


def humanize(text: str) -> str:
    return text.replace("_", " ").title()