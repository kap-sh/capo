"""Generated from Smithy shape ``com.amazonaws.connect#UpdateAnalyticsDashboardContentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.analytics_dashboard_id
    import capo_connect.types.analytics_dashboard_template_type
    import capo_connect.types.analytics_dashboard_template_version
    import capo_connect.types.analytics_dashboard_widget_list
    import capo_connect.types.analytics_data_segment_list
    import capo_connect.types.analytics_filter_option_list
    import capo_connect.types.analytics_filter_search_criteria
    import capo_connect.types.instance_id


class UpdateAnalyticsDashboardContentRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p>The identifier of the Connect Customer instance. You can <a href="https://docs.aws.amazon.com/connect/latest/adminguide/find-instance-arn.html">find the instance ID</a> in the Amazon Resource Name (ARN) of the instance.</p>"""
    dashboard_id: "capo_connect.types.analytics_dashboard_id.AnalyticsDashboardId"
    """<p>The identifier of the dashboard to update.</p>"""
    data_segments: NotRequired[
        "capo_connect.types.analytics_data_segment_list.AnalyticsDataSegmentList"
    ]
    """<p>The updated data segments of the dashboard. One of them must have the <code>Id</code> <code>Initial</code>.</p>"""
    filters: NotRequired[
        "capo_connect.types.analytics_filter_search_criteria.AnalyticsFilterSearchCriteria"
    ]
    """<p>The updated filters applied to all widgets on the dashboard.</p>"""
    filter_options: NotRequired[
        "capo_connect.types.analytics_filter_option_list.AnalyticsFilterOptionList"
    ]
    """<p>The updated filters that users viewing the dashboard can change.</p>"""
    template_type: NotRequired[
        "capo_connect.types.analytics_dashboard_template_type.AnalyticsDashboardTemplateType"
    ]
    """<p>The updated template type of the dashboard.</p>"""
    template_version: NotRequired[
        "capo_connect.types.analytics_dashboard_template_version.AnalyticsDashboardTemplateVersion"
    ]
    """<p>The updated template version of the dashboard.</p>"""
    widgets: NotRequired[
        "capo_connect.types.analytics_dashboard_widget_list.AnalyticsDashboardWidgetList"
    ]
    """<p>The updated widgets on the dashboard. A dashboard can have 1 to 11 widgets.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateAnalyticsDashboardContentRequest) -> dict:
    out: dict = {}
    if "data_segments" in value:
        import capo_connect.types.analytics_data_segment_list

        out["DataSegments"] = (
            capo_connect.types.analytics_data_segment_list.serialize_json(
                value["data_segments"]
            )
        )
    if "filters" in value:
        import capo_connect.types.analytics_filter_search_criteria

        out["Filters"] = (
            capo_connect.types.analytics_filter_search_criteria.serialize_json(
                value["filters"]
            )
        )
    if "filter_options" in value:
        import capo_connect.types.analytics_filter_option_list

        out["FilterOptions"] = (
            capo_connect.types.analytics_filter_option_list.serialize_json(
                value["filter_options"]
            )
        )
    if "template_type" in value:
        out["TemplateType"] = value["template_type"]
    if "template_version" in value:
        out["TemplateVersion"] = value["template_version"]
    if "widgets" in value:
        import capo_connect.types.analytics_dashboard_widget_list

        out["Widgets"] = (
            capo_connect.types.analytics_dashboard_widget_list.serialize_json(
                value["widgets"]
            )
        )
    return out
