"""Generated from Smithy shape ``com.amazonaws.ec2#ClientVpnEndpointAttributeStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.client_vpn_endpoint_attribute_status_code
    import capo_ec2.types.string


class ClientVpnEndpointAttributeStatus(TypedDict, closed=True):
    code: NotRequired[
        "capo_ec2.types.client_vpn_endpoint_attribute_status_code.ClientVpnEndpointAttributeStatusCode"
    ]
    """<p>The status code.</p>"""
    message: NotRequired["capo_ec2.types.string.String"]
    """<p>The status message.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ClientVpnEndpointAttributeStatus:
    out: ClientVpnEndpointAttributeStatus = {}  # type: ignore[typeddict-item]
    child_code = el.find("code")
    if child_code is not None:
        import capo_ec2.types.client_vpn_endpoint_attribute_status_code

        out["code"] = (
            capo_ec2.types.client_vpn_endpoint_attribute_status_code._deserialize_ec2_query(
                child_code
            )
        )
    child_message = el.find("message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    return out
