"""Generated from Smithy shape ``com.amazonaws.mediatailor#ChannelState``."""

from typing import Literal, TypeAlias, cast

ChannelState: TypeAlias = Literal[
    "RUNNING",
    "STOPPED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ChannelState:
    return cast(ChannelState, data)
