"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#UpdateVpcEndpointResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_elasticsearch_service.errors import DeserializationError

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.vpc_endpoint


class UpdateVpcEndpointResponse(TypedDict, closed=True):
    vpc_endpoint: "capo_elasticsearch_service.types.vpc_endpoint.VpcEndpoint"
    """<p>The endpoint to be updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateVpcEndpointResponse:
    out: UpdateVpcEndpointResponse = {}  # type: ignore[typeddict-item]
    if data.get("VpcEndpoint") is not None:
        import capo_elasticsearch_service.types.vpc_endpoint

        out["vpc_endpoint"] = (
            capo_elasticsearch_service.types.vpc_endpoint._deserialize_json(
                data["VpcEndpoint"]
            )
        )
    else:
        raise DeserializationError("UpdateVpcEndpointResponse.vpc_endpoint required")
    return out
