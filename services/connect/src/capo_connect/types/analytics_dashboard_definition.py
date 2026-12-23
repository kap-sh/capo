"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsDashboardDefinition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.analytics_dashboard_description
    import capo_connect.types.analytics_dashboard_id
    import capo_connect.types.analytics_dashboard_name
    import capo_connect.types.analytics_dashboard_owner_id
    import capo_connect.types.analytics_dashboard_status
    import capo_connect.types.analytics_dashboard_template_type
    import capo_connect.types.analytics_dashboard_template_version
    import capo_connect.types.analytics_dashboard_type
    import capo_connect.types.analytics_dashboard_widget_list
    import capo_connect.types.analytics_data_segment_list
    import capo_connect.types.analytics_filter_option_list
    import capo_connect.types.analytics_filter_search_criteria
    import capo_connect.types.arn
    import capo_connect.types.created_by_info
    import capo_connect.types.region_name
    import capo_connect.types.tag_map
    import capo_connect.types.timestamp


class AnalyticsDashboardDefinition(TypedDict, closed=True):
    arn: "capo_connect.types.arn.ARN"
    """<p>The Amazon Resource Name (ARN) of the dashboard.</p>"""
    id: "capo_connect.types.analytics_dashboard_id.AnalyticsDashboardId"
    """<p>The identifier of the dashboard.</p>"""
    name: "capo_connect.types.analytics_dashboard_name.AnalyticsDashboardName"
    """<p>The name of the dashboard.</p>"""
    description: NotRequired[
        "capo_connect.types.analytics_dashboard_description.AnalyticsDashboardDescription"
    ]
    """<p>The description of the dashboard.</p>"""
    status: "capo_connect.types.analytics_dashboard_status.AnalyticsDashboardStatus"
    """<p>The status of the dashboard. Valid values: <code>PUBLISHED</code> | <code>SAVED</code>.</p>"""
    owner_id: NotRequired[
        "capo_connect.types.analytics_dashboard_owner_id.AnalyticsDashboardOwnerId"
    ]
    """<p>The identifier of the owner of the dashboard.</p>"""
    type: "capo_connect.types.analytics_dashboard_type.AnalyticsDashboardType"
    """<p>The type of the dashboard. Valid values: <code>CUSTOMER_MANAGED</code> | <code>AWS_MANAGED</code>.</p>"""
    template_type: NotRequired[
        "capo_connect.types.analytics_dashboard_template_type.AnalyticsDashboardTemplateType"
    ]
    """<p>The template type that the dashboard was created from.</p>"""
    template_version: NotRequired[
        "capo_connect.types.analytics_dashboard_template_version.AnalyticsDashboardTemplateVersion"
    ]
    """<p>The template version that the dashboard was created from.</p>"""
    data_segments: (
        "capo_connect.types.analytics_data_segment_list.AnalyticsDataSegmentList"
    )
    """<p>The data segments of the dashboard.</p>"""
    filter_options: NotRequired[
        "capo_connect.types.analytics_filter_option_list.AnalyticsFilterOptionList"
    ]
    """<p>The filters that users viewing the dashboard can change.</p>"""
    filters: NotRequired[
        "capo_connect.types.analytics_filter_search_criteria.AnalyticsFilterSearchCriteria"
    ]
    """<p>The filters applied to all widgets on the dashboard.</p>"""
    widgets: "capo_connect.types.analytics_dashboard_widget_list.AnalyticsDashboardWidgetList"
    """<p>The widgets on the dashboard.</p>"""
    created_time: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The timestamp of when the dashboard was created.</p>"""
    created_user: NotRequired["capo_connect.types.created_by_info.CreatedByInfo"]
    """<p>The user or identity that created the dashboard.</p>"""
    last_modified_region: NotRequired["capo_connect.types.region_name.RegionName"]
    """<p>The Region where the dashboard was last modified.</p>"""
    last_modified_time: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The timestamp of when the dashboard was last modified.</p>"""
    last_modified_user: NotRequired["capo_connect.types.created_by_info.CreatedByInfo"]
    """<p>The user or identity that last modified the dashboard.</p>"""
    tags: NotRequired["capo_connect.types.tag_map.TagMap"]
    """<p>The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1", "key2":"value2"} }.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AnalyticsDashboardDefinition) -> dict:
    out: dict = {}
    out["Arn"] = value["arn"]
    out["Id"] = value["id"]
    out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    import capo_connect.types.analytics_dashboard_status

    out["Status"] = capo_connect.types.analytics_dashboard_status.serialize_json(
        value["status"]
    )
    if "owner_id" in value:
        out["OwnerId"] = value["owner_id"]
    import capo_connect.types.analytics_dashboard_type

    out["Type"] = capo_connect.types.analytics_dashboard_type.serialize_json(
        value["type"]
    )
    if "template_type" in value:
        out["TemplateType"] = value["template_type"]
    if "template_version" in value:
        out["TemplateVersion"] = value["template_version"]
    import capo_connect.types.analytics_data_segment_list

    out["DataSegments"] = capo_connect.types.analytics_data_segment_list.serialize_json(
        value["data_segments"]
    )
    if "filter_options" in value:
        import capo_connect.types.analytics_filter_option_list

        out["FilterOptions"] = (
            capo_connect.types.analytics_filter_option_list.serialize_json(
                value["filter_options"]
            )
        )
    if "filters" in value:
        import capo_connect.types.analytics_filter_search_criteria

        out["Filters"] = (
            capo_connect.types.analytics_filter_search_criteria.serialize_json(
                value["filters"]
            )
        )
    import capo_connect.types.analytics_dashboard_widget_list

    out["Widgets"] = capo_connect.types.analytics_dashboard_widget_list.serialize_json(
        value["widgets"]
    )
    if "created_time" in value:
        import capo_connect.types.timestamp

        out["CreatedTime"] = capo_connect.types.timestamp.serialize_json(
            value["created_time"]
        )
    if "created_user" in value:
        import capo_connect.types.created_by_info

        out["CreatedUser"] = capo_connect.types.created_by_info.serialize_json(
            value["created_user"]
        )
    if "last_modified_region" in value:
        out["LastModifiedRegion"] = value["last_modified_region"]
    if "last_modified_time" in value:
        import capo_connect.types.timestamp

        out["LastModifiedTime"] = capo_connect.types.timestamp.serialize_json(
            value["last_modified_time"]
        )
    if "last_modified_user" in value:
        import capo_connect.types.created_by_info

        out["LastModifiedUser"] = capo_connect.types.created_by_info.serialize_json(
            value["last_modified_user"]
        )
    if "tags" in value:
        import capo_connect.types.tag_map

        out["Tags"] = capo_connect.types.tag_map.serialize_json(value["tags"])
    return out


def deserialize_json(data: dict) -> AnalyticsDashboardDefinition:
    out: AnalyticsDashboardDefinition = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    else:
        out["arn"] = ""
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    else:
        out["id"] = ""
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
    if data.get("Type") is not None:
        import capo_connect.types.analytics_dashboard_type

        out["type"] = capo_connect.types.analytics_dashboard_type.deserialize_json(
            data["Type"]
        )
    else:
        import typing

        out["type"] = typing.cast(
            "capo_connect.types.analytics_dashboard_type.AnalyticsDashboardType", ""
        )
    if data.get("TemplateType") is not None:
        out["template_type"] = data["TemplateType"]
    if data.get("TemplateVersion") is not None:
        out["template_version"] = data["TemplateVersion"]
    if data.get("DataSegments") is not None:
        import capo_connect.types.analytics_data_segment_list

        out["data_segments"] = (
            capo_connect.types.analytics_data_segment_list.deserialize_json(
                data["DataSegments"]
            )
        )
    else:
        out["data_segments"] = []
    if data.get("FilterOptions") is not None:
        import capo_connect.types.analytics_filter_option_list

        out["filter_options"] = (
            capo_connect.types.analytics_filter_option_list.deserialize_json(
                data["FilterOptions"]
            )
        )
    if data.get("Filters") is not None:
        import capo_connect.types.analytics_filter_search_criteria

        out["filters"] = (
            capo_connect.types.analytics_filter_search_criteria.deserialize_json(
                data["Filters"]
            )
        )
    if data.get("Widgets") is not None:
        import capo_connect.types.analytics_dashboard_widget_list

        out["widgets"] = (
            capo_connect.types.analytics_dashboard_widget_list.deserialize_json(
                data["Widgets"]
            )
        )
    else:
        out["widgets"] = []
    if data.get("CreatedTime") is not None:
        import capo_connect.types.timestamp

        out["created_time"] = capo_connect.types.timestamp.deserialize_json(
            data["CreatedTime"]
        )
    if data.get("CreatedUser") is not None:
        import capo_connect.types.created_by_info

        out["created_user"] = capo_connect.types.created_by_info.deserialize_json(
            data["CreatedUser"]
        )
    if data.get("LastModifiedRegion") is not None:
        out["last_modified_region"] = data["LastModifiedRegion"]
    if data.get("LastModifiedTime") is not None:
        import capo_connect.types.timestamp

        out["last_modified_time"] = capo_connect.types.timestamp.deserialize_json(
            data["LastModifiedTime"]
        )
    if data.get("LastModifiedUser") is not None:
        import capo_connect.types.created_by_info

        out["last_modified_user"] = capo_connect.types.created_by_info.deserialize_json(
            data["LastModifiedUser"]
        )
    if data.get("Tags") is not None:
        import capo_connect.types.tag_map

        out["tags"] = capo_connect.types.tag_map.deserialize_json(data["Tags"])
    return out
