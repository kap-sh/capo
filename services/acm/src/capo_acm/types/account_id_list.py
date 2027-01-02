"""Generated from Smithy shape ``com.amazonaws.acm#AccountIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_acm.types.account_id

AccountIdList: TypeAlias = list["capo_acm.types.account_id.AccountId"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AccountIdList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> AccountIdList:
    return [item for item in data if item is not None]
