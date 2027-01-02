"""Generated from Smithy shape ``com.amazonaws.firehose#DatabaseColumnIncludeOrExcludeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_firehose.types.database_column_name

DatabaseColumnIncludeOrExcludeList: TypeAlias = list[
    "capo_firehose.types.database_column_name.DatabaseColumnName"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DatabaseColumnIncludeOrExcludeList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> DatabaseColumnIncludeOrExcludeList:
    return [item for item in data if item is not None]
