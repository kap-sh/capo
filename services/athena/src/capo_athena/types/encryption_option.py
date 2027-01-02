"""Generated from Smithy shape ``com.amazonaws.athena#EncryptionOption``."""

from typing import Literal, TypeAlias, cast

EncryptionOption: TypeAlias = Literal[
    "SSE_S3",
    "SSE_KMS",
    "CSE_KMS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: EncryptionOption) -> str:
    return value


def _deserialize_json(data: str) -> EncryptionOption:
    return cast(EncryptionOption, data)
