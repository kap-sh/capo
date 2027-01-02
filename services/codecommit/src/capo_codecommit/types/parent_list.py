"""Generated from Smithy shape ``com.amazonaws.codecommit#ParentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecommit.types.object_id

ParentList: TypeAlias = list["capo_codecommit.types.object_id.ObjectId"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ParentList:
    return [item for item in data if item is not None]
