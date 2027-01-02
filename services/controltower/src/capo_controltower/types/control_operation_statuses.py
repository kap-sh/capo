"""Generated from Smithy shape ``com.amazonaws.controltower#ControlOperationStatuses``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_controltower.types.control_operation_status

ControlOperationStatuses: TypeAlias = list[
    "capo_controltower.types.control_operation_status.ControlOperationStatus"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ControlOperationStatuses) -> list:
    import capo_controltower.types.control_operation_status

    out: list = []
    for item in value:
        out.append(
            capo_controltower.types.control_operation_status._serialize_json(item)
        )
    return out
