"""Generated from Smithy shape ``com.amazonaws.connect#SearchAnalyticsDashboardsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.analytics_dashboard_definition_list
    import capo_connect.types.approximate_total_count
    import capo_connect.types.next_token


class SearchAnalyticsDashboardsResponse(TypedDict, closed=True):
    dashboards: "capo_connect.types.analytics_dashboard_definition_list.AnalyticsDashboardDefinitionList"
    """<p>The dashboards that matched the search criteria.</p>"""
    next_token: NotRequired["capo_connect.types.next_token.NextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""
    approximate_total_count: NotRequired[
        "capo_connect.types.approximate_total_count.ApproximateTotalCount"
    ]
    """<p>The approximate total number of dashboards that matched your search criteria.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: SearchAnalyticsDashboardsResponse) -> dict:
    out: dict = {}
    import capo_connect.types.analytics_dashboard_definition_list

    out["Dashboards"] = (
        capo_connect.types.analytics_dashboard_definition_list.serialize_json(
            value["dashboards"]
        )
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "approximate_total_count" in value:
        out["ApproximateTotalCount"] = value["approximate_total_count"]
    return out


def deserialize_json(data: dict) -> SearchAnalyticsDashboardsResponse:
    out: SearchAnalyticsDashboardsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Dashboards") is not None:
        import capo_connect.types.analytics_dashboard_definition_list

        out["dashboards"] = (
            capo_connect.types.analytics_dashboard_definition_list.deserialize_json(
                data["Dashboards"]
            )
        )
    else:
        out["dashboards"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("ApproximateTotalCount") is not None:
        out["approximate_total_count"] = data["ApproximateTotalCount"]
    return out
