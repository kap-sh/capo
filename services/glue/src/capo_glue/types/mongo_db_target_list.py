"""Generated from Smithy shape ``com.amazonaws.glue#MongoDBTargetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.mongo_db_target

MongoDBTargetList: TypeAlias = list["capo_glue.types.mongo_db_target.MongoDBTarget"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MongoDBTargetList) -> list:
    import capo_glue.types.mongo_db_target

    out: list = []
    for item in value:
        out.append(capo_glue.types.mongo_db_target._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> MongoDBTargetList:
    import capo_glue.types.mongo_db_target

    out: MongoDBTargetList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.mongo_db_target._deserialize_aws_json_1_1(item))
    return out
