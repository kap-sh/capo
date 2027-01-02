"""Generated from Smithy shape ``com.amazonaws.ssm#MaintenanceWindowExecutionTaskInvocationIdentityList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.maintenance_window_execution_task_invocation_identity

MaintenanceWindowExecutionTaskInvocationIdentityList: TypeAlias = list[
    "capo_ssm.types.maintenance_window_execution_task_invocation_identity.MaintenanceWindowExecutionTaskInvocationIdentity"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: list,
) -> MaintenanceWindowExecutionTaskInvocationIdentityList:
    import capo_ssm.types.maintenance_window_execution_task_invocation_identity

    out: MaintenanceWindowExecutionTaskInvocationIdentityList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm.types.maintenance_window_execution_task_invocation_identity._deserialize_aws_json_1_1(
                item
            )
        )
    return out


def _redact_sensitive(
    value: MaintenanceWindowExecutionTaskInvocationIdentityList,
) -> list[Any]:
    import capo_ssm.types.maintenance_window_execution_task_invocation_identity

    return [
        capo_ssm.types.maintenance_window_execution_task_invocation_identity._redact_sensitive(
            item
        )
        for item in value
    ]
