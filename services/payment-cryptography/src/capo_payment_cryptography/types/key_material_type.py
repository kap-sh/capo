"""Generated from Smithy shape ``com.amazonaws.paymentcryptography#KeyMaterialType``."""

from typing import Literal, TypeAlias

KeyMaterialType: TypeAlias = Literal[
    "TR34_KEY_BLOCK",
    "TR31_KEY_BLOCK",
    "ROOT_PUBLIC_KEY_CERTIFICATE",
    "TRUSTED_PUBLIC_KEY_CERTIFICATE",
    "KEY_CRYPTOGRAM",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: KeyMaterialType) -> str:
    return value
