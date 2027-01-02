"""Generated from Smithy shape ``com.amazonaws.kafka#ReplicationInfoSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string


class ReplicationInfoSummary(TypedDict, closed=True):
    source_kafka_cluster_alias: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The alias of the source Kafka cluster.</p>"""
    target_kafka_cluster_alias: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The alias of the target Kafka cluster.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ReplicationInfoSummary:
    out: ReplicationInfoSummary = {}  # type: ignore[typeddict-item]
    if data.get("sourceKafkaClusterAlias") is not None:
        out["source_kafka_cluster_alias"] = data["sourceKafkaClusterAlias"]
    if data.get("targetKafkaClusterAlias") is not None:
        out["target_kafka_cluster_alias"] = data["targetKafkaClusterAlias"]
    return out
