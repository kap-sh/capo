"""Generated from Smithy shape ``com.amazonaws.clouddirectory#BatchWriteOperationResponseList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_clouddirectory.types.batch_write_operation_response

BatchWriteOperationResponseList: TypeAlias = list[
    "capo_clouddirectory.types.batch_write_operation_response.BatchWriteOperationResponse"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchWriteOperationResponseList:
    import capo_clouddirectory.types.batch_write_operation_response

    out: BatchWriteOperationResponseList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_clouddirectory.types.batch_write_operation_response._deserialize_json(
                item
            )
        )
    return out
