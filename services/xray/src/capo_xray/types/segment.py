"""Generated from Smithy shape ``com.amazonaws.xray#Segment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.segment_document
    import capo_xray.types.segment_id


class Segment(TypedDict, closed=True):
    id: NotRequired["capo_xray.types.segment_id.SegmentId"]
    """<p>The segment's ID.</p>"""
    document: NotRequired["capo_xray.types.segment_document.SegmentDocument"]
    """<p>The segment document.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Segment:
    out: Segment = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Document") is not None:
        out["document"] = data["Document"]
    return out
