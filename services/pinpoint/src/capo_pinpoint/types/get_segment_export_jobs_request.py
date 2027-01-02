"""Generated from Smithy shape ``com.amazonaws.pinpoint#GetSegmentExportJobsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__string


class GetSegmentExportJobsRequest(TypedDict, closed=True):
    application_id: "capo_pinpoint.types.__string.__string"
    """<p>The unique identifier for the application. This identifier is displayed as the <b>Project ID</b> on the Amazon Pinpoint console.</p>"""
    page_size: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The maximum number of items to include in each page of a paginated response. This parameter is not supported for application, campaign, and journey metrics.</p>"""
    segment_id: "capo_pinpoint.types.__string.__string"
    """<p>The unique identifier for the segment.</p>"""
    token: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The NextToken string that specifies which page of results to return in a paginated response.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetSegmentExportJobsRequest) -> dict:
    out: dict = {}
    return out
