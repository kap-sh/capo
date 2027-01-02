"""Generated from Smithy shape ``com.amazonaws.s3tables#RegionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_s3tables.types.region

RegionList: TypeAlias = list["capo_s3tables.types.region.Region"]


# --- restJson1 ser/de ---
def _serialize_json(value: RegionList) -> list:
    return list(value)


def _deserialize_json(data: list) -> RegionList:
    return [item for item in data if item is not None]
