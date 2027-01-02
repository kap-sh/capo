"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsDashboardWidget``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.analytics_dashboard_metric_configuration
    import capo_connect.types.analytics_filter_option_list
    import capo_connect.types.analytics_widget_description
    import capo_connect.types.analytics_widget_id
    import capo_connect.types.analytics_widget_name
    import capo_connect.types.analytics_widget_overrides
    import capo_connect.types.analytics_widget_presentation
    import capo_connect.types.analytics_widget_ref_id
    import capo_connect.types.analytics_widget_template_type
    import capo_connect.types.analytics_widget_template_version


class AnalyticsDashboardWidget(TypedDict, closed=True):
    id: NotRequired["capo_connect.types.analytics_widget_id.AnalyticsWidgetId"]
    """<p>The identifier of the saved widget to link.</p>"""
    name: NotRequired["capo_connect.types.analytics_widget_name.AnalyticsWidgetName"]
    """<p>The name of an inline widget.</p>"""
    description: NotRequired[
        "capo_connect.types.analytics_widget_description.AnalyticsWidgetDescription"
    ]
    """<p>The description of an inline widget.</p>"""
    presentation: NotRequired[
        "capo_connect.types.analytics_widget_presentation.AnalyticsWidgetPresentation"
    ]
    """<p>The presentation of an inline widget, as a JSON string. Some presentation properties are required as indicated below.</p> <ul> <li> <p> <code>Type</code>: The presentation type for the widget. Valid values are: <code>SUMMARY_ROW</code> | <code>TABLE</code> | <code>CHART</code>.</p> <p>Required: Yes</p> </li> <li> <p> <code>ColSpan</code>: The column span of the widget.</p> <p>Valid Range: Minimum value of 1. Maximum value of 6.</p> <p>Required: Yes</p> </li> <li> <p> <code>RowSpan</code>: The row span of the widget.</p> <p>Valid Range: Minimum value of 1. Maximum value of 100.</p> <p>Required: Yes</p> </li> <li> <p> <code>PageSize</code>: The page size of the widget, for a <code>TABLE</code> or <code>CHART</code> type.</p> <p>Valid Range: Minimum value of 1. Maximum value of 200.</p> <p>Required: No</p> </li> <li> <p> <code>Layout</code>: The layout for the widget. It applies to type <code>CHART</code>. Valid values are: <code>VERTICAL</code> | <code>HORIZONTAL</code>. It defaults to <code>VERTICAL</code>.</p> <p>Required: No</p> </li> <li> <p> <code>StackingProperties</code>: The stacking properties for the widget, which enables series stacking. It applies to type <code>CHART</code>. It includes the following:</p> <ul> <li> <p> <code>Id</code>: The identifier of the second grouping set to enable stacking on.</p> </li> </ul> <p>Required: No</p> </li> <li> <p> <code>Mark</code>: The mark applied to all data for the widget. It applies to type <code>CHART</code>. Valid values are: <code>BAR</code> | <code>LINE</code>.</p> <p>Required: No</p> </li> <li> <p> <code>ExpandAll</code>: The display setting for rows to be all expanded, for a <code>TABLE</code> type. Valid values are: <code>true</code> | <code>false</code>. It defaults to <code>false</code>.</p> <p>Required: No</p> </li> <li> <p> <code>Annotations</code>: The annotations for the widget. It applies to type <code>CHART</code>. It includes the following:</p> <ul> <li> <p> <code>Mark</code>: The mark for the annotation. Valid values are: <code>LINE</code>.</p> <p>Required: Yes</p> </li> <li> <p> <code>AnnotationType</code>: The type for the annotation. Valid values are: </p> <ul> <li> <p> <code>LAST_UPDATE</code>: The most recent metric update. Useful for intraday timeseries charts.</p> </li> </ul> <p>Required: Yes</p> </li> <li> <p> <code>Points</code>: The points for the annotation. It includes the following:</p> <ul> <li> <p> <code>X</code>: The point on the x-axis. Can be set to <code>{now}</code> for when <code>LAST_UPDATE</code> is set for the type.</p> </li> </ul> <p>Required: Yes</p> </li> </ul> <p>Required: No</p> </li> </ul>"""
    filter_options: NotRequired[
        "capo_connect.types.analytics_filter_option_list.AnalyticsFilterOptionList"
    ]
    """<p>The filters that users viewing an inline widget can change.</p> <p>Valid filter options: <code>AGENT</code> | <code>AGENT_STATUS</code> | <code>AI_AGENT_NAME</code> | <code>AI_AGENT_TYPE</code> | <code>AI_PROMPT_TYPE</code> | <code>AI_TOOL_NAME</code> | <code>AI_USE_CASE</code> | <code>AGENT_HIERARCHY_LEVEL_ONE</code> | <code>AGENT_HIERARCHY_LEVEL_TWO</code> | <code>AGENT_HIERARCHY_LEVEL_THREE</code> | <code>AGENT_HIERARCHY_LEVEL_FOUR</code> | <code>AGENT_HIERARCHY_LEVEL_FIVE</code> | <code>ASSIGNED_USER</code> | <code>BOT_ID</code> | <code>BOT_LOCALE</code> | <code>BOT_VERSION</code> | <code>CAMPAIGN</code> | <code>CAMPAIGN_DELIVERY_EVENT_TYPE</code> | <code>CASE_STATUS</code> | <code>CASE_TEMPLATE_ARN</code> | <code>CHANNEL</code> | <code>CONTACT_CATEGORY</code> | <code>CONTACT_STATE</code> | <code>contact/segmentAttributes/connect:Subtype</code> | <code>contact/segmentAttributes/connect:ValidationTestType</code> | <code>contact/segmentAttributes/connect:WorkloadType</code> | <code>CURRENT_ACTIVE_SLOTS</code> | <code>CURRENT_AGENT_ADHERENCE_STATUS</code> | <code>CURRENT_AGENT_SCHEDULED_ACTIVITY</code> | <code>CURRENT_AGENT_ADHERENCE_STATUS_DURATION</code> | <code>CURRENT_AGENT_SCHEDULE_ADHERENCE</code> | <code>CURRENT_SLOTS_ACTIVE</code> | <code>DELIVERY_DISPOSITION</code> | <code>EMAIL_ADDRESS</code> | <code>EVALUATED_PARTICIPANT_ID</code> | <code>EVALUATED_PARTICIPANT_TYPE</code> | <code>EVALUATION_FORM</code> | <code>EVALUATION_QUESTION</code> | <code>EVALUATION_SECTION</code> | <code>EVALUATION_SOURCE</code> | <code>EVALUATOR_ID</code> | <code>FLOW_TYPE</code> | <code>FLOWS_MODULE_RESOURCE_ID</code> | <code>FLOWS_RESOURCE_ID</code> | <code>INITIATING_FLOW</code> | <code>LAST_UPDATED_USER</code> | <code>LIFETIME_VALUE</code> | <code>PERFORMED_BY_USER_ARN</code> | <code>PROFICIENCY</code> | <code>Q_CONNECT_ENABLED</code> | <code>QUEUE</code> | <code>REPEAT_CALLER</code> | <code>ROUTING_PROFILE</code> | <code>ROUTING_STEP_EXPRESSION</code> | <code>SLA_NAME</code> | <code>SLA_STATUS</code> | <code>TELEPHONE_NUMBER</code> | <code>TEST_CASE</code> | <code>TEST_CASE_EXECUTION_RESULT</code> | </p>"""
    metric_configuration: NotRequired[
        "capo_connect.types.analytics_dashboard_metric_configuration.AnalyticsDashboardMetricConfiguration"
    ]
    """<p>The metric configuration of the widget. For an inline widget, this defines the metrics. For a linked widget, set only <code>Overrides</code>.</p>"""
    template_type: NotRequired[
        "capo_connect.types.analytics_widget_template_type.AnalyticsWidgetTemplateType"
    ]
    """<p>The template type of an inline widget. This is only relevant for Amazon Web Services managed widget templates.</p>"""
    template_version: NotRequired[
        "capo_connect.types.analytics_widget_template_version.AnalyticsWidgetTemplateVersion"
    ]
    """<p>The template version of an inline widget. This is only relevant for Amazon Web Services managed widget templates.</p>"""
    ref_id: NotRequired[
        "capo_connect.types.analytics_widget_ref_id.AnalyticsWidgetRefId"
    ]
    """<p>The reference ID of the widget on this dashboard. If you leave it out, Connect Customer generates a new one on every create and update, so set it when the reference ID must stay stable.</p>"""
    overrides: NotRequired[
        "capo_connect.types.analytics_widget_overrides.AnalyticsWidgetOverrides"
    ]
    """<p>Overrides for a linked saved widget, as a JSON string.</p> <ul> <li> <p> <code>Name</code>: The name for the widget. </p> </li> <li> <p> <code>ColSpan</code>: The column span of the widget.</p> <p>Valid Range: Minimum value of 1. Maximum value of 6.</p> </li> <li> <p> <code>RowSpan</code>: The row span of the widget.</p> <p>Valid Range: Minimum value of 1. Maximum value of 100.</p> </li> <li> <p> <code>PageSize</code>: The page size of the widget, for a <code>TABLE</code> or <code>CHART</code> type.</p> <p>Valid Range: Minimum value of 1. Maximum value of 200.</p> </li> <li> <p> <code>ExpandAll</code>: The display setting for rows to be all expanded, for a <code>TABLE</code> type. Valid values are: <code>true</code> | <code>false</code>. It defaults to <code>false</code>.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsDashboardWidget) -> dict:
    out: dict = {}
    if "id" in value:
        out["Id"] = value["id"]
    if "name" in value:
        out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    if "presentation" in value:
        out["Presentation"] = value["presentation"]
    if "filter_options" in value:
        import capo_connect.types.analytics_filter_option_list

        out["FilterOptions"] = (
            capo_connect.types.analytics_filter_option_list._serialize_json(
                value["filter_options"]
            )
        )
    if "metric_configuration" in value:
        import capo_connect.types.analytics_dashboard_metric_configuration

        out["MetricConfiguration"] = (
            capo_connect.types.analytics_dashboard_metric_configuration._serialize_json(
                value["metric_configuration"]
            )
        )
    if "template_type" in value:
        out["TemplateType"] = value["template_type"]
    if "template_version" in value:
        out["TemplateVersion"] = value["template_version"]
    if "ref_id" in value:
        out["RefId"] = value["ref_id"]
    if "overrides" in value:
        out["Overrides"] = value["overrides"]
    return out


def _deserialize_json(data: dict) -> AnalyticsDashboardWidget:
    out: AnalyticsDashboardWidget = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Presentation") is not None:
        out["presentation"] = data["Presentation"]
    if data.get("FilterOptions") is not None:
        import capo_connect.types.analytics_filter_option_list

        out["filter_options"] = (
            capo_connect.types.analytics_filter_option_list._deserialize_json(
                data["FilterOptions"]
            )
        )
    if data.get("MetricConfiguration") is not None:
        import capo_connect.types.analytics_dashboard_metric_configuration

        out["metric_configuration"] = (
            capo_connect.types.analytics_dashboard_metric_configuration._deserialize_json(
                data["MetricConfiguration"]
            )
        )
    if data.get("TemplateType") is not None:
        out["template_type"] = data["TemplateType"]
    if data.get("TemplateVersion") is not None:
        out["template_version"] = data["TemplateVersion"]
    if data.get("RefId") is not None:
        out["ref_id"] = data["RefId"]
    if data.get("Overrides") is not None:
        out["overrides"] = data["Overrides"]
    return out
