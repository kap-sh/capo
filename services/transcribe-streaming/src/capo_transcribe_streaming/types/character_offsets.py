"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#CharacterOffsets``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transcribe_streaming.types.integer


class CharacterOffsets(TypedDict, closed=True):
    begin: NotRequired["capo_transcribe_streaming.types.integer.Integer"]
    """<p>Provides the character count of the first character where a match is identified. For example, the first character associated with an issue or a category match in a segment transcript.</p>"""
    end: NotRequired["capo_transcribe_streaming.types.integer.Integer"]
    """<p>Provides the character count of the last character where a match is identified. For example, the last character associated with an issue or a category match in a segment transcript.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CharacterOffsets:
    out: CharacterOffsets = {}  # type: ignore[typeddict-item]
    if data.get("Begin") is not None:
        out["begin"] = data["Begin"]
    if data.get("End") is not None:
        out["end"] = data["End"]
    return out
