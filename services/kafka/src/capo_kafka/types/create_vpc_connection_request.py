"""Generated from Smithy shape ``com.amazonaws.kafka#CreateVpcConnectionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__list_of__string
    import capo_kafka.types.__map_of__string
    import capo_kafka.types.__string


class CreateVpcConnectionRequest(TypedDict, closed=True):
    target_cluster_arn: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The cluster Amazon Resource Name (ARN) for the VPC connection.</p>"""
    authentication: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The authentication type of VPC connection.</p>"""
    vpc_id: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The VPC ID of VPC connection.</p>"""
    client_subnets: NotRequired["capo_kafka.types.__list_of__string.__listOf__string"]
    """<p>The list of client subnets.</p>"""
    security_groups: NotRequired["capo_kafka.types.__list_of__string.__listOf__string"]
    """<p>The list of security groups.</p>"""
    tags: NotRequired["capo_kafka.types.__map_of__string.__mapOf__string"]
    """<p>A map of tags for the VPC connection.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateVpcConnectionRequest) -> dict:
    out: dict = {}
    if "target_cluster_arn" in value:
        out["targetClusterArn"] = value["target_cluster_arn"]
    if "authentication" in value:
        out["authentication"] = value["authentication"]
    if "vpc_id" in value:
        out["vpcId"] = value["vpc_id"]
    if "client_subnets" in value:
        import capo_kafka.types.__list_of__string

        out["clientSubnets"] = capo_kafka.types.__list_of__string._serialize_json(
            value["client_subnets"]
        )
    if "security_groups" in value:
        import capo_kafka.types.__list_of__string

        out["securityGroups"] = capo_kafka.types.__list_of__string._serialize_json(
            value["security_groups"]
        )
    if "tags" in value:
        import capo_kafka.types.__map_of__string

        out["tags"] = capo_kafka.types.__map_of__string._serialize_json(value["tags"])
    return out
