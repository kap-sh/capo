"""Generated from Smithy shape ``com.amazonaws.clouddirectory#BatchWriteOperationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_clouddirectory.types.batch_write_operation

BatchWriteOperationList: TypeAlias = list[
    "capo_clouddirectory.types.batch_write_operation.BatchWriteOperation"
]


# --- restJson1 ser/de ---
def _serialize_json(value: BatchWriteOperationList) -> list:
    import capo_clouddirectory.types.batch_write_operation

    out: list = []
    for item in value:
        out.append(
            capo_clouddirectory.types.batch_write_operation._serialize_json(item)
        )
    return out
