"""Generated from Smithy shape ``com.amazonaws.controltower#ControlOperationTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_controltower.types.control_operation_type

ControlOperationTypes: TypeAlias = list[
    "capo_controltower.types.control_operation_type.ControlOperationType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ControlOperationTypes) -> list:
    import capo_controltower.types.control_operation_type

    out: list = []
    for item in value:
        out.append(capo_controltower.types.control_operation_type._serialize_json(item))
    return out
