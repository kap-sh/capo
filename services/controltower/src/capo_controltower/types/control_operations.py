"""Generated from Smithy shape ``com.amazonaws.controltower#ControlOperations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_controltower.types.control_operation_summary

ControlOperations: TypeAlias = list[
    "capo_controltower.types.control_operation_summary.ControlOperationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ControlOperations:
    import capo_controltower.types.control_operation_summary

    out: ControlOperations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_controltower.types.control_operation_summary._deserialize_json(item)
        )
    return out
