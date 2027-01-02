"""Generated from Smithy shape ``com.amazonaws.glue#DynamoDBTargetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.dynamo_db_target

DynamoDBTargetList: TypeAlias = list["capo_glue.types.dynamo_db_target.DynamoDBTarget"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DynamoDBTargetList) -> list:
    import capo_glue.types.dynamo_db_target

    out: list = []
    for item in value:
        out.append(capo_glue.types.dynamo_db_target._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> DynamoDBTargetList:
    import capo_glue.types.dynamo_db_target

    out: DynamoDBTargetList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.dynamo_db_target._deserialize_aws_json_1_1(item))
    return out
