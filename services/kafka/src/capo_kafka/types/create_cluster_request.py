"""Generated from Smithy shape ``com.amazonaws.kafka#CreateClusterRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__integer_min1_max15
    import capo_kafka.types.__map_of__string
    import capo_kafka.types.__string_min1_max64
    import capo_kafka.types.__string_min1_max128
    import capo_kafka.types.broker_node_group_info
    import capo_kafka.types.client_authentication
    import capo_kafka.types.configuration_info
    import capo_kafka.types.encryption_info
    import capo_kafka.types.enhanced_monitoring
    import capo_kafka.types.logging_info
    import capo_kafka.types.open_monitoring_info
    import capo_kafka.types.rebalancing
    import capo_kafka.types.storage_mode


class CreateClusterRequest(TypedDict, closed=True):
    broker_node_group_info: NotRequired[
        "capo_kafka.types.broker_node_group_info.BrokerNodeGroupInfo"
    ]
    """<p>Information about the broker nodes in the cluster.</p>"""
    rebalancing: NotRequired["capo_kafka.types.rebalancing.Rebalancing"]
    """<p>Specifies if intelligent rebalancing should be turned on for the new MSK Provisioned cluster with Express brokers. By default, intelligent rebalancing status is ACTIVE for all new clusters.</p>"""
    client_authentication: NotRequired[
        "capo_kafka.types.client_authentication.ClientAuthentication"
    ]
    """<p>Includes all client authentication related information.</p>"""
    cluster_name: NotRequired["capo_kafka.types.__string_min1_max64.__stringMin1Max64"]
    """<p>The name of the cluster.</p>"""
    configuration_info: NotRequired[
        "capo_kafka.types.configuration_info.ConfigurationInfo"
    ]
    """<p>Represents the configuration that you want MSK to use for the brokers in a cluster.</p>"""
    encryption_info: NotRequired["capo_kafka.types.encryption_info.EncryptionInfo"]
    """<p>Includes all encryption-related information.</p>"""
    enhanced_monitoring: NotRequired[
        "capo_kafka.types.enhanced_monitoring.EnhancedMonitoring"
    ]
    """<p>Specifies the level of monitoring for the MSK cluster. The possible values are DEFAULT, PER_BROKER, PER_TOPIC_PER_BROKER, and PER_TOPIC_PER_PARTITION.</p>"""
    open_monitoring: NotRequired[
        "capo_kafka.types.open_monitoring_info.OpenMonitoringInfo"
    ]
    """<p>The settings for open monitoring.</p>"""
    kafka_version: NotRequired[
        "capo_kafka.types.__string_min1_max128.__stringMin1Max128"
    ]
    """<p>The version of Apache Kafka.</p>"""
    logging_info: NotRequired["capo_kafka.types.logging_info.LoggingInfo"]
    number_of_broker_nodes: NotRequired[
        "capo_kafka.types.__integer_min1_max15.__integerMin1Max15"
    ]
    """<p>The number of broker nodes in the cluster.</p>"""
    tags: NotRequired["capo_kafka.types.__map_of__string.__mapOf__string"]
    """<p>Create tags when creating the cluster.</p>"""
    storage_mode: NotRequired["capo_kafka.types.storage_mode.StorageMode"]
    """<p>This controls storage mode for supported storage tiers.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateClusterRequest) -> dict:
    out: dict = {}
    if "broker_node_group_info" in value:
        import capo_kafka.types.broker_node_group_info

        out["brokerNodeGroupInfo"] = (
            capo_kafka.types.broker_node_group_info._serialize_json(
                value["broker_node_group_info"]
            )
        )
    if "rebalancing" in value:
        import capo_kafka.types.rebalancing

        out["rebalancing"] = capo_kafka.types.rebalancing._serialize_json(
            value["rebalancing"]
        )
    if "client_authentication" in value:
        import capo_kafka.types.client_authentication

        out["clientAuthentication"] = (
            capo_kafka.types.client_authentication._serialize_json(
                value["client_authentication"]
            )
        )
    if "cluster_name" in value:
        out["clusterName"] = value["cluster_name"]
    if "configuration_info" in value:
        import capo_kafka.types.configuration_info

        out["configurationInfo"] = capo_kafka.types.configuration_info._serialize_json(
            value["configuration_info"]
        )
    if "encryption_info" in value:
        import capo_kafka.types.encryption_info

        out["encryptionInfo"] = capo_kafka.types.encryption_info._serialize_json(
            value["encryption_info"]
        )
    if "enhanced_monitoring" in value:
        import capo_kafka.types.enhanced_monitoring

        out["enhancedMonitoring"] = (
            capo_kafka.types.enhanced_monitoring._serialize_json(
                value["enhanced_monitoring"]
            )
        )
    if "open_monitoring" in value:
        import capo_kafka.types.open_monitoring_info

        out["openMonitoring"] = capo_kafka.types.open_monitoring_info._serialize_json(
            value["open_monitoring"]
        )
    if "kafka_version" in value:
        out["kafkaVersion"] = value["kafka_version"]
    if "logging_info" in value:
        import capo_kafka.types.logging_info

        out["loggingInfo"] = capo_kafka.types.logging_info._serialize_json(
            value["logging_info"]
        )
    if "number_of_broker_nodes" in value:
        out["numberOfBrokerNodes"] = value["number_of_broker_nodes"]
    if "tags" in value:
        import capo_kafka.types.__map_of__string

        out["tags"] = capo_kafka.types.__map_of__string._serialize_json(value["tags"])
    if "storage_mode" in value:
        import capo_kafka.types.storage_mode

        out["storageMode"] = capo_kafka.types.storage_mode._serialize_json(
            value["storage_mode"]
        )
    return out
