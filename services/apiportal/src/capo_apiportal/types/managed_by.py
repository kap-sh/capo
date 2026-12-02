"""Generated from Smithy shape ``com.amazonaws.apiportal#ManagedBy``."""

from typing import Literal, TypeAlias, cast

"""Who manages a MANAGED item, relative to the caller. Absent when the item is SHADOW. SELF - the caller account has created the ManagedApi. ORGANIZATION - some other account in the caller's organization has, but the caller has not."""
ManagedBy: TypeAlias = Literal[
    "SELF",
    "ORGANIZATION",
]


# --- restJson1 ser/de ---
def serialize_json(value: ManagedBy) -> str:
    return value


def deserialize_json(data: str) -> ManagedBy:
    return cast(ManagedBy, data)
