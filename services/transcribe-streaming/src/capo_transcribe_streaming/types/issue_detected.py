"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#IssueDetected``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transcribe_streaming.types.character_offsets


class IssueDetected(TypedDict, closed=True):
    character_offsets: NotRequired[
        "capo_transcribe_streaming.types.character_offsets.CharacterOffsets"
    ]
    """<p>Provides the timestamps that identify when in an audio segment the specified issue occurs.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IssueDetected:
    out: IssueDetected = {}  # type: ignore[typeddict-item]
    if data.get("CharacterOffsets") is not None:
        import capo_transcribe_streaming.types.character_offsets

        out["character_offsets"] = (
            capo_transcribe_streaming.types.character_offsets._deserialize_json(
                data["CharacterOffsets"]
            )
        )
    return out
