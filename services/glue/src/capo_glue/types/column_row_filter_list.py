"""Generated from Smithy shape ``com.amazonaws.glue#ColumnRowFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.column_row_filter

ColumnRowFilterList: TypeAlias = list[
    "capo_glue.types.column_row_filter.ColumnRowFilter"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ColumnRowFilterList:
    import capo_glue.types.column_row_filter

    out: ColumnRowFilterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.column_row_filter._deserialize_aws_json_1_1(item))
    return out
