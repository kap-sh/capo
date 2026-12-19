"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#WrappedKeyMaterialFormat``."""

from typing import Literal, TypeAlias, cast

WrappedKeyMaterialFormat: TypeAlias = Literal[
    "KEY_CRYPTOGRAM",
    "TR31_KEY_BLOCK",
    "TR34_KEY_BLOCK",
]


# --- restJson1 ser/de ---
def serialize_json(value: WrappedKeyMaterialFormat) -> str:
    return value


def deserialize_json(data: str) -> WrappedKeyMaterialFormat:
    return cast(WrappedKeyMaterialFormat, data)
