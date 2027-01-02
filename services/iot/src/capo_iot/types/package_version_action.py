"""Generated from Smithy shape ``com.amazonaws.iot#PackageVersionAction``."""

from typing import Literal, TypeAlias

PackageVersionAction: TypeAlias = Literal[
    "PUBLISH",
    "DEPRECATE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PackageVersionAction) -> str:
    return value
