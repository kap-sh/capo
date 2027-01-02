"""Generated from Smithy shape ``com.amazonaws.connect#BatchDescribeDataTableValueFailureResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.batch_describe_data_table_value_failure_result

BatchDescribeDataTableValueFailureResultList: TypeAlias = list[
    "capo_connect.types.batch_describe_data_table_value_failure_result.BatchDescribeDataTableValueFailureResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchDescribeDataTableValueFailureResultList:
    import capo_connect.types.batch_describe_data_table_value_failure_result

    out: BatchDescribeDataTableValueFailureResultList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.batch_describe_data_table_value_failure_result._deserialize_json(
                item
            )
        )
    return out
