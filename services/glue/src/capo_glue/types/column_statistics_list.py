"""Generated from Smithy shape ``com.amazonaws.glue#ColumnStatisticsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.column_statistics

ColumnStatisticsList: TypeAlias = list[
    "capo_glue.types.column_statistics.ColumnStatistics"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ColumnStatisticsList:
    import capo_glue.types.column_statistics

    out: ColumnStatisticsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.column_statistics._deserialize_aws_json_1_1(item))
    return out
