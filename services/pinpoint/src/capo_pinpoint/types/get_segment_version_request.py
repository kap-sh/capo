"""Generated from Smithy shape ``com.amazonaws.pinpoint#GetSegmentVersionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__string


class GetSegmentVersionRequest(TypedDict, closed=True):
    application_id: "capo_pinpoint.types.__string.__string"
    """<p>The unique identifier for the application. This identifier is displayed as the <b>Project ID</b> on the Amazon Pinpoint console.</p>"""
    segment_id: "capo_pinpoint.types.__string.__string"
    """<p>The unique identifier for the segment.</p>"""
    version: "capo_pinpoint.types.__string.__string"
    """<p>The unique version number (Version property) for the campaign version.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetSegmentVersionRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetSegmentVersionRequest:
    out: GetSegmentVersionRequest = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationId") is not None:
        out["application_id"] = data["ApplicationId"]
    else:
        out["application_id"] = ""
    if data.get("SegmentId") is not None:
        out["segment_id"] = data["SegmentId"]
    else:
        out["segment_id"] = ""
    if data.get("Version") is not None:
        out["version"] = data["Version"]
    else:
        out["version"] = ""
    return out
