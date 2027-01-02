"""Generated from Smithy shape ``com.amazonaws.osis#VpcEndpoint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_osis.types.string
    import capo_osis.types.vpc_options


class VpcEndpoint(TypedDict, closed=True):
    vpc_endpoint_id: NotRequired["capo_osis.types.string.String"]
    """<p>The unique identifier of the endpoint.</p>"""
    vpc_id: NotRequired["capo_osis.types.string.String"]
    """<p>The ID for your VPC. Amazon Web Services PrivateLink generates this value when you create a VPC.</p>"""
    vpc_options: NotRequired["capo_osis.types.vpc_options.VpcOptions"]
    """<p>Information about the VPC, including associated subnets and security groups.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VpcEndpoint:
    out: VpcEndpoint = {}  # type: ignore[typeddict-item]
    if data.get("VpcEndpointId") is not None:
        out["vpc_endpoint_id"] = data["VpcEndpointId"]
    if data.get("VpcId") is not None:
        out["vpc_id"] = data["VpcId"]
    if data.get("VpcOptions") is not None:
        import capo_osis.types.vpc_options

        out["vpc_options"] = capo_osis.types.vpc_options._deserialize_json(
            data["VpcOptions"]
        )
    return out
