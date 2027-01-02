"""Generated from Smithy shape ``com.amazonaws.ssm#AssociationExecutionTargetsFilterKey``."""

from typing import Literal, TypeAlias

AssociationExecutionTargetsFilterKey: TypeAlias = Literal[
    "Status",
    "ResourceId",
    "ResourceType",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AssociationExecutionTargetsFilterKey) -> str:
    return value
