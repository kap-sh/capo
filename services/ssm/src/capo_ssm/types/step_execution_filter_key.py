"""Generated from Smithy shape ``com.amazonaws.ssm#StepExecutionFilterKey``."""

from typing import Literal, TypeAlias

StepExecutionFilterKey: TypeAlias = Literal[
    "StartTimeBefore",
    "StartTimeAfter",
    "StepExecutionStatus",
    "StepExecutionId",
    "StepName",
    "Action",
    "ParentStepExecutionId",
    "ParentStepIteration",
    "ParentStepIteratorValue",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StepExecutionFilterKey) -> str:
    return value
