"""Generated from Smithy shape ``com.amazonaws.glue#ColumnStatisticsTaskRunIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.hash_string

ColumnStatisticsTaskRunIdList: TypeAlias = list[
    "capo_glue.types.hash_string.HashString"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ColumnStatisticsTaskRunIdList:
    return [item for item in data if item is not None]
