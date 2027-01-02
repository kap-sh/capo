"""Generated from Smithy shape ``com.amazonaws.devopsguru#AccountIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_guru.types.aws_account_id

AccountIdList: TypeAlias = list["capo_devops_guru.types.aws_account_id.AwsAccountId"]


# --- restJson1 ser/de ---
def _serialize_json(value: AccountIdList) -> list:
    return list(value)
