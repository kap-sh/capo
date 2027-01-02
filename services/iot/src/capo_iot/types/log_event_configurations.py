"""Generated from Smithy shape ``com.amazonaws.iot#LogEventConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.log_event_configuration

LogEventConfigurations: TypeAlias = list[
    "capo_iot.types.log_event_configuration.LogEventConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: LogEventConfigurations) -> list:
    import capo_iot.types.log_event_configuration

    out: list = []
    for item in value:
        out.append(capo_iot.types.log_event_configuration._serialize_json(item))
    return out


def _deserialize_json(data: list) -> LogEventConfigurations:
    import capo_iot.types.log_event_configuration

    out: LogEventConfigurations = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.log_event_configuration._deserialize_json(item))
    return out
