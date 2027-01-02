"""Generated from Smithy shape ``com.amazonaws.kafka#TopicReassignment``."""

from typing import Literal, TypeAlias

"""<p>Controls automatic topic reassignment when entering mixed broker mode.</p>"""
TopicReassignment: TypeAlias = Literal[
    "AUTO",
    "MANUAL",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TopicReassignment) -> str:
    return value
