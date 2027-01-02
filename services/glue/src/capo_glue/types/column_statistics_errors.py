"""Generated from Smithy shape ``com.amazonaws.glue#ColumnStatisticsErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.column_statistics_error

ColumnStatisticsErrors: TypeAlias = list[
    "capo_glue.types.column_statistics_error.ColumnStatisticsError"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ColumnStatisticsErrors:
    import capo_glue.types.column_statistics_error

    out: ColumnStatisticsErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_glue.types.column_statistics_error._deserialize_aws_json_1_1(item)
        )
    return out
