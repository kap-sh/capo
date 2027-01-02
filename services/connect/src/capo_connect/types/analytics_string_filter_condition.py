"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsStringFilterCondition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.analytics_filter_key_type
    import capo_connect.types.analytics_string_condition_comparison
    import capo_connect.types.analytics_widget_string_list
    import capo_connect.types.string


class AnalyticsStringFilterCondition(TypedDict, closed=True):
    key: "capo_connect.types.string.String"
    """<p>The filter key.</p> <p>Valid filter keys: <code>AGENT</code> | <code>AGENT_STATUS</code> | <code>AI_AGENT_NAME</code> | <code>AI_AGENT_TYPE</code> | <code>AI_PROMPT_TYPE</code> | <code>AI_TOOL_NAME</code> | <code>AI_USE_CASE</code> | <code>AGENT_HIERARCHY_LEVEL_ONE</code> | <code>AGENT_HIERARCHY_LEVEL_TWO</code> | <code>AGENT_HIERARCHY_LEVEL_THREE</code> | <code>AGENT_HIERARCHY_LEVEL_FOUR</code> | <code>AGENT_HIERARCHY_LEVEL_FIVE</code> | <code>ASSIGNED_USER</code> | <code>BOT_ID</code> | <code>BOT_LOCALE</code> | <code>BOT_VERSION</code> | <code>CAMPAIGN</code> | <code>CAMPAIGN_DELIVERY_EVENT_TYPE</code> | <code>CASE_STATUS</code> | <code>CASE_TEMPLATE_ARN</code> | <code>CHANNEL</code> | <code>CONTACT_CATEGORY</code> | <code>CONTACT_STATE</code> | <code>contact/segmentAttributes/connect:Subtype</code> | <code>contact/segmentAttributes/connect:ValidationTestType</code> | <code>contact/segmentAttributes/connect:WorkloadType</code> | <code>CURRENT_AGENT_ADHERENCE_STATUS</code> | <code>CURRENT_AGENT_SCHEDULED_ACTIVITY</code> | <code>DELIVERY_DISPOSITION</code> | <code>EMAIL_ADDRESS</code> | <code>EVALUATED_PARTICIPANT_ID</code> | <code>EVALUATED_PARTICIPANT_TYPE</code> | <code>EVALUATION_FORM</code> | <code>EVALUATION_QUESTION</code> | <code>EVALUATION_SECTION</code> | <code>EVALUATION_SOURCE</code> | <code>EVALUATOR_ID</code> | <code>FLOW_TYPE</code> | <code>FLOWS_MODULE_RESOURCE_ID</code> | <code>FLOWS_RESOURCE_ID</code> | <code>INITIATING_FLOW</code> | <code>LAST_UPDATED_USER</code> | <code>LIFETIME_VALUE</code> | <code>PERFORMED_BY_USER_ARN</code> | <code>QUEUE</code> | <code>REPEAT_CALLER</code> | <code>ROUTING_PROFILE</code> | <code>ROUTING_STEP_EXPRESSION</code> | <code>SLA_NAME</code> | <code>SLA_STATUS</code> | <code>TELEPHONE_NUMBER</code> | <code>TEST_CASE</code> | <code>TEST_CASE_EXECUTION_RESULT</code> | </p> <p> Other valid values include user defined predefined attribute keys that have been enabled to be used for analytics.</p>"""
    comparison: "capo_connect.types.analytics_string_condition_comparison.AnalyticsStringConditionComparison"
    """<p>The comparison operator. Valid values: <code>MATCHES_ANY</code> | <code>NOT_EXISTS</code>.</p>"""
    values: NotRequired[
        "capo_connect.types.analytics_widget_string_list.AnalyticsWidgetStringList"
    ]
    """<p>The values to compare against.</p>"""
    filter_key_type: NotRequired[
        "capo_connect.types.analytics_filter_key_type.AnalyticsFilterKeyType"
    ]
    """<p>The type of the filter key. Valid values: <code>PROFICIENCY</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsStringFilterCondition) -> dict:
    out: dict = {}
    out["Key"] = value["key"]
    import capo_connect.types.analytics_string_condition_comparison

    out["Comparison"] = (
        capo_connect.types.analytics_string_condition_comparison._serialize_json(
            value["comparison"]
        )
    )
    if "values" in value:
        import capo_connect.types.analytics_widget_string_list

        out["Values"] = capo_connect.types.analytics_widget_string_list._serialize_json(
            value["values"]
        )
    if "filter_key_type" in value:
        out["FilterKeyType"] = value["filter_key_type"]
    return out


def _deserialize_json(data: dict) -> AnalyticsStringFilterCondition:
    out: AnalyticsStringFilterCondition = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    else:
        out["key"] = ""
    if data.get("Comparison") is not None:
        import capo_connect.types.analytics_string_condition_comparison

        out["comparison"] = (
            capo_connect.types.analytics_string_condition_comparison._deserialize_json(
                data["Comparison"]
            )
        )
    else:
        import typing

        out["comparison"] = typing.cast(
            "capo_connect.types.analytics_string_condition_comparison.AnalyticsStringConditionComparison",
            "",
        )
    if data.get("Values") is not None:
        import capo_connect.types.analytics_widget_string_list

        out["values"] = (
            capo_connect.types.analytics_widget_string_list._deserialize_json(
                data["Values"]
            )
        )
    if data.get("FilterKeyType") is not None:
        out["filter_key_type"] = data["FilterKeyType"]
    return out
