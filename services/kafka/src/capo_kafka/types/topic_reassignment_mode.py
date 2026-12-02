"""Generated from Smithy shape ``com.amazonaws.kafka#TopicReassignmentMode``."""

from typing import Literal, TypeAlias, cast

"""<p>How topics are reassigned to the target broker type after an UpdateBrokerType operation adds brokers of that type. AUTO: Amazon MSK reassigns all topics. MANUAL: you reassign topics with the StartTopicReassignment operation.</p>"""
TopicReassignmentMode: TypeAlias = Literal[
    "AUTO",
    "MANUAL",
]


# --- restJson1 ser/de ---
def serialize_json(value: TopicReassignmentMode) -> str:
    return value


def deserialize_json(data: str) -> TopicReassignmentMode:
    return cast(TopicReassignmentMode, data)
