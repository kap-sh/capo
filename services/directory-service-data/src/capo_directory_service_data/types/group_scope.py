"""Generated from Smithy shape ``com.amazonaws.directoryservicedata#GroupScope``."""

from typing import Literal, TypeAlias, cast

GroupScope: TypeAlias = Literal[
    "DomainLocal",
    "Global",
    "Universal",
    "BuiltinLocal",
]


# --- restJson1 ser/de ---
def _serialize_json(value: GroupScope) -> str:
    return value


def _deserialize_json(data: str) -> GroupScope:
    return cast(GroupScope, data)
