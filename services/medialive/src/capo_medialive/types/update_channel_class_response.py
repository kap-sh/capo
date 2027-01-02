"""Generated from Smithy shape ``com.amazonaws.medialive#UpdateChannelClassResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.channel


class UpdateChannelClassResponse(TypedDict, closed=True):
    channel: NotRequired["capo_medialive.types.channel.Channel"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateChannelClassResponse:
    out: UpdateChannelClassResponse = {}  # type: ignore[typeddict-item]
    if data.get("channel") is not None:
        import capo_medialive.types.channel

        out["channel"] = capo_medialive.types.channel._deserialize_json(data["channel"])
    return out
