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
    """<p>The filters that users viewing the dashboard can change.</p> <p>Valid filter options: <code>AGENT</code> | <code>AGENT_STATUS</code> | <code>AI_AGENT_NAME</code> | <code>AI_AGENT_TYPE</code> | <code>AI_PROMPT_TYPE</code> | <code>AI_TOOL_NAME</code> | <code>AI_USE_CASE</code> | <code>AGENT_HIERARCHY_LEVEL_ONE</code> | <code>AGENT_HIERARCHY_LEVEL_TWO</code> | <code>AGENT_HIERARCHY_LEVEL_THREE</code> | <code>AGENT_HIERARCHY_LEVEL_FOUR</code> | <code>AGENT_HIERARCHY_LEVEL_FIVE</code> | <code>ASSIGNED_USER</code> | <code>BOT_ID</code> | <code>BOT_LOCALE</code> | <code>BOT_VERSION</code> | <code>CAMPAIGN</code> | <code>CAMPAIGN_DELIVERY_EVENT_TYPE</code> | <code>CASE_STATUS</code> | <code>CASE_TEMPLATE_ARN</code> | <code>CHANNEL</code> | <code>CONTACT_CATEGORY</code> | <code>CONTACT_STATE</code> | <code>contact/segmentAttributes/connect:Subtype</code> | <code>contact/segmentAttributes/connect:ValidationTestType</code> | <code>contact/segmentAttributes/connect:WorkloadType</code> | <code>CURRENT_ACTIVE_SLOTS</code> | <code>CURRENT_AGENT_ADHERENCE_STATUS</code> | <code>CURRENT_AGENT_SCHEDULED_ACTIVITY</code> | <code>CURRENT_AGENT_ADHERENCE_STATUS_DURATION</code> | <code>CURRENT_AGENT_SCHEDULE_ADHERENCE</code> | <code>CURRENT_SLOTS_ACTIVE</code> | <code>DELIVERY_DISPOSITION</code> | <code>EMAIL_ADDRESS</code> | <code>EVALUATED_PARTICIPANT_ID</code> | <code>EVALUATED_PARTICIPANT_TYPE</code> | <code>EVALUATION_FORM</code> | <code>EVALUATION_QUESTION</code> | <code>EVALUATION_SECTION</code> | <code>EVALUATION_SOURCE</code> | <code>EVALUATOR_ID</code> | <code>FLOW_TYPE</code> | <code>FLOWS_MODULE_RESOURCE_ID</code> | <code>FLOWS_RESOURCE_ID</code> | <code>INITIATING_FLOW</code> | <code>LAST_UPDATED_USER</code> | <code>LIFETIME_VALUE</code> | <code>PERFORMED_BY_USER_ARN</code> | <code>PROFICIENCY</code> | <code>Q_CONNECT_ENABLED</code> | <code>QUEUE</code> | <code>REPEAT_CALLER</code> | <code>ROUTING_PROFILE</code> | <code>ROUTING_STEP_EXPRESSION</code> | <code>SLA_NAME</code> | <code>SLA_STATUS</code> | <code>TELEPHONE_NUMBER</code> | <code>TEST_CASE</code> | <code>TEST_CASE_EXECUTION_RESULT</code> | </p>"""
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
def _serialize_json(value: CreateAnalyticsDashboardRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    import capo_connect.types.analytics_dashboard_status

    out["Status"] = capo_connect.types.analytics_dashboard_status._serialize_json(
        value["status"]
    )
    if "owner_id" in value:
        out["OwnerId"] = value["owner_id"]
    if "data_segments" in value:
        import capo_connect.types.analytics_data_segment_list

        out["DataSegments"] = (
            capo_connect.types.analytics_data_segment_list._serialize_json(
                value["data_segments"]
            )
        )
    if "filters" in value:
        import capo_connect.types.analytics_filter_search_criteria

        out["Filters"] = (
            capo_connect.types.analytics_filter_search_criteria._serialize_json(
                value["filters"]
            )
        )
    if "filter_options" in value:
        import capo_connect.types.analytics_filter_option_list

        out["FilterOptions"] = (
            capo_connect.types.analytics_filter_option_list._serialize_json(
                value["filter_options"]
            )
        )
    if "template_type" in value:
        out["TemplateType"] = value["template_type"]
    if "template_version" in value:
        out["TemplateVersion"] = value["template_version"]
    if "tags" in value:
        import capo_connect.types.tag_map

        out["Tags"] = capo_connect.types.tag_map._serialize_json(value["tags"])
    if "widgets" in value:
        import capo_connect.types.analytics_dashboard_widget_list

        out["Widgets"] = (
            capo_connect.types.analytics_dashboard_widget_list._serialize_json(
                value["widgets"]
            )
        )
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    return out
