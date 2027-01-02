"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#EntityStatusFilter``."""

from typing import Literal, TypeAlias

EntityStatusFilter: TypeAlias = Literal[
    "ACTIVE",
    "DRAFT",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: EntityStatusFilter) -> str:
    return value
