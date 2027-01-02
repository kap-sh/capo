"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfMediaPackageOutputDestinationSettings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.media_package_output_destination_settings

__listOfMediaPackageOutputDestinationSettings: TypeAlias = list[
    "capo_medialive.types.media_package_output_destination_settings.MediaPackageOutputDestinationSettings"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfMediaPackageOutputDestinationSettings) -> list:
    import capo_medialive.types.media_package_output_destination_settings

    out: list = []
    for item in value:
        out.append(
            capo_medialive.types.media_package_output_destination_settings._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> __listOfMediaPackageOutputDestinationSettings:
    import capo_medialive.types.media_package_output_destination_settings

    out: __listOfMediaPackageOutputDestinationSettings = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_medialive.types.media_package_output_destination_settings._deserialize_json(
                item
            )
        )
    return out
