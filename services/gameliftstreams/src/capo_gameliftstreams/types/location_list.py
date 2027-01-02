"""Generated from Smithy shape ``com.amazonaws.gameliftstreams#LocationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_gameliftstreams.types.location_name

LocationList: TypeAlias = list["capo_gameliftstreams.types.location_name.LocationName"]


# --- restJson1 ser/de ---
def _serialize_json(value: LocationList) -> list:
    return list(value)


def _deserialize_json(data: list) -> LocationList:
    return [item for item in data if item is not None]
