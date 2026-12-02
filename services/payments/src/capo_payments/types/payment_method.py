"""Generated from Smithy shape ``com.amazonaws.payments#PaymentMethod``."""

from typing import Literal, TypeAlias, cast

PaymentMethod: TypeAlias = Literal[
    "CARD",
    "US_ACH_BANK_ACCOUNT",
    "SEPA_BANK_ACCOUNT",
    "UK_BACS_BANK_ACCOUNT",
    "IN_NET_BANKING",
    "CN_BANK_REDIRECT",
    "UPI",
    "PIX",
    "PAY_BY_INVOICE",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: PaymentMethod) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> PaymentMethod:
    return cast(PaymentMethod, data)
