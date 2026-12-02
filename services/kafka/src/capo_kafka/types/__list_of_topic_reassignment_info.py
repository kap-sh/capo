"""Generated from Smithy shape ``com.amazonaws.kafka#__listOfTopicReassignmentInfo``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kafka.types.topic_reassignment_info

__listOfTopicReassignmentInfo: TypeAlias = list[
    "capo_kafka.types.topic_reassignment_info.TopicReassignmentInfo"
]


# --- restJson1 ser/de ---
def serialize_json(value: __listOfTopicReassignmentInfo) -> list:
    import capo_kafka.types.topic_reassignment_info

    out: list = []
    for item in value:
        out.append(capo_kafka.types.topic_reassignment_info.serialize_json(item))
    return out


def deserialize_json(data: list) -> __listOfTopicReassignmentInfo:
    import capo_kafka.types.topic_reassignment_info

    out: __listOfTopicReassignmentInfo = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kafka.types.topic_reassignment_info.deserialize_json(item))
    return out
