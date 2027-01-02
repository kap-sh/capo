"""Generated from Smithy shape ``com.amazonaws.gameliftstreams#GameLaunchArgList``."""

from typing import TypeAlias

GameLaunchArgList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: GameLaunchArgList) -> list:
    return list(value)


def _deserialize_json(data: list) -> GameLaunchArgList:
    return [item for item in data if item is not None]
