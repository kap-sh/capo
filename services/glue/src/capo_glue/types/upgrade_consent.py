"""Generated from Smithy shape ``com.amazonaws.glue#UpgradeConsent``."""

from typing import Literal, TypeAlias

UpgradeConsent: TypeAlias = Literal[
    "APPROVE",
    "DECLINE",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpgradeConsent) -> str:
    return value
