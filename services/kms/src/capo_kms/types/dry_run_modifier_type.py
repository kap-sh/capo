"""Generated from Smithy shape ``com.amazonaws.kms#DryRunModifierType``."""

from typing import Literal, TypeAlias

DryRunModifierType: TypeAlias = Literal["IGNORE_CIPHERTEXT",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DryRunModifierType) -> str:
    return value
