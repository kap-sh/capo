"""Generated from Smithy shape ``com.amazonaws.ssmsap#ConfigurationCheckDefinitionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_sap.types.configuration_check_definition

ConfigurationCheckDefinitionList: TypeAlias = list[
    "capo_ssm_sap.types.configuration_check_definition.ConfigurationCheckDefinition"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ConfigurationCheckDefinitionList:
    import capo_ssm_sap.types.configuration_check_definition

    out: ConfigurationCheckDefinitionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm_sap.types.configuration_check_definition.deserialize_json(item)
        )
    return out
