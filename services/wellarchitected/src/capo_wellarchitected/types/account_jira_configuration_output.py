"""Generated from Smithy shape ``com.amazonaws.wellarchitected#AccountJiraConfigurationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.account_jira_issue_management_status
    import capo_wellarchitected.types.integration_status
    import capo_wellarchitected.types.issue_management_type
    import capo_wellarchitected.types.jira_project_key
    import capo_wellarchitected.types.status_message
    import capo_wellarchitected.types.subdomain


class AccountJiraConfigurationOutput(TypedDict, closed=True):
    integration_status: NotRequired[
        "capo_wellarchitected.types.integration_status.IntegrationStatus"
    ]
    """<p>Account-level: Configuration status of the Jira integration.</p>"""
    issue_management_status: NotRequired[
        "capo_wellarchitected.types.account_jira_issue_management_status.AccountJiraIssueManagementStatus"
    ]
    """<p>Account-level: Jira issue management status.</p>"""
    issue_management_type: NotRequired[
        "capo_wellarchitected.types.issue_management_type.IssueManagementType"
    ]
    """<p>Account-level: Jira issue management type.</p>"""
    subdomain: NotRequired["capo_wellarchitected.types.subdomain.Subdomain"]
    """<p>Account-level: Jira subdomain URL.</p>"""
    jira_project_key: NotRequired[
        "capo_wellarchitected.types.jira_project_key.JiraProjectKey"
    ]
    """<p>Account-level: Jira project key to sync workloads to.</p>"""
    status_message: NotRequired[
        "capo_wellarchitected.types.status_message.StatusMessage"
    ]
    """<p>Account-level: Status message on configuration of the Jira integration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AccountJiraConfigurationOutput:
    out: AccountJiraConfigurationOutput = {}  # type: ignore[typeddict-item]
    if data.get("IntegrationStatus") is not None:
        import capo_wellarchitected.types.integration_status

        out["integration_status"] = (
            capo_wellarchitected.types.integration_status._deserialize_json(
                data["IntegrationStatus"]
            )
        )
    if data.get("IssueManagementStatus") is not None:
        import capo_wellarchitected.types.account_jira_issue_management_status

        out["issue_management_status"] = (
            capo_wellarchitected.types.account_jira_issue_management_status._deserialize_json(
                data["IssueManagementStatus"]
            )
        )
    if data.get("IssueManagementType") is not None:
        import capo_wellarchitected.types.issue_management_type

        out["issue_management_type"] = (
            capo_wellarchitected.types.issue_management_type._deserialize_json(
                data["IssueManagementType"]
            )
        )
    if data.get("Subdomain") is not None:
        out["subdomain"] = data["Subdomain"]
    if data.get("JiraProjectKey") is not None:
        out["jira_project_key"] = data["JiraProjectKey"]
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    return out
