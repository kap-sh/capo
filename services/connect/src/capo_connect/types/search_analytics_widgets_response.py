"""Generated from Smithy shape ``com.amazonaws.connect#SearchAnalyticsWidgetsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.analytics_widget_definition_list
    import capo_connect.types.approximate_total_count
    import capo_connect.types.next_token


class SearchAnalyticsWidgetsResponse(TypedDict, closed=True):
    widgets: "capo_connect.types.analytics_widget_definition_list.AnalyticsWidgetDefinitionList"
    """<p>The widgets that matched the search criteria.</p>"""
    next_token: NotRequired["capo_connect.types.next_token.NextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""
    approximate_total_count: NotRequired[
        "capo_connect.types.approximate_total_count.ApproximateTotalCount"
    ]
    """<p>The approximate total number of widgets that matched your search criteria.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: SearchAnalyticsWidgetsResponse) -> dict:
    out: dict = {}
    import capo_connect.types.analytics_widget_definition_list

    out["Widgets"] = capo_connect.types.analytics_widget_definition_list.serialize_json(
        value["widgets"]
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "approximate_total_count" in value:
        out["ApproximateTotalCount"] = value["approximate_total_count"]
    return out


def deserialize_json(data: dict) -> SearchAnalyticsWidgetsResponse:
    out: SearchAnalyticsWidgetsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Widgets") is not None:
        import capo_connect.types.analytics_widget_definition_list

        out["widgets"] = (
            capo_connect.types.analytics_widget_definition_list.deserialize_json(
                data["Widgets"]
            )
        )
    else:
        out["widgets"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("ApproximateTotalCount") is not None:
        out["approximate_total_count"] = data["ApproximateTotalCount"]
    return out
