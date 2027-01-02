"""Generated from Smithy shape ``com.amazonaws.ssm#NodeFilterKey``."""

from typing import Literal, TypeAlias

NodeFilterKey: TypeAlias = Literal[
    "AgentType",
    "AgentVersion",
    "ComputerName",
    "InstanceId",
    "InstanceStatus",
    "IpAddress",
    "ManagedStatus",
    "PlatformName",
    "PlatformType",
    "PlatformVersion",
    "ResourceType",
    "OrganizationalUnitId",
    "OrganizationalUnitPath",
    "Region",
    "AccountId",
    "SourceType",
    "SourceId",
    "SourceLocation",
    "AvailabilityZone",
    "AvailabilityZoneId",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: NodeFilterKey) -> str:
    return value
