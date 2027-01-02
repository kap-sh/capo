"""Generated from Smithy shape ``com.amazonaws.connect#ExecutionRecordList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.execution_record

ExecutionRecordList: TypeAlias = list[
    "capo_connect.types.execution_record.ExecutionRecord"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ExecutionRecordList:
    import capo_connect.types.execution_record

    out: ExecutionRecordList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.execution_record._deserialize_json(item))
    return out
