"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#CoverageStatus``."""

from typing import Literal, TypeAlias, cast

CoverageStatus: TypeAlias = Literal[
    "IN_EFFECT",
    "SUPERSEDED",
]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> CoverageStatus:
    return cast(CoverageStatus, data)
