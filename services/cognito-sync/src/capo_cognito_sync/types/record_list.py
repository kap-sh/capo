"""Generated from Smithy shape ``com.amazonaws.cognitosync#RecordList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_sync.types.record

RecordList: TypeAlias = list["capo_cognito_sync.types.record.Record"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RecordList:
    import capo_cognito_sync.types.record

    out: RecordList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cognito_sync.types.record._deserialize_json(item))
    return out
