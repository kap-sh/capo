"""Generated from Smithy shape ``com.amazonaws.kafka#KafkaCluster``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.amazon_msk_cluster
    import capo_kafka.types.apache_kafka_cluster
    import capo_kafka.types.kafka_cluster_client_authentication
    import capo_kafka.types.kafka_cluster_client_vpc_config
    import capo_kafka.types.kafka_cluster_encryption_in_transit


class KafkaCluster(TypedDict, closed=True):
    amazon_msk_cluster: NotRequired[
        "capo_kafka.types.amazon_msk_cluster.AmazonMskCluster"
    ]
    """<p>Details of an Amazon MSK Cluster.</p>"""
    apache_kafka_cluster: NotRequired[
        "capo_kafka.types.apache_kafka_cluster.ApacheKafkaCluster"
    ]
    """<p>Details of an Apache Kafka Cluster.</p>"""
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
def _serialize_json(value: KafkaCluster) -> dict:
    out: dict = {}
    if "amazon_msk_cluster" in value:
        import capo_kafka.types.amazon_msk_cluster

        out["amazonMskCluster"] = capo_kafka.types.amazon_msk_cluster._serialize_json(
            value["amazon_msk_cluster"]
        )
    if "apache_kafka_cluster" in value:
        import capo_kafka.types.apache_kafka_cluster

        out["apacheKafkaCluster"] = (
            capo_kafka.types.apache_kafka_cluster._serialize_json(
                value["apache_kafka_cluster"]
            )
        )
    if "vpc_config" in value:
        import capo_kafka.types.kafka_cluster_client_vpc_config

        out["vpcConfig"] = (
            capo_kafka.types.kafka_cluster_client_vpc_config._serialize_json(
                value["vpc_config"]
            )
        )
    if "client_authentication" in value:
        import capo_kafka.types.kafka_cluster_client_authentication

        out["clientAuthentication"] = (
            capo_kafka.types.kafka_cluster_client_authentication._serialize_json(
                value["client_authentication"]
            )
        )
    if "encryption_in_transit" in value:
        import capo_kafka.types.kafka_cluster_encryption_in_transit

        out["encryptionInTransit"] = (
            capo_kafka.types.kafka_cluster_encryption_in_transit._serialize_json(
                value["encryption_in_transit"]
            )
        )
    return out
