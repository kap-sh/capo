"""Generated from Smithy shape ``com.amazonaws.kafka#__listOfKafkaClusterDescription``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kafka.types.kafka_cluster_description

__listOfKafkaClusterDescription: TypeAlias = list[
    "capo_kafka.types.kafka_cluster_description.KafkaClusterDescription"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfKafkaClusterDescription:
    import capo_kafka.types.kafka_cluster_description

    out: __listOfKafkaClusterDescription = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kafka.types.kafka_cluster_description._deserialize_json(item))
    return out
