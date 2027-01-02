"""Generated from Smithy shape ``com.amazonaws.emr#JobFlowExecutionStateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr.types.job_flow_execution_state

JobFlowExecutionStateList: TypeAlias = list[
    "capo_emr.types.job_flow_execution_state.JobFlowExecutionState"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: JobFlowExecutionStateList) -> list:
    import capo_emr.types.job_flow_execution_state

    out: list = []
    for item in value:
        out.append(
            capo_emr.types.job_flow_execution_state._serialize_aws_json_1_1(item)
        )
    return out
