"""Generated from Smithy shape ``com.amazonaws.lakeformation#AnyResourceSupportedTypes``."""

from typing import Literal, TypeAlias, cast

AnyResourceSupportedTypes: TypeAlias = Literal[
    "TABLE",
    "ALL",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AnyResourceSupportedTypes) -> str:
    return value


def _deserialize_json(data: str) -> AnyResourceSupportedTypes:
    return cast(AnyResourceSupportedTypes, data)
