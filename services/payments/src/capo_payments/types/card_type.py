"""Generated from Smithy shape ``com.amazonaws.payments#CardType``."""

from typing import Literal, TypeAlias, cast

CardType: TypeAlias = Literal[
    "CREDIT",
    "DEBIT",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: CardType) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> CardType:
    return cast(CardType, data)
