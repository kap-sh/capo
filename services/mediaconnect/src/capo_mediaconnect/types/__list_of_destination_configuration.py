"""Generated from Smithy shape ``com.amazonaws.mediaconnect#__listOfDestinationConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.destination_configuration

__listOfDestinationConfiguration: TypeAlias = list[
    "capo_mediaconnect.types.destination_configuration.DestinationConfiguration"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfDestinationConfiguration:
    import capo_mediaconnect.types.destination_configuration

    out: __listOfDestinationConfiguration = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediaconnect.types.destination_configuration._deserialize_json(item)
        )
    return out
