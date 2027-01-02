"""Generated from Smithy shape ``com.amazonaws.wellarchitected#WorkloadJiraConfigurationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.issue_management_type
    import capo_wellarchitected.types.jira_project_key
    import capo_wellarchitected.types.workload_issue_management_status


class WorkloadJiraConfigurationInput(TypedDict, closed=True):
    issue_management_status: NotRequired[
        "capo_wellarchitected.types.workload_issue_management_status.WorkloadIssueManagementStatus"
    ]
    """<p>Workload-level: Jira issue management status.</p>"""
    issue_management_type: NotRequired[
        "capo_wellarchitected.types.issue_management_type.IssueManagementType"
    ]
    """<p>Workload-level: Jira issue management type.</p>"""
    jira_project_key: NotRequired[
        "capo_wellarchitected.types.jira_project_key.JiraProjectKey"
    ]
    """<p>Workload-level: Jira project key to sync workloads to.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: WorkloadJiraConfigurationInput) -> dict:
    out: dict = {}
    if "issue_management_status" in value:
        import capo_wellarchitected.types.workload_issue_management_status

        out["IssueManagementStatus"] = (
            capo_wellarchitected.types.workload_issue_management_status._serialize_json(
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
    return out
