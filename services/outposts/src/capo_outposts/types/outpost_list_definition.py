"""Generated from Smithy shape ``com.amazonaws.outposts#outpostListDefinition``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_outposts.types.outpost

outpostListDefinition: TypeAlias = list["capo_outposts.types.outpost.Outpost"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> outpostListDefinition:
    import capo_outposts.types.outpost

    out: outpostListDefinition = []
    for item in data:
        if item is None:
            continue
        out.append(capo_outposts.types.outpost._deserialize_json(item))
    return out
