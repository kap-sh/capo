"""Generated from Smithy shape ``com.amazonaws.glue#UpdateColumnStatisticsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.column_statistics

UpdateColumnStatisticsList: TypeAlias = list[
    "capo_glue.types.column_statistics.ColumnStatistics"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateColumnStatisticsList) -> list:
    import capo_glue.types.column_statistics

    out: list = []
    for item in value:
        out.append(capo_glue.types.column_statistics._serialize_aws_json_1_1(item))
    return out
