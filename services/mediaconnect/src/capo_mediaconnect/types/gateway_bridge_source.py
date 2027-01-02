"""Generated from Smithy shape ``com.amazonaws.mediaconnect#GatewayBridgeSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.vpc_interface_attachment


class GatewayBridgeSource(TypedDict, closed=True):
    bridge_arn: NotRequired["str"]
    """<p> The ARN of the bridge feeding this flow.</p>"""
    vpc_interface_attachment: NotRequired[
        "capo_mediaconnect.types.vpc_interface_attachment.VpcInterfaceAttachment"
    ]
    """<p> The name of the VPC interface attachment to use for this bridge source.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GatewayBridgeSource:
    out: GatewayBridgeSource = {}  # type: ignore[typeddict-item]
    if data.get("bridgeArn") is not None:
        out["bridge_arn"] = data["bridgeArn"]
    if data.get("vpcInterfaceAttachment") is not None:
        import capo_mediaconnect.types.vpc_interface_attachment

        out["vpc_interface_attachment"] = (
            capo_mediaconnect.types.vpc_interface_attachment._deserialize_json(
                data["vpcInterfaceAttachment"]
            )
        )
    return out
