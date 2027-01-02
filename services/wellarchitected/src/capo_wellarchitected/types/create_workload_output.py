"""Generated from Smithy shape ``com.amazonaws.wellarchitected#CreateWorkloadOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.workload_arn
    import capo_wellarchitected.types.workload_id


class CreateWorkloadOutput(TypedDict, closed=True):
    workload_id: NotRequired["capo_wellarchitected.types.workload_id.WorkloadId"]
    workload_arn: NotRequired["capo_wellarchitected.types.workload_arn.WorkloadArn"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateWorkloadOutput:
    out: CreateWorkloadOutput = {}  # type: ignore[typeddict-item]
    if data.get("WorkloadId") is not None:
        out["workload_id"] = data["WorkloadId"]
    if data.get("WorkloadArn") is not None:
        out["workload_arn"] = data["WorkloadArn"]
    return out
