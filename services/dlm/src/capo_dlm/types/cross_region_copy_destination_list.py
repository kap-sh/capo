"""Generated from Smithy shape ``com.amazonaws.dlm#CrossRegionCopyDestinationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dlm.types.cross_region_copy_target

CrossRegionCopyDestinationList: TypeAlias = list[
    "capo_dlm.types.cross_region_copy_target.CrossRegionCopyTarget"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CrossRegionCopyDestinationList) -> list:
    import capo_dlm.types.cross_region_copy_target

    out: list = []
    for item in value:
        out.append(capo_dlm.types.cross_region_copy_target._serialize_json(item))
    return out


def _deserialize_json(data: list) -> CrossRegionCopyDestinationList:
    import capo_dlm.types.cross_region_copy_target

    out: CrossRegionCopyDestinationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_dlm.types.cross_region_copy_target._deserialize_json(item))
    return out
