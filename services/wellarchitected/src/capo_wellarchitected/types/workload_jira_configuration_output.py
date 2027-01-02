"""Generated from Smithy shape ``com.amazonaws.wellarchitected#WorkloadJiraConfigurationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.issue_management_type
    import capo_wellarchitected.types.jira_project_key
    import capo_wellarchitected.types.status_message
    import capo_wellarchitected.types.workload_issue_management_status


class WorkloadJiraConfigurationOutput(TypedDict, closed=True):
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
    status_message: NotRequired[
        "capo_wellarchitected.types.status_message.StatusMessage"
    ]
    """<p>Workload-level: Status message on configuration of the Jira integration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> WorkloadJiraConfigurationOutput:
    out: WorkloadJiraConfigurationOutput = {}  # type: ignore[typeddict-item]
    if data.get("IssueManagementStatus") is not None:
        import capo_wellarchitected.types.workload_issue_management_status

        out["issue_management_status"] = (
            capo_wellarchitected.types.workload_issue_management_status._deserialize_json(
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
    if data.get("JiraProjectKey") is not None:
        out["jira_project_key"] = data["JiraProjectKey"]
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    return out
