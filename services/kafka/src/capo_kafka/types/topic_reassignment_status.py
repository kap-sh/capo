"""Generated from Smithy shape ``com.amazonaws.kafka#TopicReassignmentStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The lifecycle status of a topic reassignment operation.</p>"""
TopicReassignmentStatus: TypeAlias = Literal[
    "PENDING",
    "IN_PROGRESS",
    "STOPPING",
    "COMPLETE",
    "FAILED",
    "STOPPED",
]


# --- restJson1 ser/de ---
def serialize_json(value: TopicReassignmentStatus) -> str:
    return value


def deserialize_json(data: str) -> TopicReassignmentStatus:
    return cast(TopicReassignmentStatus, data)
