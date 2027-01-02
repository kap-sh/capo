"""Generated from Smithy shape ``com.amazonaws.amplifygen3#AccessControlScope``."""

from typing import Literal, TypeAlias, cast

AccessControlScope: TypeAlias = Literal[
    "ALL_DEPLOYMENTS",
    "NON_ACTIVE_DEPLOYMENTS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AccessControlScope) -> str:
    return value


def _deserialize_json(data: str) -> AccessControlScope:
    return cast(AccessControlScope, data)
