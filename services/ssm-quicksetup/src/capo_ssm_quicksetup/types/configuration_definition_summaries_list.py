"""Generated from Smithy shape ``com.amazonaws.ssmquicksetup#ConfigurationDefinitionSummariesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_quicksetup.types.configuration_definition_summary

ConfigurationDefinitionSummariesList: TypeAlias = list[
    "capo_ssm_quicksetup.types.configuration_definition_summary.ConfigurationDefinitionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConfigurationDefinitionSummariesList:
    import capo_ssm_quicksetup.types.configuration_definition_summary

    out: ConfigurationDefinitionSummariesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm_quicksetup.types.configuration_definition_summary._deserialize_json(
                item
            )
        )
    return out
