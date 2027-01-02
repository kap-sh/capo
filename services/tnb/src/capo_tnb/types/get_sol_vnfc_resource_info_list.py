"""Generated from Smithy shape ``com.amazonaws.tnb#GetSolVnfcResourceInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_tnb.types.get_sol_vnfc_resource_info

GetSolVnfcResourceInfoList: TypeAlias = list[
    "capo_tnb.types.get_sol_vnfc_resource_info.GetSolVnfcResourceInfo"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GetSolVnfcResourceInfoList:
    import capo_tnb.types.get_sol_vnfc_resource_info

    out: GetSolVnfcResourceInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_tnb.types.get_sol_vnfc_resource_info._deserialize_json(item))
    return out
