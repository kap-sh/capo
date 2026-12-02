"""Generated from Smithy shape ``com.amazonaws.amplifygen3#AliasType``."""

from typing import Literal, TypeAlias, cast

AliasType: TypeAlias = Literal[
    "ENVIRONMENT",
    "BRANCH",
    "PULL_REQUEST",
]


# --- restJson1 ser/de ---
def serialize_json(value: AliasType) -> str:
    return value


def deserialize_json(data: str) -> AliasType:
    return cast(AliasType, data)
