"""Generated from Smithy shape ``com.amazonaws.connectcontactlens#PointOfInterest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect_contact_lens.types.offset_millis


class PointOfInterest(TypedDict, closed=True):
    begin_offset_millis: NotRequired[
        "capo_connect_contact_lens.types.offset_millis.OffsetMillis"
    ]
    """<p>The beginning offset (in milliseconds) where the match was detected.</p>"""
    end_offset_millis: NotRequired[
        "capo_connect_contact_lens.types.offset_millis.OffsetMillis"
    ]
    """<p>The ending offset (in milliseconds) where the match was detected.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PointOfInterest:
    out: PointOfInterest = {}  # type: ignore[typeddict-item]
    if data.get("BeginOffsetMillis") is not None:
        out["begin_offset_millis"] = data["BeginOffsetMillis"]
    if data.get("EndOffsetMillis") is not None:
        out["end_offset_millis"] = data["EndOffsetMillis"]
    return out
