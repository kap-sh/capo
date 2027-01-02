"""Generated from Smithy shape ``com.amazonaws.polly#VoiceList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_polly.types.voice

VoiceList: TypeAlias = list["capo_polly.types.voice.Voice"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> VoiceList:
    import capo_polly.types.voice

    out: VoiceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_polly.types.voice._deserialize_json(item))
    return out


def _redact_sensitive(value: VoiceList) -> list[Any]:
    import capo_polly.types.voice

    return [capo_polly.types.voice._redact_sensitive(item) for item in value]
