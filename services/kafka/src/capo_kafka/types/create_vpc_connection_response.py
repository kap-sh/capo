"""Generated from Smithy shape ``com.amazonaws.kafka#CreateVpcConnectionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__list_of__string
    import capo_kafka.types.__map_of__string
    import capo_kafka.types.__string
    import capo_kafka.types.__timestamp_iso8601
    import capo_kafka.types.vpc_connection_state


class CreateVpcConnectionResponse(TypedDict, closed=True):
    vpc_connection_arn: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The VPC connection ARN.</p>"""
    state: NotRequired["capo_kafka.types.vpc_connection_state.VpcConnectionState"]
    """<p>The State of Vpc Connection.</p>"""
    authentication: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The authentication type of VPC connection.</p>"""
    vpc_id: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The VPC ID of the VPC connection.</p>"""
    client_subnets: NotRequired["capo_kafka.types.__list_of__string.__listOf__string"]
    """<p>The list of client subnets.</p>"""
    security_groups: NotRequired["capo_kafka.types.__list_of__string.__listOf__string"]
    """<p>The list of security groups.</p>"""
    creation_time: NotRequired[
        "capo_kafka.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The creation time of VPC connection.</p>"""
    tags: NotRequired["capo_kafka.types.__map_of__string.__mapOf__string"]
    """<p>A map of tags for the VPC connection.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateVpcConnectionResponse:
    out: CreateVpcConnectionResponse = {}  # type: ignore[typeddict-item]
    if data.get("vpcConnectionArn") is not None:
        out["vpc_connection_arn"] = data["vpcConnectionArn"]
    if data.get("state") is not None:
        import capo_kafka.types.vpc_connection_state

        out["state"] = capo_kafka.types.vpc_connection_state._deserialize_json(
            data["state"]
        )
    if data.get("authentication") is not None:
        out["authentication"] = data["authentication"]
    if data.get("vpcId") is not None:
        out["vpc_id"] = data["vpcId"]
    if data.get("clientSubnets") is not None:
        import capo_kafka.types.__list_of__string

        out["client_subnets"] = capo_kafka.types.__list_of__string._deserialize_json(
            data["clientSubnets"]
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
