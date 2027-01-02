"""Generated from Smithy shape ``com.amazonaws.securityhub#ConfigurationPolicySummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.configuration_policy_summary

ConfigurationPolicySummaryList: TypeAlias = list[
    "capo_securityhub.types.configuration_policy_summary.ConfigurationPolicySummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConfigurationPolicySummaryList:
    import capo_securityhub.types.configuration_policy_summary

    out: ConfigurationPolicySummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.configuration_policy_summary._deserialize_json(item)
        )
    return out
