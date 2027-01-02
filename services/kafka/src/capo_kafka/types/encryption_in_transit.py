"""Generated from Smithy shape ``com.amazonaws.kafka#EncryptionInTransit``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__boolean
    import capo_kafka.types.client_broker


class EncryptionInTransit(TypedDict, closed=True):
    client_broker: NotRequired["capo_kafka.types.client_broker.ClientBroker"]
    """<p>Indicates the encryption setting for data in transit between clients and brokers. The following are the possible values.</p> <p> TLS means that client-broker communication is enabled with TLS only.</p> <p> TLS_PLAINTEXT means that client-broker communication is enabled for both TLS-encrypted, as well as plaintext data.</p> <p> PLAINTEXT means that client-broker communication is enabled in plaintext only.</p> <p>The default value is TLS_PLAINTEXT.</p>"""
    in_cluster: NotRequired["capo_kafka.types.__boolean.__boolean"]
    """<p>When set to true, it indicates that data communication among the broker nodes of the cluster is encrypted. When set to false, the communication happens in plaintext.</p> <p>The default value is true.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EncryptionInTransit) -> dict:
    out: dict = {}
    if "client_broker" in value:
        import capo_kafka.types.client_broker

        out["clientBroker"] = capo_kafka.types.client_broker._serialize_json(
            value["client_broker"]
        )
    if "in_cluster" in value:
        out["inCluster"] = value["in_cluster"]
    return out


def _deserialize_json(data: dict) -> EncryptionInTransit:
    out: EncryptionInTransit = {}  # type: ignore[typeddict-item]
    if data.get("clientBroker") is not None:
        import capo_kafka.types.client_broker

        out["client_broker"] = capo_kafka.types.client_broker._deserialize_json(
            data["clientBroker"]
        )
    if data.get("inCluster") is not None:
        out["in_cluster"] = data["inCluster"]
    return out
