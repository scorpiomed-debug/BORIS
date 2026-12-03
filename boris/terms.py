"""
Display names (what the user sees) for internal BORIS field names.

The internal names (e.g. "subject", "modifier") are stored in project files and used
in code, so they must NOT change. Only the text shown on screen is mapped here.
Keep this list as the single glossary for the Index Case vocabulary.
"""

DISPLAY_NAMES: dict = {
    "subject": "Player",
    "modifier": "Qualifier",
    "behavior": "Event",
}


def label(field_name: str) -> str:
    """
    return the text to show on screen for an internal field name
    """
    return DISPLAY_NAMES.get(field_name, field_name.capitalize())
