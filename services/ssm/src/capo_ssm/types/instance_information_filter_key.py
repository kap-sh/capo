"""Generated from Smithy shape ``com.amazonaws.ssm#InstanceInformationFilterKey``."""

from typing import Literal, TypeAlias

InstanceInformationFilterKey: TypeAlias = Literal[
    "InstanceIds",
    "AgentVersion",
    "PingStatus",
    "PlatformTypes",
    "ActivationIds",
    "IamRole",
    "ResourceType",
    "AssociationStatus",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InstanceInformationFilterKey) -> str:
    return value
