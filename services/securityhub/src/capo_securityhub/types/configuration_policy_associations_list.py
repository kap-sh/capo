"""Generated from Smithy shape ``com.amazonaws.securityhub#ConfigurationPolicyAssociationsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.configuration_policy_association

ConfigurationPolicyAssociationsList: TypeAlias = list[
    "capo_securityhub.types.configuration_policy_association.ConfigurationPolicyAssociation"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ConfigurationPolicyAssociationsList) -> list:
    import capo_securityhub.types.configuration_policy_association

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.configuration_policy_association._serialize_json(
                item
            )
        )
    return out
