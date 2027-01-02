"""Generated from Smithy shape ``com.amazonaws.securityhub#BatchGetConfigurationPolicyAssociationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.configuration_policy_associations_list


class BatchGetConfigurationPolicyAssociationsRequest(TypedDict, closed=True):
    configuration_policy_association_identifiers: NotRequired[
        "capo_securityhub.types.configuration_policy_associations_list.ConfigurationPolicyAssociationsList"
    ]
    """<p> Specifies one or more target account IDs, organizational unit (OU) IDs, or the root ID to retrieve associations for. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchGetConfigurationPolicyAssociationsRequest) -> dict:
    out: dict = {}
    if "configuration_policy_association_identifiers" in value:
        import capo_securityhub.types.configuration_policy_associations_list

        out["ConfigurationPolicyAssociationIdentifiers"] = (
            capo_securityhub.types.configuration_policy_associations_list._serialize_json(
                value["configuration_policy_association_identifiers"]
            )
        )
    return out
