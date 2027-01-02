"""Generated from Smithy shape ``com.amazonaws.amplifygen3#IntegrationConfigurationSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.integration_configuration_summary

IntegrationConfigurationSummaryList: TypeAlias = list[
    "capo_amplifygen3.types.integration_configuration_summary.IntegrationConfigurationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IntegrationConfigurationSummaryList:
    import capo_amplifygen3.types.integration_configuration_summary

    out: IntegrationConfigurationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_amplifygen3.types.integration_configuration_summary._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: IntegrationConfigurationSummaryList) -> list[Any]:
    import capo_amplifygen3.types.integration_configuration_summary

    return [
        capo_amplifygen3.types.integration_configuration_summary._redact_sensitive(item)
        for item in value
    ]
