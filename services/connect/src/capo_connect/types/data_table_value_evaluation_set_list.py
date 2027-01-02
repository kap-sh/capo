"""Generated from Smithy shape ``com.amazonaws.connect#DataTableValueEvaluationSetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.data_table_value_evaluation_set

DataTableValueEvaluationSetList: TypeAlias = list[
    "capo_connect.types.data_table_value_evaluation_set.DataTableValueEvaluationSet"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DataTableValueEvaluationSetList) -> list:
    import capo_connect.types.data_table_value_evaluation_set

    out: list = []
    for item in value:
        out.append(
            capo_connect.types.data_table_value_evaluation_set._serialize_json(item)
        )
    return out
