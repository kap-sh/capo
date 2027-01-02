"""Generated from Smithy shape ``com.amazonaws.kafka#ApacheKafkaCluster``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string


class ApacheKafkaCluster(TypedDict, closed=True):
    apache_kafka_cluster_id: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The ID of the Apache Kafka cluster.</p>"""
    bootstrap_broker_string: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The bootstrap broker string of the Apache Kafka cluster.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ApacheKafkaCluster) -> dict:
    out: dict = {}
    if "apache_kafka_cluster_id" in value:
        out["apacheKafkaClusterId"] = value["apache_kafka_cluster_id"]
    if "bootstrap_broker_string" in value:
        out["bootstrapBrokerString"] = value["bootstrap_broker_string"]
    return out


def _deserialize_json(data: dict) -> ApacheKafkaCluster:
    out: ApacheKafkaCluster = {}  # type: ignore[typeddict-item]
    if data.get("apacheKafkaClusterId") is not None:
        out["apache_kafka_cluster_id"] = data["apacheKafkaClusterId"]
    if data.get("bootstrapBrokerString") is not None:
        out["bootstrap_broker_string"] = data["bootstrapBrokerString"]
    return out
