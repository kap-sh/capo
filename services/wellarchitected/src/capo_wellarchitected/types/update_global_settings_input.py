"""Generated from Smithy shape ``com.amazonaws.wellarchitected#UpdateGlobalSettingsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.account_jira_configuration_input
    import capo_wellarchitected.types.discovery_integration_status
    import capo_wellarchitected.types.organization_sharing_status


class UpdateGlobalSettingsInput(TypedDict, closed=True):
    organization_sharing_status: NotRequired[
        "capo_wellarchitected.types.organization_sharing_status.OrganizationSharingStatus"
    ]
    """<p>The status of organization sharing settings.</p>"""
    discovery_integration_status: NotRequired[
        "capo_wellarchitected.types.discovery_integration_status.DiscoveryIntegrationStatus"
    ]
    """<p>The status of discovery support settings.</p>"""
    jira_configuration: NotRequired[
        "capo_wellarchitected.types.account_jira_configuration_input.AccountJiraConfigurationInput"
    ]
    """<p>The status of Jira integration settings.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateGlobalSettingsInput) -> dict:
    out: dict = {}
    if "organization_sharing_status" in value:
        import capo_wellarchitected.types.organization_sharing_status

        out["OrganizationSharingStatus"] = (
            capo_wellarchitected.types.organization_sharing_status._serialize_json(
                value["organization_sharing_status"]
            )
        )
    if "discovery_integration_status" in value:
        import capo_wellarchitected.types.discovery_integration_status

        out["DiscoveryIntegrationStatus"] = (
            capo_wellarchitected.types.discovery_integration_status._serialize_json(
                value["discovery_integration_status"]
            )
        )
    if "jira_configuration" in value:
        import capo_wellarchitected.types.account_jira_configuration_input

        out["JiraConfiguration"] = (
            capo_wellarchitected.types.account_jira_configuration_input._serialize_json(
                value["jira_configuration"]
            )
        )
    return out
