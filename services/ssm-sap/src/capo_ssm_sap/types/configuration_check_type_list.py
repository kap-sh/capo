"""Generated from Smithy shape ``com.amazonaws.ssmsap#ConfigurationCheckTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_sap.types.configuration_check_type

ConfigurationCheckTypeList: TypeAlias = list[
    "capo_ssm_sap.types.configuration_check_type.ConfigurationCheckType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ConfigurationCheckTypeList) -> list:
    import capo_ssm_sap.types.configuration_check_type

    out: list = []
    for item in value:
        out.append(capo_ssm_sap.types.configuration_check_type._serialize_json(item))
    return out
