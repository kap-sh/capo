"""Generated from Smithy shape ``com.amazonaws.kafka#KafkaClusterEncryptionInTransit``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string
    import capo_kafka.types.kafka_cluster_encryption_in_transit_type


class KafkaClusterEncryptionInTransit(TypedDict, closed=True):
    encryption_type: NotRequired[
        "capo_kafka.types.kafka_cluster_encryption_in_transit_type.KafkaClusterEncryptionInTransitType"
    ]
    """<p>The type of encryption in transit to the Apache Kafka cluster.</p>"""
    root_ca_certificate: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The root CA certificate.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: KafkaClusterEncryptionInTransit) -> dict:
    out: dict = {}
    if "encryption_type" in value:
        import capo_kafka.types.kafka_cluster_encryption_in_transit_type

        out["encryptionType"] = (
            capo_kafka.types.kafka_cluster_encryption_in_transit_type._serialize_json(
                value["encryption_type"]
            )
        )
    if "root_ca_certificate" in value:
        out["rootCaCertificate"] = value["root_ca_certificate"]
    return out


def _deserialize_json(data: dict) -> KafkaClusterEncryptionInTransit:
    out: KafkaClusterEncryptionInTransit = {}  # type: ignore[typeddict-item]
    if data.get("encryptionType") is not None:
        import capo_kafka.types.kafka_cluster_encryption_in_transit_type

        out["encryption_type"] = (
            capo_kafka.types.kafka_cluster_encryption_in_transit_type._deserialize_json(
                data["encryptionType"]
            )
        )
    if data.get("rootCaCertificate") is not None:
        out["root_ca_certificate"] = data["rootCaCertificate"]
    return out
