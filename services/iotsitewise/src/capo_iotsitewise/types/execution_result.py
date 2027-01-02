"""Generated from Smithy shape ``com.amazonaws.iotsitewise#ExecutionResult``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.execution_result_key
    import capo_iotsitewise.types.execution_result_value

ExecutionResult: TypeAlias = dict[
    "capo_iotsitewise.types.execution_result_key.ExecutionResultKey",
    "capo_iotsitewise.types.execution_result_value.ExecutionResultValue",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExecutionResult:
    out: ExecutionResult = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
