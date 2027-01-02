"""Generated from Smithy shape ``com.amazonaws.mediatailor#ClipRange``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediatailor.types.__long


class ClipRange(TypedDict, closed=True):
    end_offset_millis: "capo_mediatailor.types.__long.__long"
    """<p>The end offset of the clip range, in milliseconds, starting from the beginning of the VOD source associated with the program.</p>"""
    start_offset_millis: NotRequired["capo_mediatailor.types.__long.__long"]
    """<p>The start offset of the clip range, in milliseconds. This offset truncates the start at the number of milliseconds into the duration of the VOD source.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ClipRange) -> dict:
    out: dict = {}
    out["EndOffsetMillis"] = value.get("end_offset_millis", 0)
    if "start_offset_millis" in value:
        out["StartOffsetMillis"] = value["start_offset_millis"]
    return out


def _deserialize_json(data: dict) -> ClipRange:
    out: ClipRange = {}  # type: ignore[typeddict-item]
    if data.get("EndOffsetMillis") is not None:
        out["end_offset_millis"] = data["EndOffsetMillis"]
    else:
        out["end_offset_millis"] = 0
    if data.get("StartOffsetMillis") is not None:
        out["start_offset_millis"] = data["StartOffsetMillis"]
    return out
