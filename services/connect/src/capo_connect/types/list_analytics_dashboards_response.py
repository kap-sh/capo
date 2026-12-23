"""Generated from Smithy shape ``com.amazonaws.connect#ListAnalyticsDashboardsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.analytics_dashboard_summary_list
    import capo_connect.types.next_token


class ListAnalyticsDashboardsResponse(TypedDict, closed=True):
    dashboard_summary_list: "capo_connect.types.analytics_dashboard_summary_list.AnalyticsDashboardSummaryList"
    """<p>The list of dashboard summaries.</p>"""
    next_token: NotRequired["capo_connect.types.next_token.NextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListAnalyticsDashboardsResponse) -> dict:
    out: dict = {}
    import capo_connect.types.analytics_dashboard_summary_list

    out["DashboardSummaryList"] = (
        capo_connect.types.analytics_dashboard_summary_list.serialize_json(
            value["dashboard_summary_list"]
        )
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListAnalyticsDashboardsResponse:
    out: ListAnalyticsDashboardsResponse = {}  # type: ignore[typeddict-item]
    if data.get("DashboardSummaryList") is not None:
        import capo_connect.types.analytics_dashboard_summary_list

        out["dashboard_summary_list"] = (
            capo_connect.types.analytics_dashboard_summary_list.deserialize_json(
                data["DashboardSummaryList"]
            )
        )
    else:
        out["dashboard_summary_list"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
