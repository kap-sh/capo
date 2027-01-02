"""Generated from Smithy shape ``com.amazonaws.emrcontainers#DeleteVirtualClusterResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr_containers.types.resource_id_string


class DeleteVirtualClusterResponse(TypedDict, closed=True):
    id: NotRequired["capo_emr_containers.types.resource_id_string.ResourceIdString"]
    """<p>This output contains the ID of the virtual cluster that will be deleted. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteVirtualClusterResponse:
    out: DeleteVirtualClusterResponse = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    return out
