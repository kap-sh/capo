"""Generated from Smithy shape ``com.amazonaws.greengrassv2#InstalledComponentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_greengrassv2.types.installed_component

InstalledComponentList: TypeAlias = list[
    "capo_greengrassv2.types.installed_component.InstalledComponent"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> InstalledComponentList:
    import capo_greengrassv2.types.installed_component

    out: InstalledComponentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_greengrassv2.types.installed_component._deserialize_json(item))
    return out
