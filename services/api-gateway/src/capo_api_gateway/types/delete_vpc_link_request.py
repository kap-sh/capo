"""Generated from Smithy shape ``com.amazonaws.apigateway#DeleteVpcLinkRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_api_gateway.types.string


class DeleteVpcLinkRequest(TypedDict, closed=True):
    vpc_link_id: "capo_api_gateway.types.string.String"
    """<p>The identifier of the VpcLink. It is used in an Integration to reference this VpcLink.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteVpcLinkRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteVpcLinkRequest:
    out: DeleteVpcLinkRequest = {}  # type: ignore[typeddict-item]
    if data.get("vpcLinkId") is not None:
        out["vpc_link_id"] = data["vpcLinkId"]
    else:
        out["vpc_link_id"] = ""
    return out
