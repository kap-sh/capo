"""Generated from Smithy shape ``com.amazonaws.transfer#ExecutionStepResults``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transfer.types.execution_step_result

ExecutionStepResults: TypeAlias = list[
    "capo_transfer.types.execution_step_result.ExecutionStepResult"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ExecutionStepResults:
    import capo_transfer.types.execution_step_result

    out: ExecutionStepResults = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_transfer.types.execution_step_result._deserialize_aws_json_1_1(item)
        )
    return out
