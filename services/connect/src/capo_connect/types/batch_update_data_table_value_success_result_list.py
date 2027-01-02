"""Generated from Smithy shape ``com.amazonaws.connect#BatchUpdateDataTableValueSuccessResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.batch_update_data_table_value_success_result

BatchUpdateDataTableValueSuccessResultList: TypeAlias = list[
    "capo_connect.types.batch_update_data_table_value_success_result.BatchUpdateDataTableValueSuccessResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchUpdateDataTableValueSuccessResultList:
    import capo_connect.types.batch_update_data_table_value_success_result

    out: BatchUpdateDataTableValueSuccessResultList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.batch_update_data_table_value_success_result._deserialize_json(
                item
            )
        )
    return out
