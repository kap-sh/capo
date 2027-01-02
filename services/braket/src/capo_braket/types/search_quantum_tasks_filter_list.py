"""Generated from Smithy shape ``com.amazonaws.braket#SearchQuantumTasksFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_braket.types.search_quantum_tasks_filter

SearchQuantumTasksFilterList: TypeAlias = list[
    "capo_braket.types.search_quantum_tasks_filter.SearchQuantumTasksFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SearchQuantumTasksFilterList) -> list:
    import capo_braket.types.search_quantum_tasks_filter

    out: list = []
    for item in value:
        out.append(capo_braket.types.search_quantum_tasks_filter._serialize_json(item))
    return out
