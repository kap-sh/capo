"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#RandomKeySendVariantMask``."""

from typing import Literal, TypeAlias

RandomKeySendVariantMask: TypeAlias = Literal[
    "VARIANT_MASK_82C0",
    "VARIANT_MASK_82",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RandomKeySendVariantMask) -> str:
    return value
