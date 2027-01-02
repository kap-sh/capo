"""Generated from Smithy shape ``com.amazonaws.xray#AliasList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_xray.types.alias

AliasList: TypeAlias = list["capo_xray.types.alias.Alias"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AliasList:
    import capo_xray.types.alias

    out: AliasList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_xray.types.alias._deserialize_json(item))
    return out
