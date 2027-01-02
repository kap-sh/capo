"""Generated from Smithy shape ``com.amazonaws.dlm#CrossRegionCopyTargetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dlm.types.cross_region_copy_target

CrossRegionCopyTargetList: TypeAlias = list[
    "capo_dlm.types.cross_region_copy_target.CrossRegionCopyTarget"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CrossRegionCopyTargetList) -> list:
    import capo_dlm.types.cross_region_copy_target

    out: list = []
    for item in value:
        out.append(capo_dlm.types.cross_region_copy_target._serialize_json(item))
    return out


def _deserialize_json(data: list) -> CrossRegionCopyTargetList:
    import capo_dlm.types.cross_region_copy_target

    out: CrossRegionCopyTargetList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_dlm.types.cross_region_copy_target._deserialize_json(item))
    return out
