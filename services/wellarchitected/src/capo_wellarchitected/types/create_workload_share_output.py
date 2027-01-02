"""Generated from Smithy shape ``com.amazonaws.wellarchitected#CreateWorkloadShareOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.share_id
    import capo_wellarchitected.types.workload_id


class CreateWorkloadShareOutput(TypedDict, closed=True):
    workload_id: NotRequired["capo_wellarchitected.types.workload_id.WorkloadId"]
    share_id: NotRequired["capo_wellarchitected.types.share_id.ShareId"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateWorkloadShareOutput:
    out: CreateWorkloadShareOutput = {}  # type: ignore[typeddict-item]
    if data.get("WorkloadId") is not None:
        out["workload_id"] = data["WorkloadId"]
    if data.get("ShareId") is not None:
        out["share_id"] = data["ShareId"]
    return out
