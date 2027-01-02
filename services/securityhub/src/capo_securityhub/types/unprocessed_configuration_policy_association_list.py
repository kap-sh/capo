"""Generated from Smithy shape ``com.amazonaws.securityhub#UnprocessedConfigurationPolicyAssociationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.unprocessed_configuration_policy_association

UnprocessedConfigurationPolicyAssociationList: TypeAlias = list[
    "capo_securityhub.types.unprocessed_configuration_policy_association.UnprocessedConfigurationPolicyAssociation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UnprocessedConfigurationPolicyAssociationList:
    import capo_securityhub.types.unprocessed_configuration_policy_association

    out: UnprocessedConfigurationPolicyAssociationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.unprocessed_configuration_policy_association._deserialize_json(
                item
            )
        )
    return out
