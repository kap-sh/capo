"""Generated from Smithy shape ``com.amazonaws.kafka#KafkaClusterDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string
    import capo_kafka.types.amazon_msk_cluster
    import capo_kafka.types.apache_kafka_cluster
    import capo_kafka.types.kafka_cluster_client_authentication
    import capo_kafka.types.kafka_cluster_client_vpc_config
    import capo_kafka.types.kafka_cluster_encryption_in_transit


class KafkaClusterDescription(TypedDict, closed=True):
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
    vpc_config: NotRequired[
        "capo_kafka.types.kafka_cluster_client_vpc_config.KafkaClusterClientVpcConfig"
    ]
    """<p>Details of an Amazon VPC which has network connectivity to the Apache Kafka cluster.</p>"""
    client_authentication: NotRequired[
        "capo_kafka.types.kafka_cluster_client_authentication.KafkaClusterClientAuthentication"
    ]
    """<p>Details of the client authentication used by the Apache Kafka cluster.</p>"""
    encryption_in_transit: NotRequired[
        "capo_kafka.types.kafka_cluster_encryption_in_transit.KafkaClusterEncryptionInTransit"
    ]
    """<p>Details of encryption in transit to the Apache Kafka cluster.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> KafkaClusterDescription:
    out: KafkaClusterDescription = {}  # type: ignore[typeddict-item]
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
    if data.get("vpcConfig") is not None:
        import capo_kafka.types.kafka_cluster_client_vpc_config

        out["vpc_config"] = (
            capo_kafka.types.kafka_cluster_client_vpc_config._deserialize_json(
                data["vpcConfig"]
            )
        )
    if data.get("clientAuthentication") is not None:
        import capo_kafka.types.kafka_cluster_client_authentication

        out["client_authentication"] = (
            capo_kafka.types.kafka_cluster_client_authentication._deserialize_json(
                data["clientAuthentication"]
            )
        )
    if data.get("encryptionInTransit") is not None:
        import capo_kafka.types.kafka_cluster_encryption_in_transit

        out["encryption_in_transit"] = (
            capo_kafka.types.kafka_cluster_encryption_in_transit._deserialize_json(
                data["encryptionInTransit"]
            )
        )
    return out
