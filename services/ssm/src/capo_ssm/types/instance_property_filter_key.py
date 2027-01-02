"""Generated from Smithy shape ``com.amazonaws.ssm#InstancePropertyFilterKey``."""

from typing import Literal, TypeAlias

InstancePropertyFilterKey: TypeAlias = Literal[
    "InstanceIds",
    "AgentVersion",
    "PingStatus",
    "PlatformTypes",
    "DocumentName",
    "ActivationIds",
    "IamRole",
    "ResourceType",
    "AssociationStatus",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InstancePropertyFilterKey) -> str:
    return value
