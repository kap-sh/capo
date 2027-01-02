"""Generated from Smithy shape ``com.amazonaws.inspector#ListReturnedArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector.types.arn

ListReturnedArnList: TypeAlias = list["capo_inspector.types.arn.Arn"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ListReturnedArnList:
    return [item for item in data if item is not None]
