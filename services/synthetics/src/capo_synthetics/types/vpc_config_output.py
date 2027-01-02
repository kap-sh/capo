"""Generated from Smithy shape ``com.amazonaws.synthetics#VpcConfigOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_synthetics.types.nullable_boolean
    import capo_synthetics.types.security_group_ids
    import capo_synthetics.types.subnet_ids
    import capo_synthetics.types.vpc_id


class VpcConfigOutput(TypedDict, closed=True):
    vpc_id: NotRequired["capo_synthetics.types.vpc_id.VpcId"]
    """<p>The IDs of the VPC where this canary is to run.</p>"""
    subnet_ids: NotRequired["capo_synthetics.types.subnet_ids.SubnetIds"]
    """<p>The IDs of the subnets where this canary is to run.</p>"""
    security_group_ids: NotRequired[
        "capo_synthetics.types.security_group_ids.SecurityGroupIds"
    ]
    """<p>The IDs of the security groups for this canary.</p>"""
    ipv6_allowed_for_dual_stack: NotRequired[
        "capo_synthetics.types.nullable_boolean.NullableBoolean"
    ]
    """<p>Indicates whether this canary allows outbound IPv6 traffic if it is connected to dual-stack subnets.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VpcConfigOutput:
    out: VpcConfigOutput = {}  # type: ignore[typeddict-item]
    if data.get("VpcId") is not None:
        out["vpc_id"] = data["VpcId"]
    if data.get("SubnetIds") is not None:
        import capo_synthetics.types.subnet_ids

        out["subnet_ids"] = capo_synthetics.types.subnet_ids._deserialize_json(
            data["SubnetIds"]
        )
    if data.get("SecurityGroupIds") is not None:
        import capo_synthetics.types.security_group_ids

        out["security_group_ids"] = (
            capo_synthetics.types.security_group_ids._deserialize_json(
                data["SecurityGroupIds"]
            )
        )
    if data.get("Ipv6AllowedForDualStack") is not None:
        out["ipv6_allowed_for_dual_stack"] = data["Ipv6AllowedForDualStack"]
    return out
