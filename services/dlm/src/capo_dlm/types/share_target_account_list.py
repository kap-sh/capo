"""Generated from Smithy shape ``com.amazonaws.dlm#ShareTargetAccountList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dlm.types.aws_account_id

ShareTargetAccountList: TypeAlias = list["capo_dlm.types.aws_account_id.AwsAccountId"]


# --- restJson1 ser/de ---
def _serialize_json(value: ShareTargetAccountList) -> list:
    return list(value)


def _deserialize_json(data: list) -> ShareTargetAccountList:
    return [item for item in data if item is not None]
