"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#StringList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transcribe_streaming.types.string

StringList: TypeAlias = list["capo_transcribe_streaming.types.string.String"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> StringList:
    return [item for item in data if item is not None]
