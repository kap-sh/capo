"""Generated from Smithy shape ``com.amazonaws.ssmincidents#EmptyChatChannel``."""

from typing_extensions import TypedDict


class EmptyChatChannel(TypedDict, closed=True):
    pass


# --- restJson1 ser/de ---
def _serialize_json(value: EmptyChatChannel) -> dict:
    out: dict = {}
    return out


def _deserialize_json(data: dict) -> EmptyChatChannel:
    out: EmptyChatChannel = {}  # type: ignore[typeddict-item]
    return out
