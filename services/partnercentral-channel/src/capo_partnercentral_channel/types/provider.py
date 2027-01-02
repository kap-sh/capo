"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#Provider``."""

from typing import Literal, TypeAlias

Provider: TypeAlias = Literal[
    "DISTRIBUTOR",
    "DISTRIBUTION_SELLER",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Provider) -> str:
    return value
