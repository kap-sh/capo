"""Generated from Smithy shape ``com.amazonaws.mediaconnect#AddFlowVpcInterfacesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.__list_of_vpc_interface


class AddFlowVpcInterfacesResponse(TypedDict, closed=True):
    flow_arn: NotRequired["str"]
    """<p> The ARN of the flow that these VPC interfaces were added to.</p>"""
    vpc_interfaces: NotRequired[
        "capo_mediaconnect.types.__list_of_vpc_interface.__listOfVpcInterface"
    ]
    """<p> The details of the newly added VPC interfaces.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AddFlowVpcInterfacesResponse:
    out: AddFlowVpcInterfacesResponse = {}  # type: ignore[typeddict-item]
    if data.get("flowArn") is not None:
        out["flow_arn"] = data["flowArn"]
    if data.get("vpcInterfaces") is not None:
        import capo_mediaconnect.types.__list_of_vpc_interface

        out["vpc_interfaces"] = (
            capo_mediaconnect.types.__list_of_vpc_interface._deserialize_json(
                data["vpcInterfaces"]
            )
        )
    return out
