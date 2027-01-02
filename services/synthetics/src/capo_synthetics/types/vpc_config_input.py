"""Generated from Smithy shape ``com.amazonaws.synthetics#VpcConfigInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_synthetics.types.nullable_boolean
    import capo_synthetics.types.security_group_ids
    import capo_synthetics.types.subnet_ids


class VpcConfigInput(TypedDict, closed=True):
    subnet_ids: NotRequired["capo_synthetics.types.subnet_ids.SubnetIds"]
    """<p>The IDs of the subnets where this canary is to run.</p>"""
    security_group_ids: NotRequired[
        "capo_synthetics.types.security_group_ids.SecurityGroupIds"
    ]
    """<p>The IDs of the security groups for this canary.</p>"""
    ipv6_allowed_for_dual_stack: NotRequired[
        "capo_synthetics.types.nullable_boolean.NullableBoolean"
    ]
    """<p>Set this to <code>true</code> to allow outbound IPv6 traffic on VPC canaries that are connected to dual-stack subnets. The default is <code>false</code> </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: VpcConfigInput) -> dict:
    out: dict = {}
    if "subnet_ids" in value:
        import capo_synthetics.types.subnet_ids

        out["SubnetIds"] = capo_synthetics.types.subnet_ids._serialize_json(
            value["subnet_ids"]
        )
    if "security_group_ids" in value:
        import capo_synthetics.types.security_group_ids

        out["SecurityGroupIds"] = (
            capo_synthetics.types.security_group_ids._serialize_json(
                value["security_group_ids"]
            )
        )
    if "ipv6_allowed_for_dual_stack" in value:
        out["Ipv6AllowedForDualStack"] = value["ipv6_allowed_for_dual_stack"]
    return out
