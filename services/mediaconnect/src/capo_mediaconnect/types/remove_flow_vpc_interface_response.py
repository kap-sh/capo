"""Generated from Smithy shape ``com.amazonaws.mediaconnect#RemoveFlowVpcInterfaceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.__list_of_string


class RemoveFlowVpcInterfaceResponse(TypedDict, closed=True):
    flow_arn: NotRequired["str"]
    """<p> The ARN of the flow that is associated with the VPC interface you removed.</p>"""
    non_deleted_network_interface_ids: NotRequired[
        "capo_mediaconnect.types.__list_of_string.__listOfString"
    ]
    """<p> IDs of network interfaces associated with the removed VPC interface that MediaConnect was unable to remove.</p>"""
    vpc_interface_name: NotRequired["str"]
    """<p> The name of the VPC interface that was removed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RemoveFlowVpcInterfaceResponse:
    out: RemoveFlowVpcInterfaceResponse = {}  # type: ignore[typeddict-item]
    if data.get("flowArn") is not None:
        out["flow_arn"] = data["flowArn"]
    if data.get("nonDeletedNetworkInterfaceIds") is not None:
        import capo_mediaconnect.types.__list_of_string

        out["non_deleted_network_interface_ids"] = (
            capo_mediaconnect.types.__list_of_string._deserialize_json(
                data["nonDeletedNetworkInterfaceIds"]
            )
        )
    if data.get("vpcInterfaceName") is not None:
        out["vpc_interface_name"] = data["vpcInterfaceName"]
    return out
