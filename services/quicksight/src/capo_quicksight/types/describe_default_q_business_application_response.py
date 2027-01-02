"""Generated from Smithy shape ``com.amazonaws.quicksight#DescribeDefaultQBusinessApplicationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class DescribeDefaultQBusinessApplicationResponse(TypedDict, closed=True):
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""
    application_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The ID of the Amazon Q Business application that is linked to the Quick Sight account.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeDefaultQBusinessApplicationResponse:
    out: DescribeDefaultQBusinessApplicationResponse = {}  # type: ignore[typeddict-item]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    if data.get("ApplicationId") is not None:
        out["application_id"] = data["ApplicationId"]
    return out
