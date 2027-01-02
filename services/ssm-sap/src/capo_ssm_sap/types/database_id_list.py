"""Generated from Smithy shape ``com.amazonaws.ssmsap#DatabaseIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_sap.types.database_id

DatabaseIdList: TypeAlias = list["capo_ssm_sap.types.database_id.DatabaseId"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DatabaseIdList:
    return [item for item in data if item is not None]
