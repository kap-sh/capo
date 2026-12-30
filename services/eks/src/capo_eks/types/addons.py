"""Generated from Smithy shape ``com.amazonaws.eks#Addons``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eks.types.addon_info

Addons: TypeAlias = list["capo_eks.types.addon_info.AddonInfo"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> Addons:
    import capo_eks.types.addon_info

    out: Addons = []
    for item in data:
        if item is None:
            continue
        out.append(capo_eks.types.addon_info.deserialize_json(item))
    return out
