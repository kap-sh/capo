"""Generated from Smithy shape ``com.amazonaws.emrcontainers#CreateManagedEndpointResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr_containers.types.endpoint_arn
    import capo_emr_containers.types.resource_id_string
    import capo_emr_containers.types.resource_name_string


class CreateManagedEndpointResponse(TypedDict, closed=True):
    id: NotRequired["capo_emr_containers.types.resource_id_string.ResourceIdString"]
    """<p>The output contains the ID of the managed endpoint.</p>"""
    name: NotRequired[
        "capo_emr_containers.types.resource_name_string.ResourceNameString"
    ]
    """<p>The output contains the name of the managed endpoint.</p>"""
    arn: NotRequired["capo_emr_containers.types.endpoint_arn.EndpointArn"]
    """<p>The output contains the ARN of the managed endpoint.</p>"""
    virtual_cluster_id: NotRequired[
        "capo_emr_containers.types.resource_id_string.ResourceIdString"
    ]
    """<p>The output contains the ID of the virtual cluster.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateManagedEndpointResponse:
    out: CreateManagedEndpointResponse = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("virtualClusterId") is not None:
        out["virtual_cluster_id"] = data["virtualClusterId"]
    return out
