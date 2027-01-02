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
    """<p>The filters that users viewing the dashboard can change.</p> <p>Valid filter options: <code>AGENT</code> | <code>AGENT_STATUS</code> | <code>AI_AGENT_NAME</code> | <code>AI_AGENT_TYPE</code> | <code>AI_PROMPT_TYPE</code> | <code>AI_TOOL_NAME</code> | <code>AI_USE_CASE</code> | <code>AGENT_HIERARCHY_LEVEL_ONE</code> | <code>AGENT_HIERARCHY_LEVEL_TWO</code> | <code>AGENT_HIERARCHY_LEVEL_THREE</code> | <code>AGENT_HIERARCHY_LEVEL_FOUR</code> | <code>AGENT_HIERARCHY_LEVEL_FIVE</code> | <code>ASSIGNED_USER</code> | <code>BOT_ID</code> | <code>BOT_LOCALE</code> | <code>BOT_VERSION</code> | <code>CAMPAIGN</code> | <code>CAMPAIGN_DELIVERY_EVENT_TYPE</code> | <code>CASE_STATUS</code> | <code>CASE_TEMPLATE_ARN</code> | <code>CHANNEL</code> | <code>CONTACT_CATEGORY</code> | <code>CONTACT_STATE</code> | <code>contact/segmentAttributes/connect:Subtype</code> | <code>contact/segmentAttributes/connect:ValidationTestType</code> | <code>contact/segmentAttributes/connect:WorkloadType</code> | <code>CURRENT_ACTIVE_SLOTS</code> | <code>CURRENT_AGENT_ADHERENCE_STATUS</code> | <code>CURRENT_AGENT_SCHEDULED_ACTIVITY</code> | <code>CURRENT_AGENT_ADHERENCE_STATUS_DURATION</code> | <code>CURRENT_AGENT_SCHEDULE_ADHERENCE</code> | <code>CURRENT_SLOTS_ACTIVE</code> | <code>DELIVERY_DISPOSITION</code> | <code>EMAIL_ADDRESS</code> | <code>EVALUATED_PARTICIPANT_ID</code> | <code>EVALUATED_PARTICIPANT_TYPE</code> | <code>EVALUATION_FORM</code> | <code>EVALUATION_QUESTION</code> | <code>EVALUATION_SECTION</code> | <code>EVALUATION_SOURCE</code> | <code>EVALUATOR_ID</code> | <code>FLOW_TYPE</code> | <code>FLOWS_MODULE_RESOURCE_ID</code> | <code>FLOWS_RESOURCE_ID</code> | <code>INITIATING_FLOW</code> | <code>LAST_UPDATED_USER</code> | <code>LIFETIME_VALUE</code> | <code>PERFORMED_BY_USER_ARN</code> | <code>PROFICIENCY</code> | <code>Q_CONNECT_ENABLED</code> | <code>QUEUE</code> | <code>REPEAT_CALLER</code> | <code>ROUTING_PROFILE</code> | <code>ROUTING_STEP_EXPRESSION</code> | <code>SLA_NAME</code> | <code>SLA_STATUS</code> | <code>TELEPHONE_NUMBER</code> | <code>TEST_CASE</code> | <code>TEST_CASE_EXECUTION_RESULT</code> | </p>"""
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
def _deserialize_json(data: dict) -> AnalyticsDashboardDefinition:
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

        out["status"] = capo_connect.types.analytics_dashboard_status._deserialize_json(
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

        out["type"] = capo_connect.types.analytics_dashboard_type._deserialize_json(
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
            capo_connect.types.analytics_data_segment_list._deserialize_json(
                data["DataSegments"]
            )
        )
    else:
        out["data_segments"] = []
    if data.get("FilterOptions") is not None:
        import capo_connect.types.analytics_filter_option_list

        out["filter_options"] = (
            capo_connect.types.analytics_filter_option_list._deserialize_json(
                data["FilterOptions"]
            )
        )
    if data.get("Filters") is not None:
        import capo_connect.types.analytics_filter_search_criteria

        out["filters"] = (
            capo_connect.types.analytics_filter_search_criteria._deserialize_json(
                data["Filters"]
            )
        )
    if data.get("Widgets") is not None:
        import capo_connect.types.analytics_dashboard_widget_list

        out["widgets"] = (
            capo_connect.types.analytics_dashboard_widget_list._deserialize_json(
                data["Widgets"]
            )
        )
    else:
        out["widgets"] = []
    if data.get("CreatedTime") is not None:
        import capo_connect.types.timestamp

        out["created_time"] = capo_connect.types.timestamp._deserialize_json(
            data["CreatedTime"]
        )
    if data.get("CreatedUser") is not None:
        import capo_connect.types.created_by_info

        out["created_user"] = capo_connect.types.created_by_info._deserialize_json(
            data["CreatedUser"]
        )
    if data.get("LastModifiedRegion") is not None:
        out["last_modified_region"] = data["LastModifiedRegion"]
    if data.get("LastModifiedTime") is not None:
        import capo_connect.types.timestamp

        out["last_modified_time"] = capo_connect.types.timestamp._deserialize_json(
            data["LastModifiedTime"]
        )
    if data.get("LastModifiedUser") is not None:
        import capo_connect.types.created_by_info

        out["last_modified_user"] = (
            capo_connect.types.created_by_info._deserialize_json(
                data["LastModifiedUser"]
            )
        )
    if data.get("Tags") is not None:
        import capo_connect.types.tag_map

        out["tags"] = capo_connect.types.tag_map._deserialize_json(data["Tags"])
    return out
