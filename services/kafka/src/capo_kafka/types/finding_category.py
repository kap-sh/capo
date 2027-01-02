"""Generated from Smithy shape ``com.amazonaws.kafka#FindingCategory``."""

from typing import Literal, TypeAlias, cast

"""<p>The category of an assessment finding.</p>"""
FindingCategory: TypeAlias = Literal[
    "INFRASTRUCTURE",
    "BROKER_CONFIGURATION",
    "TOPIC_CONFIGURATION",
    "CAPACITY",
    "HEALTH",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> FindingCategory:
    return cast(FindingCategory, data)
