"""Generated from Smithy shape ``com.amazonaws.greengrassv2#InstalledComponentTopologyFilter``."""

from typing import Literal, TypeAlias

InstalledComponentTopologyFilter: TypeAlias = Literal[
    "ALL",
    "ROOT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: InstalledComponentTopologyFilter) -> str:
    return value
