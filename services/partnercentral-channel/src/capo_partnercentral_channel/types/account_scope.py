"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#AccountScope``."""

from typing import Literal, TypeAlias, cast

AccountScope: TypeAlias = Literal[
    "ENTIRE_ORGANIZATION",
    "SPECIFIC_MEMBER_ACCOUNTS",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AccountScope) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> AccountScope:
    return cast(AccountScope, data)
