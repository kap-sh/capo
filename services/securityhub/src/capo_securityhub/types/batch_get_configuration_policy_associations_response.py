"""Generated from Smithy shape ``com.amazonaws.securityhub#BatchGetConfigurationPolicyAssociationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.configuration_policy_association_list
    import capo_securityhub.types.unprocessed_configuration_policy_association_list


class BatchGetConfigurationPolicyAssociationsResponse(TypedDict, closed=True):
    configuration_policy_associations: NotRequired[
        "capo_securityhub.types.configuration_policy_association_list.ConfigurationPolicyAssociationList"
    ]
    """<p> Describes associations for the target accounts, OUs, or the root. </p>"""
    unprocessed_configuration_policy_associations: NotRequired[
        "capo_securityhub.types.unprocessed_configuration_policy_association_list.UnprocessedConfigurationPolicyAssociationList"
    ]
    """<p> An array of configuration policy associations, one for each configuration policy association identifier, that was specified in the request but couldn’t be processed due to an error. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchGetConfigurationPolicyAssociationsResponse:
    out: BatchGetConfigurationPolicyAssociationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ConfigurationPolicyAssociations") is not None:
        import capo_securityhub.types.configuration_policy_association_list

        out["configuration_policy_associations"] = (
            capo_securityhub.types.configuration_policy_association_list._deserialize_json(
                data["ConfigurationPolicyAssociations"]
            )
        )
    if data.get("UnprocessedConfigurationPolicyAssociations") is not None:
        import capo_securityhub.types.unprocessed_configuration_policy_association_list

        out["unprocessed_configuration_policy_associations"] = (
            capo_securityhub.types.unprocessed_configuration_policy_association_list._deserialize_json(
                data["UnprocessedConfigurationPolicyAssociations"]
            )
        )
    return out
