"""Generated from Smithy shape ``com.amazonaws.ssm#MaintenanceWindowExecutionTaskIdentityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.maintenance_window_execution_task_identity

MaintenanceWindowExecutionTaskIdentityList: TypeAlias = list[
    "capo_ssm.types.maintenance_window_execution_task_identity.MaintenanceWindowExecutionTaskIdentity"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> MaintenanceWindowExecutionTaskIdentityList:
    import capo_ssm.types.maintenance_window_execution_task_identity

    out: MaintenanceWindowExecutionTaskIdentityList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm.types.maintenance_window_execution_task_identity._deserialize_aws_json_1_1(
                item
            )
        )
    return out
