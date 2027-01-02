"""Generated from Smithy shape ``com.amazonaws.braket#SearchQuantumTasksResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_braket.types.quantum_task_summary_list


class SearchQuantumTasksResponse(TypedDict, closed=True):
    quantum_tasks: "capo_braket.types.quantum_task_summary_list.QuantumTaskSummaryList"
    """<p>An array of <code>QuantumTaskSummary</code> objects for quantum tasks that match the specified filters.</p>"""
    next_token: NotRequired["str"]
    """<p>A token used for pagination of results, or null if there are no additional results. Use the token value in a subsequent request to continue search where the previous request ended.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SearchQuantumTasksResponse:
    out: SearchQuantumTasksResponse = {}  # type: ignore[typeddict-item]
    if data.get("quantumTasks") is not None:
        import capo_braket.types.quantum_task_summary_list

        out["quantum_tasks"] = (
            capo_braket.types.quantum_task_summary_list._deserialize_json(
                data["quantumTasks"]
            )
        )
    else:
        out["quantum_tasks"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
