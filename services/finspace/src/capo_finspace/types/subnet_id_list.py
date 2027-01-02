"""Generated from Smithy shape ``com.amazonaws.finspace#SubnetIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_finspace.types.subnet_id_string

SubnetIdList: TypeAlias = list["capo_finspace.types.subnet_id_string.SubnetIdString"]


# --- restJson1 ser/de ---
def _serialize_json(value: SubnetIdList) -> list:
    return list(value)


def _deserialize_json(data: list) -> SubnetIdList:
    return [item for item in data if item is not None]
