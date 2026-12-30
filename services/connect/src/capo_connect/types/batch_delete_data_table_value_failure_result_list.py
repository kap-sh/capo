"""Generated from Smithy shape ``com.amazonaws.connect#BatchDeleteDataTableValueFailureResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.batch_delete_data_table_value_failure_result

BatchDeleteDataTableValueFailureResultList: TypeAlias = list[
    "capo_connect.types.batch_delete_data_table_value_failure_result.BatchDeleteDataTableValueFailureResult"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> BatchDeleteDataTableValueFailureResultList:
    import capo_connect.types.batch_delete_data_table_value_failure_result

    out: BatchDeleteDataTableValueFailureResultList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.batch_delete_data_table_value_failure_result.deserialize_json(
                item
            )
        )
    return out
