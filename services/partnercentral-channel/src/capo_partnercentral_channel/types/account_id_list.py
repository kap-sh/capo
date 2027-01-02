"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#AccountIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.account_id

AccountIdList: TypeAlias = list[
    "capo_partnercentral_channel.types.account_id.AccountId"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AccountIdList) -> list:
    return list(value)
