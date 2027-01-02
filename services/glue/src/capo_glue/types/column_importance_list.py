"""Generated from Smithy shape ``com.amazonaws.glue#ColumnImportanceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.column_importance

ColumnImportanceList: TypeAlias = list[
    "capo_glue.types.column_importance.ColumnImportance"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ColumnImportanceList:
    import capo_glue.types.column_importance

    out: ColumnImportanceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.column_importance._deserialize_aws_json_1_1(item))
    return out
