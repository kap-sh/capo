"""Generated from Smithy shape ``com.amazonaws.finspace#TickerplantLogVolumes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_finspace.types.volume_name

TickerplantLogVolumes: TypeAlias = list["capo_finspace.types.volume_name.VolumeName"]


# --- restJson1 ser/de ---
def _serialize_json(value: TickerplantLogVolumes) -> list:
    return list(value)


def _deserialize_json(data: list) -> TickerplantLogVolumes:
    return [item for item in data if item is not None]
