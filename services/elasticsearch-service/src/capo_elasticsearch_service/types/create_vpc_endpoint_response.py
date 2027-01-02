"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#CreateVpcEndpointResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_elasticsearch_service.errors import DeserializationError

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.vpc_endpoint


class CreateVpcEndpointResponse(TypedDict, closed=True):
    vpc_endpoint: "capo_elasticsearch_service.types.vpc_endpoint.VpcEndpoint"
    """<p>Information about the newly created VPC endpoint.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateVpcEndpointResponse:
    out: CreateVpcEndpointResponse = {}  # type: ignore[typeddict-item]
    if data.get("VpcEndpoint") is not None:
        import capo_elasticsearch_service.types.vpc_endpoint

        out["vpc_endpoint"] = (
            capo_elasticsearch_service.types.vpc_endpoint._deserialize_json(
                data["VpcEndpoint"]
            )
        )
    else:
        raise DeserializationError("CreateVpcEndpointResponse.vpc_endpoint required")
    return out
