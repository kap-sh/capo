"""Generated from Smithy shape ``com.amazonaws.networkmanager#SiteState``."""

from typing import Literal, TypeAlias, cast

SiteState: TypeAlias = Literal[
    "PENDING",
    "AVAILABLE",
    "DELETING",
    "UPDATING",
]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> SiteState:
    return cast(SiteState, data)
