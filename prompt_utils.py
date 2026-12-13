"""Utilities for organising prompt-engineering experiments."""

from string import Formatter


def render_template(template: str, **values: str) -> str:
    """Fill a prompt template with values and reject missing placeholders."""
    required = {
        field_name
        for _, field_name, _, _ in Formatter().parse(template)
        if field_name
    }
    missing = required - values.keys()
    if missing:
        raise ValueError(f"Missing template values: {', '.join(sorted(missing))}")
    return template.format(**values)


def validate_experiment(record: dict) -> bool:
    """Check that an experiment has a technique, input, prompt, and response."""
    required = ("technique", "input", "prompt", "response")
    return (
        isinstance(record, dict)
        and all(isinstance(record.get(key), str) and record[key].strip()
                for key in required)
    )


def compare_responses(before: str, after: str) -> dict:
    """Return simple comparison information for two recorded responses."""
    before_words = len(before.split())
    after_words = len(after.split())
    return {
        "before_word_count": before_words,
        "after_word_count": after_words,
        "word_count_change": after_words - before_words,
        "both_present": bool(before.strip()) and bool(after.strip()),
    }
