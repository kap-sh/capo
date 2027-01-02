"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#ConfigurationBundleSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.configuration_bundle_summary

ConfigurationBundleSummaryList: TypeAlias = list[
    "capo_bedrock_agentcore_control.types.configuration_bundle_summary.ConfigurationBundleSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConfigurationBundleSummaryList:
    import capo_bedrock_agentcore_control.types.configuration_bundle_summary

    out: ConfigurationBundleSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agentcore_control.types.configuration_bundle_summary._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: ConfigurationBundleSummaryList) -> list[Any]:
    import capo_bedrock_agentcore_control.types.configuration_bundle_summary

    return [
        capo_bedrock_agentcore_control.types.configuration_bundle_summary._redact_sensitive(
            item
        )
        for item in value
    ]
