"""Generated from Smithy shape ``com.amazonaws.athena#ExecutionParameters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.execution_parameter

ExecutionParameters: TypeAlias = list[
    "capo_athena.types.execution_parameter.ExecutionParameter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ExecutionParameters) -> list:
    return list(value)


def _deserialize_json(data: list) -> ExecutionParameters:
    return [item for item in data if item is not None]
