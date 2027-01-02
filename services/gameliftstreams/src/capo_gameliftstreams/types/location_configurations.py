"""Generated from Smithy shape ``com.amazonaws.gameliftstreams#LocationConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_gameliftstreams.types.location_configuration

LocationConfigurations: TypeAlias = list[
    "capo_gameliftstreams.types.location_configuration.LocationConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: LocationConfigurations) -> list:
    import capo_gameliftstreams.types.location_configuration

    out: list = []
    for item in value:
        out.append(
            capo_gameliftstreams.types.location_configuration._serialize_json(item)
        )
    return out
