"""Generated from Smithy shape ``com.amazonaws.securityagent#ExecutionContextList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.execution_context

ExecutionContextList: TypeAlias = list[
    "capo_securityagent.types.execution_context.ExecutionContext"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ExecutionContextList:
    import capo_securityagent.types.execution_context

    out: ExecutionContextList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityagent.types.execution_context._deserialize_json(item))
    return out
