"""Generated from Smithy shape ``com.amazonaws.securityhub#ConfigurationPolicyAssociationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.configuration_policy_association_summary

ConfigurationPolicyAssociationSummaryList: TypeAlias = list[
    "capo_securityhub.types.configuration_policy_association_summary.ConfigurationPolicyAssociationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConfigurationPolicyAssociationSummaryList:
    import capo_securityhub.types.configuration_policy_association_summary

    out: ConfigurationPolicyAssociationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.configuration_policy_association_summary._deserialize_json(
                item
            )
        )
    return out
