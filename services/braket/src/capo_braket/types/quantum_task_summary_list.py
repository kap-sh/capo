"""Generated from Smithy shape ``com.amazonaws.braket#QuantumTaskSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_braket.types.quantum_task_summary

QuantumTaskSummaryList: TypeAlias = list[
    "capo_braket.types.quantum_task_summary.QuantumTaskSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> QuantumTaskSummaryList:
    import capo_braket.types.quantum_task_summary

    out: QuantumTaskSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_braket.types.quantum_task_summary._deserialize_json(item))
    return out
