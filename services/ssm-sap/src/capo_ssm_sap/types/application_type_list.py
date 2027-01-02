"""Generated from Smithy shape ``com.amazonaws.ssmsap#ApplicationTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_sap.types.application_type

ApplicationTypeList: TypeAlias = list[
    "capo_ssm_sap.types.application_type.ApplicationType"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ApplicationTypeList:
    import capo_ssm_sap.types.application_type

    out: ApplicationTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm_sap.types.application_type._deserialize_json(item))
    return out
