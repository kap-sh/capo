"""Generated from Smithy shape ``com.amazonaws.mwaaserverless#WorkflowStatus``."""

from typing import Literal, TypeAlias, cast

WorkflowStatus: TypeAlias = Literal[
    "READY",
    "DELETING",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> WorkflowStatus:
    return cast(WorkflowStatus, data)
