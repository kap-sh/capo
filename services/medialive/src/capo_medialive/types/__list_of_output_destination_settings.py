"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfOutputDestinationSettings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.output_destination_settings

__listOfOutputDestinationSettings: TypeAlias = list[
    "capo_medialive.types.output_destination_settings.OutputDestinationSettings"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfOutputDestinationSettings) -> list:
    import capo_medialive.types.output_destination_settings

    out: list = []
    for item in value:
        out.append(
            capo_medialive.types.output_destination_settings._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> __listOfOutputDestinationSettings:
    import capo_medialive.types.output_destination_settings

    out: __listOfOutputDestinationSettings = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_medialive.types.output_destination_settings._deserialize_json(item)
        )
    return out
