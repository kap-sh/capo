"""Generated from Smithy shape ``com.amazonaws.networkmanager#RouteAnalysisEndpointOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.ip_address
    import capo_networkmanager.types.transit_gateway_arn
    import capo_networkmanager.types.transit_gateway_attachment_arn


class RouteAnalysisEndpointOptions(TypedDict, closed=True):
    transit_gateway_attachment_arn: NotRequired[
        "capo_networkmanager.types.transit_gateway_attachment_arn.TransitGatewayAttachmentArn"
    ]
    """<p>The ARN of the transit gateway attachment.</p>"""
    transit_gateway_arn: NotRequired[
        "capo_networkmanager.types.transit_gateway_arn.TransitGatewayArn"
    ]
    """<p>The ARN of the transit gateway.</p>"""
    ip_address: NotRequired["capo_networkmanager.types.ip_address.IPAddress"]
    """<p>The IP address.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RouteAnalysisEndpointOptions:
    out: RouteAnalysisEndpointOptions = {}  # type: ignore[typeddict-item]
    if data.get("TransitGatewayAttachmentArn") is not None:
        out["transit_gateway_attachment_arn"] = data["TransitGatewayAttachmentArn"]
    if data.get("TransitGatewayArn") is not None:
        out["transit_gateway_arn"] = data["TransitGatewayArn"]
    if data.get("IpAddress") is not None:
        out["ip_address"] = data["IpAddress"]
    return out
