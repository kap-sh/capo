"""Generated from Smithy shape ``com.amazonaws.lambda#VpcConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.nullable_boolean
    import capo_lambda.types.security_group_ids
    import capo_lambda.types.subnet_ids
    import capo_lambda.types.vpc_id


class VpcConfigResponse(TypedDict, closed=True):
    subnet_ids: NotRequired["capo_lambda.types.subnet_ids.SubnetIds"]
    """<p>A list of VPC subnet IDs.</p>"""
    security_group_ids: NotRequired[
        "capo_lambda.types.security_group_ids.SecurityGroupIds"
    ]
    """<p>A list of VPC security group IDs.</p>"""
    vpc_id: NotRequired["capo_lambda.types.vpc_id.VpcId"]
    """<p>The ID of the VPC.</p>"""
    ipv6_allowed_for_dual_stack: NotRequired[
        "capo_lambda.types.nullable_boolean.NullableBoolean"
    ]
    """<p>Allows outbound IPv6 traffic on VPC functions that are connected to dual-stack subnets.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VpcConfigResponse:
    out: VpcConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("SubnetIds") is not None:
        import capo_lambda.types.subnet_ids

        out["subnet_ids"] = capo_lambda.types.subnet_ids._deserialize_json(
            data["SubnetIds"]
        )
    if data.get("SecurityGroupIds") is not None:
        import capo_lambda.types.security_group_ids

        out["security_group_ids"] = (
            capo_lambda.types.security_group_ids._deserialize_json(
                data["SecurityGroupIds"]
            )
        )
    if data.get("VpcId") is not None:
        out["vpc_id"] = data["VpcId"]
    if data.get("Ipv6AllowedForDualStack") is not None:
        out["ipv6_allowed_for_dual_stack"] = data["Ipv6AllowedForDualStack"]
    return out
