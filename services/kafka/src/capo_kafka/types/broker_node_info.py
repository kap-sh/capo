"""Generated from Smithy shape ``com.amazonaws.kafka#BrokerNodeInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__double
    import capo_kafka.types.__list_of__string
    import capo_kafka.types.__string
    import capo_kafka.types.broker_node_type
    import capo_kafka.types.broker_software_info


class BrokerNodeInfo(TypedDict, closed=True):
    attached_eni_id: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The attached elastic network interface of the broker.</p>"""
    broker_id: NotRequired["capo_kafka.types.__double.__double"]
    """<p>The ID of the broker.</p>"""
    broker_node_type: NotRequired["capo_kafka.types.broker_node_type.BrokerNodeType"]
    """<p>Whether this broker is a Standard broker or an Express broker. While an UpdateBrokerType operation upgrades a cluster in place from Standard brokers to Express brokers, the cluster contains brokers of both types and this field tells them apart.</p>"""
    client_subnet: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The client subnet to which this broker node belongs.</p>"""
    client_vpc_ip_address: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The virtual private cloud (VPC) of the client.</p>"""
    current_broker_software_info: NotRequired[
        "capo_kafka.types.broker_software_info.BrokerSoftwareInfo"
    ]
    """<p>Information about the version of software currently deployed on the Apache Kafka brokers in the cluster.</p>"""
    endpoints: NotRequired["capo_kafka.types.__list_of__string.__listOf__string"]
    """<p>Endpoints for accessing the broker.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BrokerNodeInfo:
    out: BrokerNodeInfo = {}  # type: ignore[typeddict-item]
    if data.get("attachedENIId") is not None:
        out["attached_eni_id"] = data["attachedENIId"]
    if data.get("brokerId") is not None:
        out["broker_id"] = float(data["brokerId"])
    if data.get("brokerNodeType") is not None:
        import capo_kafka.types.broker_node_type

        out["broker_node_type"] = capo_kafka.types.broker_node_type._deserialize_json(
            data["brokerNodeType"]
        )
    if data.get("clientSubnet") is not None:
        out["client_subnet"] = data["clientSubnet"]
    if data.get("clientVpcIpAddress") is not None:
        out["client_vpc_ip_address"] = data["clientVpcIpAddress"]
    if data.get("currentBrokerSoftwareInfo") is not None:
        import capo_kafka.types.broker_software_info

        out["current_broker_software_info"] = (
            capo_kafka.types.broker_software_info._deserialize_json(
                data["currentBrokerSoftwareInfo"]
            )
        )
    if data.get("endpoints") is not None:
        import capo_kafka.types.__list_of__string

        out["endpoints"] = capo_kafka.types.__list_of__string._deserialize_json(
            data["endpoints"]
        )
    return out
