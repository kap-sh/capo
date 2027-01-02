"""Generated from Smithy shape ``com.amazonaws.imagebuilder#InfrastructureConfigurationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_imagebuilder.types.infrastructure_configuration_summary

InfrastructureConfigurationSummaryList: TypeAlias = list[
    "capo_imagebuilder.types.infrastructure_configuration_summary.InfrastructureConfigurationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> InfrastructureConfigurationSummaryList:
    import capo_imagebuilder.types.infrastructure_configuration_summary

    out: InfrastructureConfigurationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_imagebuilder.types.infrastructure_configuration_summary._deserialize_json(
                item
            )
        )
    return out
