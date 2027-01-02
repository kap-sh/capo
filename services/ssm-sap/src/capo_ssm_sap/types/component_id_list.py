"""Generated from Smithy shape ``com.amazonaws.ssmsap#ComponentIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_sap.types.component_id

ComponentIdList: TypeAlias = list["capo_ssm_sap.types.component_id.ComponentId"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ComponentIdList:
    return [item for item in data if item is not None]
