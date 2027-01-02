"""Generated from Smithy shape ``com.amazonaws.kafka#__listOfKafkaClusterSummary``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kafka.types.kafka_cluster_summary

__listOfKafkaClusterSummary: TypeAlias = list[
    "capo_kafka.types.kafka_cluster_summary.KafkaClusterSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfKafkaClusterSummary:
    import capo_kafka.types.kafka_cluster_summary

    out: __listOfKafkaClusterSummary = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kafka.types.kafka_cluster_summary._deserialize_json(item))
    return out
