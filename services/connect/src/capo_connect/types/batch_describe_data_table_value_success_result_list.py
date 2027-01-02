"""Generated from Smithy shape ``com.amazonaws.connect#BatchDescribeDataTableValueSuccessResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.batch_describe_data_table_value_success_result

BatchDescribeDataTableValueSuccessResultList: TypeAlias = list[
    "capo_connect.types.batch_describe_data_table_value_success_result.BatchDescribeDataTableValueSuccessResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchDescribeDataTableValueSuccessResultList:
    import capo_connect.types.batch_describe_data_table_value_success_result

    out: BatchDescribeDataTableValueSuccessResultList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.batch_describe_data_table_value_success_result._deserialize_json(
                item
            )
        )
    return out
