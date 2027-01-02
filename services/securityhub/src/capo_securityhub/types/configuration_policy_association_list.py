"""Generated from Smithy shape ``com.amazonaws.securityhub#ConfigurationPolicyAssociationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.configuration_policy_association_summary

ConfigurationPolicyAssociationList: TypeAlias = list[
    "capo_securityhub.types.configuration_policy_association_summary.ConfigurationPolicyAssociationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConfigurationPolicyAssociationList:
    import capo_securityhub.types.configuration_policy_association_summary

    out: ConfigurationPolicyAssociationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.configuration_policy_association_summary._deserialize_json(
                item
            )
        )
    return out
