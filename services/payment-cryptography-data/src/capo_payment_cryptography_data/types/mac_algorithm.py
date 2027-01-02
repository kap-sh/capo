"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#MacAlgorithm``."""

from typing import Literal, TypeAlias

MacAlgorithm: TypeAlias = Literal[
    "ISO9797_ALGORITHM1",
    "ISO9797_ALGORITHM3",
    "CMAC",
    "HMAC",
    "HMAC_SHA224",
    "HMAC_SHA256",
    "HMAC_SHA384",
    "HMAC_SHA512",
    "AS2805_4_1",
]


# --- restJson1 ser/de ---
def _serialize_json(value: MacAlgorithm) -> str:
    return value
