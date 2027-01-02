"""Generated from Smithy shape ``com.amazonaws.amplifygen3#WafStatus``."""

from typing import Literal, TypeAlias, cast

WafStatus: TypeAlias = Literal[
    "ASSOCIATING",
    "ASSOCIATED",
    "ASSOCIATION_FAILED",
    "DISASSOCIATING",
    "DISASSOCIATION_FAILED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> WafStatus:
    return cast(WafStatus, data)
