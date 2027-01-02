"""Generated from Smithy shape ``com.amazonaws.imagebuilder#ComponentVersionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_imagebuilder.types.component_version

ComponentVersionList: TypeAlias = list[
    "capo_imagebuilder.types.component_version.ComponentVersion"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ComponentVersionList:
    import capo_imagebuilder.types.component_version

    out: ComponentVersionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_imagebuilder.types.component_version._deserialize_json(item))
    return out
