"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#DeleteVpcEndpointResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_elasticsearch_service.errors import DeserializationError

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.vpc_endpoint_summary


class DeleteVpcEndpointResponse(TypedDict, closed=True):
    vpc_endpoint_summary: (
        "capo_elasticsearch_service.types.vpc_endpoint_summary.VpcEndpointSummary"
    )
    """<p>Information about the deleted endpoint, including its current status (<code>DELETING</code> or <code>DELETE_FAILED</code>).</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteVpcEndpointResponse:
    out: DeleteVpcEndpointResponse = {}  # type: ignore[typeddict-item]
    if data.get("VpcEndpointSummary") is not None:
        import capo_elasticsearch_service.types.vpc_endpoint_summary

        out["vpc_endpoint_summary"] = (
            capo_elasticsearch_service.types.vpc_endpoint_summary._deserialize_json(
                data["VpcEndpointSummary"]
            )
        )
    else:
        raise DeserializationError(
            "DeleteVpcEndpointResponse.vpc_endpoint_summary required"
        )
    return out
