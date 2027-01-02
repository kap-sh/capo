"""Generated from Smithy shape ``com.amazonaws.ec2#ApplySecurityGroupsToClientVpnTargetNetworkResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.client_vpn_security_group_id_set


class ApplySecurityGroupsToClientVpnTargetNetworkResult(TypedDict, closed=True):
    security_group_ids: NotRequired[
        "capo_ec2.types.client_vpn_security_group_id_set.ClientVpnSecurityGroupIdSet"
    ]
    """<p>The IDs of the applied security groups.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> ApplySecurityGroupsToClientVpnTargetNetworkResult:
    out: ApplySecurityGroupsToClientVpnTargetNetworkResult = {}  # type: ignore[typeddict-item]
    child_security_group_ids = el.find("securityGroupIds")
    if child_security_group_ids is not None:
        import capo_ec2.types.client_vpn_security_group_id_set

        out["security_group_ids"] = (
            capo_ec2.types.client_vpn_security_group_id_set._deserialize_ec2_query(
                child_security_group_ids
            )
        )
    return out
