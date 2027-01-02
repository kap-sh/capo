"""Generated from Smithy shape ``com.amazonaws.kafka#__listOfTopicInfo``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kafka.types.topic_info

__listOfTopicInfo: TypeAlias = list["capo_kafka.types.topic_info.TopicInfo"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfTopicInfo:
    import capo_kafka.types.topic_info

    out: __listOfTopicInfo = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kafka.types.topic_info._deserialize_json(item))
    return out
