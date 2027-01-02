"""Generated from Smithy shape ``com.amazonaws.ssm#MaintenanceWindowExecutionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.maintenance_window_execution

MaintenanceWindowExecutionList: TypeAlias = list[
    "capo_ssm.types.maintenance_window_execution.MaintenanceWindowExecution"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> MaintenanceWindowExecutionList:
    import capo_ssm.types.maintenance_window_execution

    out: MaintenanceWindowExecutionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm.types.maintenance_window_execution._deserialize_aws_json_1_1(item)
        )
    return out
