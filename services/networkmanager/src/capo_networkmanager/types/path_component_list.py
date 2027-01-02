"""Generated from Smithy shape ``com.amazonaws.networkmanager#PathComponentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.path_component

PathComponentList: TypeAlias = list[
    "capo_networkmanager.types.path_component.PathComponent"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PathComponentList:
    import capo_networkmanager.types.path_component

    out: PathComponentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_networkmanager.types.path_component._deserialize_json(item))
    return out
