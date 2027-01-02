"""Generated from Smithy shape ``com.amazonaws.acm#AccountScopeMode``."""

from typing import Literal, TypeAlias, cast

"""How the account and organizational unit lists are applied. Values can be added; clients must accept values they do not know."""
AccountScopeMode: TypeAlias = Literal[
    "ALL_ACCOUNTS",
    "INCLUDE",
    "EXCLUDE",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AccountScopeMode) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> AccountScopeMode:
    return cast(AccountScopeMode, data)
