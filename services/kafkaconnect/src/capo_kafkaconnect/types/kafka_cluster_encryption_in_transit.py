"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#KafkaClusterEncryptionInTransit``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.kafka_cluster_encryption_in_transit_type


class KafkaClusterEncryptionInTransit(TypedDict, closed=True):
    encryption_type: "capo_kafkaconnect.types.kafka_cluster_encryption_in_transit_type.KafkaClusterEncryptionInTransitType"
    """<p>The type of encryption in transit to the Apache Kafka cluster.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: KafkaClusterEncryptionInTransit) -> dict:
    out: dict = {}
    out["encryptionType"] = value["encryption_type"]
    return out
