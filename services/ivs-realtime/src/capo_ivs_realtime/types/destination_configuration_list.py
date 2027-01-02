"""Generated from Smithy shape ``com.amazonaws.ivsrealtime#DestinationConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ivs_realtime.types.destination_configuration

DestinationConfigurationList: TypeAlias = list[
    "capo_ivs_realtime.types.destination_configuration.DestinationConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DestinationConfigurationList) -> list:
    import capo_ivs_realtime.types.destination_configuration

    out: list = []
    for item in value:
        out.append(
            capo_ivs_realtime.types.destination_configuration._serialize_json(item)
        )
    return out
