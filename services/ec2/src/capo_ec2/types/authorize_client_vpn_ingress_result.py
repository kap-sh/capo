"""Generated from Smithy shape ``com.amazonaws.ec2#AuthorizeClientVpnIngressResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.client_vpn_authorization_rule_status


class AuthorizeClientVpnIngressResult(TypedDict, closed=True):
    status: NotRequired[
        "capo_ec2.types.client_vpn_authorization_rule_status.ClientVpnAuthorizationRuleStatus"
    ]
    """<p>The current state of the authorization rule.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> AuthorizeClientVpnIngressResult:
    out: AuthorizeClientVpnIngressResult = {}  # type: ignore[typeddict-item]
    child_status = el.find("status")
    if child_status is not None:
        import capo_ec2.types.client_vpn_authorization_rule_status

        out["status"] = (
            capo_ec2.types.client_vpn_authorization_rule_status._deserialize_ec2_query(
                child_status
            )
        )
    return out
