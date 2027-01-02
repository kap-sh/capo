"""Generated from Smithy shape ``com.amazonaws.kms#KeyEncryptionMechanism``."""

from typing import Literal, TypeAlias

KeyEncryptionMechanism: TypeAlias = Literal["RSAES_OAEP_SHA_256",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: KeyEncryptionMechanism) -> str:
    return value
