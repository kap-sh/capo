"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#ChannelDefinitions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transcribe_streaming.types.channel_definition

ChannelDefinitions: TypeAlias = list[
    "capo_transcribe_streaming.types.channel_definition.ChannelDefinition"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ChannelDefinitions) -> list:
    import capo_transcribe_streaming.types.channel_definition

    out: list = []
    for item in value:
        out.append(
            capo_transcribe_streaming.types.channel_definition._serialize_json(item)
        )
    return out
