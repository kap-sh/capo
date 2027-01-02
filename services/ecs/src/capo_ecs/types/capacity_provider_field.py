"""Generated from Smithy shape ``com.amazonaws.ecs#CapacityProviderField``."""

from typing import Literal, TypeAlias

CapacityProviderField: TypeAlias = Literal["TAGS",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CapacityProviderField) -> str:
    return value
