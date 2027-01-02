"""Generated from Smithy shape ``com.amazonaws.kafka#BrokerNodeGroupInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__list_of__string
    import capo_kafka.types.__string_min5_max64
    import capo_kafka.types.broker_az_distribution
    import capo_kafka.types.connectivity_info
    import capo_kafka.types.storage_info


class BrokerNodeGroupInfo(TypedDict, closed=True):
    broker_az_distribution: NotRequired[
        "capo_kafka.types.broker_az_distribution.BrokerAZDistribution"
    ]
    """<p>The distribution of broker nodes across Availability Zones. This is an optional parameter. If you don't specify it, Amazon MSK gives it the value DEFAULT. You can also explicitly set this parameter to the value DEFAULT. No other values are currently allowed.</p> <p>Amazon MSK distributes the broker nodes evenly across the Availability Zones that correspond to the subnets you provide when you create the cluster.</p>"""
    client_subnets: NotRequired["capo_kafka.types.__list_of__string.__listOf__string"]
    """<p>The list of subnets to connect to in the client virtual private cloud (VPC). AWS creates elastic network interfaces inside these subnets. Client applications use elastic network interfaces to produce and consume data. Client subnets can't occupy the Availability Zone with ID use use1-az3.</p>"""
    instance_type: NotRequired["capo_kafka.types.__string_min5_max64.__stringMin5Max64"]
    """<p>The type of Amazon EC2 instances to use for Apache Kafka brokers. The following instance types are allowed: kafka.m5.large, kafka.m5.xlarge, kafka.m5.2xlarge, kafka.m5.4xlarge, kafka.m5.12xlarge, and kafka.m5.24xlarge.</p>"""
    security_groups: NotRequired["capo_kafka.types.__list_of__string.__listOf__string"]
    """<p>The AWS security groups to associate with the elastic network interfaces in order to specify who can connect to and communicate with the Amazon MSK cluster. If you don't specify a security group, Amazon MSK uses the default security group associated with the VPC.</p>"""
    storage_info: NotRequired["capo_kafka.types.storage_info.StorageInfo"]
    """<p>Contains information about storage volumes attached to MSK broker nodes.</p>"""
    connectivity_info: NotRequired[
        "capo_kafka.types.connectivity_info.ConnectivityInfo"
    ]
    """<p>Information about the broker access configuration.</p>"""
    zone_ids: NotRequired["capo_kafka.types.__list_of__string.__listOf__string"]
    """<p>The list of zoneIds for the cluster in the virtual private cloud (VPC).</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BrokerNodeGroupInfo) -> dict:
    out: dict = {}
    if "broker_az_distribution" in value:
        import capo_kafka.types.broker_az_distribution

        out["brokerAZDistribution"] = (
            capo_kafka.types.broker_az_distribution._serialize_json(
                value["broker_az_distribution"]
            )
        )
    if "client_subnets" in value:
        import capo_kafka.types.__list_of__string

        out["clientSubnets"] = capo_kafka.types.__list_of__string._serialize_json(
            value["client_subnets"]
        )
    if "instance_type" in value:
        out["instanceType"] = value["instance_type"]
    if "security_groups" in value:
        import capo_kafka.types.__list_of__string

        out["securityGroups"] = capo_kafka.types.__list_of__string._serialize_json(
            value["security_groups"]
        )
    if "storage_info" in value:
        import capo_kafka.types.storage_info

        out["storageInfo"] = capo_kafka.types.storage_info._serialize_json(
            value["storage_info"]
        )
    if "connectivity_info" in value:
        import capo_kafka.types.connectivity_info

        out["connectivityInfo"] = capo_kafka.types.connectivity_info._serialize_json(
            value["connectivity_info"]
        )
    if "zone_ids" in value:
        import capo_kafka.types.__list_of__string

        out["zoneIds"] = capo_kafka.types.__list_of__string._serialize_json(
            value["zone_ids"]
        )
    return out


def _deserialize_json(data: dict) -> BrokerNodeGroupInfo:
    out: BrokerNodeGroupInfo = {}  # type: ignore[typeddict-item]
    if data.get("brokerAZDistribution") is not None:
        import capo_kafka.types.broker_az_distribution

        out["broker_az_distribution"] = (
            capo_kafka.types.broker_az_distribution._deserialize_json(
                data["brokerAZDistribution"]
            )
        )
    if data.get("clientSubnets") is not None:
        import capo_kafka.types.__list_of__string

        out["client_subnets"] = capo_kafka.types.__list_of__string._deserialize_json(
            data["clientSubnets"]
        )
    if data.get("instanceType") is not None:
        out["instance_type"] = data["instanceType"]
    if data.get("securityGroups") is not None:
        import capo_kafka.types.__list_of__string

        out["security_groups"] = capo_kafka.types.__list_of__string._deserialize_json(
            data["securityGroups"]
        )
    if data.get("storageInfo") is not None:
        import capo_kafka.types.storage_info

        out["storage_info"] = capo_kafka.types.storage_info._deserialize_json(
            data["storageInfo"]
        )
    if data.get("connectivityInfo") is not None:
        import capo_kafka.types.connectivity_info

        out["connectivity_info"] = capo_kafka.types.connectivity_info._deserialize_json(
            data["connectivityInfo"]
        )
    if data.get("zoneIds") is not None:
        import capo_kafka.types.__list_of__string

        out["zone_ids"] = capo_kafka.types.__list_of__string._deserialize_json(
            data["zoneIds"]
        )
    return out
