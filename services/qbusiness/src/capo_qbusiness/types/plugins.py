"""Generated from Smithy shape ``com.amazonaws.qbusiness#Plugins``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qbusiness.types.plugin

Plugins: TypeAlias = list["capo_qbusiness.types.plugin.Plugin"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Plugins:
    import capo_qbusiness.types.plugin

    out: Plugins = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qbusiness.types.plugin._deserialize_json(item))
    return out
