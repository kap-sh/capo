"""Generated from Smithy shape ``com.amazonaws.quicksight#ListDashboardVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.dashboard_version_summary_list
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class ListDashboardVersionsResponse(TypedDict, closed=True):
    dashboard_version_summary_list: NotRequired[
        "capo_quicksight.types.dashboard_version_summary_list.DashboardVersionSummaryList"
    ]
    """<p>A structure that contains information about each version of the dashboard.</p>"""
    next_token: NotRequired["capo_quicksight.types.string.String"]
    """<p>The token for the next set of results, or null if there are no more results.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDashboardVersionsResponse:
    out: ListDashboardVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("DashboardVersionSummaryList") is not None:
        import capo_quicksight.types.dashboard_version_summary_list

        out["dashboard_version_summary_list"] = (
            capo_quicksight.types.dashboard_version_summary_list._deserialize_json(
                data["DashboardVersionSummaryList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
