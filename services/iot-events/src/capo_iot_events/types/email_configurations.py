"""Generated from Smithy shape ``com.amazonaws.iotevents#EmailConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_events.types.email_configuration

EmailConfigurations: TypeAlias = list[
    "capo_iot_events.types.email_configuration.EmailConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: EmailConfigurations) -> list:
    import capo_iot_events.types.email_configuration

    out: list = []
    for item in value:
        out.append(capo_iot_events.types.email_configuration._serialize_json(item))
    return out


def _deserialize_json(data: list) -> EmailConfigurations:
    import capo_iot_events.types.email_configuration

    out: EmailConfigurations = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot_events.types.email_configuration._deserialize_json(item))
    return out
