"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#BotAliasStatus``."""

from typing import Literal, TypeAlias, cast

BotAliasStatus: TypeAlias = Literal[
    "Creating",
    "Available",
    "Deleting",
    "Failed",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> BotAliasStatus:
    return cast(BotAliasStatus, data)
