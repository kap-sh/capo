"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#MemberAccountIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.account_id

MemberAccountIdList: TypeAlias = list[
    "capo_partnercentral_channel.types.account_id.AccountId"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: MemberAccountIdList) -> list:
    return list(value)


def _deserialize_aws_json_1_0(data: list) -> MemberAccountIdList:
    return [item for item in data if item is not None]
