"""Generated from Smithy shape ``com.amazonaws.emrcontainers#CancelJobRunRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_emr_containers.types.resource_id_string


class CancelJobRunRequest(TypedDict, closed=True):
    id: "capo_emr_containers.types.resource_id_string.ResourceIdString"
    """<p>The ID of the job run to cancel.</p>"""
    virtual_cluster_id: "capo_emr_containers.types.resource_id_string.ResourceIdString"
    """<p>The ID of the virtual cluster for which the job run will be canceled.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CancelJobRunRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> CancelJobRunRequest:
    out: CancelJobRunRequest = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("virtualClusterId") is not None:
        out["virtual_cluster_id"] = data["virtualClusterId"]
    else:
        out["virtual_cluster_id"] = ""
    return out
