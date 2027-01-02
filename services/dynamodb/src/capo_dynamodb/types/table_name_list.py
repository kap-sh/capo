"""Generated from Smithy shape ``com.amazonaws.dynamodb#TableNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dynamodb.types.table_name

TableNameList: TypeAlias = list["capo_dynamodb.types.table_name.TableName"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> TableNameList:
    return [item for item in data if item is not None]
