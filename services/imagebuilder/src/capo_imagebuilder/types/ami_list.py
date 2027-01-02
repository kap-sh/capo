"""Generated from Smithy shape ``com.amazonaws.imagebuilder#AmiList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_imagebuilder.types.ami

AmiList: TypeAlias = list["capo_imagebuilder.types.ami.Ami"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AmiList:
    import capo_imagebuilder.types.ami

    out: AmiList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_imagebuilder.types.ami._deserialize_json(item))
    return out
