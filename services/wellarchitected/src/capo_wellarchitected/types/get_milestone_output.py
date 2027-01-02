"""Generated from Smithy shape ``com.amazonaws.wellarchitected#GetMilestoneOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.milestone
    import capo_wellarchitected.types.workload_id


class GetMilestoneOutput(TypedDict, closed=True):
    workload_id: NotRequired["capo_wellarchitected.types.workload_id.WorkloadId"]
    milestone: NotRequired["capo_wellarchitected.types.milestone.Milestone"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetMilestoneOutput:
    out: GetMilestoneOutput = {}  # type: ignore[typeddict-item]
    if data.get("WorkloadId") is not None:
        out["workload_id"] = data["WorkloadId"]
    if data.get("Milestone") is not None:
        import capo_wellarchitected.types.milestone

        out["milestone"] = capo_wellarchitected.types.milestone._deserialize_json(
            data["Milestone"]
        )
    return out
