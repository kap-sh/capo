"""Generated from Smithy shape ``com.amazonaws.ec2#ModifyClientVpnEndpointAuthorizationPolicyResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.client_vpn_authorization_policy_status


class ModifyClientVpnEndpointAuthorizationPolicyResult(TypedDict, closed=True):
    status: NotRequired[
        "capo_ec2.types.client_vpn_authorization_policy_status.ClientVpnAuthorizationPolicyStatus"
    ]
    """<p>The current state of the authorization policy.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> ModifyClientVpnEndpointAuthorizationPolicyResult:
    out: ModifyClientVpnEndpointAuthorizationPolicyResult = {}  # type: ignore[typeddict-item]
    child_status = el.find("status")
    if child_status is not None:
        import capo_ec2.types.client_vpn_authorization_policy_status

        out["status"] = (
            capo_ec2.types.client_vpn_authorization_policy_status._deserialize_ec2_query(
                child_status
            )
        )
    return out
