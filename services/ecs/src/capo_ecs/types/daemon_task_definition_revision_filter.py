"""Generated from Smithy shape ``com.amazonaws.ecs#DaemonTaskDefinitionRevisionFilter``."""

from typing import Literal, TypeAlias

DaemonTaskDefinitionRevisionFilter: TypeAlias = Literal["LAST_REGISTERED",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DaemonTaskDefinitionRevisionFilter) -> str:
    return value
