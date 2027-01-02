"""Generated from Smithy shape ``com.amazonaws.emrcontainers#DeleteManagedEndpointResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr_containers.types.resource_id_string


class DeleteManagedEndpointResponse(TypedDict, closed=True):
    id: NotRequired["capo_emr_containers.types.resource_id_string.ResourceIdString"]
    """<p>The output displays the ID of the managed endpoint.</p>"""
    virtual_cluster_id: NotRequired[
        "capo_emr_containers.types.resource_id_string.ResourceIdString"
    ]
    """<p>The output displays the ID of the endpoint's virtual cluster.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteManagedEndpointResponse:
    out: DeleteManagedEndpointResponse = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("virtualClusterId") is not None:
        out["virtual_cluster_id"] = data["virtualClusterId"]
    return out
