"""Generated from Smithy shape ``com.amazonaws.codegurusecurity#ScanState``."""

from typing import Literal, TypeAlias, cast

ScanState: TypeAlias = Literal[
    "InProgress",
    "Successful",
    "Failed",
]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> ScanState:
    return cast(ScanState, data)
