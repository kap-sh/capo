"""Generated from Smithy shape ``com.amazonaws.mediaconnect#UpdateGatewayBridgeSourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.vpc_interface_attachment


class UpdateGatewayBridgeSourceRequest(TypedDict, closed=True):
    bridge_arn: NotRequired["str"]
    """<p> The ARN of the bridge feeding this flow.</p>"""
    vpc_interface_attachment: NotRequired[
        "capo_mediaconnect.types.vpc_interface_attachment.VpcInterfaceAttachment"
    ]
    """<p> The name of the VPC interface attachment to use for this bridge source.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateGatewayBridgeSourceRequest) -> dict:
    out: dict = {}
    if "bridge_arn" in value:
        out["bridgeArn"] = value["bridge_arn"]
    if "vpc_interface_attachment" in value:
        import capo_mediaconnect.types.vpc_interface_attachment

        out["vpcInterfaceAttachment"] = (
            capo_mediaconnect.types.vpc_interface_attachment._serialize_json(
                value["vpc_interface_attachment"]
            )
        )
    return out
