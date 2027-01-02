"""Generated from Smithy shape ``com.amazonaws.ssmsap#ComponentInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_sap.types.component_info

ComponentInfoList: TypeAlias = list["capo_ssm_sap.types.component_info.ComponentInfo"]


# --- restJson1 ser/de ---
def _serialize_json(value: ComponentInfoList) -> list:
    import capo_ssm_sap.types.component_info

    out: list = []
    for item in value:
        out.append(capo_ssm_sap.types.component_info._serialize_json(item))
    return out
