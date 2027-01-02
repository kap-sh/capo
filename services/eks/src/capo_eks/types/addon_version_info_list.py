"""Generated from Smithy shape ``com.amazonaws.eks#AddonVersionInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eks.types.addon_version_info

AddonVersionInfoList: TypeAlias = list[
    "capo_eks.types.addon_version_info.AddonVersionInfo"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AddonVersionInfoList:
    import capo_eks.types.addon_version_info

    out: AddonVersionInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_eks.types.addon_version_info._deserialize_json(item))
    return out
