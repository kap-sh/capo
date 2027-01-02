"""Generated from Smithy shape ``com.amazonaws.wellarchitected#CreateMilestoneOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.milestone_number
    import capo_wellarchitected.types.workload_id


class CreateMilestoneOutput(TypedDict, closed=True):
    workload_id: NotRequired["capo_wellarchitected.types.workload_id.WorkloadId"]
    milestone_number: NotRequired[
        "capo_wellarchitected.types.milestone_number.MilestoneNumber"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateMilestoneOutput:
    out: CreateMilestoneOutput = {}  # type: ignore[typeddict-item]
    if data.get("WorkloadId") is not None:
        out["workload_id"] = data["WorkloadId"]
    if data.get("MilestoneNumber") is not None:
        out["milestone_number"] = data["MilestoneNumber"]
    return out
