"""Generated from Smithy shape ``com.amazonaws.emrcontainers#DescribeManagedEndpointRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_emr_containers.types.resource_id_string


class DescribeManagedEndpointRequest(TypedDict, closed=True):
    id: "capo_emr_containers.types.resource_id_string.ResourceIdString"
    """<p>This output displays ID of the managed endpoint.</p>"""
    virtual_cluster_id: "capo_emr_containers.types.resource_id_string.ResourceIdString"
    """<p>The ID of the endpoint's virtual cluster.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeManagedEndpointRequest) -> dict:
    out: dict = {}
    return out
