"""Generated from Smithy shape ``com.amazonaws.iotevents#Actions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_events.types.action

Actions: TypeAlias = list["capo_iot_events.types.action.Action"]


# --- restJson1 ser/de ---
def _serialize_json(value: Actions) -> list:
    import capo_iot_events.types.action

    out: list = []
    for item in value:
        out.append(capo_iot_events.types.action._serialize_json(item))
    return out


def _deserialize_json(data: list) -> Actions:
    import capo_iot_events.types.action

    out: Actions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot_events.types.action._deserialize_json(item))
    return out
