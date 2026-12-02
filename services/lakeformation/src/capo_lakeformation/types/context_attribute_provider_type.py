"""Generated from Smithy shape ``com.amazonaws.lakeformation#ContextAttributeProviderType``."""

from typing import Literal, TypeAlias, cast

ContextAttributeProviderType: TypeAlias = Literal[
    "IAM",
    "IDP",
]


# --- restJson1 ser/de ---
def serialize_json(value: ContextAttributeProviderType) -> str:
    return value


def deserialize_json(data: str) -> ContextAttributeProviderType:
    return cast(ContextAttributeProviderType, data)
