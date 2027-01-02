"""Generated from Smithy shape ``com.amazonaws.ssmquicksetup#ConfigurationDefinitionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_quicksetup.types.configuration_definition

ConfigurationDefinitionsList: TypeAlias = list[
    "capo_ssm_quicksetup.types.configuration_definition.ConfigurationDefinition"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConfigurationDefinitionsList:
    import capo_ssm_quicksetup.types.configuration_definition

    out: ConfigurationDefinitionsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm_quicksetup.types.configuration_definition._deserialize_json(item)
        )
    return out
