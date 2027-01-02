"""Generated from Smithy shape ``com.amazonaws.sqs#ActionNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sqs.types.string

ActionNameList: TypeAlias = list["capo_sqs.types.string.String"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ActionNameList) -> list:
    return list(value)
