"""Generated from Smithy shape ``com.amazonaws.wellarchitected#GetWorkloadOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.workload


class GetWorkloadOutput(TypedDict, closed=True):
    workload: NotRequired["capo_wellarchitected.types.workload.Workload"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetWorkloadOutput:
    out: GetWorkloadOutput = {}  # type: ignore[typeddict-item]
    if data.get("Workload") is not None:
        import capo_wellarchitected.types.workload

        out["workload"] = capo_wellarchitected.types.workload._deserialize_json(
            data["Workload"]
        )
    return out
