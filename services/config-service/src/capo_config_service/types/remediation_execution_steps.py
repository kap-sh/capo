"""Generated from Smithy shape ``com.amazonaws.configservice#RemediationExecutionSteps``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.remediation_execution_step

RemediationExecutionSteps: TypeAlias = list[
    "capo_config_service.types.remediation_execution_step.RemediationExecutionStep"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RemediationExecutionSteps:
    import capo_config_service.types.remediation_execution_step

    out: RemediationExecutionSteps = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.remediation_execution_step._deserialize_aws_json_1_1(
                item
            )
        )
    return out
