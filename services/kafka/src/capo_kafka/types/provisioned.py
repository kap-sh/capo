"""Generated from Smithy shape ``com.amazonaws.kafka#Provisioned``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__integer_min1_max15
    import capo_kafka.types.__string
    import capo_kafka.types.broker_node_group_info
    import capo_kafka.types.broker_software_info
    import capo_kafka.types.client_authentication
    import capo_kafka.types.customer_action_status
    import capo_kafka.types.encryption_info
    import capo_kafka.types.enhanced_monitoring
    import capo_kafka.types.logging_info
    import capo_kafka.types.open_monitoring_info
    import capo_kafka.types.rebalancing
    import capo_kafka.types.storage_mode


class Provisioned(TypedDict, closed=True):
    broker_node_group_info: NotRequired[
        "capo_kafka.types.broker_node_group_info.BrokerNodeGroupInfo"
    ]
    """<p>Information about the brokers.</p>"""
    rebalancing: NotRequired["capo_kafka.types.rebalancing.Rebalancing"]
    """<p>Specifies whether or not intelligent rebalancing is turned on for a newly created MSK Provisioned cluster with Express brokers. Intelligent rebalancing performs automatic partition balancing operations when you scale your clusters up or down. By default, intelligent rebalancing is ACTIVE for all new Express-based clusters.</p>"""
    current_broker_software_info: NotRequired[
        "capo_kafka.types.broker_software_info.BrokerSoftwareInfo"
    ]
    """<p>Information about the Apache Kafka version deployed on the brokers.</p>"""
    client_authentication: NotRequired[
        "capo_kafka.types.client_authentication.ClientAuthentication"
    ]
    """<p>Includes all client authentication information.</p>"""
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
    logging_info: NotRequired["capo_kafka.types.logging_info.LoggingInfo"]
    """<p>Log delivery information for the cluster.</p>"""
    number_of_broker_nodes: NotRequired[
        "capo_kafka.types.__integer_min1_max15.__integerMin1Max15"
    ]
    """<p>The number of broker nodes in the cluster.</p>"""
    zookeeper_connect_string: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The connection string to use to connect to the Apache ZooKeeper cluster.</p>"""
    zookeeper_connect_string_tls: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The connection string to use to connect to the Apache ZooKeeper cluster on a TLS port.</p>"""
    storage_mode: NotRequired["capo_kafka.types.storage_mode.StorageMode"]
    """<p>This controls storage mode for supported storage tiers.</p>"""
    customer_action_status: NotRequired[
        "capo_kafka.types.customer_action_status.CustomerActionStatus"
    ]
    """<p>Determines if there is an action required from the customer.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Provisioned:
    out: Provisioned = {}  # type: ignore[typeddict-item]
    if data.get("brokerNodeGroupInfo") is not None:
        import capo_kafka.types.broker_node_group_info

        out["broker_node_group_info"] = (
            capo_kafka.types.broker_node_group_info._deserialize_json(
                data["brokerNodeGroupInfo"]
            )
        )
    if data.get("rebalancing") is not None:
        import capo_kafka.types.rebalancing

        out["rebalancing"] = capo_kafka.types.rebalancing._deserialize_json(
            data["rebalancing"]
        )
    if data.get("currentBrokerSoftwareInfo") is not None:
        import capo_kafka.types.broker_software_info

        out["current_broker_software_info"] = (
            capo_kafka.types.broker_software_info._deserialize_json(
                data["currentBrokerSoftwareInfo"]
            )
        )
    if data.get("clientAuthentication") is not None:
        import capo_kafka.types.client_authentication

        out["client_authentication"] = (
            capo_kafka.types.client_authentication._deserialize_json(
                data["clientAuthentication"]
            )
        )
    if data.get("encryptionInfo") is not None:
        import capo_kafka.types.encryption_info

        out["encryption_info"] = capo_kafka.types.encryption_info._deserialize_json(
            data["encryptionInfo"]
        )
    if data.get("enhancedMonitoring") is not None:
        import capo_kafka.types.enhanced_monitoring

        out["enhanced_monitoring"] = (
            capo_kafka.types.enhanced_monitoring._deserialize_json(
                data["enhancedMonitoring"]
            )
        )
    if data.get("openMonitoring") is not None:
        import capo_kafka.types.open_monitoring_info

        out["open_monitoring"] = (
            capo_kafka.types.open_monitoring_info._deserialize_json(
                data["openMonitoring"]
            )
        )
    if data.get("loggingInfo") is not None:
        import capo_kafka.types.logging_info

        out["logging_info"] = capo_kafka.types.logging_info._deserialize_json(
            data["loggingInfo"]
        )
    if data.get("numberOfBrokerNodes") is not None:
        out["number_of_broker_nodes"] = data["numberOfBrokerNodes"]
    if data.get("zookeeperConnectString") is not None:
        out["zookeeper_connect_string"] = data["zookeeperConnectString"]
    if data.get("zookeeperConnectStringTls") is not None:
        out["zookeeper_connect_string_tls"] = data["zookeeperConnectStringTls"]
    if data.get("storageMode") is not None:
        import capo_kafka.types.storage_mode

        out["storage_mode"] = capo_kafka.types.storage_mode._deserialize_json(
            data["storageMode"]
        )
    if data.get("customerActionStatus") is not None:
        import capo_kafka.types.customer_action_status

        out["customer_action_status"] = (
            capo_kafka.types.customer_action_status._deserialize_json(
                data["customerActionStatus"]
            )
        )
    return out
