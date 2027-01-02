"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#ChannelRole``."""

from typing import Literal, TypeAlias

ChannelRole: TypeAlias = Literal[
    "MASTER",
    "VIEWER",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ChannelRole) -> str:
    return value
