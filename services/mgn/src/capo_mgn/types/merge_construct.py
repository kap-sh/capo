"""Generated from Smithy shape ``com.amazonaws.mgn#MergeConstruct``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.construct_id
    import capo_mgn.types.segment_id


class MergeConstruct(TypedDict, closed=True):
    segment_id: NotRequired["capo_mgn.types.segment_id.SegmentID"]
    """<p>The segment ID of the construct to merge.</p>"""
    construct_id: NotRequired["capo_mgn.types.construct_id.ConstructID"]
    """<p>The construct ID to merge.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MergeConstruct) -> dict:
    out: dict = {}
    if "segment_id" in value:
        out["segmentID"] = value["segment_id"]
    if "construct_id" in value:
        out["constructID"] = value["construct_id"]
    return out
