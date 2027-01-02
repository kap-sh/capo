"""Generated from Smithy shape ``com.amazonaws.entityresolution#AwsAccountIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_entityresolution.types.aws_account_id

AwsAccountIdList: TypeAlias = list[
    "capo_entityresolution.types.aws_account_id.AwsAccountId"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AwsAccountIdList:
    return [item for item in data if item is not None]
