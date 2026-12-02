"""Generated from Smithy shape ``com.amazonaws.payments#BankAccountType``."""

from typing import Literal, TypeAlias, cast

BankAccountType: TypeAlias = Literal[
    "CHECKING",
    "SAVINGS",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: BankAccountType) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> BankAccountType:
    return cast(BankAccountType, data)
