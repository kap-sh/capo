"""Generated from Smithy shape ``com.amazonaws.ioteventsdata#AlarmState``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_events_data.types.alarm_state_name
    import capo_iot_events_data.types.customer_action
    import capo_iot_events_data.types.rule_evaluation
    import capo_iot_events_data.types.system_event


class AlarmState(TypedDict, closed=True):
    state_name: NotRequired[
        "capo_iot_events_data.types.alarm_state_name.AlarmStateName"
    ]
    """<p>The name of the alarm state. The state name can be one of the following values:</p> <ul> <li> <p> <code>DISABLED</code> - When the alarm is in the <code>DISABLED</code> state, it isn't ready to evaluate data. To enable the alarm, you must change the alarm to the <code>NORMAL</code> state.</p> </li> <li> <p> <code>NORMAL</code> - When the alarm is in the <code>NORMAL</code> state, it's ready to evaluate data.</p> </li> <li> <p> <code>ACTIVE</code> - If the alarm is in the <code>ACTIVE</code> state, the alarm is invoked.</p> </li> <li> <p> <code>ACKNOWLEDGED</code> - When the alarm is in the <code>ACKNOWLEDGED</code> state, the alarm was invoked and you acknowledged the alarm.</p> </li> <li> <p> <code>SNOOZE_DISABLED</code> - When the alarm is in the <code>SNOOZE_DISABLED</code> state, the alarm is disabled for a specified period of time. After the snooze time, the alarm automatically changes to the <code>NORMAL</code> state. </p> </li> <li> <p> <code>LATCHED</code> - When the alarm is in the <code>LATCHED</code> state, the alarm was invoked. However, the data that the alarm is currently evaluating is within the specified range. To change the alarm to the <code>NORMAL</code> state, you must acknowledge the alarm.</p> </li> </ul>"""
    rule_evaluation: NotRequired[
        "capo_iot_events_data.types.rule_evaluation.RuleEvaluation"
    ]
    """<p>Information needed to evaluate data.</p>"""
    customer_action: NotRequired[
        "capo_iot_events_data.types.customer_action.CustomerAction"
    ]
    """<p>Contains information about the action that you can take to respond to the alarm.</p>"""
    system_event: NotRequired["capo_iot_events_data.types.system_event.SystemEvent"]
    """<p>Contains information about alarm state changes.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AlarmState:
    out: AlarmState = {}  # type: ignore[typeddict-item]
    if data.get("stateName") is not None:
        import capo_iot_events_data.types.alarm_state_name

        out["state_name"] = (
            capo_iot_events_data.types.alarm_state_name._deserialize_json(
                data["stateName"]
            )
        )
    if data.get("ruleEvaluation") is not None:
        import capo_iot_events_data.types.rule_evaluation

        out["rule_evaluation"] = (
            capo_iot_events_data.types.rule_evaluation._deserialize_json(
                data["ruleEvaluation"]
            )
        )
    if data.get("customerAction") is not None:
        import capo_iot_events_data.types.customer_action

        out["customer_action"] = (
            capo_iot_events_data.types.customer_action._deserialize_json(
                data["customerAction"]
            )
        )
    if data.get("systemEvent") is not None:
        import capo_iot_events_data.types.system_event

        out["system_event"] = capo_iot_events_data.types.system_event._deserialize_json(
            data["systemEvent"]
        )
    return out
