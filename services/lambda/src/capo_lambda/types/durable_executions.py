"""Generated from Smithy shape ``com.amazonaws.lambda#DurableExecutions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lambda.types.execution

DurableExecutions: TypeAlias = list["capo_lambda.types.execution.Execution"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DurableExecutions:
    import capo_lambda.types.execution

    out: DurableExecutions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lambda.types.execution._deserialize_json(item))
    return out
