"""Generated from Smithy shape ``com.amazonaws.kafka#__listOfCompatibleKafkaVersion``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kafka.types.compatible_kafka_version

__listOfCompatibleKafkaVersion: TypeAlias = list[
    "capo_kafka.types.compatible_kafka_version.CompatibleKafkaVersion"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfCompatibleKafkaVersion:
    import capo_kafka.types.compatible_kafka_version

    out: __listOfCompatibleKafkaVersion = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kafka.types.compatible_kafka_version._deserialize_json(item))
    return out
