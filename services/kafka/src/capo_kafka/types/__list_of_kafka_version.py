"""Generated from Smithy shape ``com.amazonaws.kafka#__listOfKafkaVersion``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kafka.types.kafka_version

__listOfKafkaVersion: TypeAlias = list["capo_kafka.types.kafka_version.KafkaVersion"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfKafkaVersion:
    import capo_kafka.types.kafka_version

    out: __listOfKafkaVersion = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kafka.types.kafka_version._deserialize_json(item))
    return out
