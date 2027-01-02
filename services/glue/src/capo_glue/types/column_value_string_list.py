"""Generated from Smithy shape ``com.amazonaws.glue#ColumnValueStringList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.column_values_string

ColumnValueStringList: TypeAlias = list[
    "capo_glue.types.column_values_string.ColumnValuesString"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ColumnValueStringList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> ColumnValueStringList:
    return [item for item in data if item is not None]
