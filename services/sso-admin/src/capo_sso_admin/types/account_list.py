"""Generated from Smithy shape ``com.amazonaws.ssoadmin#AccountList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sso_admin.types.account_id

AccountList: TypeAlias = list["capo_sso_admin.types.account_id.AccountId"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AccountList:
    return [item for item in data if item is not None]
