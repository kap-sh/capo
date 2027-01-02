"""Generated from Smithy shape ``com.amazonaws.vpclattice#ResourceConfigurationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_vpc_lattice.types.resource_configuration_summary

ResourceConfigurationSummaryList: TypeAlias = list[
    "capo_vpc_lattice.types.resource_configuration_summary.ResourceConfigurationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ResourceConfigurationSummaryList:
    import capo_vpc_lattice.types.resource_configuration_summary

    out: ResourceConfigurationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_vpc_lattice.types.resource_configuration_summary._deserialize_json(
                item
            )
        )
    return out
