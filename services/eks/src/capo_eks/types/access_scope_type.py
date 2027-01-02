"""Generated from Smithy shape ``com.amazonaws.eks#AccessScopeType``."""

from typing import Literal, TypeAlias, cast

AccessScopeType: TypeAlias = Literal[
    "cluster",
    "namespace",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AccessScopeType) -> str:
    return value


def _deserialize_json(data: str) -> AccessScopeType:
    return cast(AccessScopeType, data)
