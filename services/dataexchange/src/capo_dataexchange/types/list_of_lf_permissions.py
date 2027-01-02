"""Generated from Smithy shape ``com.amazonaws.dataexchange#ListOfLFPermissions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dataexchange.types.lf_permission

ListOfLFPermissions: TypeAlias = list[
    "capo_dataexchange.types.lf_permission.LFPermission"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfLFPermissions:
    return [item for item in data if item is not None]
