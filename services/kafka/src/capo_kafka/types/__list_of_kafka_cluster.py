"""Generated from Smithy shape ``com.amazonaws.kafka#__listOfKafkaCluster``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kafka.types.kafka_cluster

__listOfKafkaCluster: TypeAlias = list["capo_kafka.types.kafka_cluster.KafkaCluster"]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfKafkaCluster) -> list:
    import capo_kafka.types.kafka_cluster

    out: list = []
    for item in value:
        out.append(capo_kafka.types.kafka_cluster._serialize_json(item))
    return out
