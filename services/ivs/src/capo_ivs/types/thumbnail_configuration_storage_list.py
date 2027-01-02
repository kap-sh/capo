"""Generated from Smithy shape ``com.amazonaws.ivs#ThumbnailConfigurationStorageList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ivs.types.thumbnail_configuration_storage

ThumbnailConfigurationStorageList: TypeAlias = list[
    "capo_ivs.types.thumbnail_configuration_storage.ThumbnailConfigurationStorage"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ThumbnailConfigurationStorageList) -> list:
    return list(value)


def _deserialize_json(data: list) -> ThumbnailConfigurationStorageList:
    return [item for item in data if item is not None]
