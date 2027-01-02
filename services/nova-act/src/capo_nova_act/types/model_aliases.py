"""Generated from Smithy shape ``com.amazonaws.novaact#ModelAliases``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_nova_act.types.model_alias

ModelAliases: TypeAlias = list["capo_nova_act.types.model_alias.ModelAlias"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ModelAliases:
    import capo_nova_act.types.model_alias

    out: ModelAliases = []
    for item in data:
        if item is None:
            continue
        out.append(capo_nova_act.types.model_alias._deserialize_json(item))
    return out
