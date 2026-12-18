"""Generated from Smithy shape ``com.amazonaws.medialive#StopChannelRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string


class StopChannelRequest(TypedDict, closed=True):
    channel_id: "capo_medialive.types.__string.__string"
    """A request to stop a running channel"""


# --- restJson1 ser/de ---
def serialize_json(value: StopChannelRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> StopChannelRequest:
    out: StopChannelRequest = {}  # type: ignore[typeddict-item]
    if data.get("ChannelId") is not None:
        out["channel_id"] = data["ChannelId"]
    else:
        out["channel_id"] = ""
    return out
