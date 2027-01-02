"""Generated from Smithy shape ``com.amazonaws.paymentcryptography#KeyDerivationHashAlgorithm``."""

from typing import Literal, TypeAlias

KeyDerivationHashAlgorithm: TypeAlias = Literal[
    "SHA_256",
    "SHA_384",
    "SHA_512",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: KeyDerivationHashAlgorithm) -> str:
    return value
