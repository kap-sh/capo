"""Generated from Smithy shape ``com.amazonaws.kafka#TopicReassignment``."""

from typing import Literal, TypeAlias, cast

"""<p>Controls automatic topic reassignment when entering mixed broker mode.</p>"""
TopicReassignment: TypeAlias = Literal[
    "AUTO",
    "MANUAL",
]


# --- restJson1 ser/de ---
def serialize_json(value: TopicReassignment) -> str:
    return value


def deserialize_json(data: str) -> TopicReassignment:
    return cast(TopicReassignment, data)
