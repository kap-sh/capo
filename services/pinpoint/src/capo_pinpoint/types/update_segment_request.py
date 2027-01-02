"""Generated from Smithy shape ``com.amazonaws.pinpoint#UpdateSegmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.write_segment_request


class UpdateSegmentRequest(TypedDict, closed=True):
    application_id: "capo_pinpoint.types.__string.__string"
    """<p>The unique identifier for the application. This identifier is displayed as the <b>Project ID</b> on the Amazon Pinpoint console.</p>"""
    segment_id: "capo_pinpoint.types.__string.__string"
    """<p>The unique identifier for the segment.</p>"""
    write_segment_request: NotRequired[
        "capo_pinpoint.types.write_segment_request.WriteSegmentRequest"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateSegmentRequest) -> dict:
    out: dict = {}
    if "write_segment_request" in value:
        import capo_pinpoint.types.write_segment_request

        out["WriteSegmentRequest"] = (
            capo_pinpoint.types.write_segment_request._serialize_json(
                value["write_segment_request"]
            )
        )
    return out
