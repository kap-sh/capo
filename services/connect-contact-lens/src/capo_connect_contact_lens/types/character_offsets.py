"""Generated from Smithy shape ``com.amazonaws.connectcontactlens#CharacterOffsets``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect_contact_lens.types.character_offset


class CharacterOffsets(TypedDict, closed=True):
    begin_offset_char: NotRequired[
        "capo_connect_contact_lens.types.character_offset.CharacterOffset"
    ]
    """<p>The beginning of the issue.</p>"""
    end_offset_char: NotRequired[
        "capo_connect_contact_lens.types.character_offset.CharacterOffset"
    ]
    """<p>The end of the issue.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CharacterOffsets:
    out: CharacterOffsets = {}  # type: ignore[typeddict-item]
    if data.get("BeginOffsetChar") is not None:
        out["begin_offset_char"] = data["BeginOffsetChar"]
    if data.get("EndOffsetChar") is not None:
        out["end_offset_char"] = data["EndOffsetChar"]
    return out
