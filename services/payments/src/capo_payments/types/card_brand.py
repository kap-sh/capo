"""Generated from Smithy shape ``com.amazonaws.payments#CardBrand``."""

from typing import Literal, TypeAlias, cast

CardBrand: TypeAlias = Literal[
    "VISA",
    "MASTERCARD",
    "AMEX",
    "DISCOVER",
    "JCB",
    "RUPAY",
    "CHINA_UNIONPAY",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: CardBrand) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> CardBrand:
    return cast(CardBrand, data)
