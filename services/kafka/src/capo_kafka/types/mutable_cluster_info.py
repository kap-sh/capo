"""Generated from Smithy shape ``com.amazonaws.kafka#MutableClusterInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__integer
    import capo_kafka.types.__list_of_broker_ebs_volume_info
    import capo_kafka.types.__string
    import capo_kafka.types.broker_count_update_info
    import capo_kafka.types.client_authentication
    import capo_kafka.types.configuration_info
    import capo_kafka.types.connectivity_info
    import capo_kafka.types.encryption_info
    import capo_kafka.types.enhanced_monitoring
    import capo_kafka.types.logging_info
    import capo_kafka.types.open_monitoring
    import capo_kafka.types.rebalancing
    import capo_kafka.types.storage_mode
    import capo_kafka.types.zookeeper_access


class MutableClusterInfo(TypedDict, closed=True):
    broker_ebs_volume_info: NotRequired[
        "capo_kafka.types.__list_of_broker_ebs_volume_info.__listOfBrokerEBSVolumeInfo"
    ]
    """<p>Specifies the size of the EBS volume and the ID of the associated broker.</p>"""
    configuration_info: NotRequired[
        "capo_kafka.types.configuration_info.ConfigurationInfo"
    ]
    """<p>Information about the changes in the configuration of the brokers.</p>"""
    number_of_broker_nodes: NotRequired["capo_kafka.types.__integer.__integer"]
    """<p>The number of broker nodes in the cluster.</p>"""
    enhanced_monitoring: NotRequired[
        "capo_kafka.types.enhanced_monitoring.EnhancedMonitoring"
    ]
    """<p>Specifies which Apache Kafka metrics Amazon MSK gathers and sends to Amazon CloudWatch for this cluster.</p>"""
    open_monitoring: NotRequired["capo_kafka.types.open_monitoring.OpenMonitoring"]
    """<p>The settings for open monitoring.</p>"""
    zookeeper_access: NotRequired["capo_kafka.types.zookeeper_access.ZookeeperAccess"]
    """<p>Access control settings for zookeeper</p>"""
    kafka_version: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The Apache Kafka version.</p>"""
    logging_info: NotRequired["capo_kafka.types.logging_info.LoggingInfo"]
    """<p>You can configure your MSK cluster to send broker logs to different destination types. This is a container for the configuration details related to broker logs.</p>"""
    instance_type: NotRequired["capo_kafka.types.__string.__string"]
    """<p>Information about the Amazon MSK broker type.</p>"""
    client_authentication: NotRequired[
        "capo_kafka.types.client_authentication.ClientAuthentication"
    ]
    """<p>Includes all client authentication information.</p>"""
    encryption_info: NotRequired["capo_kafka.types.encryption_info.EncryptionInfo"]
    """<p>Includes all encryption-related information.</p>"""
    connectivity_info: NotRequired[
        "capo_kafka.types.connectivity_info.ConnectivityInfo"
    ]
    """<p>Information about the broker access configuration.</p>"""
    storage_mode: NotRequired["capo_kafka.types.storage_mode.StorageMode"]
    """<p>This controls storage mode for supported storage tiers.</p>"""
    broker_count_update_info: NotRequired[
        "capo_kafka.types.broker_count_update_info.BrokerCountUpdateInfo"
    ]
    """<p>Describes brokers being changed during a broker count update.</p>"""
    rebalancing: NotRequired["capo_kafka.types.rebalancing.Rebalancing"]
    """<p>Describes the intelligent rebalancing configuration of an MSK Provisioned cluster with Express brokers.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MutableClusterInfo:
    out: MutableClusterInfo = {}  # type: ignore[typeddict-item]
    if data.get("brokerEBSVolumeInfo") is not None:
        import capo_kafka.types.__list_of_broker_ebs_volume_info

        out["broker_ebs_volume_info"] = (
            capo_kafka.types.__list_of_broker_ebs_volume_info._deserialize_json(
                data["brokerEBSVolumeInfo"]
            )
        )
    if data.get("configurationInfo") is not None:
        import capo_kafka.types.configuration_info

        out["configuration_info"] = (
            capo_kafka.types.configuration_info._deserialize_json(
                data["configurationInfo"]
            )
        )
    if data.get("numberOfBrokerNodes") is not None:
        out["number_of_broker_nodes"] = data["numberOfBrokerNodes"]
    if data.get("enhancedMonitoring") is not None:
        import capo_kafka.types.enhanced_monitoring

        out["enhanced_monitoring"] = (
            capo_kafka.types.enhanced_monitoring._deserialize_json(
                data["enhancedMonitoring"]
            )
        )
    if data.get("openMonitoring") is not None:
        import capo_kafka.types.open_monitoring

        out["open_monitoring"] = capo_kafka.types.open_monitoring._deserialize_json(
            data["openMonitoring"]
        )
    if data.get("zookeeperAccess") is not None:
        import capo_kafka.types.zookeeper_access

        out["zookeeper_access"] = capo_kafka.types.zookeeper_access._deserialize_json(
            data["zookeeperAccess"]
        )
    if data.get("kafkaVersion") is not None:
        out["kafka_version"] = data["kafkaVersion"]
    if data.get("loggingInfo") is not None:
        import capo_kafka.types.logging_info

        out["logging_info"] = capo_kafka.types.logging_info._deserialize_json(
            data["loggingInfo"]
        )
    if data.get("instanceType") is not None:
        out["instance_type"] = data["instanceType"]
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
    if data.get("connectivityInfo") is not None:
        import capo_kafka.types.connectivity_info

        out["connectivity_info"] = capo_kafka.types.connectivity_info._deserialize_json(
            data["connectivityInfo"]
        )
    if data.get("storageMode") is not None:
        import capo_kafka.types.storage_mode

        out["storage_mode"] = capo_kafka.types.storage_mode._deserialize_json(
            data["storageMode"]
        )
    if data.get("brokerCountUpdateInfo") is not None:
        import capo_kafka.types.broker_count_update_info

        out["broker_count_update_info"] = (
            capo_kafka.types.broker_count_update_info._deserialize_json(
                data["brokerCountUpdateInfo"]
            )
        )
    if data.get("rebalancing") is not None:
        import capo_kafka.types.rebalancing

        out["rebalancing"] = capo_kafka.types.rebalancing._deserialize_json(
            data["rebalancing"]
        )
    return out
