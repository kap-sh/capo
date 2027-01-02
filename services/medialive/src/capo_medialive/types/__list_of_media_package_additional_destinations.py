"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfMediaPackageAdditionalDestinations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.media_package_additional_destinations

__listOfMediaPackageAdditionalDestinations: TypeAlias = list[
    "capo_medialive.types.media_package_additional_destinations.MediaPackageAdditionalDestinations"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfMediaPackageAdditionalDestinations) -> list:
    import capo_medialive.types.media_package_additional_destinations

    out: list = []
    for item in value:
        out.append(
            capo_medialive.types.media_package_additional_destinations._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> __listOfMediaPackageAdditionalDestinations:
    import capo_medialive.types.media_package_additional_destinations

    out: __listOfMediaPackageAdditionalDestinations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_medialive.types.media_package_additional_destinations._deserialize_json(
                item
            )
        )
    return out
