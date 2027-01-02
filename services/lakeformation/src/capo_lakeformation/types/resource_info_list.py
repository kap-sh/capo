"""Generated from Smithy shape ``com.amazonaws.lakeformation#ResourceInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lakeformation.types.resource_info

ResourceInfoList: TypeAlias = list[
    "capo_lakeformation.types.resource_info.ResourceInfo"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ResourceInfoList:
    import capo_lakeformation.types.resource_info

    out: ResourceInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lakeformation.types.resource_info._deserialize_json(item))
    return out
