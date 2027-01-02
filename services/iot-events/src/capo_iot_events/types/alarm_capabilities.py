"""Generated from Smithy shape ``com.amazonaws.iotevents#AlarmCapabilities``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_events.types.acknowledge_flow
    import capo_iot_events.types.initialization_configuration


class AlarmCapabilities(TypedDict, closed=True):
    initialization_configuration: NotRequired[
        "capo_iot_events.types.initialization_configuration.InitializationConfiguration"
    ]
    """<p>Specifies the default alarm state. The configuration applies to all alarms that were created based on this alarm model.</p>"""
    acknowledge_flow: NotRequired[
        "capo_iot_events.types.acknowledge_flow.AcknowledgeFlow"
    ]
    """<p>Specifies whether to get notified for alarm state changes.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AlarmCapabilities) -> dict:
    out: dict = {}
    if "initialization_configuration" in value:
        import capo_iot_events.types.initialization_configuration

        out["initializationConfiguration"] = (
            capo_iot_events.types.initialization_configuration._serialize_json(
                value["initialization_configuration"]
            )
        )
    if "acknowledge_flow" in value:
        import capo_iot_events.types.acknowledge_flow

        out["acknowledgeFlow"] = capo_iot_events.types.acknowledge_flow._serialize_json(
            value["acknowledge_flow"]
        )
    return out


def _deserialize_json(data: dict) -> AlarmCapabilities:
    out: AlarmCapabilities = {}  # type: ignore[typeddict-item]
    if data.get("initializationConfiguration") is not None:
        import capo_iot_events.types.initialization_configuration

        out["initialization_configuration"] = (
            capo_iot_events.types.initialization_configuration._deserialize_json(
                data["initializationConfiguration"]
            )
        )
    if data.get("acknowledgeFlow") is not None:
        import capo_iot_events.types.acknowledge_flow

        out["acknowledge_flow"] = (
            capo_iot_events.types.acknowledge_flow._deserialize_json(
                data["acknowledgeFlow"]
            )
        )
    return out
