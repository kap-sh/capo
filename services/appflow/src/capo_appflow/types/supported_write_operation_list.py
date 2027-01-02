"""Generated from Smithy shape ``com.amazonaws.appflow#SupportedWriteOperationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appflow.types.write_operation_type

SupportedWriteOperationList: TypeAlias = list[
    "capo_appflow.types.write_operation_type.WriteOperationType"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SupportedWriteOperationList:
    import capo_appflow.types.write_operation_type

    out: SupportedWriteOperationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appflow.types.write_operation_type._deserialize_json(item))
    return out
