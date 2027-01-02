"""Generated from Smithy shape ``com.amazonaws.sqs#AWSAccountIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sqs.types.string

AWSAccountIdList: TypeAlias = list["capo_sqs.types.string.String"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AWSAccountIdList) -> list:
    return list(value)
