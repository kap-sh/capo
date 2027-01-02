"""Generated from Smithy shape ``com.amazonaws.personalize#ColumnNamesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_personalize.types.column_name

ColumnNamesList: TypeAlias = list["capo_personalize.types.column_name.ColumnName"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ColumnNamesList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> ColumnNamesList:
    return [item for item in data if item is not None]
