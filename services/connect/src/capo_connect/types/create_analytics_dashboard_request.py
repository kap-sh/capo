"""Generated from Smithy shape ``com.amazonaws.connect#CreateAnalyticsDashboardRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.analytics_dashboard_description
    import capo_connect.types.analytics_dashboard_name
    import capo_connect.types.analytics_dashboard_owner_id
    import capo_connect.types.analytics_dashboard_status
    import capo_connect.types.analytics_dashboard_template_type
    import capo_connect.types.analytics_dashboard_template_version
    import capo_connect.types.analytics_dashboard_widget_list
    import capo_connect.types.analytics_data_segment_list
    import capo_connect.types.analytics_filter_option_list
    import capo_connect.types.analytics_filter_search_criteria
    import capo_connect.types.client_token
    import capo_connect.types.instance_id
    import capo_connect.types.tag_map


class CreateAnalyticsDashboardRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p>The identifier of the Connect Customer instance. You can <a href="https://docs.aws.amazon.com/connect/latest/adminguide/find-instance-arn.html">find the instance ID</a> in the Amazon Resource Name (ARN) of the instance.</p>"""
    name: "capo_connect.types.analytics_dashboard_name.AnalyticsDashboardName"
    """<p>The name of the dashboard.</p>"""
    description: NotRequired[
        "capo_connect.types.analytics_dashboard_description.AnalyticsDashboardDescription"
    ]
    """<p>The description of the dashboard.</p>"""
    status: "capo_connect.types.analytics_dashboard_status.AnalyticsDashboardStatus"
    """<p>The status of the dashboard. Valid values: <code>PUBLISHED</code> | <code>SAVED</code>. Set to <code>PUBLISHED</code> to make the dashboard available to users, or <code>SAVED</code> to keep it in draft state.</p>"""
    owner_id: NotRequired[
        "capo_connect.types.analytics_dashboard_owner_id.AnalyticsDashboardOwnerId"
    ]
    """<p>The identifier of the owner of the dashboard. This would correspond to a Connect Customer user id.</p>"""
    data_segments: NotRequired[
        "capo_connect.types.analytics_data_segment_list.AnalyticsDataSegmentList"
    ]
    """<p>The data segments of the dashboard, which narrows the set of data to retrieve to a specified time range or filters. A dashboard has one or two data segments, and one of them must have the <code>Id</code> <code>Initial</code> with a time range set.</p>"""
    filters: NotRequired[
        "capo_connect.types.analytics_filter_search_criteria.AnalyticsFilterSearchCriteria"
    ]
    """<p>The filters applied to all widgets on the dashboard.</p>"""
    filter_options: NotRequired[
        "capo_connect.types.analytics_filter_option_list.AnalyticsFilterOptionList"
    ]
    """<p>The filters that users viewing the dashboard can change.</p>"""
    template_type: NotRequired[
        "capo_connect.types.analytics_dashboard_template_type.AnalyticsDashboardTemplateType"
    ]
    """<p>The template type that the dashboard is created from.</p>"""
    template_version: NotRequired[
        "capo_connect.types.analytics_dashboard_template_version.AnalyticsDashboardTemplateVersion"
    ]
    """<p>The template version that the dashboard is created from.</p>"""
    tags: NotRequired["capo_connect.types.tag_map.TagMap"]
    """<p>The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1", "key2":"value2"} }.</p>"""
    widgets: NotRequired[
        "capo_connect.types.analytics_dashboard_widget_list.AnalyticsDashboardWidgetList"
    ]
    """<p>The widgets on the dashboard. A dashboard can have 1 to 11 widgets.</p>"""
    client_token: NotRequired["capo_connect.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided, the Amazon Web Services SDK populates this field. For more information about idempotency, see <a href="https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/">Making retries safe with idempotent APIs</a>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateAnalyticsDashboardRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    import capo_connect.types.analytics_dashboard_status

    out["Status"] = capo_connect.types.analytics_dashboard_status.serialize_json(
        value["status"]
    )
    if "owner_id" in value:
        out["OwnerId"] = value["owner_id"]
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
    if "tags" in value:
        import capo_connect.types.tag_map

        out["Tags"] = capo_connect.types.tag_map.serialize_json(value["tags"])
    if "widgets" in value:
        import capo_connect.types.analytics_dashboard_widget_list

        out["Widgets"] = (
            capo_connect.types.analytics_dashboard_widget_list.serialize_json(
                value["widgets"]
            )
        )
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    return out


def deserialize_json(data: dict) -> CreateAnalyticsDashboardRequest:
    out: CreateAnalyticsDashboardRequest = {}  # type: ignore[typeddict-item]
    if data.get("InstanceId") is not None:
        out["instance_id"] = data["InstanceId"]
    else:
        out["instance_id"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Status") is not None:
        import capo_connect.types.analytics_dashboard_status

        out["status"] = capo_connect.types.analytics_dashboard_status.deserialize_json(
            data["Status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_connect.types.analytics_dashboard_status.AnalyticsDashboardStatus", ""
        )
    if data.get("OwnerId") is not None:
        out["owner_id"] = data["OwnerId"]
    if data.get("DataSegments") is not None:
        import capo_connect.types.analytics_data_segment_list

        out["data_segments"] = (
            capo_connect.types.analytics_data_segment_list.deserialize_json(
                data["DataSegments"]
            )
        )
    if data.get("Filters") is not None:
        import capo_connect.types.analytics_filter_search_criteria

        out["filters"] = (
            capo_connect.types.analytics_filter_search_criteria.deserialize_json(
                data["Filters"]
            )
        )
    if data.get("FilterOptions") is not None:
        import capo_connect.types.analytics_filter_option_list

        out["filter_options"] = (
            capo_connect.types.analytics_filter_option_list.deserialize_json(
                data["FilterOptions"]
            )
        )
    if data.get("TemplateType") is not None:
        out["template_type"] = data["TemplateType"]
    if data.get("TemplateVersion") is not None:
        out["template_version"] = data["TemplateVersion"]
    if data.get("Tags") is not None:
        import capo_connect.types.tag_map

        out["tags"] = capo_connect.types.tag_map.deserialize_json(data["Tags"])
    if data.get("Widgets") is not None:
        import capo_connect.types.analytics_dashboard_widget_list

        out["widgets"] = (
            capo_connect.types.analytics_dashboard_widget_list.deserialize_json(
                data["Widgets"]
            )
        )
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    return out
