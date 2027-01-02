"""Generated from Smithy shape ``com.amazonaws.emrcontainers#CancelJobRunResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr_containers.types.resource_id_string


class CancelJobRunResponse(TypedDict, closed=True):
    id: NotRequired["capo_emr_containers.types.resource_id_string.ResourceIdString"]
    """<p>The output contains the ID of the cancelled job run.</p>"""
    virtual_cluster_id: NotRequired[
        "capo_emr_containers.types.resource_id_string.ResourceIdString"
    ]
    """<p>The output contains the virtual cluster ID for which the job run is cancelled.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CancelJobRunResponse:
    out: CancelJobRunResponse = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("virtualClusterId") is not None:
        out["virtual_cluster_id"] = data["virtualClusterId"]
    return out
