"""Generated from Smithy shape ``com.amazonaws.wellarchitected#UpdateWorkloadShareOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.workload_id
    import capo_wellarchitected.types.workload_share


class UpdateWorkloadShareOutput(TypedDict, closed=True):
    workload_id: NotRequired["capo_wellarchitected.types.workload_id.WorkloadId"]
    workload_share: NotRequired[
        "capo_wellarchitected.types.workload_share.WorkloadShare"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateWorkloadShareOutput:
    out: UpdateWorkloadShareOutput = {}  # type: ignore[typeddict-item]
    if data.get("WorkloadId") is not None:
        out["workload_id"] = data["WorkloadId"]
    if data.get("WorkloadShare") is not None:
        import capo_wellarchitected.types.workload_share

        out["workload_share"] = (
            capo_wellarchitected.types.workload_share._deserialize_json(
                data["WorkloadShare"]
            )
        )
    return out
