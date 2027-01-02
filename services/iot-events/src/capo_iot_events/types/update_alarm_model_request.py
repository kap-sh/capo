"""Generated from Smithy shape ``com.amazonaws.iotevents#UpdateAlarmModelRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_events.types.alarm_capabilities
    import capo_iot_events.types.alarm_event_actions
    import capo_iot_events.types.alarm_model_description
    import capo_iot_events.types.alarm_model_name
    import capo_iot_events.types.alarm_notification
    import capo_iot_events.types.alarm_rule
    import capo_iot_events.types.amazon_resource_name
    import capo_iot_events.types.severity


class UpdateAlarmModelRequest(TypedDict, closed=True):
    alarm_model_name: "capo_iot_events.types.alarm_model_name.AlarmModelName"
    """<p>The name of the alarm model.</p>"""
    alarm_model_description: NotRequired[
        "capo_iot_events.types.alarm_model_description.AlarmModelDescription"
    ]
    """<p>The description of the alarm model.</p>"""
    role_arn: "capo_iot_events.types.amazon_resource_name.AmazonResourceName"
    """<p>The ARN of the IAM role that allows the alarm to perform actions and access AWS resources. For more information, see <a href="https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html">Amazon Resource Names (ARNs)</a> in the <i>AWS General Reference</i>.</p>"""
    severity: NotRequired["capo_iot_events.types.severity.Severity"]
    """<p>A non-negative integer that reflects the severity level of the alarm.</p>"""
    alarm_rule: "capo_iot_events.types.alarm_rule.AlarmRule"
    """<p>Defines when your alarm is invoked.</p>"""
    alarm_notification: NotRequired[
        "capo_iot_events.types.alarm_notification.AlarmNotification"
    ]
    """<p>Contains information about one or more notification actions.</p>"""
    alarm_event_actions: NotRequired[
        "capo_iot_events.types.alarm_event_actions.AlarmEventActions"
    ]
    """<p>Contains information about one or more alarm actions.</p>"""
    alarm_capabilities: NotRequired[
        "capo_iot_events.types.alarm_capabilities.AlarmCapabilities"
    ]
    """<p>Contains the configuration information of alarm state changes.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateAlarmModelRequest) -> dict:
    out: dict = {}
    if "alarm_model_description" in value:
        out["alarmModelDescription"] = value["alarm_model_description"]
    out["roleArn"] = value["role_arn"]
    if "severity" in value:
        out["severity"] = value["severity"]
    import capo_iot_events.types.alarm_rule

    out["alarmRule"] = capo_iot_events.types.alarm_rule._serialize_json(
        value["alarm_rule"]
    )
    if "alarm_notification" in value:
        import capo_iot_events.types.alarm_notification

        out["alarmNotification"] = (
            capo_iot_events.types.alarm_notification._serialize_json(
                value["alarm_notification"]
            )
        )
    if "alarm_event_actions" in value:
        import capo_iot_events.types.alarm_event_actions

        out["alarmEventActions"] = (
            capo_iot_events.types.alarm_event_actions._serialize_json(
                value["alarm_event_actions"]
            )
        )
    if "alarm_capabilities" in value:
        import capo_iot_events.types.alarm_capabilities

        out["alarmCapabilities"] = (
            capo_iot_events.types.alarm_capabilities._serialize_json(
                value["alarm_capabilities"]
            )
        )
    return out
