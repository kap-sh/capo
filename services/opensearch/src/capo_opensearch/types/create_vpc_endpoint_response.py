"""Generated from Smithy shape ``com.amazonaws.opensearch#CreateVpcEndpointResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_opensearch.errors import DeserializationError

if TYPE_CHECKING:
    import capo_opensearch.types.vpc_endpoint


class CreateVpcEndpointResponse(TypedDict, closed=True):
    vpc_endpoint: "capo_opensearch.types.vpc_endpoint.VpcEndpoint"
    """<p>Information about the newly created VPC endpoint.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateVpcEndpointResponse:
    out: CreateVpcEndpointResponse = {}  # type: ignore[typeddict-item]
    if data.get("VpcEndpoint") is not None:
        import capo_opensearch.types.vpc_endpoint

        out["vpc_endpoint"] = capo_opensearch.types.vpc_endpoint._deserialize_json(
            data["VpcEndpoint"]
        )
    else:
        raise DeserializationError("CreateVpcEndpointResponse.vpc_endpoint required")
    return out
