"""Generated from Smithy shape ``com.amazonaws.mediaconnect#BridgeFlowSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.vpc_interface_attachment


class BridgeFlowSource(TypedDict, closed=True):
    flow_arn: NotRequired["str"]
    """<p> The ARN of the cloud flow used as a source of this bridge.</p>"""
    flow_vpc_interface_attachment: NotRequired[
        "capo_mediaconnect.types.vpc_interface_attachment.VpcInterfaceAttachment"
    ]
    """<p> The name of the VPC interface attachment to use for this source.</p>"""
    name: NotRequired["str"]
    """<p> The name of the flow source.</p>"""
    output_arn: NotRequired["str"]
    """<p> The Amazon Resource Number (ARN) of the output.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BridgeFlowSource:
    out: BridgeFlowSource = {}  # type: ignore[typeddict-item]
    if data.get("flowArn") is not None:
        out["flow_arn"] = data["flowArn"]
    if data.get("flowVpcInterfaceAttachment") is not None:
        import capo_mediaconnect.types.vpc_interface_attachment

        out["flow_vpc_interface_attachment"] = (
            capo_mediaconnect.types.vpc_interface_attachment._deserialize_json(
                data["flowVpcInterfaceAttachment"]
            )
        )
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("outputArn") is not None:
        out["output_arn"] = data["outputArn"]
    return out
