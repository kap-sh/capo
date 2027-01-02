"""Generated from Smithy shape ``com.amazonaws.emrcontainers#CreateVirtualClusterResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr_containers.types.resource_id_string
    import capo_emr_containers.types.resource_name_string
    import capo_emr_containers.types.virtual_cluster_arn


class CreateVirtualClusterResponse(TypedDict, closed=True):
    id: NotRequired["capo_emr_containers.types.resource_id_string.ResourceIdString"]
    """<p>This output contains the virtual cluster ID.</p>"""
    name: NotRequired[
        "capo_emr_containers.types.resource_name_string.ResourceNameString"
    ]
    """<p>This output contains the name of the virtual cluster.</p>"""
    arn: NotRequired["capo_emr_containers.types.virtual_cluster_arn.VirtualClusterArn"]
    """<p>This output contains the ARN of virtual cluster.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateVirtualClusterResponse:
    out: CreateVirtualClusterResponse = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    return out
