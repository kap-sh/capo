"""Generated from Smithy shape ``com.amazonaws.connect#HierarchyGroupMatchType``."""

from typing import Literal, TypeAlias

HierarchyGroupMatchType: TypeAlias = Literal[
    "EXACT",
    "WITH_CHILD_GROUPS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: HierarchyGroupMatchType) -> str:
    return value
