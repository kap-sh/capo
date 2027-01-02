"""Generated from Smithy shape ``com.amazonaws.mediaconnect#AddBridgeFlowSourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.vpc_interface_attachment


class AddBridgeFlowSourceRequest(TypedDict, closed=True):
    flow_arn: NotRequired["str"]
    """<p> The Amazon Resource Number (ARN) of the flow to use as a source of this bridge. </p>"""
    flow_vpc_interface_attachment: NotRequired[
        "capo_mediaconnect.types.vpc_interface_attachment.VpcInterfaceAttachment"
    ]
    """<p>The name of the VPC interface attachment to use for this source. </p>"""
    name: NotRequired["str"]
    """<p> The name of the flow source. This name is used to reference the source and must be unique among sources in this bridge. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AddBridgeFlowSourceRequest) -> dict:
    out: dict = {}
    if "flow_arn" in value:
        out["flowArn"] = value["flow_arn"]
    if "flow_vpc_interface_attachment" in value:
        import capo_mediaconnect.types.vpc_interface_attachment

        out["flowVpcInterfaceAttachment"] = (
            capo_mediaconnect.types.vpc_interface_attachment._serialize_json(
                value["flow_vpc_interface_attachment"]
            )
        )
    if "name" in value:
        out["name"] = value["name"]
    return out
