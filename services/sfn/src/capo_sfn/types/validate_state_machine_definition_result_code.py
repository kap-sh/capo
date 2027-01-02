"""Generated from Smithy shape ``com.amazonaws.sfn#ValidateStateMachineDefinitionResultCode``."""

from typing import Literal, TypeAlias, cast

ValidateStateMachineDefinitionResultCode: TypeAlias = Literal[
    "OK",
    "FAIL",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> ValidateStateMachineDefinitionResultCode:
    return cast(ValidateStateMachineDefinitionResultCode, data)
