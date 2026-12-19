"""Generated from Smithy shape ``com.amazonaws.paymentcryptography#WrappedKeyMaterialFormat``."""

from typing import Literal, TypeAlias, cast

WrappedKeyMaterialFormat: TypeAlias = Literal[
    "KEY_CRYPTOGRAM",
    "TR31_KEY_BLOCK",
    "TR34_KEY_BLOCK",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: WrappedKeyMaterialFormat) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> WrappedKeyMaterialFormat:
    return cast(WrappedKeyMaterialFormat, data)
