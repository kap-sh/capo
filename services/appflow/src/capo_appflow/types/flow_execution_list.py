"""Generated from Smithy shape ``com.amazonaws.appflow#FlowExecutionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appflow.types.execution_record

FlowExecutionList: TypeAlias = list[
    "capo_appflow.types.execution_record.ExecutionRecord"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FlowExecutionList:
    import capo_appflow.types.execution_record

    out: FlowExecutionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appflow.types.execution_record._deserialize_json(item))
    return out
