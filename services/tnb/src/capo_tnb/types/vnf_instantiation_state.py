"""Generated from Smithy shape ``com.amazonaws.tnb#VnfInstantiationState``."""

from typing import Literal, TypeAlias, cast

VnfInstantiationState: TypeAlias = Literal[
    "INSTANTIATED",
    "NOT_INSTANTIATED",
]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> VnfInstantiationState:
    return cast(VnfInstantiationState, data)
