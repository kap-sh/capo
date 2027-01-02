"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsMetricConfigurationOverrides``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.analytics_filter_search_criteria
    import capo_connect.types.analytics_widget_sort_order


class AnalyticsMetricConfigurationOverrides(TypedDict, closed=True):
    sort_order: NotRequired[
        "capo_connect.types.analytics_widget_sort_order.AnalyticsWidgetSortOrder"
    ]
    """<p>The sort order to use instead of the sort order of the saved widget.</p>"""
    filters: NotRequired[
        "capo_connect.types.analytics_filter_search_criteria.AnalyticsFilterSearchCriteria"
    ]
    """<p>The filters to use instead of the filters of the saved widget.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsMetricConfigurationOverrides) -> dict:
    out: dict = {}
    if "sort_order" in value:
        import capo_connect.types.analytics_widget_sort_order

        out["SortOrder"] = (
            capo_connect.types.analytics_widget_sort_order._serialize_json(
                value["sort_order"]
            )
        )
    if "filters" in value:
        import capo_connect.types.analytics_filter_search_criteria

        out["Filters"] = (
            capo_connect.types.analytics_filter_search_criteria._serialize_json(
                value["filters"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AnalyticsMetricConfigurationOverrides:
    out: AnalyticsMetricConfigurationOverrides = {}  # type: ignore[typeddict-item]
    if data.get("SortOrder") is not None:
        import capo_connect.types.analytics_widget_sort_order

        out["sort_order"] = (
            capo_connect.types.analytics_widget_sort_order._deserialize_json(
                data["SortOrder"]
            )
        )
    if data.get("Filters") is not None:
        import capo_connect.types.analytics_filter_search_criteria

        out["filters"] = (
            capo_connect.types.analytics_filter_search_criteria._deserialize_json(
                data["Filters"]
            )
        )
    return out
