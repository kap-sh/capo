"""Generated from Smithy shape ``com.amazonaws.imagebuilder#DistributionConfigurationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_imagebuilder.types.distribution_configuration_summary

DistributionConfigurationSummaryList: TypeAlias = list[
    "capo_imagebuilder.types.distribution_configuration_summary.DistributionConfigurationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DistributionConfigurationSummaryList:
    import capo_imagebuilder.types.distribution_configuration_summary

    out: DistributionConfigurationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_imagebuilder.types.distribution_configuration_summary._deserialize_json(
                item
            )
        )
    return out
