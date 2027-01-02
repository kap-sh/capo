"""Generated from Smithy shape ``com.amazonaws.ssm#MaintenanceWindowTaskParametersList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.maintenance_window_task_parameters

MaintenanceWindowTaskParametersList: TypeAlias = list[
    "capo_ssm.types.maintenance_window_task_parameters.MaintenanceWindowTaskParameters"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> MaintenanceWindowTaskParametersList:
    import capo_ssm.types.maintenance_window_task_parameters

    out: MaintenanceWindowTaskParametersList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm.types.maintenance_window_task_parameters._deserialize_aws_json_1_1(
                item
            )
        )
    return out
