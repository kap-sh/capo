"""Generated from Smithy shape ``com.amazonaws.launchwizard#GetWorkloadInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_launch_wizard.types.workload_name


class GetWorkloadInput(TypedDict, closed=True):
    workload_name: "capo_launch_wizard.types.workload_name.WorkloadName"
    """<p>The name of the workload.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetWorkloadInput) -> dict:
    out: dict = {}
    out["workloadName"] = value["workload_name"]
    return out
