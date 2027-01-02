"""Generated from Smithy shape ``com.amazonaws.lakeformation#LakeFormationOptInsInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lakeformation.types.lake_formation_opt_ins_info

LakeFormationOptInsInfoList: TypeAlias = list[
    "capo_lakeformation.types.lake_formation_opt_ins_info.LakeFormationOptInsInfo"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LakeFormationOptInsInfoList:
    import capo_lakeformation.types.lake_formation_opt_ins_info

    out: LakeFormationOptInsInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lakeformation.types.lake_formation_opt_ins_info._deserialize_json(item)
        )
    return out
