"""Generated from Smithy shape ``com.amazonaws.wellarchitected#AccountJiraConfigurationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.account_jira_issue_management_status
    import capo_wellarchitected.types.integration_status_input
    import capo_wellarchitected.types.issue_management_type
    import capo_wellarchitected.types.jira_project_key


class AccountJiraConfigurationInput(TypedDict, closed=True):
    issue_management_status: NotRequired[
        "capo_wellarchitected.types.account_jira_issue_management_status.AccountJiraIssueManagementStatus"
    ]
    """<p>Account-level: Jira issue management status.</p>"""
    issue_management_type: NotRequired[
        "capo_wellarchitected.types.issue_management_type.IssueManagementType"
    ]
    """<p>Account-level: Jira issue management type.</p>"""
    jira_project_key: NotRequired[
        "capo_wellarchitected.types.jira_project_key.JiraProjectKey"
    ]
    """<p>Account-level: Jira project key to sync workloads to.</p>"""
    integration_status: NotRequired[
        "capo_wellarchitected.types.integration_status_input.IntegrationStatusInput"
    ]
    """<p>Account-level: Configuration status of the Jira integration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AccountJiraConfigurationInput) -> dict:
    out: dict = {}
    if "issue_management_status" in value:
        import capo_wellarchitected.types.account_jira_issue_management_status

        out["IssueManagementStatus"] = (
            capo_wellarchitected.types.account_jira_issue_management_status._serialize_json(
                value["issue_management_status"]
            )
        )
    if "issue_management_type" in value:
        import capo_wellarchitected.types.issue_management_type

        out["IssueManagementType"] = (
            capo_wellarchitected.types.issue_management_type._serialize_json(
                value["issue_management_type"]
            )
        )
    if "jira_project_key" in value:
        out["JiraProjectKey"] = value["jira_project_key"]
    if "integration_status" in value:
        import capo_wellarchitected.types.integration_status_input

        out["IntegrationStatus"] = (
            capo_wellarchitected.types.integration_status_input._serialize_json(
                value["integration_status"]
            )
        )
    return out
