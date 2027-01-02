"""Generated from Smithy shape ``com.amazonaws.ec2#ClientVpnRouteStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.client_vpn_route_status_code
    import capo_ec2.types.string


class ClientVpnRouteStatus(TypedDict, closed=True):
    code: NotRequired[
        "capo_ec2.types.client_vpn_route_status_code.ClientVpnRouteStatusCode"
    ]
    """<p>The state of the Client VPN endpoint route.</p>"""
    message: NotRequired["capo_ec2.types.string.String"]
    """<p>A message about the status of the Client VPN endpoint route, if applicable.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ClientVpnRouteStatus:
    out: ClientVpnRouteStatus = {}  # type: ignore[typeddict-item]
    child_code = el.find("code")
    if child_code is not None:
        import capo_ec2.types.client_vpn_route_status_code

        out["code"] = (
            capo_ec2.types.client_vpn_route_status_code._deserialize_ec2_query(
                child_code
            )
        )
    child_message = el.find("message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    return out
