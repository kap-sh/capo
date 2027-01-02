"""Generated from Smithy shape ``com.amazonaws.wellarchitected#GetGlobalSettingsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.account_jira_configuration_output
    import capo_wellarchitected.types.discovery_integration_status
    import capo_wellarchitected.types.organization_sharing_status


class GetGlobalSettingsOutput(TypedDict, closed=True):
    organization_sharing_status: NotRequired[
        "capo_wellarchitected.types.organization_sharing_status.OrganizationSharingStatus"
    ]
    """<p>Amazon Web Services Organizations sharing status.</p>"""
    discovery_integration_status: NotRequired[
        "capo_wellarchitected.types.discovery_integration_status.DiscoveryIntegrationStatus"
    ]
    """<p>Discovery integration status.</p>"""
    jira_configuration: NotRequired[
        "capo_wellarchitected.types.account_jira_configuration_output.AccountJiraConfigurationOutput"
    ]
    """<p>Jira configuration status.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetGlobalSettingsOutput:
    out: GetGlobalSettingsOutput = {}  # type: ignore[typeddict-item]
    if data.get("OrganizationSharingStatus") is not None:
        import capo_wellarchitected.types.organization_sharing_status

        out["organization_sharing_status"] = (
            capo_wellarchitected.types.organization_sharing_status._deserialize_json(
                data["OrganizationSharingStatus"]
            )
        )
    if data.get("DiscoveryIntegrationStatus") is not None:
        import capo_wellarchitected.types.discovery_integration_status

        out["discovery_integration_status"] = (
            capo_wellarchitected.types.discovery_integration_status._deserialize_json(
                data["DiscoveryIntegrationStatus"]
            )
        )
    if data.get("JiraConfiguration") is not None:
        import capo_wellarchitected.types.account_jira_configuration_output

        out["jira_configuration"] = (
            capo_wellarchitected.types.account_jira_configuration_output._deserialize_json(
                data["JiraConfiguration"]
            )
        )
    return out
