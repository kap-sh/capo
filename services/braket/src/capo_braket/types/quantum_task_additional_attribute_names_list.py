"""Generated from Smithy shape ``com.amazonaws.braket#QuantumTaskAdditionalAttributeNamesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_braket.types.quantum_task_additional_attribute_name

QuantumTaskAdditionalAttributeNamesList: TypeAlias = list[
    "capo_braket.types.quantum_task_additional_attribute_name.QuantumTaskAdditionalAttributeName"
]


# --- restJson1 ser/de ---
def _serialize_json(value: QuantumTaskAdditionalAttributeNamesList) -> list:
    return list(value)
