"""Generated from Smithy shape ``com.amazonaws.pinpoint#UpdateVoiceChannelResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.voice_channel_response


class UpdateVoiceChannelResponse(TypedDict, closed=True):
    voice_channel_response: NotRequired[
        "capo_pinpoint.types.voice_channel_response.VoiceChannelResponse"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateVoiceChannelResponse:
    out: UpdateVoiceChannelResponse = {}  # type: ignore[typeddict-item]
    if data.get("VoiceChannelResponse") is not None:
        import capo_pinpoint.types.voice_channel_response

        out["voice_channel_response"] = (
            capo_pinpoint.types.voice_channel_response._deserialize_json(
                data["VoiceChannelResponse"]
            )
        )
    return out
