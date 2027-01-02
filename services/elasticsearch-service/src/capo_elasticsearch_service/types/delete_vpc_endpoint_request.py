"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#DeleteVpcEndpointRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.vpc_endpoint_id


class DeleteVpcEndpointRequest(TypedDict, closed=True):
    vpc_endpoint_id: "capo_elasticsearch_service.types.vpc_endpoint_id.VpcEndpointId"
    """<p>The unique identifier of the endpoint to be deleted.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteVpcEndpointRequest) -> dict:
    out: dict = {}
    return out
