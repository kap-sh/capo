"""Generated from Smithy shape ``com.amazonaws.kafka#KafkaClusterSaslScramAuthentication``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string
    import capo_kafka.types.kafka_cluster_sasl_scram_mechanism


class KafkaClusterSaslScramAuthentication(TypedDict, closed=True):
    mechanism: NotRequired[
        "capo_kafka.types.kafka_cluster_sasl_scram_mechanism.KafkaClusterSaslScramMechanism"
    ]
    """<p>The SASL/SCRAM authentication mechanism.</p>"""
    secret_arn: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the Secrets Manager secret.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: KafkaClusterSaslScramAuthentication) -> dict:
    out: dict = {}
    if "mechanism" in value:
        import capo_kafka.types.kafka_cluster_sasl_scram_mechanism

        out["mechanism"] = (
            capo_kafka.types.kafka_cluster_sasl_scram_mechanism._serialize_json(
                value["mechanism"]
            )
        )
    if "secret_arn" in value:
        out["secretArn"] = value["secret_arn"]
    return out


def _deserialize_json(data: dict) -> KafkaClusterSaslScramAuthentication:
    out: KafkaClusterSaslScramAuthentication = {}  # type: ignore[typeddict-item]
    if data.get("mechanism") is not None:
        import capo_kafka.types.kafka_cluster_sasl_scram_mechanism

        out["mechanism"] = (
            capo_kafka.types.kafka_cluster_sasl_scram_mechanism._deserialize_json(
                data["mechanism"]
            )
        )
    if data.get("secretArn") is not None:
        out["secret_arn"] = data["secretArn"]
    return out
