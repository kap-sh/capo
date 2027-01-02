"""Generated from Smithy shape ``com.amazonaws.kafka#DescribeVpcConnectionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__list_of__string
    import capo_kafka.types.__map_of__string
    import capo_kafka.types.__string
    import capo_kafka.types.__timestamp_iso8601
    import capo_kafka.types.vpc_connection_state


class DescribeVpcConnectionResponse(TypedDict, closed=True):
    vpc_connection_arn: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) that uniquely identifies a MSK VPC connection.</p>"""
    target_cluster_arn: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) that uniquely identifies an MSK cluster.</p>"""
    state: NotRequired["capo_kafka.types.vpc_connection_state.VpcConnectionState"]
    """<p>The state of VPC connection.</p>"""
    authentication: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The authentication type of VPC connection.</p>"""
    vpc_id: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The VPC Id for the VPC connection.</p>"""
    subnets: NotRequired["capo_kafka.types.__list_of__string.__listOf__string"]
    """<p>The list of subnets for the VPC connection.</p>"""
    security_groups: NotRequired["capo_kafka.types.__list_of__string.__listOf__string"]
    """<p>The list of security groups for the VPC connection.</p>"""
    creation_time: NotRequired[
        "capo_kafka.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The creation time of the VPC connection.</p>"""
    tags: NotRequired["capo_kafka.types.__map_of__string.__mapOf__string"]
    """<p>A map of tags for the VPC connection.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeVpcConnectionResponse:
    out: DescribeVpcConnectionResponse = {}  # type: ignore[typeddict-item]
    if data.get("vpcConnectionArn") is not None:
        out["vpc_connection_arn"] = data["vpcConnectionArn"]
    if data.get("targetClusterArn") is not None:
        out["target_cluster_arn"] = data["targetClusterArn"]
    if data.get("state") is not None:
        import capo_kafka.types.vpc_connection_state

        out["state"] = capo_kafka.types.vpc_connection_state._deserialize_json(
            data["state"]
        )
    if data.get("authentication") is not None:
        out["authentication"] = data["authentication"]
    if data.get("vpcId") is not None:
        out["vpc_id"] = data["vpcId"]
    if data.get("subnets") is not None:
        import capo_kafka.types.__list_of__string

        out["subnets"] = capo_kafka.types.__list_of__string._deserialize_json(
            data["subnets"]
        )
    if data.get("securityGroups") is not None:
        import capo_kafka.types.__list_of__string

        out["security_groups"] = capo_kafka.types.__list_of__string._deserialize_json(
            data["securityGroups"]
        )
    if data.get("creationTime") is not None:
        import capo_kafka.types.__timestamp_iso8601

        out["creation_time"] = capo_kafka.types.__timestamp_iso8601._deserialize_json(
            data["creationTime"]
        )
    if data.get("tags") is not None:
        import capo_kafka.types.__map_of__string

        out["tags"] = capo_kafka.types.__map_of__string._deserialize_json(data["tags"])
    return out
