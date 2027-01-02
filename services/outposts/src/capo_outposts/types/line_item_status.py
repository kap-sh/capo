"""Generated from Smithy shape ``com.amazonaws.outposts#LineItemStatus``."""

from typing import Literal, TypeAlias, cast

LineItemStatus: TypeAlias = Literal[
    "PREPARING",
    "BUILDING",
    "SHIPPED",
    "DELIVERED",
    "INSTALLING",
    "INSTALLED",
    "ERROR",
    "CANCELLED",
    "REPLACED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> LineItemStatus:
    return cast(LineItemStatus, data)
