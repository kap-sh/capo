"""Generated from Smithy shape ``com.amazonaws.sfn#ValidateStateMachineDefinitionSeverity``."""

from typing import Literal, TypeAlias, cast

ValidateStateMachineDefinitionSeverity: TypeAlias = Literal[
    "ERROR",
    "WARNING",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ValidateStateMachineDefinitionSeverity) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> ValidateStateMachineDefinitionSeverity:
    return cast(ValidateStateMachineDefinitionSeverity, data)
