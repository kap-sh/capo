"""Generated from Smithy shape ``com.amazonaws.lakeformation#ResourceShareList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lakeformation.types.ram_resource_share_arn

ResourceShareList: TypeAlias = list[
    "capo_lakeformation.types.ram_resource_share_arn.RAMResourceShareArn"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ResourceShareList:
    return [item for item in data if item is not None]
