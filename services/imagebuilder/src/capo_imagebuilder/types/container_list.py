"""Generated from Smithy shape ``com.amazonaws.imagebuilder#ContainerList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_imagebuilder.types.container

ContainerList: TypeAlias = list["capo_imagebuilder.types.container.Container"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ContainerList:
    import capo_imagebuilder.types.container

    out: ContainerList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_imagebuilder.types.container._deserialize_json(item))
    return out
