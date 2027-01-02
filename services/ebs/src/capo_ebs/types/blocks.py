"""Generated from Smithy shape ``com.amazonaws.ebs#Blocks``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ebs.types.block

Blocks: TypeAlias = list["capo_ebs.types.block.Block"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Blocks:
    import capo_ebs.types.block

    out: Blocks = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ebs.types.block._deserialize_json(item))
    return out
