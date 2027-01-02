"""Generated from Smithy shape ``com.amazonaws.swf#DecisionType``."""

from typing import Literal, TypeAlias

DecisionType: TypeAlias = Literal[
    "ScheduleActivityTask",
    "RequestCancelActivityTask",
    "CompleteWorkflowExecution",
    "FailWorkflowExecution",
    "CancelWorkflowExecution",
    "ContinueAsNewWorkflowExecution",
    "RecordMarker",
    "StartTimer",
    "CancelTimer",
    "SignalExternalWorkflowExecution",
    "RequestCancelExternalWorkflowExecution",
    "StartChildWorkflowExecution",
    "ScheduleLambdaFunction",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DecisionType) -> str:
    return value
