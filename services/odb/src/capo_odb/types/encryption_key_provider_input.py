"""Generated from Smithy shape ``com.amazonaws.odb#EncryptionKeyProviderInput``."""

from typing import Literal, TypeAlias

EncryptionKeyProviderInput: TypeAlias = Literal[
    "ORACLE_MANAGED",
    "AWS_KMS",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: EncryptionKeyProviderInput) -> str:
    return value
