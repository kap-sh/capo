"""Generated from Smithy shape ``com.amazonaws.wickr#BotStatus``."""

from typing import Literal, TypeAlias, cast

BotStatus: TypeAlias = Literal[
    1,
    2,
]


# --- restJson1 ser/de ---
def _serialize_json(value: BotStatus) -> int:
    return value


def _deserialize_json(data: int) -> BotStatus:
    return cast(BotStatus, data)
