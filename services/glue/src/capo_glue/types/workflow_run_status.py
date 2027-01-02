"""Generated from Smithy shape ``com.amazonaws.glue#WorkflowRunStatus``."""

from typing import Literal, TypeAlias, cast

WorkflowRunStatus: TypeAlias = Literal[
    "RUNNING",
    "COMPLETED",
    "STOPPING",
    "STOPPED",
    "ERROR",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> WorkflowRunStatus:
    return cast(WorkflowRunStatus, data)
