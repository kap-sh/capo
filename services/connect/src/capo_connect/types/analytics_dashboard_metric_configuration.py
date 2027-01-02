"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsDashboardMetricConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.analytics_data_segment_list
    import capo_connect.types.analytics_filter_search_criteria
    import capo_connect.types.analytics_metric_configuration_overrides
    import capo_connect.types.analytics_widget_default_resource_type
    import capo_connect.types.analytics_widget_grouping_list
    import capo_connect.types.analytics_widget_metric_list
    import capo_connect.types.analytics_widget_sort_order


class AnalyticsDashboardMetricConfiguration(TypedDict, closed=True):
    data_segments: NotRequired[
        "capo_connect.types.analytics_data_segment_list.AnalyticsDataSegmentList"
    ]
    """<p>The data segments of the widget.</p>"""
    groupings: NotRequired[
        "capo_connect.types.analytics_widget_grouping_list.AnalyticsWidgetGroupingList"
    ]
    """<p>The groupings of the widget data.</p>"""
    metrics: NotRequired[
        "capo_connect.types.analytics_widget_metric_list.AnalyticsWidgetMetricList"
    ]
    """<p>The metrics shown in the widget.</p>"""
    sort_order: NotRequired[
        "capo_connect.types.analytics_widget_sort_order.AnalyticsWidgetSortOrder"
    ]
    """<p>The sort order of the widget data.</p>"""
    filters: NotRequired[
        "capo_connect.types.analytics_filter_search_criteria.AnalyticsFilterSearchCriteria"
    ]
    """<p>The filters applied to the widget data.</p>"""
    default_resource_type: NotRequired[
        "capo_connect.types.analytics_widget_default_resource_type.AnalyticsWidgetDefaultResourceType"
    ]
    """<p>The default resource type of the widget.</p>"""
    overrides: NotRequired[
        "capo_connect.types.analytics_metric_configuration_overrides.AnalyticsMetricConfigurationOverrides"
    ]
    """<p>Overrides for the metric configuration of a linked saved widget.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsDashboardMetricConfiguration) -> dict:
    out: dict = {}
    if "data_segments" in value:
        import capo_connect.types.analytics_data_segment_list

        out["DataSegments"] = (
            capo_connect.types.analytics_data_segment_list._serialize_json(
                value["data_segments"]
            )
        )
    if "groupings" in value:
        import capo_connect.types.analytics_widget_grouping_list

        out["Groupings"] = (
            capo_connect.types.analytics_widget_grouping_list._serialize_json(
                value["groupings"]
            )
        )
    if "metrics" in value:
        import capo_connect.types.analytics_widget_metric_list

        out["Metrics"] = (
            capo_connect.types.analytics_widget_metric_list._serialize_json(
                value["metrics"]
            )
        )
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
    if "default_resource_type" in value:
        out["DefaultResourceType"] = value["default_resource_type"]
    if "overrides" in value:
        import capo_connect.types.analytics_metric_configuration_overrides

        out["Overrides"] = (
            capo_connect.types.analytics_metric_configuration_overrides._serialize_json(
                value["overrides"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AnalyticsDashboardMetricConfiguration:
    out: AnalyticsDashboardMetricConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("DataSegments") is not None:
        import capo_connect.types.analytics_data_segment_list

        out["data_segments"] = (
            capo_connect.types.analytics_data_segment_list._deserialize_json(
                data["DataSegments"]
            )
        )
    if data.get("Groupings") is not None:
        import capo_connect.types.analytics_widget_grouping_list

        out["groupings"] = (
            capo_connect.types.analytics_widget_grouping_list._deserialize_json(
                data["Groupings"]
            )
        )
    if data.get("Metrics") is not None:
        import capo_connect.types.analytics_widget_metric_list

        out["metrics"] = (
            capo_connect.types.analytics_widget_metric_list._deserialize_json(
                data["Metrics"]
            )
        )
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
    if data.get("DefaultResourceType") is not None:
        out["default_resource_type"] = data["DefaultResourceType"]
    if data.get("Overrides") is not None:
        import capo_connect.types.analytics_metric_configuration_overrides

        out["overrides"] = (
            capo_connect.types.analytics_metric_configuration_overrides._deserialize_json(
                data["Overrides"]
            )
        )
    return out
