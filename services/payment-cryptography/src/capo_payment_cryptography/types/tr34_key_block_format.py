"""Generated from Smithy shape ``com.amazonaws.paymentcryptography#Tr34KeyBlockFormat``."""

from typing import Literal, TypeAlias, cast

Tr34KeyBlockFormat: TypeAlias = Literal["X9_TR34_2012",]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: Tr34KeyBlockFormat) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> Tr34KeyBlockFormat:
    return cast(Tr34KeyBlockFormat, data)
