"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfRouterDestinationSettings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.router_destination_settings

__listOfRouterDestinationSettings: TypeAlias = list[
    "capo_medialive.types.router_destination_settings.RouterDestinationSettings"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfRouterDestinationSettings) -> list:
    import capo_medialive.types.router_destination_settings

    out: list = []
    for item in value:
        out.append(
            capo_medialive.types.router_destination_settings._serialize_json(item)
        )
    return out
