"""Generated from Smithy shape ``com.amazonaws.ssmquicksetup#ConfigurationDefinitionsInputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_quicksetup.types.configuration_definition_input

ConfigurationDefinitionsInputList: TypeAlias = list[
    "capo_ssm_quicksetup.types.configuration_definition_input.ConfigurationDefinitionInput"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ConfigurationDefinitionsInputList) -> list:
    import capo_ssm_quicksetup.types.configuration_definition_input

    out: list = []
    for item in value:
        out.append(
            capo_ssm_quicksetup.types.configuration_definition_input._serialize_json(
                item
            )
        )
    return out
