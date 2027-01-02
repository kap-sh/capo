"""Generated from Smithy shape ``com.amazonaws.kafka#__listOfTopicReassignmentInfo``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kafka.types.topic_reassignment_info

__listOfTopicReassignmentInfo: TypeAlias = list[
    "capo_kafka.types.topic_reassignment_info.TopicReassignmentInfo"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfTopicReassignmentInfo:
    import capo_kafka.types.topic_reassignment_info

    out: __listOfTopicReassignmentInfo = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kafka.types.topic_reassignment_info._deserialize_json(item))
    return out
