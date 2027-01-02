"""Generated from Smithy shape ``com.amazonaws.novaact#ModelIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_nova_act.types.model_id

ModelIdList: TypeAlias = list["capo_nova_act.types.model_id.ModelId"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ModelIdList:
    return [item for item in data if item is not None]
