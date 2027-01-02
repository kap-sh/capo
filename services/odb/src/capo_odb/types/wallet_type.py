"""Generated from Smithy shape ``com.amazonaws.odb#WalletType``."""

from typing import Literal, TypeAlias

WalletType: TypeAlias = Literal[
    "REGIONAL",
    "INSTANCE",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: WalletType) -> str:
    return value
