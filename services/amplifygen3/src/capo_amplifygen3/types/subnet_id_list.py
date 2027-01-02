"""Generated from Smithy shape ``com.amazonaws.amplifygen3#SubnetIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.subnet_id

SubnetIdList: TypeAlias = list["capo_amplifygen3.types.subnet_id.SubnetId"]


# --- restJson1 ser/de ---
def _serialize_json(value: SubnetIdList) -> list:
    return list(value)


def _deserialize_json(data: list) -> SubnetIdList:
    return [item for item in data if item is not None]
