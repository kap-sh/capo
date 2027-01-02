"""Generated from Smithy shape ``com.amazonaws.ssm#DescribeMaintenanceWindowExecutionTasksResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.maintenance_window_execution_task_identity_list
    import capo_ssm.types.next_token


class DescribeMaintenanceWindowExecutionTasksResult(TypedDict, closed=True):
    window_execution_task_identities: NotRequired[
        "capo_ssm.types.maintenance_window_execution_task_identity_list.MaintenanceWindowExecutionTaskIdentityList"
    ]
    """<p>Information about the task executions.</p>"""
    next_token: NotRequired["capo_ssm.types.next_token.NextToken"]
    """<p>The token to use when requesting the next set of items. If there are no additional items to return, the string is empty.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> DescribeMaintenanceWindowExecutionTasksResult:
    out: DescribeMaintenanceWindowExecutionTasksResult = {}  # type: ignore[typeddict-item]
    if data.get("WindowExecutionTaskIdentities") is not None:
        import capo_ssm.types.maintenance_window_execution_task_identity_list

        out["window_execution_task_identities"] = (
            capo_ssm.types.maintenance_window_execution_task_identity_list._deserialize_aws_json_1_1(
                data["WindowExecutionTaskIdentities"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
