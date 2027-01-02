"""Generated from Smithy shape ``com.amazonaws.kafka#KafkaClusterSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string
    import capo_kafka.types.amazon_msk_cluster
    import capo_kafka.types.apache_kafka_cluster


class KafkaClusterSummary(TypedDict, closed=True):
    amazon_msk_cluster: NotRequired[
        "capo_kafka.types.amazon_msk_cluster.AmazonMskCluster"
    ]
    """<p>Details of an Amazon MSK Cluster.</p>"""
    apache_kafka_cluster: NotRequired[
        "capo_kafka.types.apache_kafka_cluster.ApacheKafkaCluster"
    ]
    """<p>Details of an Apache Kafka Cluster.</p>"""
    kafka_cluster_alias: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The alias of the Kafka cluster. Used to prefix names of replicated topics.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> KafkaClusterSummary:
    out: KafkaClusterSummary = {}  # type: ignore[typeddict-item]
    if data.get("amazonMskCluster") is not None:
        import capo_kafka.types.amazon_msk_cluster

        out["amazon_msk_cluster"] = (
            capo_kafka.types.amazon_msk_cluster._deserialize_json(
                data["amazonMskCluster"]
            )
        )
    if data.get("apacheKafkaCluster") is not None:
        import capo_kafka.types.apache_kafka_cluster

        out["apache_kafka_cluster"] = (
            capo_kafka.types.apache_kafka_cluster._deserialize_json(
                data["apacheKafkaCluster"]
            )
        )
    if data.get("kafkaClusterAlias") is not None:
        out["kafka_cluster_alias"] = data["kafkaClusterAlias"]
    return out
