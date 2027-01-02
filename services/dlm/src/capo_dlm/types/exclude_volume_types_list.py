"""Generated from Smithy shape ``com.amazonaws.dlm#ExcludeVolumeTypesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dlm.types.volume_type_values

ExcludeVolumeTypesList: TypeAlias = list[
    "capo_dlm.types.volume_type_values.VolumeTypeValues"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ExcludeVolumeTypesList) -> list:
    return list(value)


def _deserialize_json(data: list) -> ExcludeVolumeTypesList:
    return [item for item in data if item is not None]
