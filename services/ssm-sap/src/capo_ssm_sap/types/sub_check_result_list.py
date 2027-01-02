"""Generated from Smithy shape ``com.amazonaws.ssmsap#SubCheckResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_sap.types.sub_check_result

SubCheckResultList: TypeAlias = list[
    "capo_ssm_sap.types.sub_check_result.SubCheckResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SubCheckResultList:
    import capo_ssm_sap.types.sub_check_result

    out: SubCheckResultList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm_sap.types.sub_check_result._deserialize_json(item))
    return out
