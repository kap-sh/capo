"""Generated from Smithy shape ``com.amazonaws.ecs#Scope``."""

from typing import Literal, TypeAlias, cast

Scope: TypeAlias = Literal[
    "task",
    "shared",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Scope) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> Scope:
    return cast(Scope, data)
