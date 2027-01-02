"""Generated from Smithy shape ``com.amazonaws.outposts#AssetState``."""

from typing import Literal, TypeAlias

AssetState: TypeAlias = Literal[
    "ACTIVE",
    "RETIRING",
    "ISOLATED",
    "INSTALLING",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AssetState) -> str:
    return value
