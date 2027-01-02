"""Generated from Smithy shape ``com.amazonaws.ssm#AssociationExecutionFilterKey``."""

from typing import Literal, TypeAlias

AssociationExecutionFilterKey: TypeAlias = Literal[
    "ExecutionId",
    "Status",
    "CreatedTime",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AssociationExecutionFilterKey) -> str:
    return value
