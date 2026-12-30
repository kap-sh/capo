"""Generated from Smithy shape ``com.amazonaws.lakeformation#ContextAttributeProviderType``."""

from typing import Literal, TypeAlias

ContextAttributeProviderType: TypeAlias = Literal[
    "IAM",
    "IDP",
]


# --- restJson1 ser/de ---
def serialize_json(value: ContextAttributeProviderType) -> str:
    return value
