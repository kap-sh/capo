"""Generated from Smithy shape ``com.amazonaws.bcmdashboards#ListDashboardsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bcm_dashboards.types.max_results
    import capo_bcm_dashboards.types.next_page_token


class ListDashboardsRequest(TypedDict, closed=True):
    max_results: NotRequired["capo_bcm_dashboards.types.max_results.MaxResults"]
    """<p>The maximum number of results to return in a single call. The default value is 20.</p>"""
    next_token: NotRequired["capo_bcm_dashboards.types.next_page_token.NextPageToken"]
    """<p>The token for the next page of results. Use the value returned in the previous response.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListDashboardsRequest) -> dict:
    out: dict = {}
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out
