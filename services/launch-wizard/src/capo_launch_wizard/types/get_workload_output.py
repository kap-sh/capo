"""Generated from Smithy shape ``com.amazonaws.launchwizard#GetWorkloadOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_launch_wizard.types.workload_data


class GetWorkloadOutput(TypedDict, closed=True):
    workload: NotRequired["capo_launch_wizard.types.workload_data.WorkloadData"]
    """<p>Information about the workload.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetWorkloadOutput:
    out: GetWorkloadOutput = {}  # type: ignore[typeddict-item]
    if data.get("workload") is not None:
        import capo_launch_wizard.types.workload_data

        out["workload"] = capo_launch_wizard.types.workload_data._deserialize_json(
            data["workload"]
        )
    return out
