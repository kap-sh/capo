"""Generated from Smithy shape ``com.amazonaws.configservice#RemediationExecutionStatuses``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.remediation_execution_status

RemediationExecutionStatuses: TypeAlias = list[
    "capo_config_service.types.remediation_execution_status.RemediationExecutionStatus"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RemediationExecutionStatuses:
    import capo_config_service.types.remediation_execution_status

    out: RemediationExecutionStatuses = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.remediation_execution_status._deserialize_aws_json_1_1(
                item
            )
        )
    return out
