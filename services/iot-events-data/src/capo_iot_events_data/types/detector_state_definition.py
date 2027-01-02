"""Generated from Smithy shape ``com.amazonaws.ioteventsdata#DetectorStateDefinition``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot_events_data.types.state_name
    import capo_iot_events_data.types.timer_definitions
    import capo_iot_events_data.types.variable_definitions


class DetectorStateDefinition(TypedDict, closed=True):
    state_name: "capo_iot_events_data.types.state_name.StateName"
    """<p>The name of the new state of the detector (instance).</p>"""
    variables: "capo_iot_events_data.types.variable_definitions.VariableDefinitions"
    """<p>The new values of the detector's variables. Any variable whose value isn't specified is cleared.</p>"""
    timers: "capo_iot_events_data.types.timer_definitions.TimerDefinitions"
    """<p>The new values of the detector's timers. Any timer whose value isn't specified is cleared, and its timeout event won't occur.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DetectorStateDefinition) -> dict:
    out: dict = {}
    out["stateName"] = value["state_name"]
    import capo_iot_events_data.types.variable_definitions

    out["variables"] = capo_iot_events_data.types.variable_definitions._serialize_json(
        value["variables"]
    )
    import capo_iot_events_data.types.timer_definitions

    out["timers"] = capo_iot_events_data.types.timer_definitions._serialize_json(
        value["timers"]
    )
    return out
