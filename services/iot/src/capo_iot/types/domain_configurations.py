"""Generated from Smithy shape ``com.amazonaws.iot#DomainConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.domain_configuration_summary

DomainConfigurations: TypeAlias = list[
    "capo_iot.types.domain_configuration_summary.DomainConfigurationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DomainConfigurations:
    import capo_iot.types.domain_configuration_summary

    out: DomainConfigurations = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.domain_configuration_summary._deserialize_json(item))
    return out
