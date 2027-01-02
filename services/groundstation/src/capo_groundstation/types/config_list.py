"""Generated from Smithy shape ``com.amazonaws.groundstation#ConfigList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_groundstation.types.config_list_item

ConfigList: TypeAlias = list["capo_groundstation.types.config_list_item.ConfigListItem"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConfigList:
    import capo_groundstation.types.config_list_item

    out: ConfigList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_groundstation.types.config_list_item._deserialize_json(item))
    return out
