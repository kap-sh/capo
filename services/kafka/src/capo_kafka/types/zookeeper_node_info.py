"""Generated from Smithy shape ``com.amazonaws.kafka#ZookeeperNodeInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__double
    import capo_kafka.types.__list_of__string
    import capo_kafka.types.__string


class ZookeeperNodeInfo(TypedDict, closed=True):
    attached_eni_id: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The attached elastic network interface of the broker.</p>"""
    client_vpc_ip_address: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The virtual private cloud (VPC) IP address of the client.</p>"""
    endpoints: NotRequired["capo_kafka.types.__list_of__string.__listOf__string"]
    """<p>Endpoints for accessing the ZooKeeper.</p>"""
    zookeeper_id: NotRequired["capo_kafka.types.__double.__double"]
    """<p>The role-specific ID for Zookeeper.</p>"""
    zookeeper_version: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The version of Zookeeper.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ZookeeperNodeInfo:
    out: ZookeeperNodeInfo = {}  # type: ignore[typeddict-item]
    if data.get("attachedENIId") is not None:
        out["attached_eni_id"] = data["attachedENIId"]
    if data.get("clientVpcIpAddress") is not None:
        out["client_vpc_ip_address"] = data["clientVpcIpAddress"]
    if data.get("endpoints") is not None:
        import capo_kafka.types.__list_of__string

        out["endpoints"] = capo_kafka.types.__list_of__string._deserialize_json(
            data["endpoints"]
        )
    if data.get("zookeeperId") is not None:
        out["zookeeper_id"] = float(data["zookeeperId"])
    if data.get("zookeeperVersion") is not None:
        out["zookeeper_version"] = data["zookeeperVersion"]
    return out
