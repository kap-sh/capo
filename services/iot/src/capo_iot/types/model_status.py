"""Generated from Smithy shape ``com.amazonaws.iot#ModelStatus``."""

from typing import Literal, TypeAlias, cast

ModelStatus: TypeAlias = Literal[
    "PENDING_BUILD",
    "ACTIVE",
    "EXPIRED",
]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> ModelStatus:
    return cast(ModelStatus, data)
